"""Parse external rewrite-rule collections, keep the rules in the +,-,*,&,|,^,~ fragment,
decide each at every width (rulecheck.decide) and time z3 at 64 bits.

    python -I tools/rules_external.py ruler   FILE ...       # Ruler/egg s-expression rules
    python -I tools/rules_external.py alive   FILE ...       # Alive .opt transformations
    python -I tools/rules_external.py list    FILE ...       # our hand-transcribed lists (tab separated)
  options:  --z3 SECONDS (default 10, 0 = skip z3)   --out out/NAME.jsonl

All input files are untrusted data: they are read as text and parsed; nothing is executed.
"""
import ast, json, os, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rulecheck import decide, parse, names_of, z3_check

# ------------------------------------------------------------------ Ruler / egg s-expressions
RULER_OPS = {"+": "+", "--": "-", "*": "*", "&": "&", "|": "|", "^": "^"}

def sexp(tokens):
    t = tokens.pop(0)
    if t == "(":
        lst = []
        while tokens[0] != ")":
            lst.append(sexp(tokens))
        tokens.pop(0)
        return lst
    return t

def ruler_expr(e):
    if isinstance(e, str):
        if e.startswith("?"): return "v_" + e[1:]
        if re.fullmatch(r"-?\d+", e): return e
        raise ValueError("atom " + e)
    op, *args = e
    if op in RULER_OPS and len(args) == 2:
        return f"({ruler_expr(args[0])} {RULER_OPS[op]} {ruler_expr(args[1])})"
    if op == "-" and len(args) == 1: return f"(-{ruler_expr(args[0])})"
    if op == "~" and len(args) == 1: return f"(~{ruler_expr(args[0])})"
    raise ValueError("operator " + op)

def read_ruler(path):
    for i, line in enumerate(open(path, errors="replace")):
        line = line.strip()
        if not line or "==>" not in line: continue
        l, r = line.split("==>")
        rec = {"source": f"{os.path.basename(path)}:{i+1}", "text": line}
        try:
            tl = sexp(l.replace("(", " ( ").replace(")", " ) ").split())
            tr = sexp(r.replace("(", " ( ").replace(")", " ) ").split())
            rec["lhs"], rec["rhs"] = ruler_expr(tl), ruler_expr(tr)
        except ValueError as e:
            rec["outside"] = str(e)
        yield rec

# ------------------------------------------------------------------ Alive .opt
BIN = {"add": "+", "sub": "-", "mul": "*", "and": "&", "or": "|", "xor": "^"}
FLAGS = {"nsw", "nuw", "exact"}

def split_top(s, sep=","):
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(": depth += 1
        if ch == ")": depth -= 1
        if ch == sep and depth == 0:
            out.append(cur); cur = ""
        else:
            cur += ch
    out.append(cur)
    return [x.strip() for x in out]

def alive_operand(s, env):
    s = s.strip()
    s = re.sub(r"^i\d+\s+", "", s)                         # typed operand
    if s in ("true", "false", "undef", "null"): raise ValueError("operand " + s)
    def var(m):
        n = m.group(1)
        return f"({env[n]})" if n in env else "v_" + n
    py = re.sub(r"%([A-Za-z_][\w.]*)", var, s)
    py = re.sub(r"\b(C\d*)\b", r"c_\1", py)
    py = py.replace("/u", "//").replace("u>", ">").replace("u<", "<")
    parse(py)                                                 # raises ValueError outside fragment
    return py if re.fullmatch(r"[\w]+", py) else f"({py})"

def read_alive(path):
    text = open(path, errors="replace").read()
    blocks = re.split(r"\n(?=Name:)", "\n" + text)
    for b in blocks:
        lines = [l.split(";")[0].rstrip() for l in b.strip().splitlines()]
        lines = [l for l in lines if l.strip()]
        if not lines or not lines[0].startswith("Name:"): continue
        rec = {"source": f"{os.path.basename(path)}", "name": lines[0][5:].strip(),
               "text": "\n".join(lines)}
        try:
            pre = [l[4:].strip() for l in lines if l.startswith("Pre:")]
            body = [l.strip() for l in lines[1:] if not l.startswith("Pre:")]
            if "=>" not in body: raise ValueError("no =>")
            k = body.index("=>")
            src, tgt = body[:k], body[k+1:]
            flags, widths = set(), set()
            def define(lines_, env):
                last = None
                for l in lines_:
                    m = re.fullmatch(r"%([\w.]+)\s*=\s*(.*)", l)
                    if not m: raise ValueError("line " + l)
                    name, rhs = m.groups()
                    words = rhs.split(None, 1)
                    op = words[0]
                    if op in BIN:
                        rest = words[1]
                        while rest.split(None, 1)[0] in FLAGS:
                            flags.add(rest.split(None, 1)[0]); rest = rest.split(None, 1)[1]
                        mw = re.match(r"i(\d+)\s+", rest)
                        if mw: widths.add(int(mw.group(1)))
                        a, bb = split_top(rest)
                        env[name] = f"{alive_operand(a, env)} {BIN[op]} {alive_operand(bb, env)}"
                    elif op == "shl":
                        rest = words[1]
                        while rest.split(None, 1)[0] in FLAGS:
                            flags.add(rest.split(None, 1)[0]); rest = rest.split(None, 1)[1]
                        mw = re.match(r"i(\d+)\s+", rest)
                        if mw: widths.add(int(mw.group(1)))
                        a, bb = split_top(rest)
                        if not re.fullmatch(r"\d+", bb.strip()): raise ValueError("shl by non-literal")
                        env[name] = f"{alive_operand(a, env)} * {1 << int(bb)}"
                        rec["shl_literal"] = max(rec.get("shl_literal", 0), int(bb))
                    elif rhs.startswith("%") or re.fullmatch(r"-?\d+|C\d*", rhs):
                        env[name] = alive_operand(rhs, env)
                    else:
                        raise ValueError("op " + op)
                    last = name
                return last
            senv = {}
            root = define(src, senv)
            tenv = dict(senv)
            define(tgt, tenv)
            subst = {}
            for p in pre:
                for c in split_top(p.replace("&&", "\x00"), "\x00"):
                    c = c.strip()
                    if c.startswith("hasOneUse("): continue      # profitability only, no semantics
                    m = re.fullmatch(r"(C\d*)\s*==\s*(.+)|(.+?)\s*==\s*(C\d*)", c)
                    if not m: raise ValueError("precondition " + c)
                    sym, e = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
                    subst["c_" + sym] = alive_operand(e, {})
                    if re.search(rf"\bc_{sym}\b", subst["c_" + sym]): raise ValueError("precondition recursive")
            lhs, rhs = senv[root], tenv[root]
            for s_, e in subst.items():
                lhs = re.sub(rf"\b{s_}\b", f"({e})", lhs); rhs = re.sub(rf"\b{s_}\b", f"({e})", rhs)
            rec.update(lhs=lhs, rhs=rhs)
            if flags: rec["flags"] = sorted(flags)
            if widths: rec["pinned_widths"] = sorted(widths)
            if subst: rec["pre_substituted"] = subst
        except (ValueError, KeyError, IndexError) as e:
            rec["outside"] = str(e)[:60]
        yield rec

# ------------------------------------------------------------------ hand-transcribed lists
def read_list(path):
    for i, line in enumerate(open(path)):
        line = line.rstrip("\n")
        if not line or line.startswith("#"): continue
        parts = line.split("\t")
        rec = {"source": f"{os.path.basename(path)}:{i+1}", "name": parts[0],
               "lhs": parts[1], "rhs": parts[2], "text": line}
        if len(parts) > 3 and parts[3]: rec["validated_width"] = int(parts[3])
        if len(parts) > 4: rec["ref"] = parts[4]
        yield rec

# ------------------------------------------------------------------ driver
def run(kind, files, z3_timeout, out_path):
    reader = {"ruler": read_ruler, "alive": read_alive, "list": read_list}[kind]
    recs = [r for f in files for r in reader(f)]
    seen = {}
    for r in recs:
        if "outside" in r: continue
        key = (r["lhs"], r["rhs"])
        if key in seen:
            r.update({k: seen[key][k] for k in seen[key] if k in ("verdict", "method", "width", "inputs",
                      "smallest_width", "smallest_inputs", "smallest_confirmed", "confirmed",
                      "z3_64", "z3_64_s", "tool_seconds")}); r["duplicate_of"] = seen[key]["source"]
            continue
        d = decide(r["lhs"], r["rhs"])
        r.update({k: v for k, v in d.items() if k not in ("lhs", "rhs")})
        if z3_timeout:
            tl, tr = parse(r["lhs"]), parse(r["rhs"])
            res, dt = z3_check(tl, tr, names_of(tl, tr) or ["_d"], 64, z3_timeout)
            r["z3_64"], r["z3_64_s"] = res, round(dt, 3)
        has_mul = "*" in r["lhs"] + r["rhs"]
        r["has_mul_of_vars"] = bool(re.search(r"[\w)]\s*\*\s*[(\w]", r["lhs"] + " " + r["rhs"])) and has_mul
        seen[key] = r
    with open(out_path, "w") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")
    # summary
    tot = len(recs); inside = [r for r in recs if "outside" not in r]
    from collections import Counter
    c = Counter(r["verdict"] for r in inside)
    why = Counter(re.sub(r"[: ].*", "", r["outside"]) if r["outside"].split()[0] not in ("op", "operator", "precondition") else " ".join(r["outside"].split()[:2]) for r in recs if "outside" in r)
    print(f"{kind}: {tot} rules, {len(inside)} in fragment ({sum('flags' in r for r in inside)} with nsw/nuw/exact flags), verdicts {dict(c)}")
    if z3_timeout:
        cz = Counter(r.get("z3_64") for r in inside)
        print(f"  z3 at 64 bits ({z3_timeout}s): {dict(cz)}; max time {max((r.get('z3_64_s',0) for r in inside), default=0):.2f}s")
    print("  outside, by first reason:", dict(why.most_common(12)))
    for r in inside:
        if r["verdict"] != "proved" or r.get("z3_64") not in (None, "unsat"):
            print("  **", r["source"], r.get("name", ""), r["verdict"], r.get("method"), "| z3:", r.get("z3_64"),
                  "| smallest width", r.get("smallest_width"), r.get("smallest_inputs"), "| pinned", r.get("pinned_widths"),
                  "| confirmed", r.get("smallest_confirmed"), "\n     ", r["lhs"], " == ", r["rhs"])
    return recs

if __name__ == "__main__":
    a = sys.argv[1:]
    z3t = 10.0; out = None
    if "--z3" in a:
        i = a.index("--z3"); z3t = float(a[i+1]); del a[i:i+2]
    if "--out" in a:
        i = a.index("--out"); out = a[i+1]; del a[i:i+2]
    kind, files = a[0], a[1:]
    out = out or os.path.join(HERE, "..", "out", f"{kind}.jsonl")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    run(kind, files, z3t, out)

#!/usr/bin/env python3
"""Random std::optional programs shaped like the model's predicted cases, plus "mirrored"
variants with the same semantics but reversed successor order (if/else swapped with a negated
condition, switch cases listed in reverse order).  Runs bugprone-unchecked-optional-access under
clang-tidy 17..22 and compares, per function, the set of warned access ids.

usage: gen_fuzz.py OUTDIR NFILES FUNCS_PER_FILE SEED [goto_mode]
  goto_mode: 'pure' (goto-loop bodies never write optionals/flags; default) or 'any'

Each access sits on its own line tagged `// A<id>`, so warnings map to ids across variants.
Each function starts with a sentinel access; a function without its sentinel warning was not
analysed to completion (in practice: the block-visit limit).
"""
import json, os, random, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

VERSIONS = [18, 19, 20, 21, 22]  # 17 dropped: its SAT budget makes some files run for minutes
VARIANTS = (0, 1, 2, 3)
TIMEOUT = 30
HERE = os.path.dirname(os.path.abspath(__file__))
HEADER = "#include <optional>\nint g(int);\nbool c(int);\nvoid use(int);\n"


class Gen:
    def __init__(self, rng, goto_mode):
        self.rng, self.goto_mode = rng, goto_mode
        self.acc = 0
        self.lab = 0
        self.loopvar = 0

    def aid(self):
        self.acc += 1
        return self.acc

    def simple(self, pure):
        r = self.rng
        a, b = r.randrange(2), r.randrange(2)
        writes = [
            f"o{a} = p;", f"o{a} = 1;", f"o{a}.reset();", f"o{a} = o{1-a};",
            f"ok{a} = o{a}.has_value();", f"ok{a} = false;",
            f"if (c(x)) {{ o{a} = p; ok{a} = p.has_value(); }}",
        ]
        reads = [
            ("use(*o{a}); // A{i}", 1), ("if (ok{a}) use(*o{a}); // A{i}", 1),
            ("if (o{a}) use(*o{a}); // A{i}", 1), ("if (!o{a}) return 0;", 0),
            ("x = g(x);", 0),
        ]
        if not pure and r.random() < 0.55:
            return [r.choice(writes)]
        t, n = r.choice(reads)
        return [t.format(a=a, i=self.aid() if n else 0)]

    def block(self, depth, pure, n=None):
        n = n or self.rng.randint(1, 3)
        out = []
        for _ in range(n):
            out += self.stmt(depth, pure)
        return out

    def stmt(self, depth, pure):
        r = self.rng
        if depth >= 2 or r.random() < 0.45:
            return self.simple(pure)
        k = r.choice(["if", "while", "for", "do", "gotoswitch", "goto"])
        d = depth + 1
        if k == "if":
            A, B = self.block(d, pure), self.block(d, pure)
            return [("IF", A, B)]
        if k == "while":
            return [("WHILE", self.block(d, pure))]
        if k == "for":
            self.loopvar += 1
            v = f"i{self.loopvar}"
            return [f"for (int {v} = 0; c({v}); ++{v}) {{"] + self.block(d, pure) + ["}"]
        if k == "do":
            return ["do {"] + self.block(d, pure) + ["} while (c(x));"]
        gp = pure or self.goto_mode == "pure"
        self.lab += 1
        L = f"L{self.lab}"
        if k == "goto":
            return [f"{L}:", "x = g(x);"] + self.block(d, gp) + [f"if (c(x)) goto {L};"]
        # luaD_precall shape: retry: switch { ... default: body; goto retry; }
        cases = [("case 0:", self.block(d, pure) + ["break;"]),
                 ("case 1:", self.block(d, pure) + ["return 0;"]),
                 ("default:", ["x = g(x);"] + self.block(d, gp) + [f"goto {L};"])]
        return [("SWITCH", L, cases)]


def render(items, m, ind="  "):
    """m=0 plain, m=1 if/switch successors reversed, m=2/3 while loops rewritten as
    for(;;) with the exit test first (exit successor first / body successor first)."""
    mirror = m == 1
    out = []
    for it in items:
        if isinstance(it, str):
            out.append(ind + it)
        elif it[0] == "WHILE":
            if m == 2:
                out.append(ind + "for (;;) { if (!c(x)) break;"); out += render(it[1], m, ind + "  ")
                out.append(ind + "}")
            elif m == 3:
                out.append(ind + "for (;;) { if (c(x)) {"); out += render(it[1], m, ind + "  ")
                out.append(ind + "} else break; }")
            else:
                out.append(ind + "while (c(x)) {"); out += render(it[1], m, ind + "  ")
                out.append(ind + "}")
        elif it[0] == "IF":
            _, A, B = it
            if mirror:
                out.append(ind + "if (!c(x)) {"); out += render(B, m, ind + "  ")
                out.append(ind + "} else {"); out += render(A, m, ind + "  ")
            else:
                out.append(ind + "if (c(x)) {"); out += render(A, m, ind + "  ")
                out.append(ind + "} else {"); out += render(B, m, ind + "  ")
            out.append(ind + "}")
        else:
            _, L, cases = it
            out.append(f"{L}:")
            out.append(ind + "switch (g(x)) {")
            for lab, body in (reversed(cases) if mirror else cases):
                out.append(ind + "  " + lab + " {")
                out += render(body, m, ind + "    ")
                out.append(ind + "  }")
            out.append(ind + "}")
    return out


def make_file(path, nfuncs, rng, goto_mode, mirror_seed_list):
    """Write path_{m}.cpp for the variants m in VARIANTS; return their line->id maps."""
    funcs = []
    for fi in range(nfuncs):
        gen = Gen(rng, goto_mode)
        body = gen.block(0, False, n=rng.randint(2, 4))
        tail = [f"if (ok0) use(*o0); // A{gen.aid()}", f"if (ok1) use(*o1); // A{gen.aid()}",
                f"use(*o0); // A{gen.aid()}"]
        funcs.append((fi, body, tail))
    maps = []
    for m in VARIANTS:
        lines = HEADER.splitlines()
        lmap = {}
        for fi, body, tail in funcs:
            lines.append(f"int f{fi}(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {{")
            lines.append("  std::optional<int> s; use(*s); // S")
            lines.append("  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();")
            lines += render(body, m) + ["  " + t for t in tail] + ["  return 0;", "}"]
        for ln, text in enumerate(lines, 1):
            mm = re.search(r"// (A\d+|S)$", text)
            if mm:
                fn = max(i for i, l in enumerate(lines[:ln]) if l.startswith("int f"))
                fname = re.match(r"int (f\d+)", lines[fn]).group(1)
                lmap[ln] = (fname, mm.group(1))
        with open(f"{path}_{m}.cpp", "w") as f:
            f.write("\n".join(lines) + "\n")
        maps.append(lmap)
    return maps


def tidy(v, path, lmap):
    try:
        p = subprocess.run([f"clang-tidy-{v}", "-checks=-*,bugprone-unchecked-optional-access", path,
                            "--", "-std=c++17", "-isystem", os.path.join(HERE, "mock")],
                           capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:  # wall-clock limit (SAT-heavy files); file excluded
        return {fname: {"TIMEOUT"} for fname, _ in lmap.values()}
    if "error:" in p.stdout + p.stderr:
        raise RuntimeError(f"compile error {v} {path}:\n{p.stdout}{p.stderr}")
    res = {}
    for fname, _ in lmap.values():
        res.setdefault(fname, set())
    for ln in re.findall(r":(\d+):\d+: warning: unchecked access", p.stdout):
        fname, aid = lmap[int(ln)]
        res[fname].add(aid)
    return res


def main():
    outdir, nfiles, nf, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    goto_mode = sys.argv[5] if len(sys.argv) > 5 else "pure"
    os.makedirs(outdir, exist_ok=True)
    rng = random.Random(seed)
    jobs = []
    for k in range(nfiles):
        base = os.path.join(outdir, f"fz{k:03d}")
        maps = make_file(base, nf, rng, goto_mode, None)
        for m in VARIANTS:
            for v in VERSIONS:
                jobs.append((k, m, v, f"{base}_{m}.cpp", maps[VARIANTS.index(m)]))
    with ThreadPoolExecutor(6) as ex:
        outs = list(ex.map(lambda j: (j[:3], tidy(j[2], j[3], j[4])), jobs))
    R = {key: r for key, r in outs}  # (file, mirror, version) -> {func: set(ids)}
    stats = {"functions": 0, "timeout": {}, "aborted": {}, "version_diff": {},
             "version_diff_both_complete": {}, "mirror_diff": {}}
    def bump(d, key):
        stats[d][key] = stats[d].get(key, 0) + 1
    detail = []
    for k in range(nfiles):
        for fname in R[(k, 0, VERSIONS[0])]:
            stats["functions"] += 1
            for m in VARIANTS:
                for v in VERSIONS:
                    if "TIMEOUT" in R[(k, m, v)][fname]:
                        bump("timeout", f"m{m}v{v}")
                    elif "S" not in R[(k, m, v)][fname]:
                        bump("aborted", f"m{m}v{v}")
            for m in VARIANTS:
                for v1, v2 in zip(VERSIONS, VERSIONS[1:]):
                    a, b = R[(k, m, v1)][fname], R[(k, m, v2)][fname]
                    if a != b and "TIMEOUT" not in a | b:
                        key = f"m{m} {v1}->{v2}"
                        bump("version_diff", key)
                        if "S" in a and "S" in b:
                            bump("version_diff_both_complete", key)
                        detail.append((f"fz{k:03d}_{m}", fname, v1, sorted(a), v2, sorted(b)))
            for m1, m2 in ((0, 1), (2, 3)):
                for v in VERSIONS:
                    a, b = R[(k, m1, v)][fname], R[(k, m2, v)][fname]
                    if a != b and "TIMEOUT" not in a | b:
                        key = f"m{m1}/m{m2} v{v}"
                        bump("mirror_diff", key)
                        detail.append((f"fz{k:03d}", fname, f"v{v} m{m1}", sorted(a), f"m{m2}", sorted(b)))
    print(json.dumps(stats, indent=1))
    for d in detail:
        print(*d)


if __name__ == "__main__":
    main()

"""Evaluate simplify.py on public MBA benchmark files (lines `obfuscated,groundtruth`).

    python -I simplify_eval.py [--n 300] [--timeout 20] [--seed 0] [--dump out.jsonl] FILE [FILE ...]

--shard i/m runs every m-th sampled pair starting at i (to spread a file over processes);
--summarise A.jsonl B.jsonl ... prints the table from the --dump files of earlier runs.
--timeout T: the simplifier gets a budget of T seconds per expression (it keeps what it has when
the budget runs out), then the end-to-end proof gets another T seconds.

Only the obfuscated half of each line is given to the simplifier; the ground truth is read
afterwards, for scoring.  Dataset text is parsed (ast.parse + a whitelist of node types), never
evaluated.  Per file:

  n          pairs tried (a seeded random sample of --n lines; --n 0 takes the whole file)
  proved     output proved equal to the input at EVERY width by an existing exact checker, end to end
             (minterm canonical form / nested.equal / bitserial.check); 'identity' outputs, where
             the simplifier gave the input back, are NOT counted here
  stepwise   every rewrite step was proved by a checker, but the end-to-end check did not decide
  unchanged  simplifier returned the input (nothing shorter found)
  fail       timeout / unsupported syntax / error
  <=gt       output has at most as many AST nodes as the ground truth as written in the file
  <=gt*      same against the ground truth after deleting factors `1*` (generator artefacts)
  <gt*       strictly fewer nodes than the tidied ground truth
  same       output is the ground truth up to commutativity/associativity of + * & | ^, the
             placement of minus signs and `1*`
  S(e)=S(gt) the simplifier, run on the ground truth as well, returns the identical string (the
             criterion "ii" of the GAMBA paper, section 6); expected for polynomial MBA, where
             the computed output is a function of the canonical polynomial, open for the rest
  shortest   output is certified shortest by the exact oracle table of simplify.py: no polynomial
             MBA expression over the same variables with constants in {0, +-1, +-2} has fewer
             nodes (only decidable for outputs of <= 9 nodes on <= 2 variables, <= 7 on 3)
  gt long    the same table contains an expression strictly shorter than the tidied ground truth
  med out/gt* median of (output nodes / tidied ground-truth nodes)
  med out/in  median of (output nodes / input nodes)
The denominators of <=gt, <=gt*, <gt*, same and the medians are the `proved` outputs only.
Every proved output is also compared with the input on random 64-bit values by an independent
interpreter (column `bug` must be 0).
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import ast, json, os, random, signal, statistics, sys, time
from simplify import rewrite, verify, size, ast_to_tree, parse, tsize, oracle_lookup, show


def interp(node, env, mask):
    """independent reference semantics on machine words"""
    if isinstance(node, ast.Expression): return interp(node.body, env, mask)
    if isinstance(node, ast.Name): return env[node.id] & mask
    if isinstance(node, ast.Constant) and isinstance(node.value, int): return node.value & mask
    if isinstance(node, ast.UnaryOp):
        v = interp(node.operand, env, mask)
        if isinstance(node.op, ast.Invert): return ~v & mask
        if isinstance(node.op, ast.USub): return -v & mask
        if isinstance(node.op, ast.UAdd): return v
    if isinstance(node, ast.BinOp):
        a, b = interp(node.left, env, mask), interp(node.right, env, mask)
        t = type(node.op)
        if t is ast.Add: return (a + b) & mask
        if t is ast.Sub: return (a - b) & mask
        if t is ast.Mult: return (a * b) & mask
        if t is ast.BitAnd: return a & b
        if t is ast.BitOr: return a | b
        if t is ast.BitXor: return a ^ b
        if t is ast.Pow and isinstance(node.right, ast.Constant) and 0 <= node.right.value < 64:
            return pow(a, node.right.value, mask + 1)
    raise ValueError("unsupported node " + type(node).__name__)


def tidy(t):
    """delete multiplications by 1 (and turn -1*e into -e)"""
    k = t[0]
    if k in ('v', 'c'):
        return t
    if k in ('~', 'neg'):
        return (k, tidy(t[1]))
    if k == '**':
        return (k, tidy(t[1]), t[2])
    a, b = tidy(t[1]), tidy(t[2])
    if k == '*':
        for x, y in ((a, b), (b, a)):
            if x == ('c', 1):
                return y
            if x == ('c', -1):
                return ('neg', y)
    if k == '+' and b[0] == 'neg':
        return ('-', a, b[1])
    if k == '-' and b[0] == 'neg':
        return ('+', a, b[1])
    return (k, a, b)


def canon(t):
    """normal form modulo associativity/commutativity of + * & | ^, sign placement and 1*"""
    def terms(t, sign, out):
        k = t[0]
        if k == '+':
            terms(t[1], sign, out); terms(t[2], sign, out)
        elif k == '-':
            terms(t[1], sign, out); terms(t[2], -sign, out)
        elif k == 'neg':
            terms(t[1], -sign, out)
        else:
            coef, facs = factors(t)
            out.append((sign * coef, facs))
    def factors(t):
        k = t[0]
        if k == 'c':
            return t[1], ()
        if k == '*':
            c1, f1 = factors(t[1]); c2, f2 = factors(t[2])
            return c1 * c2, tuple(sorted(f1 + f2, key=repr))
        if k == 'neg':
            c, f = factors(t[1])
            return -c, f
        if k == '**' and t[2] <= 8:
            c, f = factors(t[1])
            if len(f) <= 1:
                return c ** t[2], f * t[2]
        return 1, (canon(t),)
    k = t[0]
    if k == 'v':
        return t
    if k in ('&', '|', '^'):
        items = []
        def flat(x):
            if x[0] == k:
                flat(x[1]); flat(x[2])
            else:
                items.append(canon(x))
        flat(t)
        return (k, tuple(sorted(items, key=repr)))
    if k == '~':
        a = canon(t[1])
        return a[1] if a[0] == '~' else ('~', a)
    if k == '**' and not (t[2] <= 8):
        return ('**', canon(t[1]), t[2])
    out = []
    terms(t, 1, out)
    const = sum(c for c, f in out if not f)
    rest = sorted(((c, f) for c, f in out if f), key=repr)
    if const == 0 and len(rest) == 1 and rest[0][0] == 1 and len(rest[0][1]) == 1:
        return rest[0][1][0]
    return ('sum', const, tuple(rest))


class Timeout(Exception):
    pass

def _alarm(*_):
    raise Timeout()


def read_pairs(path):
    out = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for ln, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(",")
            if len(parts) >= 2:
                out.append((ln, parts[0].strip(), parts[1].strip()))
    return out


def run(path, n, timeout, seed, dump=None, shard=(0, 1)):
    pairs = read_pairs(path)
    if n and len(pairs) > n:
        pairs = random.Random(seed).sample(pairs, n)
    pairs = pairs[shard[0]::shard[1]]
    rng = random.Random(seed + 1)
    rows = []
    signal.signal(signal.SIGALRM, _alarm)
    for ln, obf, gt in pairs:
        row = dict(line=ln)
        t0 = time.time()
        signal.alarm(2 * timeout)
        try:
            out, n_in, n_out = rewrite(obf, budget=timeout)      # the ground truth is not passed
            row.update(status='stepwise', out=out, n_in=n_in, n_out=n_out)
            signal.alarm(timeout)                               # separate allowance for the proof
            try:
                row['status'] = 'identity' if out == obf else (verify(obf, out) or 'stepwise')
            except Timeout:
                pass
        except Timeout:
            row.update(status='fail', why='timeout')
        except RecursionError:
            row.update(status='fail', why='too deep')
        except (ValueError, SyntaxError, KeyError, MemoryError) as e:
            row.update(status='fail', why=type(e).__name__ + ': ' + str(e)[:60])
        finally:
            signal.alarm(0)
        row['sec'] = round(time.time() - t0, 3)
        if row['status'] not in ('fail',):
            try:
                gtree = ast_to_tree(parse(gt))
                row['n_gt'] = tsize(gtree)
                row['n_gt_tidy'] = tsize(tidy(gtree))
                row['same'] = canon(ast_to_tree(parse(row['out']))) == canon(gtree)
                row['gt'] = gt
                hit = oracle_lookup(row['out'])            # exact table of shortest expressions
                row['certified'] = bool(hit and hit[0] == row['n_out'])
                hit = oracle_lookup(tidy(gtree))
                row['gt_not_shortest'] = bool(hit and hit[0] < row['n_gt_tidy'])
            except (ValueError, SyntaxError, RecursionError):
                row['n_gt'] = None
            # independent numeric cross-check of output against input
            ti, to = ast.parse(obf, mode='eval'), ast.parse(row['out'], mode='eval')
            names = sorted({x.id for x in ast.walk(ti) if isinstance(x, ast.Name)})
            bug = False
            try:
                for _ in range(8):
                    env = {v: rng.getrandbits(64) for v in names}
                    if interp(ti, env, 2**64 - 1) != interp(to, env, 2**64 - 1):
                        bug = True
            except (ValueError, RecursionError):
                bug = None                      # not checkable by the interpreter
            row['bug'] = bug
        add_same_s(row, timeout)
        rows.append(row)
        if dump:
            dump.write(json.dumps(dict(file=os.path.basename(path), **row)) + "\n")
    return rows


def add_same_s(row, timeout, force=False):
    """GAMBA's verification criterion ii: is S(obfuscated) identical to S(ground truth)?
    (both printed by the same printer, so spacing and redundant parentheses do not matter)"""
    if ('same_s' in row and not force) or not row.get('n_gt'):
        return
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(2 * timeout)
    try:
        s_gt = rewrite(row['gt'], budget=timeout)[0]
        row['same_s'] = show(ast_to_tree(parse(s_gt))) == show(ast_to_tree(parse(row['out'])))
    except (Timeout, ValueError, SyntaxError, RecursionError):
        row['same_s'] = False
    finally:
        signal.alarm(0)


def summarise(name, rows):
    n = len(rows)
    proved = [r for r in rows if r['status'] in ('minterm', 'nested', 'automaton')]
    scored = [r for r in proved if r.get('n_gt')]
    def cnt(f):
        return sum(1 for r in scored if f(r))
    med = lambda xs: f"{statistics.median(xs):.2f}" if xs else "-"
    return dict(
        file=name, n=n, proved=len(proved),
        stepwise=sum(r['status'] == 'stepwise' for r in rows),
        unchanged=sum(r['status'] == 'identity' for r in rows),
        fail=sum(r['status'] == 'fail' for r in rows),
        bug=sum(bool(r.get('bug')) for r in rows),
        le_gt=cnt(lambda r: r['n_out'] <= r['n_gt']),
        le_gt_tidy=cnt(lambda r: r['n_out'] <= r['n_gt_tidy']),
        lt_gt_tidy=cnt(lambda r: r['n_out'] < r['n_gt_tidy']),
        same=cnt(lambda r: r['same']),
        same_s=cnt(lambda r: r.get('same_s')),
        certified=cnt(lambda r: r.get('certified')),
        gt_long=cnt(lambda r: r.get('gt_not_shortest')),
        med_gt=med([r['n_out'] / r['n_gt_tidy'] for r in scored]),
        med_in=med([r['n_out'] / r['n_in'] for r in proved]),
        sec=f"{sum(r['sec'] for r in rows):.0f}")


if __name__ == "__main__":
    args = sys.argv[1:]
    opt = dict(n=300, timeout=20, seed=0, dump=None, shard="0/1", summarise=None)
    files = []
    while args:
        a = args.pop(0)
        if a.startswith("--"):
            opt[a[2:]] = args.pop(0)
        else:
            files.append(a)
    dump = open(opt['dump'], "w") if opt['dump'] else None
    shard = tuple(int(x) for x in opt['shard'].split("/"))
    cols = ["file", "n", "proved", "stepwise", "unchanged", "fail", "bug", "le_gt", "le_gt_tidy", "lt_gt_tidy",
            "same", "same_s", "certified", "gt_long", "med_gt", "med_in", "sec"]
    head = ["file", "n", "proved", "stepwise", "unchanged", "fail", "bug", "<=gt", "<=gt*", "<gt*", "same", "S(e)=S(gt)", "shortest", "gt long",
            "med out/gt*", "med out/in", "sec"]
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head), flush=True)
    if opt['summarise']:                       # merge the --dump files of several (sharded) runs
        byfile = {}
        for path in [opt['summarise']] + files:
            for line in open(path):
                r = json.loads(line)
                byfile.setdefault(r['file'], []).append(r)
        for name, rows in byfile.items():
            for r in rows:
                add_same_s(r, int(opt['timeout']), force=True)
            s = summarise(name, rows)
            print("| " + " | ".join(str(s[c]) for c in cols) + " |")
        sys.exit(0)
    for path in files:
        rows = run(path, int(opt['n']), int(opt['timeout']), int(opt['seed']), dump, shard)
        s = summarise(os.path.basename(path), rows)
        print("| " + " | ".join(str(s[c]) for c in cols) + " |", flush=True)
        for r in [r for r in rows if r['status'] == 'fail'][:3]:
            print(f"      fail line {r['line']}: {r['why']}", file=sys.stderr)
    if dump:
        dump.close()

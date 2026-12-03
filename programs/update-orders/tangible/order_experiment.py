"""Does the block order of Clang's dataflow solver change analysis results?

Orders compared (all three exist in Clang):
  old  = RPO with natural child order        (ForwardDataflowWorklist before #80030, Jan 2024)
  new  = RPO with children reversed          (ForwardDataflowWorklist today)
  wto  = interval WTO                        (WTODataflowWorklist; defined, unused; reducible CFGs only)

For each real CFG and each random analysis we run the solver model under two orders and classify:
  E  the two effective update traces leave the same free terms (update-orders checker):
     results are equal for *every* choice of update functions that produces these traces
  M  free terms differ, results equal anyway (monotonicity / convergence did the work)
  D  results differ
Usage: order_experiment.py [n_analyses_per_cfg] [family]   family in {widen, finite, wild, all}
"""
import sys, os, glob, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib')); sys.path.insert(0, HERE)
from hk_terms import Sem
from clang_model import parse_dump, reachable, rpo_priority, back_edges, interval_wto, run_solver, bourdoncle_wto, loop_closed
from analyses import Intervals, Wild

def free_equal(cfg, R, widen, tr1, tr2):
    idx = {b: i for i, b in enumerate(sorted(R))}
    arrows = []
    for b in R:
        for p in cfg.pred[b]:
            if p is not None and p in R and (idx[b], idx[p]) not in arrows:
                arrows.append((idx[b], idx[p]))
        if b in widen: arrows.append((idx[b], idx[b]))
    S = Sem(len(idx), arrows)
    w1 = [idx[b] for b, eff in tr1 if eff]; w2 = [idx[b] for b, eff in tr2 if eff]
    if S.run(w1) != S.run(w2): return False
    # equal in HK; is commutation of non-adjacent letters (Mazurkiewicz traces) already enough?
    return 'comm' if trace_equal(arrows, w1, w2) else 'hk'

def trace_equal(arrows, w1, w2):
    """Mazurkiewicz equivalence (commutation of non-adjacent letters only): same letter counts and the same
    projection onto every adjacent pair {a, b} (projection lemma for traces)."""
    if sorted(w1) != sorted(w2): return False
    for a, b in arrows:
        if a != b and [x for x in w1 if x == a or x == b] != [x for x in w2 if x == a or x == b]:
            return False
    return True

def reduce_word(S, word):
    """Aragona-D'Andrea cancellations, extended to letters that read themselves (no cancellation for those).
    Drops a later `a` when nothing `a` reads changed since the earlier `a`, and an earlier `a` that nobody read."""
    w = list(word)
    changed = True
    while changed:
        changed = False; last = {}
        for p, a in enumerate(w):
            if a in last and a not in S.out[a]:
                q = last[a]; between = w[q + 1:p]
                if not any(b in S.out[a] for b in between):
                    del w[p]; changed = True; break
                if not any(b in S.inn[a] for b in between):
                    del w[q]; changed = True; break
            last[a] = p
    return w

def reduced_len(cfg, R, widen, word):
    idx = {b: i for i, b in enumerate(sorted(R))}
    arrows = [(idx[b], idx[p]) for b in R for p in cfg.pred[b] if p is not None and p in R]
    arrows += [(idx[b], idx[b]) for b in widen]
    S = Sem(len(idx), arrows)
    w = [idx[b] for b in word]
    red = reduce_word(S, w)
    assert S.run(red) == S.run(w)
    return len(red)

def loop_shape(cfg, R, be):
    """'one' | 'nested' | 'sequential' | 'mixed' | 'shared head' from the natural loops of the back edges"""
    if len(be) == 1: return 'one back edge'
    if len({h for t, h in be}) < len(be): return 'shared head'
    bodies = []
    for t, h in be:
        body = {h, t}; st = [t]
        while st:
            x = st.pop()
            for p in cfg.pred[x]:
                if p is not None and p in R and p not in body:
                    body.add(p); st.append(p)
        bodies.append(body)
    kinds = set()
    for i in range(len(bodies)):
        for j in range(i + 1, len(bodies)):
            a, b = bodies[i], bodies[j]
            kinds.add('nested' if (a <= b or b <= a) else 'sequential' if not (a & b) else 'overlap')
    return 'nested' if kinds == {'nested'} else 'sequential' if kinds == {'sequential'} else 'mixed'

def main():
    nA = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    fam = sys.argv[2] if len(sys.argv) > 2 else 'all'
    files = sorted(glob.glob(os.path.join(HERE, 'cfgs', '*.cfg')))
    cfgs = [(os.path.basename(f)[:-4], c) for f in files for c in parse_dump(f)]
    fams = ['widen', 'finite', 'wild'] if fam == 'all' else [fam]
    stats = {}; examples = {}; shape = {'functions': 0, 'with_loop': 0, 'irreducible': 0}
    visits = {}; closed_count = {}
    t0 = time.time()
    for fname, cfg in cfgs:
        R = reachable(cfg); be = back_edges(cfg)
        shape['functions'] += 1
        if not be: continue
        shape['with_loop'] += 1
        widen_src = {s for s, t in be}
        pr = {'old': rpo_priority(cfg, False), 'new': rpo_priority(cfg, True)}
        w = interval_wto(cfg)
        if w is None: shape['irreducible'] += 1
        else: pr['wto'] = w
        pr['bou'] = bourdoncle_wto(cfg)          # not in Clang: Bourdoncle's recursive WTO, flattened
        closed = {k: loop_closed(cfg, R, be, p) for k, p in pr.items()}
        if len(be) > 1:
            for k, v in closed.items(): closed_count.setdefault(k, []).append(v)
        nloops = len({t for s, t in be})
        shp = loop_shape(cfg, R, be); shape.setdefault(shp, 0); shape[shp] += 1
        if len(be) == 1:                 # hypothesis of the one-back-edge theorem (TANGIBLE.md §3)
            e = be[0]; shape.setdefault('one_back_edge', 0); shape['one_back_edge'] += 1
            ok = all((x, y) == e or p[x] < p[y] for p in pr.values() for x in R for y in cfg.succ[x] if y in R)
            shape.setdefault('one_back_edge_orders_topological', 0); shape['one_back_edge_orders_topological'] += ok
        for family in fams:
            for a in range(nA):
                seed = hash((fname, cfg.name, a)) & 0xffffffff
                if family == 'widen':
                    an = Intervals(cfg, seed); widen = widen_src
                elif family == 'wild':
                    an = Wild(cfg, seed); widen = widen_src
                else:
                    an = Intervals(cfg, seed, clip=6); widen = set()
                res = {k: run_solver(cfg, p, an, widen) for k, p in pr.items()}
                for k, r in res.items():
                    visits.setdefault((family, k), []).append(r[2])
                    eff = [b for b, e in r[1] if e]
                    visits.setdefault((family, k, 'effective'), []).append(len(eff))
                    visits.setdefault((family, k, 'HK-reduced'), []).append(reduced_len(cfg, R, widen, eff))
                for x, y in [('old', 'new'), ('new', 'wto'), ('old', 'wto'), ('new', 'bou'), ('wto', 'bou')]:
                    if x not in res or y not in res: continue
                    sx, tx, _, tox = res[x]; sy, ty, _, toy = res[y]
                    if tox or toy: c = 'T'
                    elif free_equal(cfg, R, widen, tx, ty):
                        c = 'E'
                        k2 = (family, x + '/' + y, 'E needs HK relations')
                        stats.setdefault(k2, {}).setdefault('n', 0)
                        stats[k2]['n'] += free_equal(cfg, R, widen, tx, ty) == 'hk'
                    elif sx == sy: c = 'M'
                    else: c = 'D'
                    key = (family, x + '/' + y, shp)
                    stats.setdefault(key, {}).setdefault(c, 0); stats[key][c] += 1
                    if len(be) > 1:
                        lk = ('loopclosed', family, x + '/' + y, 'both loop-closed' if closed[x] and closed[y] else 'not both')
                        stats.setdefault(lk, {}).setdefault(c, 0); stats[lk][c] += 1
                    fkey = (family, x + '/' + y, c)
                    stats.setdefault(('fn',) + fkey, set()).add((fname, cfg.name))
                    if c == 'D' and (fkey not in examples or len(R) < examples[fkey][3]):
                        examples[fkey] = (fname, cfg.name, seed, len(R), len(be))
    print(f"# {shape}  ({time.time() - t0:.0f} s)")
    print("| family | pair | CFG | E | M | D | timeout |")
    print("|---|---|---|---|---|---|---|")
    for key in sorted(k for k in stats if k[0] not in ('fn', 'loopclosed') and k[2] != 'E needs HK relations'):
        d = stats[key]
        print(f"| {key[0]} | {key[1]} | {key[2]} | {d.get('E', 0)} | {d.get('M', 0)} | {d.get('D', 0)} | {d.get('T', 0)} |")
    print("\nseveral back edges, split by loop closure of the two orders:")
    print("| family | pair | orders | E | M | D |")
    print("|---|---|---|---|---|---|")
    for key in sorted(k for k in stats if k[0] == 'loopclosed'):
        d = stats[key]
        print(f"| {key[1]} | {key[2]} | {key[3]} | {d.get('E', 0)} | {d.get('M', 0)} | {d.get('D', 0)} |")
    print("loop-closed orders among functions with several back edges:",
          {k: sum(v) for k, v in closed_count.items()})
    print("\nE pairs whose equality needs the HK relations (aa = a, aba = ba), not only commutation:")
    for key in sorted(k for k in stats if k[0] != 'fn' and k[2] == 'E needs HK relations'):
        print(" ", key[:2], stats[key]['n'])
    print("\nfunctions with at least one D, per family/pair:")
    for key in sorted(k for k in stats if k[0] == 'fn' and k[3] == 'D'):
        print(" ", key[1:3], len(stats[key]))
    print("\nsmallest D example per family/pair (file, function, seed, |reachable blocks|, back edges):")
    for k, v in sorted(examples.items()): print(" ", k[:2], v)
    print("\ntotal block visits:")
    for k, v in sorted(visits.items()): print(f"  {k}: runs {len(v)}, sum {sum(v)}")

if __name__ == '__main__':
    main()

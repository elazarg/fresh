"""Clang's own NestedWhile test program (clang/unittests/Analysis/IntervalPartitionTest.cpp),
analysed with a textbook interval analysis under the three block orders of Clang's solver.

    void f() { int x = 3; while (x >= 3) { --x; int y = x; while (y > 0) --y; } x = x + x; }

CFG: clang_tests/nestedwhile.cfg (clang 21 DumpCFG).  Widening at the loop-target blocks B3 (inner
latch) and B2 (outer latch), as `isBackedgeCFGNode` does.  Also prints the update-orders check
(free terms) on the two effective traces.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'lib'))
from clang_model import parse_dump, rpo_priority, interval_wto, run_solver, reachable
from analyses import Intervals, UNREACH, INF
from hk_terms import Sem

cfg = parse_dump(os.path.join(HERE, 'clang_tests', 'nestedwhile.cfg'))[0]
X, Y = 0, 1

class Prog(Intervals):
    """vars (x, y); None = not yet assigned"""
    def __init__(self, inner_init=None):
        self.nv, self.clip = 2, None
        self.guard = {(7, 6): (X, 3, INF), (7, 1): (X, -INF, 2), (5, 4): (Y, 1, INF), (5, 2): (Y, -INF, 0)}
        self._init = (None, None)
    def transfer(self, b, st):
        if st == UNREACH: return UNREACH
        x, y = st
        if b == 8: x = (3, 3)
        elif b == 6: x = (x[0] - 1, x[1] - 1); y = x
        elif b == 4: y = (y[0] - 1, y[1] - 1)
        elif b == 1: x = (2 * x[0], 2 * x[1])
        return (x, y)

def show(st):
    f = lambda iv: '⊥' if iv is None else '[%s, %s]' % tuple('-∞' if v == -INF else '+∞' if v == INF else int(v) for v in iv)
    return 'unreachable' if st == UNREACH else '(x %s, y %s)' % (f(st[0]), f(st[1]))

W = {3, 2}
orders = {'RPO, natural children (before #80030)': rpo_priority(cfg, False),
          'RPO, reversed children (ForwardDataflowWorklist today)': rpo_priority(cfg, True),
          'interval WTO (WTODataflowWorklist)': interval_wto(cfg)}
runs = {}
for name, pr in orders.items():
    st, tr, v, _ = run_solver(cfg, pr, Prog(), W)
    runs[name] = (st, tr)
    print(f'{name}\n  order {sorted(pr, key=pr.get)}\n  effective updates: {" ".join(str(b) for b, e in tr if e)}   ({v} block visits)')
    for b in (7, 5, 2, 3, 1):
        print(f'    B{b}: {show(st[b])}')
R = sorted(reachable(cfg)); idx = {b: i for i, b in enumerate(R)}
arrows = [(idx[b], idx[p]) for b in R for p in cfg.pred[b] if p is not None] + [(idx[w], idx[w]) for w in W]
S = Sem(len(R), arrows)
names = list(runs)
for i in range(3):
    for j in range(i + 1, 3):
        a = [idx[b] for b, e in runs[names[i]][1] if e]; c = [idx[b] for b, e in runs[names[j]][1] if e]
        print(f'free terms equal [{i}] vs [{j}]: {S.run(a) == S.run(c)};  results equal: {runs[names[i]][0] == runs[names[j]][0]}')

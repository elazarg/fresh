"""Print one solver run pair in detail.  Usage: witness.py <cfg file> <function substring> <seed> [family]"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from clang_model import parse_dump, reachable, rpo_priority, back_edges, interval_wto, run_solver
from analyses import Intervals

path, sub, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
fam = sys.argv[4] if len(sys.argv) > 4 else 'widen'
cfg = [c for c in parse_dump(path) if sub in c.name][0]
be = back_edges(cfg); W = {s for s, t in be}
print(cfg.name); print('succ', {b: cfg.succ[b] for b in sorted(reachable(cfg))}); print('back edges', be)
an = Intervals(cfg, seed) if fam == 'widen' else Intervals(cfg, seed, clip=6)
pr = {'old': rpo_priority(cfg, False), 'new': rpo_priority(cfg, True)}
w = interval_wto(cfg)
if w: pr['wto'] = w
def pseudo(b):
    if fam != 'widen': return ''
    names = 'xy'; out = []
    for v, op in enumerate(an.tf[b]):
        n = names[v]
        if op[0] == 'add': out.append(f'{n} += {op[1]};')
        elif op[0] == 'set': out.append(f'{n} = {op[1]};')
        elif op[0] == 'copy' and op[1] != v: out.append(f'{n} = {names[op[1]]};')
        elif op[0] == 'range': out.append(f'{n} = any in [{op[1]}, {op[2]}];')
    return ' '.join(out)
print('\nprogram (statements of each block; branch conditions on the edges):')
for b in sorted(reachable(cfg), reverse=True):
    conds = []
    for s_ in cfg.succ[b]:
        g = an.guard.get((b, s_)) if fam == 'widen' else None
        if g: conds.append(f"B{s_} if {'xy'[g[0]]} {'<= ' + str(g[2]) if g[1] == -float('inf') else '>= ' + str(g[1])}")
        elif s_ is not None: conds.append(f'B{s_}')
    print(f'  B{b}: {pseudo(b):40s} -> ' + ', '.join(conds) + ('   [widening]' if b in W else ''))
for k, p in pr.items():
    st, tr, v, to = run_solver(cfg, p, an, W if fam == 'widen' else set())
    print(f'\n[{k}] order', sorted(p, key=p.get))
    print(' effective trace', ' '.join(str(b) for b, e in tr if e), f'({v} visits)')
    print(' widening nodes', {b: st.get(b) for b in sorted(W)})
    print(' exit', st.get(cfg.exit))

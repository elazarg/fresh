"""Nerode quotients for the refinements (finite compositional statistics from games.py)."""
import sys
from games import thp_algebra, admissible_algebra
from alg import close, nerode, kernel_is_congruence, Blowup

def run(name, alg, K, cap, show=False):
    consts, ops, obs = alg
    try:
        states, wit = close(consts, ops, cap)
    except Blowup as e:
        print(f"K={K} {name}: more than {cap} reachable states", flush=True); return
    ok, w = kernel_is_congruence(states, ops, obs)
    print(f"K={K} {name}: reachable states {len(states)}, distinct observations {len({obs(s) for s in states})}, bare observation composes: {ok}", flush=True)
    if not ok:
        nm, x, y, t, side = w
        print("    witness: equal observation", sorted(obs(x)), "for", wit[x], "and", wit[y], "; after", nm, "with", wit[t], "->",
              sorted(obs(ops[nm][1](x, t) if side == 0 else ops[nm][1](t, x))), "vs", sorted(obs(ops[nm][1](y, t) if side == 0 else ops[nm][1](t, y))), flush=True)
    if len(states) <= 1500:
        cls = nerode(states, ops, obs)
        print(f"    syntactic classes: {len(set(cls.values()))}", flush=True)
        if show:
            groups = {}
            for s in states:
                groups.setdefault(cls[s], []).append(s)
            for g in groups.values():
                if len(g) > 1:
                    print("    merged:", [(sorted(a), sorted(b)) for a, b in g])
            return states, cls

for K in (2, 3, 4, 5):
    run("THP (T,L)", thp_algebra(K), K, 20000, show=(K <= 4))
for K in (2, 3):
    run("admissible SPE (Omega,L)", admissible_algebra(K), K, 1500)

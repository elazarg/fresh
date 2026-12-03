"""Do THP outcome sets and admissible-SPE outcome sets coincide?  Product-algebra closure."""
import sys
from games import thp_algebra
from games_adm import algebra, nerode_tables
from alg import close, Blowup
K = int(sys.argv[1]); cap = int(sys.argv[2])
c1, o1, obs1 = thp_algebra(K); c2, o2, obs2 = algebra(K)
consts = {n: (c1[n], c2[n]) for n in c1}
ops = {n: (2, (lambda f, g: (lambda x, y: (f(x[0], y[0]), g(x[1], y[1]))))(o1[n][1], o2[n][1])) for n in o1}
try:
    states, wit = close(consts, ops, cap)
except Blowup:
    print(f"K={K}: more than {cap} product states"); sys.exit()
diff = [s for s in states if obs1(s[0]) != obs2(s[1])]
print(f"K={K}: {len(states)} reachable product states; THP set != admissible set on {len(diff)} of them")
if diff:
    s = min(diff, key=lambda s: len(wit[s]))
    print("   smallest witness:", wit[s], "THP", sorted(obs1(s[0])), "admissible", sorted(obs2(s[1])))
if len(states) <= 2500:
    cls = nerode_tables(states, ops, lambda s: obs2(s[1]))
    print("   syntactic classes (admissible obs):", len(set(cls)), "; THP-states (T,L):", len({s[0] for s in states}))
    m = {}
    okmap = all(m.setdefault(s[0], c) == c for s, c in zip(states, cls))
    print("   admissible class is a function of the THP state (T,L):", okmap)

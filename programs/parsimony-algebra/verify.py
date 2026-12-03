"""Independent brute-force checks of the statements of NOTES.md (plain evaluator in fitchlib.py, no bit-plane
machinery).   Run:  python verify.py      (about 30 seconds)"""
import itertools, random, sys
from fitchlib import *

def check(name, cond):
    print(("ok   " if cond else "FAIL ") + name, flush=True)
    if not cond: sys.exit(1)

# --- Lemma 1 (Hartigan): Fitch value/score = optimal root states / parsimony score, set-valued leaves --------------------
def score(t, env):
    if isinstance(t, str): return env[t], 0
    (S, m), (T, m2) = score(t[0], env), score(t[1], env)
    return fitch(S, T), m + m2 + (0 if S & T else 1)
def sankoff(t, env, k):
    """cost vector: cost[a] = min number of changes below a node labelled a (leaf: 0 if a in set else 1)"""
    if isinstance(t, str): return [0 if (env[t] >> a) & 1 else 1 for a in range(k)]
    cs = [sankoff(u, env, k) for u in t]
    return [sum(min(c[a], min(c) + 1) for c in cs) for a in range(k)]
random.seed(1)
def rand_term(n, vs):
    if n == 1: return random.choice(vs)
    i = random.randint(1, n - 1); return (rand_term(i, vs), rand_term(n - i, vs))
ok = True
for _ in range(3000):
    k = random.randint(2, 5); t = rand_term(random.randint(2, 12), "xyzw")
    env = {v: random.randint(1, (1 << k) - 1) for v in "xyzw"}
    S, m = score(t, env); c = sankoff(t, env, k)
    ok &= (min(c) == m) and (S == sum(1 << a for a in range(k) if c[a] == m))
check("Lemma 1: Fitch set = optimal root states and #unions = parsimony score (3000 random trees, set-valued leaves)", ok)

# --- Prop 4: binary term operations ---------------------------------------------------------------------------------------
B = ["x", "y", "(xy)", "(x(xy))", "(y(xy))"]
for k in (2, 3, 4):
    tabs = {}
    for b in B: tabs[tuple(ev(parse(b) if len(b) > 1 else b, e) for e in valuations("xy", k))] = b
    closed = all(tuple(fitch(p, q) for p, q in zip(t1, t2)) in tabs for t1 in tabs for t2 in tabs)
    check(f"Prop 4: exactly 5 binary term operations, closed under *, k={k}", len(tabs) == 5 and closed)

# --- Thm 5: ternary Hartigan rule is a term ----------------------------------------------------------------------------------
def approval(sets, k):
    cnt = [sum((S >> a) & 1 for S in sets) for a in range(k)]; m = max(cnt)
    return sum(1 << a for a in range(k) if cnt[a] == m)
A3 = parse("((xy)(z(y(xz))))")
for k in (2, 3, 4, 5):
    check(f"Thm 5: A3(x,y,z) = (xy)(z(y(xz))) on F_{k}", all(ev(A3, e) == approval(list(e.values()), k) for e in valuations("xyz", k)))
# cocycle / root independence of the score
ok = all((0 if S & T else 1) + (0 if fitch(S, T) & U else 1) == 3 - max(sum((X >> a) & 1 for X in (S, T, U)) for a in range(4))
         for S in range(1, 16) for T in range(1, 16) for U in range(1, 16))
check("Prop 14: c(S,T) + c(S*T,U) = 3 - max multiplicity (k=4), hence symmetric in S,T,U", ok)

# --- Thm 7: pigeonhole identities eps_n -------------------------------------------------------------------------------------
def eps(n):
    ys = "abcdefgh"[:n]
    S, T = (ys[0], (ys[0], ys[1])), (ys[0], ys[1])
    for x in ys[2:]:
        S, T = (x, (T, (S, x))), ((x, (S, x)), T)
    return S, T, ys
for n in (2, 3, 4, 5, 6):
    S, T, ys = eps(n)
    exact = True
    def test(e):
        sets = list(e.values())
        pairwise_disjoint = all(not (sets[i] & sets[j]) for i in range(n) for j in range(i))
        return (ev(S, e) != ev(T, e)) == pairwise_disjoint
    if n <= 4:
        for k in (n - 1, n): exact &= all(test(e) for e in valuations(ys, k))
        how = f"all valuations of F_{n-1} and F_{n}"
    else:
        exact &= test({y: 1 << i for i, y in enumerate(ys)})          # distinct singletons: must fail
        for _ in range(200000):
            k = random.choice((n - 1, n, n + 1)); exact &= test({y: random.randint(1, (1 << k) - 1) for y in ys})
        for _ in range(100000):                                        # nearly disjoint valuations
            k = n + 1; e = {y: 1 << random.randrange(k) for y in ys}
            if random.random() < .5: e[random.choice(ys)] |= 1 << random.randrange(k)
            exact &= test(e)
        how = "the disjoint singleton valuation and 300000 random valuations"
    check(f"Thm 7: eps_{n} ({leaves(S)}+{leaves(T)} leaves) fails exactly at pairwise disjoint valuations ({how})", exact)

# --- Thm 8: the pair test fails for k >= 4; the top-free test fails for k = 3 -----------------------------------------------
L, R = "((((xz)x)y)y)", "(((((xz)x)y)y)((((xz)x)((z(yz))((xy)x)))y))"
check("Thm 8a: eta holds in F_3", holds(L, R, 3))
check("Thm 8a: eta fails in F_4", not holds(L, R, 4))
for k in (4, 5, 6): check(f"Thm 8a: eta holds at all valuations of F_{k} by sets of size <= 2", holds(L, R, k, maxcard=2))
check("Thm 8a: eta holds in F_4 fails only with a 3-set: holds for |S|<=2, fails for |S|<=3", not holds(L, R, 4, maxcard=3))
L2, R2 = "((y(xy))((xy)(z(yw))))", "((y(xy))((xy)(w(z(y(xy))))))"
check("Thm 8b/c: theta holds at all valuations of F_3 avoiding the top", holds(L2, R2, 3, exclude_top=True))
check("Thm 8b/c: theta fails in F_3", not holds(L2, R2, 3))
check("Thm 8b/c: x(xy) = x holds on singletons, fails on F_2 (pairs needed)", holds("(x(xy))", "x", 3, maxcard=1) and not holds("(x(xy))", "x", 2))
check("separating F_2 / F_3: ((yz)x)x = (xz)((xy)x) holds in F_2, fails in F_3", holds("(((yz)x)x)", "((xz)((xy)x))", 2) and not holds("(((yz)x)x)", "((xz)((xy)x))", 3))

# --- Prop 9: F_k is simple -----------------------------------------------------------------------------------------------------
def simple(k):
    n = (1 << k)
    for S in range(1, n):
        for T in range(S + 1, n):
            par = list(range(n))
            def find(x):
                while par[x] != x: par[x] = par[par[x]]; x = par[x]
                return x
            par[find(S)] = find(T); changed = True
            while changed:
                changed = False
                cls = {}
                for X in range(1, n): cls.setdefault(find(X), []).append(X)
                for c in cls.values():
                    if len(c) < 2: continue
                    for U in range(1, n):
                        r = find(fitch(c[0], U))
                        for X in c[1:]:
                            r2 = find(fitch(X, U))
                            if r2 != r: par[r2] = r; changed = True
            if len({find(X) for X in range(1, n)}) != 1: return False
    return True
for k in (2, 3, 4, 5): check(f"Prop 9: F_{k} is simple (every pair generates the full congruence)", simple(k))

# --- identities quoted in the notes ----------------------------------------------------------------------------------------------
check("x(y(xz)) = (xy)(xz) holds in every F_k (109 generic valuations)", holds_everywhere("(x(y(xz)))", "((xy)(xz))"))
check("Thm 5 again: A3 = (xy)(z(y(xz))) at the 109 generic valuations (all k)",
      all(ev(A3, e) == approval(list(e.values()), 7) for e in generic_valuations("xyz")))
check("A3 = (xy)((xz)(yz)) in every F_k", holds_everywhere("((xy)(z(y(xz))))", "((xy)((xz)(yz)))"))
check("A3 is symmetric: (xy)(z(y(xz))) = (yz)(x(z(yx))) = (xz)(y(z(xy))) in every F_k",
      holds_everywhere("((xy)(z(y(xz))))", "((yz)(x(z(yx))))") and holds_everywhere("((xy)(z(y(xz))))", "((xz)(y(z(xy))))"))
check("(a*b)*x = (a*x)*(b*x) with a = y(yz), b = z(zy): fails exactly when x,y,z pairwise disjoint (k=3)",
      all((ev(parse("(((y(yz))(z(zy)))x)"), e) != ev(parse("(((y(yz))x)((z(zy))x))"), e)) ==
          (not (e["x"] & e["y"]) and not (e["x"] & e["z"]) and not (e["y"] & e["z"])) for e in valuations("xyz", 3)))
print("all checks passed")

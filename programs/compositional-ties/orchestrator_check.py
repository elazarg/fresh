"""Independent brute-force check of two claims from programs/compositional-ties/NOTES.md.
(1) For game trees with arbitrary payoffs, the set of SPE outcomes of a node owned by r is
    {x in S : u_r(x) >= min u_r(T)} ∪ {y in T : u_r(y) >= min u_r(S)}.
(2) For one-winner (win/lose) payoffs, the set of pure Nash equilibrium winners equals the set of
    SPE winners, for any tree (owners may repeat)."""
import itertools, random

def rand_tree(rng, n_internal, K, leaves):
    """random binary tree: ('leaf', outcome) or ('node', owner, left, right)"""
    if n_internal == 0:
        return ('leaf', rng.choice(leaves))
    a = rng.randrange(n_internal)
    return ('node', rng.randrange(K), rand_tree(rng, a, K, leaves), rand_tree(rng, n_internal - 1 - a, K, leaves))

def nodes(t, path=()):
    if t[0] == 'node':
        yield path, t
        yield from nodes(t[2], path + (0,)); yield from nodes(t[3], path + (1,))

def outcome(t, prof, path=()):
    while t[0] == 'node':
        b = prof[path]; t = t[2 + b]; path = path + (b,)
    return t[1]

def spe_outcomes_brute(t, u):
    """all profiles that are Nash in every subtree (payoff u[player][outcome])"""
    ns = list(nodes(t)); paths = [p for p, _ in ns]; owner = {p: nd[1] for p, nd in ns}
    res = set()
    for bits in itertools.product((0, 1), repeat=len(paths)):
        prof = dict(zip(paths, bits)); ok = True
        for p, nd in ns:                      # one-shot deviation principle: enough to check single-node deviations in each subtree
            r = owner[p]
            cur = outcome(nd, {q[len(p):]: b for q, b in prof.items() if q[:len(p)] == p})
            alt_prof = dict(prof); alt_prof[p] = 1 - prof[p]
            alt = outcome(nd, {q[len(p):]: b for q, b in alt_prof.items() if q[:len(p)] == p})
            if u[r][alt] > u[r][cur]: ok = False; break
        if ok: res.add(outcome(t, prof))
    return res

def spe_formula(t, u):
    if t[0] == 'leaf': return {t[1]}
    r = t[1]; S = spe_formula(t[2], u); T = spe_formula(t[3], u)
    mS = min(u[r][x] for x in S); mT = min(u[r][y] for y in T)
    return {x for x in S if u[r][x] >= mT} | {y for y in T if u[r][y] >= mS}

def nash_winners_brute(t, K):
    ns = list(nodes(t)); paths = [p for p, _ in ns]; owner = {p: nd[1] for p, nd in ns}
    mine = {r: [p for p in paths if owner[p] == r] for r in range(K)}
    res = set()
    for bits in itertools.product((0, 1), repeat=len(paths)):
        prof = dict(zip(paths, bits)); w = outcome(t, prof); ok = True
        for r in range(K):
            if r == w or not mine[r]: continue
            for dev in itertools.product((0, 1), repeat=len(mine[r])):
                p2 = dict(prof); p2.update(zip(mine[r], dev))
                if outcome(t, p2) == r: ok = False; break
            if not ok: break
        if ok: res.add(w)
    return res

rng = random.Random(4)
n1 = n2 = 0
for _ in range(1500):
    K = rng.choice([2, 3, 4]); nout = rng.choice([2, 3, 4, 5])
    t = rand_tree(rng, rng.randrange(1, 7), K, list(range(nout)))
    u = [[rng.randrange(0, 3) for _ in range(nout)] for _ in range(K)]      # many ties
    assert spe_outcomes_brute(t, u) == spe_formula(t, u), (t, u); n1 += 1
for _ in range(1500):
    K = rng.choice([3, 4, 5])
    t = rand_tree(rng, rng.randrange(1, 8), K, list(range(K)))               # leaf = winner
    u = [[int(x == r) for x in range(K)] for r in range(K)]
    assert nash_winners_brute(t, K) == spe_formula(t, u), t; n2 += 1
print(f"(1) SPE outcome formula with arbitrary payoffs: {n1} random trees agree with brute force")
print(f"(2) Nash winners = SPE winners for win/lose payoffs: {n2} random trees (K = 3..5, owners repeat) agree")

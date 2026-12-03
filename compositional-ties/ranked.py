"""Games with general (ranked) payoffs.  Leaves are outcomes o in O with utilities u[r][o].
(1) brute force: SPE outcome sets (SPE = no profitable whole-player deviation in any subtree)
    agree with the set rule  S *_r T = {x in S: u_r(x) >= min u_r(T)} u {y in T: u_r(y) >= min u_r(S)}.
(2) Nerode quotients of coarser observations on the finite algebra of outcome sets."""
import itertools, random, sys
from alg import close, nerode, kernel_is_congruence
from games import internal, sub, profiles, sub_outcome


def star(u, r, S, T):
    mS, mT = min(u[r][x] for x in S), min(u[r][x] for x in T)
    return frozenset(x for x in S if u[r][x] >= mT) | frozenset(y for y in T if u[r][y] >= mS)


def value(u, t):
    if not isinstance(t, tuple):
        return frozenset([t])
    return star(u, t[0], value(u, t[1]), value(u, t[2]))


def best_dev(u, t, prof, i, root):
    def rec(s, p):
        if not isinstance(s, tuple):
            return u[i][s]
        if s[0] == i:
            return max(rec(s[1], p + (0,)), rec(s[2], p + (1,)))
        b = prof[p]
        return rec(s[1 + b], p + (b,))
    return rec(sub(t, root), root)


def spe_bruteforce(u, t, K):
    nodes = internal(t)
    out = set()
    for pr in profiles(t):
        if all(best_dev(u, t, pr, i, n) <= u[i][sub_outcome(t, pr, n)] for n in nodes for i in range(K)):
            out.add(sub_outcome(t, pr, ()))
    return frozenset(out)


def rtree(rng, K, nO, n):
    if n == 1:
        return rng.randrange(nO)
    a = rng.randint(1, n - 1)
    return (rng.randrange(K), rtree(rng, K, nO, a), rtree(rng, K, nO, n - a))


def check(trials=4000, seed=3):
    rng = random.Random(seed)
    for _ in range(trials):
        K = rng.choice((2, 3))
        nO = rng.randint(2, 6)
        u = [[rng.randint(0, 2) for _ in range(nO)] for _ in range(K)]
        t = rtree(rng, K, nO, rng.randint(1, 7))
        assert spe_bruteforce(u, t, K) == value(u, t), (u, t)
    print(f"SPE outcome set == set rule on {trials} random games (K in 2,3; payoffs in 0..2; <= 7 leaves)")


def algebra(u, K, nO, obs):
    consts = {str(o): frozenset([o]) for o in range(nO)}
    ops = {f"*{r}": (2, (lambda r: (lambda S, T: star(u, r, S, T)))(r)) for r in range(K)}
    return consts, ops, obs


def report(name, u, K, nO, obs_list):
    consts, ops, _ = algebra(u, K, nO, None)
    states, wit = close(consts, ops)
    print(f"{name}: {nO} outcomes, {len(states)} reachable SPE outcome sets (of {2**nO-1} nonempty sets)")
    for oname, obs in obs_list:
        cls = nerode(states, ops, obs)
        ok, w = kernel_is_congruence(states, ops, obs)
        print(f"    observation '{oname}': {len({obs(s) for s in states})} values, syntactic classes "
              f"{len(set(cls.values()))}, composes by itself: {ok}")
        if not ok:
            nm, x, y, t, side = w
            f = ops[nm][1]
            print("        witness:", wit[x], "~obs~", wit[y], "but after", nm, "with", wit[t], ":",
                  sorted(obs(f(x, t) if side == 0 else f(t, x))), "vs", sorted(obs(f(y, t) if side == 0 else f(t, y))))


if __name__ == "__main__":
    check()
    # three players, outcomes = strict rankings (first, second, third); utility 2/1/0
    perms = list(itertools.permutations(range(3)))
    u = [[2 - p.index(r) for p in perms] for r in range(3)]
    report("3 players, leaves = rankings", u, 3, 6,
           [("full outcome set", lambda S: S),
            ("set of possible first-place players", lambda S: frozenset(perms[o][0] for o in S)),
            ("set of possible ranks of player 0", lambda S: frozenset(u[0][o] for o in S))])
    # three players, win/draw: outcome = set of winners (nonempty subset), utility 1 if in it
    subsets = [frozenset(c) for n in (1, 2, 3) for c in itertools.combinations(range(3), n)]
    u = [[int(r in s) for s in subsets] for r in range(3)]
    report("3 players, leaves = nonempty winner sets (shared wins)", u, 3, 7,
           [("full outcome set", lambda S: S),
            ("set of players who win in some SPE", lambda S: frozenset(r for o in S for r in subsets[o]))])
    # two players, payoffs in {0,1,2}^2
    outs = list(itertools.product(range(3), repeat=2))
    u = [[o[r] for o in outs] for r in range(2)]
    report("2 players, leaves = payoff pairs in {0,1,2}^2", u, 2, 9,
           [("full outcome set", lambda S: S),
            ("set of SPE payoffs of player 0", lambda S: frozenset(outs[o][0] for o in S))])
    # two players zero-sum win/draw/loss
    u = [[2, 1, 0], [0, 1, 2]]
    report("2 players, zero-sum W/D/L", u, 2, 3, [("full outcome set", lambda S: S)])

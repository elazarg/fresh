"""Game trees with one-winner payoffs: SPE, Nash, trembling-hand perfect (THP) and
normal-form-admissible SPE outcome sets; brute-force definitions, compositional
statistics, and their Myhill-Nerode quotients.

Tree: leaf = int winner i in range(K);  node = (owner, left, right).
Profile: tuple of 0/1 choices, one per internal node in preorder.
usage: games.py check | nerode
"""
import itertools, sys, random
from fractions import Fraction
from alg import close, nerode, kernel_is_congruence, summary


# ---------------- trees ----------------
def trees(K, nleaves):
    """all binary trees with nleaves leaves, owners and winners in range(K)"""
    if nleaves == 1:
        for i in range(K):
            yield i
        return
    for a in range(1, nleaves):
        for L in trees(K, a):
            for R in trees(K, nleaves - a):
                for r in range(K):
                    yield (r, L, R)


def internal(t):
    """preorder list of internal nodes as paths (tuples of 0/1)"""
    out = []

    def rec(t, p):
        if isinstance(t, tuple):
            out.append(p)
            rec(t[1], p + (0,))
            rec(t[2], p + (1,))

    rec(t, ())
    return out


def sub(t, p):
    for b in p:
        t = t[1 + b]
    return t


def outcome(t, prof):
    """prof: dict path -> 0/1"""
    p = ()
    while isinstance(t, tuple):
        b = prof[p]
        t = t[1 + b]
        p = p + (b,)
    return t


# ---------------- brute-force solution concepts ----------------
def profiles(t):
    nodes = internal(t)
    for ch in itertools.product((0, 1), repeat=len(nodes)):
        yield dict(zip(nodes, ch))


def can_win_by_deviation(t, prof, i, root=()):
    """can player i, changing only own choices in the subtree at `root`, reach an i-leaf?"""
    def rec(s, p):
        if not isinstance(s, tuple):
            return s == i
        if s[0] == i:
            return rec(s[1], p + (0,)) or rec(s[2], p + (1,))
        b = prof[p]
        return rec(s[1 + b], p + (b,))
    return rec(sub(t, root), root)


def sub_outcome(t, prof, root):
    s, p = sub(t, root), root
    while isinstance(s, tuple):
        b = prof[p]
        s = s[1 + b]
        p = p + (b,)
    return s


def is_nash_at(t, prof, K, root=()):
    w = sub_outcome(t, prof, root)
    return not any(i != w and can_win_by_deviation(t, prof, i, root) for i in range(K))


def nash_outcomes(t, K):
    return frozenset(outcome(t, pr) for pr in profiles(t) if is_nash_at(t, pr, K))


def spe_outcomes(t, K):
    nodes = internal(t)
    return frozenset(outcome(t, pr) for pr in profiles(t)
                     if all(is_nash_at(t, pr, K, n) for n in nodes))


def spe_profiles(t, K):
    nodes = internal(t)
    return [pr for pr in profiles(t) if all(is_nash_at(t, pr, K, n) for n in nodes)]


def owned(r, S, T):
    if S == frozenset([r]) or T == frozenset([r]):
        return frozenset([r])
    return S | T


def value(t):
    if not isinstance(t, tuple):
        return frozenset([t])
    return owned(t[0], value(t[1]), value(t[2]))


def leafset(t):
    if not isinstance(t, tuple):
        return frozenset([t])
    return leafset(t[1]) | leafset(t[2])


# ---------------- THP: combinatorial characterisation (NOTES Prop G3) ----------------
def thp_ok(t, prof):
    """pure profile is trembling-hand perfect (agent form) iff at every node (owner r,
    chosen child A, other child B, with selected outcomes xA, xB):
       xA == r, or
       xA != r != xB and (r in L(A) or r not in L(B)),          [and if xA==r==xB:]
       xA == r == xB requires L(A) == {r} or L(B) != {r}."""
    for p in internal(t):
        s = sub(t, p)
        r = s[0]
        b = prof[p]
        A, B = s[1 + b], s[2 - b]
        xA = sub_outcome(t, prof, p + (b,))
        xB = sub_outcome(t, prof, p + (1 - b,))
        LA, LB = leafset(A), leafset(B)
        if xA == r and xB == r:
            if not (LA == frozenset([r]) or LB != frozenset([r])):
                return False
        elif xA == r:
            pass
        elif xB == r:
            return False
        else:
            if not (r in LA or r not in LB):
                return False
    return True


def thp_outcomes_bruteforce(t):
    return frozenset(outcome(t, pr) for pr in profiles(t) if thp_ok(t, pr))


def win_prob(t, prof, eps, r, root):
    """probability that r wins from `root` when node p plays prof[p] w.p. 1-eps[p]"""
    s = sub(t, root)
    if not isinstance(s, tuple):
        return Fraction(int(s == r))
    b = prof[root]
    return ((1 - eps[root]) * win_prob(t, prof, eps, r, root + (b,))
            + eps[root] * win_prob(t, prof, eps, r, root + (1 - b,)))


def build_trembles(t, prof, tt, root=()):
    """Constructive half of Prop G3: trembles (all <= tt) under which every prescribed
    choice is a local best reply.  Returns dict path->eps or None if a condition fails."""
    s = sub(t, root)
    if not isinstance(s, tuple):
        return {}
    r = s[0]
    b = prof[root]
    pa, pb = root + (b,), root + (1 - b,)
    ea = build_trembles(t, prof, tt, pa)
    eb = build_trembles(t, prof, tt, pb)
    if ea is None or eb is None:
        return None
    for _ in range(200):
        eps = dict(ea)
        eps.update(eb)
        PA = win_prob(t, prof, eps, r, pa)
        PB = win_prob(t, prof, eps, r, pb)
        if PA >= PB:
            eps[root] = tt
            return eps
        xA, xB = sub_outcome(t, prof, pa), sub_outcome(t, prof, pb)
        if xA != r and xB != r:      # shrink trembles in B
            tb = min(eb.values()) / 4 if eb else None
            if tb is None:
                return None
            eb = build_trembles(t, prof, tb, pb)
        elif xA == r and xB == r:    # shrink trembles in A
            ta = min(ea.values()) / 4 if ea else None
            if ta is None:
                return None
            ea = build_trembles(t, prof, ta, pa)
        else:
            return None
    return None


# ---------------- normal-form admissible SPE (brute force) ----------------
def strategies(t, i):
    nodes = [p for p in internal(t) if sub(t, p)[0] == i]
    return nodes, list(itertools.product((0, 1), repeat=len(nodes)))


def admissible_spe_outcomes_bruteforce(t, K):
    nodes = internal(t)
    own = {i: [p for p in nodes if sub(t, p)[0] == i] for i in range(K)}
    undominated = {}
    for i in range(K):
        mine = own[i]
        others = [p for p in nodes if p not in mine]
        W = {}
        for s in itertools.product((0, 1), repeat=len(mine)):
            wins = set()
            for o in itertools.product((0, 1), repeat=len(others)):
                pr = dict(zip(mine, s))
                pr.update(zip(others, o))
                if outcome(t, pr) == i:
                    wins.add(o)
            W[s] = frozenset(wins)
        undominated[i] = {s for s in W if not any(W[s] < W[s2] for s2 in W)}
    res = set()
    for pr in spe_profiles(t, K):
        if all(tuple(pr[p] for p in own[i]) in undominated[i] for i in range(K)):
            res.add(outcome(t, pr))
    return frozenset(res)


# ---------------- compositional statistics ----------------
def thp_algebra(K):
    """state = (T, L): THP outcome set and leaf set."""
    def leaf(i):
        return (frozenset([i]), frozenset([i]))

    def op(r):
        R = frozenset([r])

        def f(x, y):
            out = set()
            for (TA, LA), (TB, LB) in ((x, y), (y, x)):
                for xA in TA:
                    for xB in TB:
                        if xA == r and xB == r:
                            ok = LA == R or LB != R
                        elif xA == r:
                            ok = True
                        elif xB == r:
                            ok = False
                        else:
                            ok = (r in LA) or (r not in LB)
                        if ok:
                            out.add(xA)
            return (frozenset(out), x[1] | y[1])
        return f

    consts = {str(i): leaf(i) for i in range(K)}
    ops = {f"*{r}": (2, op(r)) for r in range(K)}
    return consts, ops, (lambda s: s[0])


def admissible_algebra(K):
    """state = (Omega, L): Omega = {(w, U)} over SPE profiles, U = set of players whose
    strategy is undominated in the normal form; L = leaf set.  Obs = {w : (w, all) in Omega}."""
    ALL = frozenset(range(K))

    def leaf(i):
        return (frozenset([(i, ALL)]), frozenset([i]))

    def forced(Om):
        ws = {w for w, U in Om}
        return next(iter(ws)) if len(ws) == 1 else None

    def op(r):
        def f(x, y):
            out = set()
            for (OA, LA), (OB, LB) in ((x, y), (y, x)):
                FA, FB = forced(OA) == r, forced(OB) == r
                for (wA, UA) in OA:
                    for (wB, UB) in OB:
                        if not (wA == r or wB != r):
                            continue  # not SPE at the root
                        U = set(i for i in (UA & UB) if i != r)
                        if r in UA and not (r not in LA and r in LB) and not (FB and not FA):
                            U.add(r)
                        out.add((wA, frozenset(U)))
            return (frozenset(out), x[1] | y[1])
        return f

    consts = {str(i): leaf(i) for i in range(K)}
    ops = {f"*{r}": (2, op(r)) for r in range(K)}
    obs = lambda s: frozenset(w for w, U in s[0] if U == ALL)
    return consts, ops, obs


def eval_alg(alg, t):
    consts, ops, obs = alg
    if not isinstance(t, tuple):
        return consts[str(t)]
    return ops[f"*{t[0]}"][1](eval_alg(alg, t[1]), eval_alg(alg, t[2]))


# ---------------- checks ----------------
def check(K, nmax):
    n_trees = 0
    thp_alg = thp_algebra(K)
    adm_alg = admissible_algebra(K)
    n_tremble = 0
    for n in range(1, nmax + 1):
        for t in trees(K, n):
            n_trees += 1
            v = value(t)
            assert spe_outcomes(t, K) == v, t
            assert nash_outcomes(t, K) == v, ("Nash != SPE", t)
            tb = thp_outcomes_bruteforce(t)
            assert eval_alg(thp_alg, t)[0] == tb, t
            assert tb and tb <= v
            ab = admissible_spe_outcomes_bruteforce(t, K)
            assert adm_alg[2](eval_alg(adm_alg, t)) == ab, (t, ab, eval_alg(adm_alg, t))
            assert ab, t
            if n <= 4:
                for pr in profiles(t):
                    ok = thp_ok(t, pr)
                    if ok:
                        for tt in (Fraction(1, 10), Fraction(1, 1000)):
                            eps = build_trembles(t, pr, tt)
                            assert eps is not None and all(0 < e <= tt for e in eps.values()), (t, pr)
                            for p in internal(t):
                                r = sub(t, p)[0]
                                b = pr[p]
                                assert win_prob(t, pr, eps, r, p + (b,)) >= win_prob(t, pr, eps, r, p + (1 - b,))
                            n_tremble += 1
    print(f"K={K}: {n_trees} trees with <= {nmax} leaves: SPE = owned-choice value, "
          f"Nash set = SPE set, THP recursion = profile enumeration, admissible recursion = "
          f"normal-form brute force; {n_tremble} explicit tremble certificates verified")


def nerode_report(K):
    for name, alg in (("THP (T,L)", thp_algebra(K)), ("admissible SPE (Omega,L)", admissible_algebra(K))):
        r = summary(*alg, cap=60000)
        print(f"K={K} {name}: reachable states {r['n_states']}, distinct observations {r['n_obs']}, "
              f"syntactic classes {r['n_classes']}, bare observation composes: {r['bare']}")
        if not r["bare"]:
            nm, x, y, t, side = r["witness"]
            w = r["wit"]
            print("    witness: obs equal for", w[x], "and", w[y], "but differ after", nm, "with", w[t])
        yield name, r


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode == "check":
        check(2, 5)
        check(3, 5)
        check(4, 4)
    else:
        for K in (2, 3, 4):
            for name, r in nerode_report(K):
                if name.startswith("THP"):
                    # is the syntactic congruence exactly (T, L)?
                    print("    all reachable (T,L) pairwise inequivalent:", r["n_classes"] == r["n_states"])
                    cls = r["cls"]
                    groups = {}
                    for s in r["states"]:
                        groups.setdefault(cls[s], []).append(s)
                    for g in groups.values():
                        if len(g) > 1 and K <= 3:
                            print("    merged:", [(sorted(a), sorted(b)) for a, b in g])

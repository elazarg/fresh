"""Weighted (Sankoff) parsimony as a tree algebra, and its minimal statistic.

Terms: rooted binary trees, leaves labelled by states 0..k-1.
v_leaf(a) = 0 at a, INF elsewhere;  v_node(t1,t2) = M v_t1 + M v_t2  with
(M v)(i) = min_j c[i][j] + v[j]   (c[i][j] = cost of an edge parent-state i -> child-state j).
Obs(t) = argmin_i v_t(i).

Finite statistic (NOTES Thm P1):  sigma(t) = (argmin v_t, u_t),  u_t = M v_t - min(M v_t).
node acts on sigma by  D = u1 + u2 - min;  A = zeros(D);  u = norm(M D).
"""
import itertools, sys
from fractions import Fraction
from alg import close, nerode, kernel_is_congruence, Blowup

INF = float("inf")


def norm(v):
    m = min(v)
    return tuple(x - m for x in v)


def relax(c, v):
    k = len(v)
    return tuple(min(c[i][j] + v[j] for j in range(k)) for i in range(k))


def make_algebra(c):
    k = len(c)

    def leaf(a):
        d = tuple(0 if i == a else INF for i in range(k))
        return (frozenset([a]), norm(relax(c, d)))

    def node(x, y):
        d = norm(tuple(p + q for p, q in zip(x[1], y[1])))
        A = frozenset(i for i in range(k) if d[i] == 0)
        return (A, norm(relax(c, d)))

    consts = {str(a): leaf(a) for a in range(k)}
    ops = {"N": (2, node)}
    obs = lambda s: s[0]
    return consts, ops, obs


def analyse(c, cap=20000):
    """Returns dict: n_states (reachable sigma values), n_sets, n_classes (index of the
    syntactic congruence), bare (does the bare argmin set compose), u_fn_of_A,
    OS (optimum-supported: M v attained on argmin v, for every reachable non-leaf v),
    sharp (u_t = min_{j in A} c[.][j] normalised, i.e. u = 'distance to A')."""
    k = len(c)
    consts, ops, obs = make_algebra(c)
    states, wit = close(consts, ops, cap)
    cls = nerode(states, ops, obs)
    ok, w = kernel_is_congruence(states, ops, obs)
    uA = {}
    u_fn = True
    for s in states:
        if uA.setdefault(s[0], s[1]) != s[1]:
            u_fn = False
    # optimum-supportedness: check on all node values D = norm(u1+u2)
    OS = True
    for x in states:
        for y in states:
            d = norm(tuple(p + q for p, q in zip(x[1], y[1])))
            A = [i for i in range(k) if d[i] == 0]
            full = relax(c, d)
            onA = tuple(min(c[i][j] for j in A) for i in range(k))
            if full != onA:
                OS = False
                break
        if not OS:
            break
    res = dict(n_states=len(states), n_sets=len({s[0] for s in states}),
               n_classes=len(set(cls.values())), bare=ok, u_fn_of_A=u_fn, OS=OS,
               states=states, wit=wit, cls=cls, witness=w)
    return res


# ---------- independent brute force (no DP): minimise over all internal labelings ----------
def parse(term):
    """term grammar: digit | N(term,term)  -> nested tuples / ints"""
    pos = 0

    def rec():
        nonlocal pos
        if term[pos] == "N":
            pos += 2
            a = rec()
            pos += 1
            b = rec()
            pos += 1
            return (a, b)
        j = pos
        while pos < len(term) and term[pos].isdigit():
            pos += 1
        return int(term[j:pos])

    return rec()


def brute_roots(c, tree):
    """Set of optimal root states by explicit enumeration of all labelings of internal nodes."""
    k = len(c)
    nodes = []  # internal nodes in preorder

    def collect(t):
        if isinstance(t, tuple):
            nodes.append(t)
            collect(t[0])
            collect(t[1])

    collect(tree)
    if not nodes:
        return frozenset([tree]), 0
    best = {}
    n = _count_internal(tree)
    for lab in itertools.product(range(k), repeat=n):
        it = iter(lab)

        def cost(t, parent):
            if not isinstance(t, tuple):
                return 0 if parent is None else c[parent][t]
            s = next(it)
            e = 0 if parent is None else c[parent][s]
            return e + cost(t[0], s) + cost(t[1], s)

        tot = cost(tree, None)
        r = lab[0]
        if tot < best.get(r, INF):
            best[r] = tot
    m = min(best.values())
    return frozenset(r for r, x in best.items() if x == m), m


def _count_internal(t):
    return 0 if not isinstance(t, tuple) else 1 + _count_internal(t[0]) + _count_internal(t[1])


def dp_roots(c, tree):
    k = len(c)

    def v(t):
        if not isinstance(t, tuple):
            return tuple(0 if i == t else INF for i in range(k))
        a, b = relax(c, v(t[0])), relax(c, v(t[1]))
        return tuple(p + q for p, q in zip(a, b))

    vec = v(tree)
    m = min(vec)
    return frozenset(i for i in range(k) if vec[i] == m), m


def explicit_counterexample(c, res):
    """Turn the witness of non-compositionality into terms and re-check it by brute force."""
    name, x, y, t, side = res["witness"]
    wit = res["wit"]
    tx, ty, tt = wit[x], wit[y], wit[t]
    T1, T2 = f"N({tx},{tt})", f"N({ty},{tt})"
    out = []
    for term in (tx, ty, T1, T2):
        tree = parse(term)
        d = dp_roots(c, tree)
        if _count_internal(tree) <= 9 and len(c) ** _count_internal(tree) <= 300000:
            b = brute_roots(c, tree)
            assert b == d, (term, b, d)
            chk = "brute-force checked"
        else:
            chk = "DP only"
        out.append((term, sorted(d[0]), d[1], chk))
    return out


if __name__ == "__main__":
    # demo: unit costs k=3 (Fitch), linear costs k=3 (Wagner/Farris), ts/tv costs
    examples = {
        "unit k=3": [[0, 1, 1], [1, 0, 1], [1, 1, 0]],
        "unit k=4": [[int(i != j) for j in range(4)] for i in range(4)],
        "linear k=4 |i-j|": [[abs(i - j) for j in range(4)] for i in range(4)],
        "ts/tv (A,G,C,T) 1/2": [[0, 1, 2, 2], [1, 0, 2, 2], [2, 2, 0, 1], [2, 2, 1, 0]],
        "k=2 asym a=1,b=2": [[0, 1], [2, 0]],
        "k=2 asym a=2,b=3": [[0, 2], [3, 0]],
        "k=3 path 1-2 weights 1,2": [[0, 1, 3], [1, 0, 2], [3, 2, 0]],
    }
    for name, c in examples.items():
        r = analyse(c)
        print(f"{name:28s} sigma-states={r['n_states']:4d} sets={r['n_sets']:3d} "
              f"syntactic classes={r['n_classes']:4d} bare={r['bare']} u=f(A):{r['u_fn_of_A']} OS={r['OS']}")
        if not r["bare"]:
            for row in explicit_counterexample(c, r):
                print("      ", row)

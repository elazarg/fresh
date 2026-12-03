"""Tie-set algebras of classical optimisation problems on rooted trees.

Signature: one or more constants (a single vertex) and one binary constructor
graft(t, s) = "attach the root of s as a new child of the root of t".
A problem is a tropical tree DP: states Q, a vector for each constant, a weight table
w[(q, q_host, q_child)] for graft (missing = infinity), final states F.
Value of a tree: v_t in (Z u {inf})^Q;  Obs(t) = argmin of v_t over F.

For each problem we compute the syntactic congruence of Obs on the slack vectors
clamped at B (for several B, to see that the clamp does not matter) and validate the
DP itself against brute force over all vertex/edge subsets of small trees.
"""
import itertools, random, sys
from alg import close, nerode, kernel_is_congruence, Blowup

INF = float("inf")


class Problem:
    def __init__(self, name, Q, consts, table, final, sense="min"):
        self.name, self.Q, self.consts, self.table, self.final = name, Q, consts, table, final
        self.idx = {q: i for i, q in enumerate(Q)}
        self.rules = [(self.idx[q], self.idx[a], self.idx[b], w) for (q, a, b), w in table.items()]

    def graft_raw(self, x, y):
        out = [INF] * len(self.Q)
        for q, a, b, w in self.rules:
            val = w + x[a] + y[b]
            if val < out[q]:
                out[q] = val
        return tuple(out)

    def norm(self, v, B):
        m = min(v)
        return tuple(INF if x == INF else (x - m if B is None else min(x - m, B)) for x in v)

    def obs(self, s):
        f = [self.idx[q] for q in self.final]
        m = min(s[i] for i in f)
        return frozenset(self.Q[i] for i in f if s[i] == m)

    def algebra(self, B):
        consts = {n: self.norm(tuple(v), B) for n, v in self.consts.items()}
        ops = {"g": (2, lambda x, y: self.norm(self.graft_raw(x, y), B))}
        return consts, ops, self.obs

    def value(self, tree):
        """tree = (const name, [children]) ; exact (unclamped, unnormalised) vector"""
        v = tuple(self.consts[tree[0]])
        for ch in tree[1]:
            v = self.graft_raw(v, self.value(ch))
        return v


def mis(weights=(1,)):
    Q = ["in", "out"]
    consts = {f"v{w}": (-w, 0) for w in weights}
    table = {("in", "in", "out"): 0, ("out", "out", "in"): 0, ("out", "out", "out"): 0}
    return Problem("max independent set, weights %s" % (weights,), Q, consts, table, Q)


def matching():
    Q = ["U", "M"]
    table = {("U", "U", "U"): 0, ("U", "U", "M"): 0, ("M", "M", "U"): 0, ("M", "M", "M"): 0,
             ("M", "U", "U"): -1}
    return Problem("max matching (root Unmatched/Matched)", Q, {"v": (0, INF)}, table, Q)


def domination(independent=False):
    Q = ["D", "C", "N"]
    table = {("D", "D", "C"): 0, ("D", "D", "N"): 0, ("N", "N", "C"): 0,
             ("C", "C", "D"): 0, ("C", "C", "C"): 0, ("C", "N", "D"): 0}
    if not independent:
        table[("D", "D", "D")] = 0
    nm = "min independent dominating set" if independent else "min dominating set"
    return Problem(nm, Q, {"v": (1, INF, 0)}, table, ["D", "C"])


def parsimony_star(k=2):
    """unit-cost parsimony with multifurcations: graft(t, s) adds s below the root of t.
    Leaves carry observed states; internal vertices are created by the constant 'x' (free)."""
    Q = list(range(k))
    consts = {"x": tuple(0 for _ in Q)}
    for a in Q:
        consts[f"l{a}"] = tuple(0 if i == a else INF for i in Q)
    table = {(q, q, b): int(q != b) for q in Q for b in Q}
    return Problem(f"unit parsimony, multifurcating, k={k}", Q, consts, table, Q)


# ---------- brute-force validation on small trees ----------
def random_tree(n, consts, rng):
    """random rooted tree on n vertices as (const, children)"""
    parent = [None] + [rng.randrange(i) for i in range(1, n)]
    kids = {i: [] for i in range(n)}
    for i in range(1, n):
        kids[parent[i]].append(i)
    lab = [rng.choice(consts) for _ in range(n)]

    def build(i):
        return (lab[i], [build(c) for c in kids[i]])

    return build(0), parent, lab


def brute(problem_name, parent, lab):
    """root status by exhaustive search.  Returns the set of optimal root states."""
    n = len(parent)
    edges = [(parent[i], i) for i in range(1, n)]
    adj = {i: set() for i in range(n)}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    best = {}
    if problem_name.startswith("max independent"):
        wt = [int(l[1:]) for l in lab]
        for mask in range(1 << n):
            S = [i for i in range(n) if mask >> i & 1]
            if any(b in adj[a] for a in S for b in S):
                continue
            st = "in" if 0 in S else "out"
            val = -sum(wt[i] for i in S)
            best[st] = min(best.get(st, INF), val)
    elif problem_name.startswith("max matching"):
        for mask in range(1 << len(edges)):
            M = [edges[i] for i in range(len(edges)) if mask >> i & 1]
            used = [x for e in M for x in e]
            if len(used) != len(set(used)):
                continue
            st = "M" if 0 in used else "U"
            best[st] = min(best.get(st, INF), -len(M))
    else:
        indep = "independent" in problem_name
        for mask in range(1 << n):
            S = {i for i in range(n) if mask >> i & 1}
            if any(i not in S and not (adj[i] & S) for i in range(n)):
                continue
            if indep and any(b in adj[a] for a in S for b in S):
                continue
            st = "D" if 0 in S else "C"
            best[st] = min(best.get(st, INF), len(S))
    m = min(best.values())
    return frozenset(s for s, v in best.items() if v == m)


def validate(P, trials=300, nmax=9, seed=1):
    rng = random.Random(seed)
    for _ in range(trials):
        n = rng.randint(1, nmax)
        tree, parent, lab = random_tree(n, list(P.consts), rng)
        v = P.value(tree)
        assert P.obs(v) == brute(P.name, parent, lab), (P.name, tree)
    return trials


def report(P, Bs=(2, 3, 4, 6), check=True, cap=5000):
    if check:
        n = validate(P)
        print(f"{P.name}: DP validated against exhaustive search on {n} random trees (<= 9 vertices)")
    else:
        print(f"{P.name}:")
    res = None
    for B in Bs:
        try:
            consts, ops, obs = P.algebra(B)
            states, wit = close(consts, ops, cap)
            cls = nerode(states, ops, obs)
            ok, w = kernel_is_congruence(states, ops, obs)
            print(f"   clamp {B}: clamped slack vectors {len(states):4d}, observations "
                  f"{len({obs(s) for s in states})}, syntactic classes {len(set(cls.values())):3d}, "
                  f"tie set composes: {ok}")
            res = (states, wit, cls, obs, ops)
        except Blowup as e:
            print(f"   clamp {B}: more than {cap} states")
    return res


def show_classes(P, res, maxshow=12):
    states, wit, cls, obs, ops = res
    groups = {}
    for s in states:
        groups.setdefault(cls[s], []).append(s)
    reps = {c: g[0] for c, g in groups.items()}
    names = {c: f"{sorted(obs(reps[c]), key=str)}#{c}" for c in groups}
    print("   classes (observation # id : smallest witness term):")
    for c, g in list(groups.items())[:maxshow]:
        print(f"     {names[c]:24s} {min((wit[s] for s in g), key=len)}")
    if len(groups) <= 6:
        print("   graft table (rows host, columns new child):")
        cs = list(groups)
        for a in cs:
            print("     ", names[a], "|", "  ".join(names[cls[ops['g'][1](reps[a], reps[b])]] for b in cs))


if __name__ == "__main__":
    for P in (mis(), matching(), domination(), domination(True), mis((1, 2)), mis((2, 3))):
        r = report(P)
        if r:
            show_classes(P, r)
    P = parsimony_star(2)
    report(P, Bs=(2, 4, 8, 16), check=False)
    print("   (index grows with the clamp: a star with m leaves 0 and n leaves 1 is a majority vote;"
          " the syntactic congruence is infinite)")

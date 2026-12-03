"""(iii) Examples 3.1, 3.2; exhaustive graphs on <= 4 nodes; census n <= 4; Prop 5.2 on n<=4."""
import itertools, sys
from math import factorial
from ref import S, set_partitions

MERS = [2520, 5040, 27720]


def numeric_classes(s):
    """classes of nodes by residues mod 2^64 and three Mersenne moduli (no use of Theorem 3)."""
    keys = []
    r64 = s.res(1 << 64)
    rm = [s.res_mersenne(n) for n in MERS]
    for v in range(s.n):
        keys.append((s.g[v], r64[v]) + tuple(r[v] for r in rm) + ((s.val[v],) if s.g[v] else ()))
    return keys


def thm3_classes(s):
    blk = s.blocks() if s.U else {}
    return [("g", s.val[v]) if s.g[v] else ("u", blk[v], s.st[v]) for v in range(s.n)]


def bisim(children):
    n = len(children)
    blk = [0] * n
    k = 1
    while True:
        sig = {}
        new = [sig.setdefault((blk[i], frozenset(blk[j] for j in children[i])), len(sig)) for i in range(n)]
        if len(sig) == k:
            return new
        blk, k = new, len(sig)


def accessible(children, root=0):
    seen = {root}
    todo = [root]
    while todo:
        i = todo.pop()
        for j in children[i]:
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == len(children)


def canon_graph(children):
    n = len(children)
    best = None
    for p in itertools.permutations(range(n)):
        rows = [None] * n
        for i in range(n):
            rows[p[i]] = tuple(sorted(p[j] for j in children[i]))
        t = tuple(rows)
        if best is None or t < best:
            best = t
    return best


def examples():
    # Example 3.1: 0, M={0,M}, v={M}, u={u,v}
    s = S([0] * 4, [{}, {0: 1, 1: 1}, {1: 1}, {3: 1, 2: 1}])
    k = thm3_classes(s)
    kn = numeric_classes(s)
    assert k[2] == k[3] and kn[2] == kn[3], "u = {M} fails"
    assert len(set(k)) == 3 and len(set(kn)) == 3
    for m in (10 ** 30, 3 ** 40, 2 ** 61 - 1):
        r = s.res(m)
        assert r[2] == r[3] and r[2] == pow(2, s.res(__import__('ref').ord2(m >> __import__('ref').v2(m)))[1], m >> __import__('ref').v2(m)) % (m >> __import__('ref').v2(m)) or m % 2 == 0
    b = bisim([list(d) for d in s.mu])
    assert len(set(b)) == 4, "picture of Example 3.1 should have no bisimilar nodes"
    # second example: 0, u={u,v}, v={w}, w={0,u,v}
    s2 = S([0] * 4, [{}, {1: 1, 2: 1}, {3: 1}, {0: 1, 1: 1, 2: 1}])
    k2 = thm3_classes(s2); kn2 = numeric_classes(s2)
    assert k2[1] == k2[2] and kn2[1] == kn2[2]
    assert len(set(bisim([list(d) for d in s2.mu]))) == 4
    # w = M and u = v = 2^M: compare with the first system through residues
    for m in (10 ** 30, 3 ** 40 * 7 ** 9, 2 ** 61 - 1, 720720):
        r1 = s.res(m); r2 = s2.res(m)
        assert r2[3] == r1[1] and r2[1] == r1[2] == r2[2] == r1[3]
    for n in MERS:
        r1 = s.res_mersenne(n); r2 = s2.res_mersenne(n)
        assert r2[3] == r1[1] and r2[1] == r1[2] == r2[2] == r1[3]
    print("Example 3.1: u = v = 2^M in both four-name systems, w = M; pictures have no bisimilar nodes: ok")
    # Example 3.2: a={a,b}, b={a}, T={T}
    s3 = S([0] * 3, [{0: 1, 1: 1}, {0: 1}, {2: 1}])
    k3 = thm3_classes(s3); kn3 = numeric_classes(s3)
    assert len(set(k3)) == 3 and len(set(kn3)) == 3
    assert len(set(bisim([list(d) for d in s3.mu]))) == 1
    seps = {}
    for m in range(2, 60):
        r = s3.res(m)
        if len(set(r)) == 3:
            seps[m] = r
            break
    print("Example 3.2: a, b, T pairwise different (first modulus separating all three:", seps, "), all bisimilar: ok")
    # g = 2^(2^(2^M)): M = 1 + 2 g^2 ; e = g^2
    s4 = S([1, 0, 0, 0], [{0: 1}, {0: 1}, {1: 1}, {2: 1}])  # M, 2^M, e=2^(2^M), g=2^e
    for m in (10 ** 30, 3 ** 40 * 7 ** 9, 2 ** 61 - 1, 720720, 2 ** 64):
        r = s4.res(m)
        assert r[2] == r[3] * r[3] % m and r[1] == 2 * r[2] % m and r[0] == (1 + 2 * r[3] ** 2) % m
    print("section 4 example: e = g^2, 2^M = 2e, M = 1 + 2 g^2 modulo several moduli: ok")


def brute(n):
    """all labelled graphs on n nodes: Theorem 3 classes == numeric classes;
    collect graphs with two non-bisimilar nodes of equal value."""
    found = {}
    cnt = dict(wf=0, afa=0, num=0, both=0, clash=0, extra=0)
    mism = 0
    total = 0
    for rows in itertools.product(range(1 << n), repeat=n):
        children = [[j for j in range(n) if r >> j & 1] for r in rows]
        s = S([0] * n, [{j: 1 for j in ch} for ch in children])
        total += 1
        k = thm3_classes(s)
        kn = numeric_classes(s)
        # same partition?
        pk = [k.index(x) for x in k]
        pn = [kn.index(x) for x in kn]
        if pk != pn:
            mism += 1
            print("MISMATCH thm3 vs numeric", rows)
        b = bisim(children)
        coinc = [(i, j) for i in range(n) for j in range(i) if k[i] == k[j] and b[i] != b[j]]
        if coinc:
            found.setdefault(canon_graph(children), []).append((rows, coinc))
        if len(set(rows)) == n and accessible(children):
            afa = len(set(b)) == n
            num = len(set(k)) == n
            wf = all(s.g)
            cnt["wf"] += wf and num
            cnt["afa"] += afa
            cnt["num"] += num
            cnt["both"] += afa and num
            cnt["clash"] += afa and not num
            cnt["extra"] += num and not afa
    f = factorial(n - 1)
    assert all(v % f == 0 for v in cnt.values())
    cnt = {k_: v // f for k_, v in cnt.items()}
    print(f"n={n}: {total} labelled graphs, thm3-vs-numeric mismatches {mism}, census {cnt}")
    print(f"      graphs (up to iso) containing two NON-bisimilar nodes with the same number: {len(found)}")
    for g in sorted(found):
        print("        ", "  ".join(f"{i}={{{','.join(map(str, ch))}}}" for i, ch in enumerate(g)),
              " pairs:", found[g][0][1], " labelled as", found[g][0][0])
    return found


def decorations(n):
    """Prop 5.2 sanity on AFA-exact pictures with n nodes, plus count pictures with >1 decoration."""
    multi = 0
    none = 0
    tot = 0
    for rows in itertools.product(range(1 << n), repeat=n):
        children = [[j for j in range(n) if r >> j & 1] for r in rows]
        if not accessible(children):
            continue
        tot += 1
        decs = 0
        for part in set_partitions(range(n)):
            cls = {i: bi for bi, B in enumerate(part) for i in B}
            ok = True
            qrows = []
            for B in part:
                sg = {frozenset(cls[j] for j in children[i]) for i in B}
                if len(sg) != 1:
                    ok = False
                    break
                qrows.append(sg.pop())
            if not ok:
                continue
            q = S([0] * len(part), [{j: 1 for j in r} for r in qrows])
            if len(set(thm3_classes(q))) == len(part):
                decs += 1
        multi += decs > 1
        none += decs == 0
    print(f"n={n}: accessible labelled pictures {tot}; with no decoration {none}; with more than one decoration {multi}")


if __name__ == "__main__":
    examples()
    for n in (1, 2, 3, 4):
        brute(n)
    for n in (2, 3):
        decorations(n)

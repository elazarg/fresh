"""ER91–94. Small exact ranks, masked traces and entropy accounting."""
from itertools import combinations, product
from math import log, log2
from collections import Counter, defaultdict


def entropy(probs):
    return -sum(p*log2(p) for p in probs if p)


def transitions():
    # Enumerate *all* pairs of three-state updates, including collisions.
    maps = list(product(range(3), repeat=3))
    count = 0
    for a in range(6):
        for b in range(6-a):
            weights = [a/5, b/5, (5-a-b)/5]
            for first, second in product(maps, repeat=2):
                p = sum(v for v, x, y in zip(weights, first, second) if x != y)
                def law(f):
                    return [sum(v for v, y in zip(weights, f) if y == j) for j in range(3)]
                left, right = law(first), law(second)
                mixture = [(x+y)/2 for x, y in zip(left, right)]
                bias = sum(abs(x-y) for x, y in zip(left, right))/2
                lost = entropy(weights)-(entropy(left)+entropy(right))/2
                charge = entropy(mixture)-entropy(weights)+2*lost
                assert lost >= -1e-12
                assert bias*bias <= 2*log(2)*p*charge+1e-12
                count += 1
    print("ER94:", count, "transition pairs and priors")


def feature_rank(rows):
    # Integer row elimination.
    pivots = {}
    for v in rows:
        while any(v):
            i = next(i for i, x in enumerate(v) if x)
            if i not in pivots:
                pivots[i] = v
                break
            w = pivots[i]
            v = [w[i]*x-v[i]*y for x, y in zip(v, w)]
    return len(pivots)


def masks():
    for m in (2,3,4):
        start = [1 << i for i in range(m)]
        later = [v for v in range(1, 2**m) if v.bit_count() >= 2]
        rows = [[1]+[(v & r).bit_count() % 2 for v in start+later]
                for r in range(2**m)]
        assert feature_rank(rows) == 2**m
        for i, j in combinations(range(1,len(rows[0])), 2):
            assert set(Counter((row[i],row[j]) for row in rows).values()) == {2**(m-2)}
    print("ER92: sharp initial ranks at 4, 8 and 16 seeds")


def supports():
    # Group all multisets of four observations of 4-bit histories by
    # observable moments. Coincident rows model nonuniform seeds.
    groups = defaultdict(set)
    for rows in combinations(range(19), 4):
        points = tuple(x-i for i, x in enumerate(rows))
        feats = [[1]+[int((x & m) == m) for m in range(1,16)
                     if m.bit_count() <= 2] for x in points]
        key = tuple(map(sum,zip(*feats)))
        groups[key].add(points)
    for family in groups.values():
        support = set().union(*family)
        def rank(points):
            return feature_rank([[1]+[(x >> i) & 1 for i in range(4)] for x in points])
        assert all(rank(row) == rank(support) for row in family)
        assert len(support) <= 2**(rank(support)-1)
    assert any(len(f) > 1 for f in groups.values())
    print("ER92:", len(groups), "classes of identical pair observations")

    # All restrictions to 3 bits. Include degree two and check the
    # h-projection estimate on the entire greedy monomial basis.
    for mask in range(1,256):
        points = [x for x in range(8) if mask >> x & 1]
        basis, kept = [], []
        for m in sorted(range(8), key=int.bit_count):
            col = [int((m & x) == m) for x in points]
            if feature_rank(basis+[col]) > len(basis):
                kept.append(m)
                basis.append(col)
        assert len(kept) == len(points)
        assert all((i & j) in kept for i in kept for j in range(8))
        counts = Counter(i.bit_count() for i in kept)
        assert (6*counts[3])**2 <= (2*counts[2])**3
    print("ER93: 255 restrictions and their down-sets")



def robustness():
    import random
    rng = random.Random(97)
    # Pairwise masking by random sign columns followed by arbitrary input
    # translations. Check the determinant inequality for full bit changes.
    for m, n in product((3,5,7), (8,24,64)):
        M = 2**m
        base = [[1-2*(i >> j & 1) for i in range(M)] for j in range(m)]
        cols = []
        for _ in range(n):
            col = [1,-1]*(M//2)
            rng.shuffle(col)
            cols.append(col)
        rows = base+cols
        eps = max(abs(sum(x*y for x,y in zip(a,b)))/M for a,b in combinations(rows,2))
        for lam in (1/100,1,10,100):
            lhs = sum(log(1+1/(lam+t*eps**2)) for t in range(n))
            assert lhs <= M*log(1+n/(M*lam))+1e-10
    # Common parity makes single snapshots exactly uniform even with
    # approximate table masks. Check adaptive two-read distances via
    # the maximum choice of second read separately on each first reply.
    for i, a in enumerate(cols[:-1]):
        for x in (-1,1):
            assert a.count(x)*2 == M
            for b in cols[i+1:]:
                dist = abs(sum(x*v for u,v in zip(a,b) if u == x))*2/M
                assert dist <= eps+1e-12
    print("ER96–97: 36 determinant bounds and balanced mask pairs")


def letters():
    # Exhaust all 3-letter, 2-state deterministic transitions.
    count = 0
    for maps in product(product(range(2), repeat=2), repeat=3):
        for u in (0,.125,.5,.625,1):
            for prior in ((.2,.3,.5),(.98,.01,.01),(.5,.5,0)):
                initial = (u,1-u)
                matrix = [[sum(q for q, f in zip(prior, maps) if f[i] == j)
                           for j in range(2)] for i in range(2)]
                cond = [[sum(initial[i] for i in range(2) if f[i] == j)
                         for j in range(2)] for f in maps]
                dest = [sum(q*row[j] for q,row in zip(prior,cond)) for j in range(2)]
                A = sum(q*entropy(row) for q,row in zip(initial,matrix))
                E = entropy(initial)-sum(q*entropy(row) for q,row in zip(prior,cond))
                G = entropy(dest)-entropy(initial)
                tv = sum(q*abs(row[0]-dest[0]) for q,row in zip(prior,cond))
                triple = [q*p for q in prior for p in initial]
                joint = [q*p for q,row in zip(prior,cond) for p in row]
                C = entropy(joint)+entropy(initial)+A-entropy(dest)-entropy(triple)
                assert abs(A-C-E-G) < 1e-10
                assert tv**2 <= log(2)*A*(G+2*E)+1e-11
                count += 1
    print("ER98:",count,"ternary transitions and priors")

if __name__ == "__main__":
    letters()
    robustness()
    masks()
    supports()
    transitions()

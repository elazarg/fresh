"""ER186–187. Compare charges on actual runs and enumerate compatible arrays."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod
from functools import cache
from sympy import Matrix, eye

from check_correlated_streams import factor, canonical


def cuts():
    # Compare entropy identities exactly, as 2^(total weight times entropy).
    n = 8
    rows = list(product((0,1),repeat=n))
    weights = [1+sum(a*(1+i) for i,a in enumerate(row)) % 4 for row in rows]
    total = sum(weights)

    def phi(keys):
        return factor(canonical(k for k,w in zip(keys,weights) for _ in range(w)))

    def cond(A,B):
        return Fraction(phi(B), phi(list(zip(A,B))))

    cases = 0
    for t in (2,3):
        for s in (1,2,3):
            for h in range(5):
                P = [row[:t] for row in rows]
                X = [row[t:t+s] for row in rows]
                S = [(p[-1],sum(p)%2) for p in P]
                R = [(x[-1],a[1]^x[0]) for x,a in zip(X,S)]
                blank = [()]*len(rows)
                states = [blank]
                for j in range(1,n+1):
                    if j < t:
                        states.append([row[:j] for row in rows])
                    elif j < t+s:
                        states.append([(a,row[t:j]) for a,row in zip(S,rows)])
                    else:
                        states.append([(b,row[t+s:j]) for b,row in zip(R,rows)])
                states.append(blank)
                cost = prod(cond(states[j],[(u,row[j:j+1+h])
                            for u,row in zip(states[j+1],rows)]) for j in range(n+1))
                excess = cost / Fraction(total**total, phi(rows))

                def term(j,length,U):
                    letter = [row[j+h:j+h+length] for row in rows]
                    short = [(u,row[j:j+h]) for u,row in zip(U,rows)]
                    long = [row[:j+h] for row in rows]
                    return cond(letter,short)/cond(letter,long)

                assert excess == term(t,s,S)*term(t+s,n,R)
                cases += 1
    print(cases, "two-cut identities including both orders of the horizons and end padding")


def sign(i,j):
    return (-1)**((i & j).bit_count() % 2)


def gram(A):
    return tuple(sum(x*y for x,y in zip(u,v)) for u in A for v in A)


def family(d,l):
    bins = defaultdict(list)
    for A in product(product(range(2),repeat=l), repeat=d):
        bins[gram(A)].append(A)
    return max(bins.values(),key=len)


@cache
def extra_rows(d):
    # Choose common rows by avoiding every span, as in the proof.
    rows = range(d)
    pairs = [Matrix([[int(k==i) for k in rows], [sign(j,k) for k in rows]])
             for i,j in product(rows, repeat=2)]
    extra = []
    for z in range(2, d*d*d+3):
        if len(extra) == d-2:
            break
        row = [z**i for i in rows]
        extended = [A.col_join(Matrix([row])) for A in pairs]
        if all(A.rank() == A.rows for A in extended):
            extra.append(row)
            pairs = extended
    assert len(extra) == d-2
    return extra


def joined(d, arrays):
    # Join all projections on the shared entries by exhaustive search.
    labels = range(d)
    lists = defaultdict(dict)
    for A in arrays:
        def linear(row):
            return tuple(sum(a*x for a,x in zip(row,v)) for v in zip(*A))
        B = [linear([sign(i,j) for i in labels]) for j in labels]
        C = tuple(linear(row) for row in extra_rows(d))
        for i,j in product(labels, repeat=2):
            key = (A[i],B[j],C)
            assert key not in lists[i,j]
            lists[i,j][key] = A
    answers = 0
    for C in {key[2] for key in lists[0,0]}:
        options = [{a for a,_,c in lists[i,0] if c==C} for i in labels]
        for A in product(*options):
            partners = [set.intersection(*({b for a,b,c in lists[i,j] if a==A[i] and c==C}
                                           for i in labels)) for j in labels]
            for B in product(*partners):
                matched = {lists[i,j][A[i],B[j],C] for i,j in product(labels,repeat=2)}
                answers += 1
                if len(matched) > 1:
                    return False,answers
                assert matched == {A}
    assert answers == len(arrays)
    return True,answers


def check_ranks():
    for d in (2,4,8):
        rows = list(range(d))
        extra = extra_rows(d)
        for i,j in product(rows,repeat=2):
            A = Matrix([[int(k==i) for k in rows], [sign(j,k) for k in rows]]+extra)
            assert A.det() != 0
        H = Matrix([[sign(i,j) for j in rows] for i in rows])
        assert H.T*H == d*eye(d)


if __name__ == "__main__":
    cuts()
    check_ranks()
    total = 0
    for d,l in ((2,4),(2,5),(2,6),(4,3),(4,4)):
        arrays = family(d,l)
        valid,count = joined(d,arrays)
        assert valid
        total += count
    # Dropping the Gram condition actually admits false joins.
    assert not joined(2,list(product(product(range(3),repeat=1),repeat=2)))[0]
    print(total,"coherent arrays, false join without fixed Gram data, all row choices for d=2,4,8")

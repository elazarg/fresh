"""ER183. Compare residual widths, polynomial support and arbitrary transitions."""
from collections import Counter
from itertools import product
from math import log2
from check_correlated_streams import transitions


def residuals(m):
    size = 1 << m
    allowed = []
    for j in range(1,m+1):
        # Each low bit of a monomial index represents a later input.
        groups = [(1 << (m-j+1))-1]+[3 << (m-i-1) for i in range(1,j)]
        allowed.append(sum(1 << u for u in range(size) if any(u & g == u for g in groups)))
    for table in range(1 << size):
        poly = table
        for i in range(m):
            step = 1 << i
            mask = sum(1 << x for x in range(size) if not x & step)
            poly ^= (poly & mask) << step
        works = True
        for j in range(1,m+1):
            span = 1 << (m-j)
            mask = (1 << span)-1
            # Number of distinct realized tables, counting both display classes.
            count = 0
            for b in range(2):
                parts = {(table >> (u*span)) & mask for u in range(b,1 << j,2)}
                count += len(parts | {mask ^ x for x in parts})
            works &= count <= 4
            assert works == (not (poly & ~allowed[j-1]))


def entropy(part, y):
    cells = Counter(part)
    joint = Counter(zip(part, y))
    return sum(v*log2(cells[x]/v) for (x,_),v in joint.items())/len(y)


def arbitrary():
    # At m=3, h=0 there are 64 functions in the allowed class.
    # Work over unlabeled partitions, allowing even 3+1 states per display.
    rows = list(product(range(2), repeat=4))
    parts = {tuple(r[0] for r in rows)}
    for i in range(1,4):
        x = tuple(r[i] for r in rows)
        parts = {p for old in parts for p in transitions(old,x,2)}
    def y(table):
        return tuple(a ^ (table >> (4*b+2*c+d) & 1) for a,b,c,d in rows)
    # Include the two forbidden monomials, a perturbation and a legal parity.
    ok = [f for f in range(256) if all(
        len({((f >> (4*b+2*c)) & 3) ^ (3 if (f >> (4*b+2*c)) & 1 else 0)
             for b in range(2)}) == 1 for c in range(2))]
    assert len(ok) == 64
    for f in (160,128,129,150,151,31,11,37):
        dist = min((f ^ g).bit_count() for g in ok)/8
        upper = 0 if not dist else -dist*log2(dist)-(1-dist)*log2(1-dist)
        ans = y(f)
        cost = min(entropy(p,ans) for p in parts)
        assert min(0.25,2*dist)-1e-10 <= cost <= upper+1e-10
    print(len(parts), "reachable partitions checked at m=3 on eight loss minimizations")


if __name__ == "__main__":
    for m in range(1,5):
        residuals(m)
    print("Residual and polynomial tests agree for all 65,812 functions on one through four bits")
    arbitrary()

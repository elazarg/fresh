"""Two feedback instructions. Enumerate all first codes and second-batch capacities."""
from functools import cache
from itertools import product
from math import isqrt


@cache
def options(size, labels):
    # A resource vector counts first tests, the two second batches and
    # owners of all-zero second answers for (default,0), (default,other),
    # and (other instruction,any label). Remove dominated vectors.
    vec = []
    bound = size.bit_length()
    for q in range(min(bound, (2*labels-1).bit_length())+1):
        for a in range(min(labels-1, 2**q-1)+1):
            b = min(labels, 2**q-1-a)
            for x in range(bound+1):
                for y in range(bound+1 if b else 1):
                    ordinary = (a+1)*(2**x-1)+b*(2**y-1)
                    need = max(0, size-ordinary)
                    if need > a+b+1:
                        continue
                    for z in range(min(1, need)+1):
                        for l in range(max(0, need-z-b), min(a, need-z)+1):
                            vec.append((q, x, y, z, l, need-z-l))
    minimal = []
    for v in sorted(set(vec), key=sum):
        if not any(all(a <= b for a, b in zip(u, v)) for u in minimal):
            minimal.append(v)
    return minimal


def optimum(parts, labels):
    labels = min(labels, sum(parts))
    costs = {(0, 0, 0, 0, 0): 0}
    # Store the least first cost at fixed second costs and used zero slots.
    for size in sorted(parts, reverse=True):
        nxt = {}
        for q, x, y, z, a, b in options(size, labels):
            for (s, t, u, l, r), old in costs.items():
                if z+u > 1 or a+l >= labels or b+r > labels:
                    continue
                key = (x+s, y+t, z+u, a+l, b+r)
                if old+q < nxt.get(key, 10**9):
                    nxt[key] = old+q
        costs = nxt
    return min(q+max(s, t) for (s, t, *_), q in costs.items())


def triangular(n):
    return n*(n+1)//2


def formula(d, labels):
    return min(m+max(triangular(d-m), (triangular(d)-min(m, labels)+1)//2)
               for m in range(d//2+1))


def witness():
    # The two instructions are "part 8 or 2 hit" and its complement.
    # Only for a hit is the archive consulted, after a zero second code.
    seen = set()
    for part, size in enumerate((8, 4, 2, 1, 1)):
        for i in range(size):
            first = (part == 0, part == 2)
            hit = any(first)
            code = (i, i+1, i << 3, 8, 0)[part]
            outcome = (hit, code, first[0] if hit and code == 0 else False)
            assert outcome not in seen and code < 16
            seen.add(outcome)
    assert len(seen) == 16
    assert (formula(4, 1), formula(4, 2)) == (7, 6)


def assignment(d, w, labels):
    # Integral version of the upper bound, rounding the target number
    # of removed parts upwards. Directly count its test costs.
    T = d*(d+1)//2
    R = d-isqrt(2*T//w)
    U = (T-min(R, (w-1)*labels))//w
    h = (isqrt(1+8*U)-1)//2
    h -= (h-d) % (w-1)
    count = 4*w
    assert h >= count
    a, b = divmod(U-h*(h+1)//2, count)
    default = {i if i <= h-count else i+a+(i > h-b) for i in range(1, h+1)}
    assert len(default) == h and sum(default) == U and max(default) <= d
    rest = [i for i in range(1, d+1) if i not in default]
    loads = [0]*(w-1)
    for start in range(0, len(rest), w-1):
        block = rest[start:start+w-1]
        assert len(block) == w-1
        loads = [a+b for a, b in zip(sorted(loads, reverse=True), block)]
        assert max(loads)-min(loads) <= 5*w
    second = max(U, max(loads)-min(labels, len(rest)//(w-1)))
    assert abs(len(rest)-R) <= w+3 and U <= second <= U+7*w


if __name__ == "__main__":
    witness()
    for d in range(1, 9):
        parts = [1 << j for j in range(d)] + [1]
        row = [optimum(parts, b) for b in (1, 2, 4, 8)]
        assert row == [formula(d, b) for b in (1, 2, 4, 8)]
        assert row[-1] >= 2*d-(1+isqrt(8*d-7))//2
        print(f"IS2: d={d}, two instructions and 1,2,4,8 labels: {row}", flush=True)
    cases = list(product((1000, 1234, 5000), range(2, 21), (1, 4, 15, 200, 10000)))
    for args in cases:
        assignment(*args)
    print(f"IS1: {len(cases)} explicit large weight assignments")

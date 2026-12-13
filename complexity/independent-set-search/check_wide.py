"""IS8–10. Compare exact wide-feedback costs against a transcript DP."""
from functools import cache
from itertools import product
from math import isqrt


def tri(n):
    return n * (n + 1) // 2


def inverse(n):
    return (isqrt(8 * n + 1) - 1) // 2


def pooled(d, delay, early):
    """IS8 if early == delay. IS10 lower bound for more early nodes."""
    best = tri(d)
    for g in range(min(d - 1, inverse(early)) + 1):
        p = d - 1 - g
        lo, hi = 0, min(d, inverse(p + delay)) + 1
        while hi > lo + 1:
            n = (lo + hi) // 2  # h-1, with the extra singleton untouched
            excess = tri(g) - tri(max(0, n - 1 - p))
            if tri(n) + excess <= early + p:
                lo = n
            else:
                hi = n
        best = min(best, d - lo + delay + p)
    return best


@cache
def options(m, caps, p, whole):
    """First x tests in a part. Capacities are common, left, right.
    Left prefix is default. Positive first answers can use a fresh leaf
    under either prefix. With full recall, each first pattern can reuse
    every second answer, even when the instruction repeats.
    """
    out = []
    for a, b, c, private, zero in product(
            *(range(min(t, m + 1) + 1) for t in (*caps, p)), range(2)):
        default = (1 << (a+b+private)) - 1 + zero
        positive = 1 << (a+max(b,c)+p)
        if default >= 1 << m:
            x = 0
        elif whole:
            if positive < 1 << m:
                continue
            x = 1
        else:
            # Least x with (2**x-1) * positive + default >= 2**m.
            x = (((1 << m) - default + positive - 1) // positive).bit_length()
        item = (a,b,c,private,zero,x)
        if not any(all(i <= j for i,j in zip(old,item)) for old in out):
            out.append(item)
    return out


def transcripts(d, root, split, whole):
    """Unlimited leaves per prefix. Optimize independently of IS8."""
    caps = (root, split, split)
    delay = root + split
    best = tri(d)
    # Any p > d suffices for every whole part, but could reduce
    # first cost by retaining more parts on the default branch.
    for p in range(best - delay):
        if p + delay >= best:
            break
        costs = {(0,0,0,0,0): 0}
        for m in [0, *range(d)]:
            nxt = {}
            for a,b,c,y,z,x in options(m, caps, p, whole):
                for (aa,bb,cc,yy,zz),q in costs.items():
                    if (q+x+p+delay >= best or aa+a > root or bb+b > split or
                            cc+c > split or yy+y > p or zz+z > 1):
                        continue
                    key = (aa+a,bb+b,cc+c,yy+y,zz+z)
                    nxt[key] = min(q+x, nxt.get(key, best))
            costs = nxt
        if costs:
            best = min(best, min(costs.values()) + p + delay)
    return best


if __name__ == '__main__':
    count = 0
    for d in range(1, 9):
        for root, split in product(range(5), range(4)):
            mixed = transcripts(d, root, split, False)
            whole = transcripts(d, root, split, True)
            low = pooled(d, root+split, root+2*split)
            assert low <= mixed == whole, (d, root, split, low, mixed, whole)
            if not split:
                assert low == mixed
            count += 1
    print(count, 'transcript comparisons passed')
    d = 10000
    print('d = delay =', d)
    for prefixes, expected in ((1, 29719), (2, 29655)):
        assert (1 << 14) // prefixes >= 1 + inverse(prefixes*d)
        assert inverse(2*d) <= d - inverse(prefixes*d)
        cost = pooled(d, d, prefixes*d)
        assert cost == expected
        print(prefixes, 'early prefixes, exact cost', cost)

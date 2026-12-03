"""Exact finite checks of what rank calibration identifies about a pivot policy."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import comb

from check_search import boundary, race


@cache
def trees(lo, hi):
    if lo == hi:
        return (None,)
    return tuple((i, left, right) for i in range(lo, hi)
                 for left in trees(lo, i) for right in trees(i+1, hi))


def answer(tree, bits, lo=0):
    while tree is not None:
        i, left, right = tree
        if bits[i]:
            tree = left
        else:
            lo = i+1
            tree = right
    return lo


def tree_from_order(order):
    if not order:
        return None
    r = order[0]
    return (r, tree_from_order([i for i in order if i < r]),
            tree_from_order([i for i in order if i > r]))


def modular_rank(rows, p=1009):
    pivots = {}
    for row in rows:
        a = [x % p for x in row]
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in pivots:
                inv = pow(a[i], -1, p)
                pivots[i] = [x * inv % p for x in a]
                break
            c = a[i]
            a = [(x-c*y) % p for x, y in zip(a, pivots[i])]
    return len(pivots)


def check_rank(n):
    words = [w for w in product((0, 1), repeat=n) if w != tuple(sorted(w))]
    all_trees = trees(0, n)
    base = [answer(all_trees[0], w) for w in words]
    rows = ([answer(tree, w)-v for w, v in zip(words, base)] for tree in all_trees[1:])
    assert modular_rank(rows) == len(words) == 2**n-n-1
    assert sum(sum(a > b for a,b in zip(w,w[1:])) == 1 for w in words) == comb(n+1, 3)


def subtree_counts(tree, lo, hi, probability, counts):
    if tree is None:
        return
    i, left, right = tree
    counts[lo, hi, i] += probability
    subtree_counts(left, lo, i, probability, counts)
    subtree_counts(right, i+1, hi, probability, counts)


def recover(n, distribution):
    counts = defaultdict(Fraction)
    marginals = defaultdict(Fraction)
    for order, prob in distribution:
        subtree_counts(tree_from_order(order), 0, n, prob, counts)
    for lo in range(n):
        for hi in range(lo+1,n+1):
            # Invert the endpoint means to get the CDF of the first pivot in [lo,hi).
            prev = Fraction(0)
            for cut in range(lo+1,hi+1):
                bits = (0,)*lo + (1,)*(cut-lo) + (0,)*(hi-cut) + (1,)*(n-hi)
                mean = sum(p*boundary(bits,0,order) for order,p in distribution)
                cdf = (hi-mean)/(hi-lo)
                marginals[lo,hi,cut-1] = cdf-prev
                prev = cdf
            assert prev == 1
    for (lo,hi,i), p in marginals.copy().items():
        val = p
        if lo:
            val -= marginals[lo-1,hi,i]
        if hi < n:
            val -= marginals[lo,hi+1,i]
        if lo and hi < n:
            val += marginals[lo-1,hi+1,i]
        assert val == counts[lo,hi,i]


def four_position_example():
    probabilities = {p:Fraction(1,24) for p in permutations(range(4))}
    for p, sign in [((0,1,2,3),1), ((0,1,3,2),-1), ((1,2,3,0),-1), ((1,3,2,0),1)]:
        probabilities[p] += Fraction(sign,24)
    for bits in product((0,1),repeat=4):
        mean = sum(p*boundary(bits,0,order) for order,p in probabilities.items())
        target = Fraction(25,12) if bits == (1,0,1,0) else bits.count(0)
        assert mean == target
    recover(4, probabilities.items())


def transcript(order, bits):
    lo, hi = 0, len(bits)
    positions = []
    for i in order:
        if lo <= i < hi:
            positions.append(i)
            if bits[i]:
                hi = i
            else:
                lo = i+1
    return tuple(positions), lo


def check_couplings():
    baseline = dict(race((1,) * 5))
    values = (2,1,3,5,4)
    for sign in (1,-1):
        modified = baseline.copy()
        for order in baseline:
            if order[0] == 2:
                same = (order.index(0)<order.index(1)) == (order.index(3)<order.index(4))
                modified[order] *= 2 if same == (sign == 1) else 0
        for word in product((0,1),repeat=5):
            differences = defaultdict(Fraction)
            for order,p in modified.items():
                differences[transcript(order,word)] += p-baseline[order]
            assert all(v == 0 for v in differences.values())
        # The true ranks at 1 and 4 are one and four.
        cov = sum(p*(boundary(values,1,o)-1)*(boundary(values,4,o)-4) for o,p in modified.items())
        assert cov == Fraction(sign,5)


if __name__ == "__main__":
    for n in range(2,8):
        check_rank(n)
    four_position_example()
    check_couplings()
    recover(5, race((1,3,2,5,7)))
    print("Exact full bias rank through n=7; all rooted-subtree probabilities recovered.")
    print("All five-position transcripts coincide under two couplings with covariances +1/5 and -1/5.")
    print("The four-position prior passes every input except 1010, with mean 25/12.")

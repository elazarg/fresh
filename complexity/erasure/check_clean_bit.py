"""ER63–67. Construct symmetric permutations and check equality policies exactly."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb

from check_wagers import backward, direct


def step(v, weight):
    """Return both input permutations and the readout, using mirrored ties."""
    w = len(v)
    m = w//2

    def bar(i):
        return w-1-i

    assert all(v[i] == -v[bar(i)] for i in range(w))
    first = []
    for i in range(w):
        score = v[i]+weight
        first.append((score, i, 1) if score >= 0 else (-score, bar(i), -1))
    first.sort(reverse=True)
    entries = first+[(-x, bar(i), -s) for x, i, s in reversed(first)]
    assert len({(i, s) for _, i, s in entries}) == 2*w
    # One representative per edge orbit, chosen at the top source.
    graph = defaultdict(list)
    for e, (_, dest, _) in enumerate(entries[:w]):
        graph[0, e//2].append(e)
        graph[1, min(dest, bar(dest))].append(e)
    adj = defaultdict(list)
    for a, b in graph.values():
        adj[a].append(b)
        adj[b].append(a)
    colors = {}
    for start in range(w):
        stack = [(start, 0)] if start not in colors else []
        while stack:
            edge, color = stack.pop()
            if edge in colors:
                assert colors[edge] == color
                continue
            colors[edge] = color
            stack.extend((i, 1-color) for i in adj[edge])
    perm = [[None]*w for _ in range(2)]
    read = [None]*w
    for e, (_, dest, sign) in enumerate(entries):
        bit = colors[min(e, 2*w-1-e)]
        perm[bit][e//2] = dest
        if sign == 1:
            read[dest] = bit
    for row in perm:
        assert sorted(row) == list(range(w))
        assert all(row[bar(i)] == bar(row[i]) for i in range(w))
    assert None not in read
    assert all(read[i] != read[bar(i)] for i in range(m))
    return [(a[0]+b[0])/2 for a, b in zip(entries[::2], entries[1::2])], (perm, read)


def register(m, weights):
    w = 2*m
    v, program = [F(0)]*w, []
    for weight in reversed(weights):
        v, update = step(v, weight)
        program.append(update)
    assert v == backward(weights, w)[1]
    if m <= 2:
        assert v == direct(w, weights)
    score = 0
    for word in product(range(2), repeat=len(weights)):
        states = list(range(m))
        for bit, weight, (perm, read) in zip(word, weights, reversed(program)):
            states = [perm[bit][i] for i in states]
            assert sorted(min(i, w-1-i) for i in states) == list(range(m))
            score += weight*sum(1 if read[i] == bit else -1 for i in states)
    assert F(score, 2**len(weights)) == sum(v[:m])


def beta(n):
    return F(comb(n-1, (n-1)//2), 2**(n-1))


def odd(n):
    m = 1 << (n-1-(n//2).bit_count())
    assert beta(n).denominator == m
    # Count victorious suffixes directly in the binary tree folded by count.
    row = [int(2*u > n) for u in range(n+1)]
    for t in reversed(range(n+1)):
        assert all(2*m*c % (1 << (n-t)) == 0 for c in row)
        row = [x+y for x, y in zip(row, row[1:])]


def even(q, m):
    """Propagate exact joint probabilities of the walk and randomized stake."""
    n = 2*q
    dist = {(0, m): F(1)}
    for t in range(n):
        total, nxt = 0, Counter()
        for (u, k), mass in dist.items():
            a, left = q-u, n-t
            if not 0 <= a <= left:
                assert k == (0 if a > left else 2*m)
                stake = F(0)
            else:
                ties = comb(left, a)
                wins = sum(comb(left, z) for z in range(a+1, left+1))
                p = F(ties, 2**left)
                err = k-F(m*(2*wins+ties), 2**left)
                stake = m*p+err*(F(2*a, left)-1)
            r = int(stake)
            for bet, chance in [(r, 1-(stake-r)), (r+1, stake-r)]:
                if not chance:
                    continue
                assert 0 < chance <= 1 and 0 <= bet <= min(k, 2*m-k)
                total += mass*chance*bet
                nxt[u+1, k+bet] += mass*chance/2
                nxt[u, k-bet] += mass*chance/2
        assert total == m*beta(n)
        dist = nxt
    assert sum(dist.values()) == 1
    assert all(u == q or k == (0 if u < q else 2*m) for u, k in dist)


def error_bound(q):
    """Worst-case rounding envelope at each tie-compatible count, without histories."""
    m = 4 << q
    error = {(q, q): F(0)}
    for left in range(2*q, 0, -1):
        for a in range(max(0, left-q), min(left, q)+1):
            b = left-a
            e = error[a, b]
            p = F(comb(left, a), 2**left)
            assert e <= m*p
            for i, j in ((a-1, b), (a, b-1)):
                if min(i, j) >= 0:
                    child = F(comb(left-1, i), 2**(left-1))
                    error[i, j] = max(error.get((i, j), 0), e*child/p + 1)
    assert error[0, 0] <= m


def three_ticks():
    for word in product(range(2), repeat=3):
        good = Counter()
        for masks in product(range(2), repeat=3):
            x, y, z = [a ^ b for a, b in zip(word, masks)]
            for label in (0, 1):
                c = x if label == 0 else 0
                guesses = (c, 1 ^ label ^ y ^ c, c ^ z)
                for t, g in enumerate(guesses):
                    good[t] += (g ^ masks[t]) == word[t]
        assert list(good.values()) == [12]*3


if __name__ == "__main__":
    three_ticks()
    for m in range(1, 10):
        for weights in product((0, 1, 3), repeat=3):
            register(m, weights)
    print("ER63: uniform labels and weighted scores for 243 reversible programs")
    for n in range(1, 202, 2):
        odd(n)
    print("ER66: exact denominator and all capital levels through 201 ticks")
    for q in range(1, 11):
        for extra in (0, 1):
            even(q, (4 << q)+extra)
    print("ER67: exact randomized stake and boundary checks for 20 even cases")
    for q in (1, 3, 12, 25, 51, 100):
        error_bound(q)
    print("ER67: rounding envelopes at six horizons including 102 and 200")

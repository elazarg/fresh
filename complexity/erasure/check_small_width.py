"""Finite exact checks for ER51. All weights below are integer counts."""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


def dispersion(p):
    return sum(abs(x-y) for x, y in combinations(p, 2))


def check_layers():
    count = 0
    for w in range(2, 7):
        gaps = [i*(w-i) for i in range(1, w)]
        v = [sum(gaps[i:]) for i in range(w)]
        for values in combinations_with_replacement(range(5), w):
            p = values[::-1]
            d = dispersion(p)
            # One conditional law may be sorted by renaming the states.
            for b in permutations(p):
                q2 = [x+y for x, y in zip(p, b)]
                assert 2*d-dispersion(q2) >= sum(abs(x-y) for x, y in zip(p, b))
                count += 1
            potential_drop = 0
            for parity in range(2):
                b = list(p)
                for i in range(parity, w-1, 2):
                    b[i], b[i+1] = p[i+1], p[i]
                q2 = [x+y for x, y in zip(p, b)]
                assert q2 == sorted(q2, reverse=True)
                assert 2*d-dispersion(q2) == sum(abs(x-y) for x, y in zip(p, b))
                potential_drop += sum((x-y)*z for x, y, z in zip(p, b, v))
            assert potential_drop == d
    return count


def run(w, schedule, bits):
    state = 0
    score = []
    for parity, bit in zip(schedule, bits):
        left = state if state % 2 == parity else state-1
        if not 0 <= left < w-1:
            guess = 0
        else:
            if bit:
                state = 2*left+1-state
            guess = int(state == left+1)
        score.append(1 if bit == guess else -1)
    return score, state


def check_schedule(w, k, n):
    gain = [0]*k
    for schedule in product(range(2), repeat=k):
        counts = [0]*w
        scores = [0]*k
        for bits in product(range(2), repeat=k):
            score, state = run(w, schedule, bits)
            counts[state] += 1
            for j, value in enumerate(score):
                scores[j] += value
                gain[j] += value
        assert sum(scores) == (w-1)*2**k-dispersion(counts)
    assert 3*k*sum(gain) >= (w-1)*(3*k-2*w*(w+1))*4**k
    for t in range(1, n+1):
        offsets = [t-start for start in range(2-k, n+1) if 0 <= t-start < k]
        assert sorted(offsets) == list(range(k))
        assert sum(gain[i] for i in offsets) == sum(gain)


def decoder_bound():
    # Enumerate every pair of binary prediction trees with true past bits.
    for n in (1, 2, 3):
        words = list(product((-1, 1), repeat=n))
        rows = []
        for tree in product((-1, 1), repeat=2**n-1):
            scores = []
            for word in words:
                node, score = 0, 0
                for sign in word:
                    score += sign*tree[node]
                    node = 2*node+1+(sign == 1)
                scores.append(score)
            rows.append(scores)
        optimum = max(sum(map(max, a, b)) for a, b in product(rows, repeat=2))
        assert optimum == sum(comb(n, i)*abs(2*i-n) for i in range(n+1))


if __name__ == "__main__":
    print("ER51:", check_layers(), "weighted layers with widths 2–6")
    for width, length in ((2, 5), (3, 7), (4, 6), (6, 6)):
        for horizon in (3, 19):
            check_schedule(width, length, horizon)
    decoder_bound()
    print("ER51: exact matching schedules and offsets, all two-message decoders through n=3")

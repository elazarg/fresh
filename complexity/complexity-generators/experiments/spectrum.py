"""A generator whose cases are not equally likely has a line of sizes, one for each demand.

For probabilities p_1, ..., p_r put  S_a(p) = sum_i p_i^a  and  H_a(p) = log2 S_a(p) / (1 - a)
(H_1 is Shannon's entropy, the limit a -> 1).  The surprise of case i is s_i = -log2 p_i, the
length of its name in the best code.  Checked here:

1. H_a is one average of the surprise for each a:  H_a = (1/t) log2 E[2^(t s)]  with t = 1 - a.
2. S_a multiplies over independent copies and adds over alternatives, for every a.
3. Spreading the probabilities out (averaging over rearrangements) raises S_a for a < 1 and
   lowers it for a > 1: every S_a is a consistent way of saying 'larger'.
4. What each demand reads off, for a coin with p = 0.9 and many copies:
     a name that never fails                 H_0      (bits per copy)
     a name, on average (Huffman code)       H_1
     visiting cases, likeliest first, until  H_1/2    (log2 of the mean number of visits, per copy)
       the actual one is met
     two independent draws agreeing          H_2      (-log2 of the chance, per copy)
     one guess                               H_inf    (-log2 of the chance, per copy)
5. Campbell's family between naming and visiting: the cost  (1/t) log2 E[2^(t * length)]  of a
   code is at least H_(1/(1+t)), with equality for lengths -log2 of p_i^a / S_a.
   t -> 0 is naming on average, t = 1 is visiting, t -> infinity is the name that never fails.
6. The same line read by four ways of storing keys that are asked for with unequal frequencies
   (10,000 keys, frequency proportional to 1/rank):
     a search tree (best prefix code)        mean depth between H_1 and H_1 + 1
     a list scanned from the front, in the   mean position between 2^(H_1/2) / (1 + ln M) and
       best order                              2^(H_1/2)                    (Arikan's bounds)
     one slot holding the likeliest key      hit rate 2^(-H_inf)
     two requests asking for the same key    chance 2^(-H_2)

Run:  .venv/bin/python -B complexity/complexity-generators/experiments/spectrum.py      (about 5 s)
"""
import heapq
import math
from fractions import Fraction

import numpy as np


def S(p, a):
    return float(np.sum(np.asarray(p, dtype=float) ** a))


def H(p, a):
    p = np.asarray([x for x in p if x > 0], dtype=float)
    if a == 1:
        return float(-np.sum(p * np.log2(p)))
    if a == math.inf:
        return float(-math.log2(p.max()))
    return math.log2(S(p, a)) / (1 - a)


def kron(p, q):
    return np.outer(p, q).ravel()


def check_average_of_surprise(rng):
    for _ in range(50):
        p = rng.dirichlet(np.ones(6))
        s = -np.log2(p)
        for a in (0.25, 0.5, 0.75, 2.0, 3.0):
            t = 1 - a
            assert abs(math.log2(np.sum(p * 2.0 ** (t * s))) / t - H(p, a)) < 1e-9
        assert abs(np.sum(p * s) - H(p, 1)) < 1e-9
    print("1  H_a is the average (1/t) log2 E[2^(t * surprise)], t = 1 - a; t -> 0 gives the plain mean")


def check_laws(rng):
    for _ in range(50):
        p, q = rng.dirichlet(np.ones(4)), rng.dirichlet(np.ones(5))
        w = rng.uniform(0.2, 0.8)
        for a in (0.0, 0.3, 0.5, 1.5, 2.0, 4.0):
            assert abs(S(kron(p, q), a) - S(p, a) * S(q, a)) < 1e-9
            # alternatives: an unnormalised union of w p and (1 - w) q
            assert abs(S(np.concatenate([w * p, (1 - w) * q]), a) - (S(w * p, a) + S((1 - w) * q, a))) < 1e-9
    print("2  S_a(p x q) = S_a(p) S_a(q) and S_a(p + q) = S_a(p) + S_a(q) for every a tried")


def check_order(rng):
    for _ in range(200):
        p = rng.dirichlet(np.ones(6))
        mix = rng.dirichlet(np.ones(4))
        q = sum(w * p[rng.permutation(6)] for w in mix)       # q is p averaged over rearrangements
        for a in (0.2, 0.5, 0.8):
            assert S(q, a) >= S(p, a) - 1e-12
        for a in (1.5, 2.0, 5.0):
            assert S(q, a) <= S(p, a) + 1e-12
        assert q.max() <= p.max() + 1e-12
    print("3  spreading out raises S_a for a < 1 and lowers it for a > 1 (200 random cases)")


def huffman_mean_length(probs):
    heap = [(p, i) for i, p in enumerate(probs)]
    heapq.heapify(heap)
    total, tick = 0.0, len(probs)
    while len(heap) > 1:
        a, _ = heapq.heappop(heap)
        b, _ = heapq.heappop(heap)
        total += a + b
        heapq.heappush(heap, (a + b, tick))
        tick += 1
    return total


def mean_guesses_log2(m, p1):
    """log2 of the mean number of visits, likeliest first, for m independent coins with
    P(one) = p1 < 1/2.  Cases with j ones are C(m, j) in number and equally likely."""
    p0 = Fraction(1) - p1
    before, mean = 0, Fraction(0)
    for j in range(m + 1):
        count = math.comb(m, j)
        prob = p0 ** (m - j) * p1 ** j
        mean += count * prob * (before + Fraction(count + 1, 2))
        before += count
    num, den = mean.numerator, mean.denominator
    return math.log2(num) - math.log2(den) if num.bit_length() < 1000 else (
        num.bit_length() - den.bit_length() + math.log2((num >> (num.bit_length() - 60)) / (den >> (den.bit_length() - 60))))


def check_demands():
    p = [0.9, 0.1]
    h0, h1, h_half, h2, hinf = H(p, 0), H(p, 1), H(p, 0.5), H(p, 2), H(p, math.inf)
    print("4  a coin with p = 0.9: H_0 = %.4f, H_1/2 = %.4f, H_1 = %.4f, H_2 = %.4f, H_inf = %.4f" % (h0, h_half, h1, h2, hinf))
    print("      copies   name, never fails   name, on average   visits until found   two draws agree   one guess")
    blocks = np.array([1.0])
    huff = {}
    for m in range(1, 15):
        blocks = kron(blocks, p)
        huff[m] = huffman_mean_length(blocks.tolist()) / m
    guesses = {m: mean_guesses_log2(m, Fraction(1, 10)) / m for m in (1, 2, 4, 14, 100, 1000, 4000)}
    for m in (1, 2, 4, 14, 100, 1000, 4000):
        hf = "%.4f" % huff[m] if m in huff else "   -  "
        print("      %6d   %.4f              %s             %.4f               %.4f            %.4f"
              % (m, h0, hf, guesses[m], h2, hinf))
    print("      limit    %.4f              %.4f             %.4f               %.4f            %.4f" % (h0, h1, h_half, h2, hinf))
    assert all(huff[m] >= h1 - 1e-12 and huff[m] <= h1 + 1 / m + 1e-12 for m in huff)
    assert huff[14] < huff[1] and abs(huff[14] - h1) < 0.02
    assert abs(guesses[4000] - h_half) < 0.003 and guesses[1] < guesses[100] < guesses[4000] < h_half
    # collisions and single guesses multiply exactly, so their per-copy values do not move
    for m in (2, 5):
        q = np.array([1.0])
        for _ in range(m):
            q = kron(q, p)
        assert abs(-math.log2(np.sum(q * q)) / m - h2) < 1e-9 and abs(-math.log2(q.max()) / m - hinf) < 1e-9
    assert hinf < h2 < h1 < h_half < h0


def check_campbell(rng):
    for _ in range(100):
        p = rng.dirichlet(np.ones(5))
        for t in (0.1, 0.5, 1.0, 3.0, 20.0):
            a = 1 / (1 + t)
            best = p ** a / np.sum(p ** a)
            cost = lambda q: math.log2(np.sum(p * q ** (-t))) / t          # lengths -log2 q, sum q = 1
            assert abs(cost(best) - H(p, a)) < 1e-9
            for _ in range(5):
                assert cost(rng.dirichlet(np.ones(5))) >= H(p, a) - 1e-9
    p = np.array([0.9, 0.1])
    values = [H(p, 1 / (1 + t)) for t in (1e-6, 1.0, 1e6)]
    assert abs(values[0] - H(p, 1)) < 1e-5 and abs(values[1] - H(p, 0.5)) < 1e-12 and abs(values[2] - H(p, 0)) < 1e-4
    print("5  Campbell: least (1/t) log2 E[2^(t * length)] over codes is H_(1/(1+t)); "
          "t -> 0: H_1, t = 1: H_1/2, t -> infinity: H_0")


def check_storage():
    M = 10_000
    p = 1 / np.arange(1, M + 1)
    p /= p.sum()
    tree = huffman_mean_length(p.tolist())
    position = float(np.sum(np.arange(1, M + 1) * p))
    guess = 2 ** H(p, 0.5)
    assert H(p, 1) <= tree < H(p, 1) + 1
    assert guess / (1 + math.log(M)) <= position <= guess
    assert abs(p.max() - 2 ** -H(p, math.inf)) < 1e-12 and abs(np.sum(p * p) - 2 ** -H(p, 2)) < 1e-12
    print("6  10,000 keys with frequency 1/rank: H_0 = %.2f, H_1/2 = %.2f, H_1 = %.2f, H_2 = %.2f, H_inf = %.2f"
          % (H(p, 0), H(p, 0.5), H(p, 1), H(p, 2), H(p, math.inf)))
    print("      tree: mean depth %.2f;  list: mean position %.0f, against 2^(H_1/2) = %.0f;  "
          "one slot: hit rate %.3f;  two requests agree: %.4f" % (tree, position, guess, p.max(), np.sum(p * p)))


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    check_average_of_surprise(rng)
    check_laws(rng)
    check_order(rng)
    check_demands()
    check_campbell(rng)
    check_storage()
    print("ALL PASS")

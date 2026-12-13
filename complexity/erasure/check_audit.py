"""Finite checks for nonuniform seeds, path counts and exact audits."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, floor, log

LETTERS = range(3)
SHEETS = [frozenset(v) for k in (1, 2) for v in combinations(LETTERS, k)]


def check_reweight():
    # The charge c+g exponentiates to rational numbers at z=4.
    # This example checks path packing even for inaccurate machines.
    z = 4
    mu = F(2*z+1, z+2)
    n = 4
    for strict in (False, True):
        totals = Counter()
        for seed, word in product(LETTERS, product(LETTERS, repeat=n)):
            state = seed
            weight = F(1)
            for t, x in enumerate(word):
                state = (2*state + x + t) % 3
                sheet = SHEETS[(state+t) % 6]
                if strict and state == 0:
                    sheet = ()
                weight *= F(z**int(x in sheet), z+2)*mu**(1-len(sheet))
            totals[state] += weight
        assert len(totals) == 3
        assert all(v < 1 if strict else v == 1 for v in totals.values())

    # The test concentrating on the half-mass seed defeats the subset gap.
    w = (F(1, 2), F(1, 4), F(1, 4))
    sets = [bits for bits in product(range(2), repeat=3)
            if sum(x*b for x, b in zip(w, bits)) <= F(1, 4)]
    assert max(sum(x*b for x, b in zip(w, bits)) for bits in sets) == F(1, 4)
    assert max(bits[0] for bits in sets) == 0
    print("ER24: exact reverse path sums with and without strict sheets")


def balance(n, h):
    # At tilt z=4 the three-letter tolerance is 3/11. For a pair containing
    # the true letter, probability is (3/11)(8/9)/2 = 4/33 per pair.
    p, c = F(3, 11), 22
    optimal = [F(i, 33) for i in (16, 4, 4, 4, 4, 1)]
    assert sum(optimal) == 1
    depth = (n-1).bit_length()
    frac = [F(0)]*6
    laws = []
    for j in range(1, depth+1):
        law = [v*(1-F(c+j, n)) for v in optimal]
        law[0] += F(c, n)
        law[1] += F(j, n)
        assert min(law)*h > 20
        frac = [(2*f+h*v) % 1 for f, v in zip(frac, law)]
        laws.append((law, frac))
    cumulative = [Counter() for _ in laws]
    for block in range(1, (n+h-1)//h+1):
        prev = [F(0)]*6
        mixture = [F(0)]*6
        mixture[1] = F(1, 2**depth)
        for j, (law, fr) in enumerate(laws, 1):
            err = [v-floor(block*v)+floor((block-1)*v) for v in fr[:5]]
            err.append(-sum(err))
            counts = [h*v+2*u-e for v, u, e in zip(law, prev, err)]
            assert min(counts) >= 0 and sum(counts) == h
            assert all(v.denominator == 1 for v in counts)
            prev = err
            for a, v in enumerate(counts):
                mixture[a] += v/(h*2**j)
                cumulative[j-1][a] += v
                assert abs(cumulative[j-1][a]-block*h*law[a]) <= 15
        assert sum(mixture) == 1
        for q in LETTERS:
            error = sum(v for sheet, v in zip(SHEETS, mixture)
                        if (q in sheet) != (q == 0))
            assert error <= p
    print(f"ER25: exact sheet and time discrepancies at n={n}, {depth} levels")


def check_reverse():
    # Compare direct and backwards probabilities, grouped by terminal,
    # number of pairs and total score type, on an adaptive reversible machine.
    n = 6
    def sheet(t, slot):
        return SHEETS[(t+slot) % 6]
    direct = Counter()
    reverse = Counter()
    for word in product(LETTERS, repeat=n):
        state = hits = pairs = 0
        for t, x in enumerate(word):
            state = (2*state + x + t) % 5
            a = sheet(t, state)
            hits += x in a
            pairs += len(a) == 2
        direct[state, pairs, hits] += F(1, 3**n)
        for y in range(5):
            state = y
            hits = pairs = 0
            prob = F(1)
            for t in reversed(range(n)):
                a = sheet(t, state)
                state = (3*(state-word[t]-t)) % 5
                hits += word[t] in a
                pairs += len(a) == 2
                prob *= F(4**int(word[t] in a), 3+3*len(a))
            if state == 0:
                reverse[y, pairs, hits] += prob
    for (y, k, hits), mass in direct.items():
        ratio = F(3**n * 4**hits, 9**k * 6**(n-k))
        assert reverse[y, k, hits] == mass*ratio
    assert set(reverse) == set(direct)
    assert len({k for y, k, _ in direct if y == 1}) > 1
    print("ER26: exact change of measure by final state, size count and score")


def check_exits():
    # Exact small stress test for the bookkeeping, independent of asymptotic
    # thresholds. A random program can exit due to the count or the slot.
    n = 5
    # The exit probabilities by tick are bounded by 0,0,2/32,3/32,3/32.
    # The extra exact tick has probabilities four times these numbers.
    extra = (2, 2, 3, 3, 3, 4, 4, 4)
    occasions = set()
    for word in product(LETTERS, repeat=n):
        errors = Counter()
        for program, fix in product(range(32), extra):
            slot = ()
            count = reported = adjust = 0
            exit_time = None
            for t, x in enumerate(word):
                if exit_time is None:
                    pair = program < 2 or (program == 2 and t == 3)
                    if (count + pair > 2 or
                            (program == 2 and t == 3 and x == 1)):
                        exit_time = t
                        occasions.add(('exit', t))
                    else:
                        slot += (x,)
                        count += pair
                if exit_time is None:
                    a = {x, (x+1) % 3} if pair else {x}
                else:
                    a = set()
                    assert slot == word[:exit_time]
                if t == fix:
                    adjust = int(len(a) == 2)
                    if exit_time is not None:
                        occasions.add(('fix', t))
                    a = {x}
                reported += len(a) == 2
                assert reported == count-adjust
                for q in LETTERS:
                    errors[t, q] += ((q in a) != (q == x))
            assert reported == count-adjust
        assert max(errors.values()) <= 32*len(extra)//4
    assert {('exit', 2), ('exit', 3), ('fix', 2), ('fix', 4)} <= occasions
    # Summable size and error envelopes used for the two truncations.
    for n in (50, 500, 5000):
        q = [exp(-0.07*r)+(1+r)*exp(-0.05*r) for r in reversed(range(n+1))]
        running = total = 0
        for t, prob in enumerate(q):
            running += prob
            if t:
                total += running
        assert total <= sum((n+1-t)*v for t, v in enumerate(q))+1e-8
        assert sum(exp(-0.1*r) for r in range(n+1)) < 11
    print("ER27: all 243 five-letter words with count exits, slot exits and corrections")


if __name__ == "__main__":
    check_reweight()
    balance(800*27+117, 800)
    check_reverse()
    check_exits()

"""Checks for DT177. All arithmetic concerning prices is exact."""

from itertools import combinations, product
from random import Random


def jumps():
    # Each region can be approached independently. Include attacks on the
    # last level of a region before touching any cheaper region of the tree.
    count = 0
    for p, q in product(range(1, 5), range(1, 5)):
        k = 1 << p
        w = [128 * p * q * k**i for i in range(q + 1)]
        ends = sorted({a + j for a in w for j in (0, 1)} | {64*w[q]})
        for d in combinations(ends, q):
            if d[-1] <= w[q]:
                continue
            i = next(i for i in range(q)
                     if not any(w[i] < x <= w[i + 1] for x in d))
            regions = [(w[i], w[i + 1], w[i + 1])]
            while regions[-1][1] < d[-1]:
                u = regions[-1][1]
                regions.append((u, 2*u, u))
            for end, b in product(d, [1 << e for e in range(p + 1)]):
                delay = 0
                for start, stop, price in regions:
                    if start >= end:
                        break
                    assert price % b == 0
                    cost = price // b
                    assert stop <= 2*b*cost
                    assert cost*b >= w[i+1]
                    delay += cost
                assert delay*b <= 3*end
                count += 1
    return count


def skips():
    # Every possible sequence of first failures under an active position,
    # including inconsistent advisory hits at earlier levels. A success
    # pays the final weight, a run off the end would be an error.
    cases = 0
    for k, q in [(2, 3), (3, 2), (2, 4), (4, 2)]:
        n = k**q
        for target in range(n):
            def walk(j, spent):
                assert j <= target < n
                assert spent <= 2*j
                assert spent + sum(k**h for h in range(q+1)) <= 4*n
                total = 1
                for i in range(q):
                    if target >= j+k**i:
                        total += walk(j+k**i, spent + sum(k**h for h in range(i+1)))
                return total
            cases += walk(0, 0)
    return cases


def prescriptions():
    # Enumerate all row prescriptions on four columns and compare their
    # exact success probabilities with the estimate used in the proof.
    cases = 0
    for p in range(1, 6):
        k = 1 << p
        assert 8 * (k-1)**k >= k**k
        for target in range(4):
            for zeros in range(16):
                if zeros >> target & 1:
                    continue
                # Conditional on the sparse row, each mask has denominator k^4.
                good = sum((k-1)**(4 - mask.bit_count()) for mask in range(16)
                           if (mask or 15) >> target & 1 and not (mask or 15) & zeros)
                assert good * k**(1+zeros.bit_count()) >= k**4 * (k-1)**zeros.bit_count()
                cases += 1
    return cases


def prefix_repair():
    # Small parity blocks have precisely the required completion property.
    # Keep the path prefix, force all provisional zeros in heavy products,
    # freely change lighter ones, and complete the actual queried words.
    rng = Random(177)
    count = 0
    for q in range(1, 5):
        for i in range(q):
            for _ in range(500):
                # Random queries to column tuples, with repeats.
                tuples = [tuple(rng.randrange(4) for _ in range(h+1))
                          for h in range(q) for _ in range(3)]
                probes = []
                for _ in range(60):
                    c = rng.choice(tuples)
                    probes.append((c, rng.randrange(2**len(c))))
                h = rng.randrange(1, 61)
                seen = {}
                for c, pos in probes[:h]:
                    seen.setdefault(c, set()).add(pos)
                forbidden = {c[i] for c, positions in seen.items()
                             if i < len(c) and len(positions) == 2**len(c)}
                assert len(forbidden) * 2**(i+1) <= h
                # Column 4 is always available as the helper reservation.
                hits = {4} | (set(range(4)) - forbidden)
                for c, positions in seen.items():
                    provisional = int(len(c) <= i)
                    actual = int(len(c) <= i or c[i] in hits)
                    bits = [0] * (2**len(c))
                    bits[-1] = provisional
                    old = [bits[j] for j in positions]
                    if actual != provisional:
                        free = next(j for j in range(len(bits)) if j not in positions)
                        bits[free] ^= 1
                    assert sum(bits) % 2 == actual
                    assert old == [bits[j] for j in positions]
                    count += 1
    return count


def accounting():
    rng = Random(17778)
    cases = 0
    for p, q in product(range(1, 5), range(1, 5)):
        k, n, s = 1 << p, 1 << (p*q), p*q
        for b in (1, k):
            limit = n*n*k*s*s // (b*p)
            assert 2*b*limit < n**14
            assert limit + 2*b*limit**2 + 2 < n**30
            for _ in range(8):
                spent = 0
                diff = [0] * (n+1)
                for _ in range(512):
                    i, j = rng.randrange(q), rng.randrange(n)
                    price = 128*s*k**i
                    if rng.randrange(2):
                        # A helper lookup costs price. Charge k times (1).
                        cost, charge = price, 1
                    else:
                        cost = (price*k // b) * rng.randrange(1, 6)
                        zeros = b*cost // price
                        charge = k*p + zeros
                    if spent + cost >= limit:
                        continue
                    spent += cost
                    diff[j] += charge
                    diff[min(j+k**i, n)] -= charge
                loads, value = [], 0
                for delta in diff[:-1]:
                    value += delta
                    loads.append(value)
                assert sum(loads)*128*s <= (p*b+b+1)*spent
                assert min(loads) <= k*n*s
                cases += 1
    return cases


if __name__ == "__main__":
    print("DT177 deadline and jump costs, skip sequences, row prescriptions, "
          "repaired words, charge profiles:",
          jumps(), skips(), prescriptions(), prefix_repair(), accounting())

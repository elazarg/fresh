"""FC78–79, FC81, FC83. Local hash routing, independent addresses and exact small-summary tests."""
from fractions import Fraction
from itertools import product

import numpy as np


def routed(s):
    """Follow every data label through the actual adjacent exchanges."""
    q = s-1
    # Coordinates inside the temporary 4s-site interval after fixed routing.
    state = [None]*(4*s)
    for i in range(q):
        state[2*i] = ("w", i)
        state[2*s+1+2*i] = ("x", i)
    original = state[:]
    layers, meetings = [], set()
    for tick in range(2*s):
        layer = list(range(tick % 2, 4*s-1, 2))
        layers.append(layer)
        seed_swaps = set()
        for a in layer:
            u, v = state[a:a+2]
            if u and v and u[0] == "w" and v[0] == "x":
                i, j = u[1], v[1]
                assert a == s+i+j and tick == s+j-i
                assert (i, j) not in meetings
                meetings.add((i, j))
                # In the translated hash these adjacent swaps bring the seed
                # under the new gate and are undone after it.
                assert not seed_swaps.intersection({a, a+1})
                seed_swaps.update((a, a+1))
            state[a], state[a+1] = v, u
    assert len(meetings) == q*q
    for layer in reversed(layers):
        for a in layer:
            state[a], state[a+1] = state[a+1], state[a]
    assert state == original


def hashed(w, x, seed, q):
    return w ^ sum(((x & (seed >> i)).bit_count() % 2) << i for i in range(q))


def selected(controls, s):
    names = list(range(s))
    for j in range(s.bit_length()-1):
        half = 1 << j
        for a in range(0, s, 2*half):
            c = a+half
            if controls >> (c-1) & 1:
                names[a], names[c] = names[c], names[a]
    return names[0]


def collision(q):
    # For every nonzero X-difference the seed gives all output differences.
    for x in range(1, 1 << q):
        counts = [0]*(1 << q)
        for t in range(1 << (2*q-1)):
            counts[hashed(0, x, t, q)] += 1
        assert counts == [1 << (q-1)]*(1 << q)


def small_summaries():
    """Two blocks, two possible movers each and a seed bit per block.

    Compare all noisily observed four-bit strips at p=1/4. The two
    unchanged seed positions can be conditioned upon. Their noisy copies
    have the same independent law on both sides and thus integrate out.
    """
    empty = 0
    full = 0
    mixed = 0
    data_only = np.zeros(1 << 15, dtype=np.int64)
    # Complementing a one-bit summary has no effect on total variation.
    summaries = ((np.arange(1 << 15)[:, None] >> np.arange(16)) & 1).astype(np.int32)
    for output, seeds in product(range(16), range(4)):
        diffs = []
        for d in range(16):
            i = hashed(d & 1, d >> 1 & 1, seeds & 1, 1)
            j = 2+hashed(d >> 2 & 1, d >> 3 & 1, seeds >> 1, 1)
            mask = ((1 << i) | (1 << j)) if (output >> i ^ output >> j) & 1 else 0
            recovered = output ^ mask
            diffs.append([3**(4-(b ^ recovered).bit_count()) -
                          3**(4-(b ^ output).bit_count()) for b in range(16)])
        diff = np.array(diffs, dtype=np.int32)
        total = diff.sum(axis=0)
        zeros = summaries @ diff
        values = (np.abs(zeros)+np.abs(total-zeros)).sum(axis=1)
        full += int(np.abs(diff).sum())
        empty += int(np.abs(total).sum())
        # A mixed summary may choose its map from data independently at each
        # returned strip. A data-only summary must use one map throughout.
        mixed += int(values.max())
        data_only += values
    denom = 2*64*16*4**4
    results = [Fraction(int(x), denom) for x in (empty, data_only.max(), mixed, full)]
    print("Exact TV with no summary, a data bit, a mixed bit and all data:",
          ", ".join(map(str, results)))
    assert results[0] <= results[1] < results[2] <= results[3]
    assert results == [Fraction(31, 128), Fraction(63, 256), Fraction(1, 4), Fraction(1, 4)]


def partial_visibility():
    # Each input uses one seed bit to choose the address of its second read.
    # Output signs depend on the input and on both inspected bits.
    for q in (2, 3, 4):
        seeds = range(1 << (2*q-1))
        inputs = list(product(range(1 << q), repeat=2))
        signs = [(7*w+3*x+w*x) % 11-5 for w, x in inputs]
        total = 0
        tables = []
        for t in seeds:
            row = []
            buckets = [0]*(1 << q)
            for (w, x), weight in zip(inputs, signs):
                h = hashed(w, x, t, q)
                buckets[h] += weight
                a = (w+x) % (2*q-1)
                first = t >> a & 1
                second = t >> ((a+1+first) % (2*q-1)) & 1
                row.append((first+second+w+x) % 2)
            tables.append(row)
            # 2^q times centered unnormalized sum in each bucket.
            total += sum(((v << q)-sum(signs))**2 for v in buckets)
        columns = [sum(signs[x::1 << q]) for x in range(1 << q)]
        rhs = ((sum(v*v for v in signs) << q)-sum(v*v for v in columns)) << q
        assert total == len(seeds)*rhs
        # Exact Walsh transform in the seed coordinates.
        data = np.array(tables, dtype=np.int64)
        for j in range(2*q-1):
            view = data.reshape(-1, 2, 1 << j, len(inputs))
            a, b = view[:, 0].copy(), view[:, 1].copy()
            view[:, 0], view[:, 1] = a+b, a-b
        assert not any(data[i].any() for i in seeds if i.bit_count() > 2)
    print("Signed hash moment and adaptive seed degree passed at q=2,3,4")


def rare_noise():
    # Exact disagreement-count distributions for one site through a whole band.
    from math import comb, sqrt
    for q in (1, 2, 6, 16, 65):
        for inv in (4, 7, 64, 4096):
            scale = max(1, sqrt(q/inv))
            gain = 0
            for h in range(q+1):
                law = [comb(q-h,i)*(inv-1)**(q-h-i) for i in range(q-h+1)]
                changed = [comb(h,i)*(inv-1)**i for i in range(h+1)]
                dist = np.convolve(np.array(law,dtype=object),np.array(changed,dtype=object))
                assert sum(dist) == inv**q
                expected = sum((v/inv**q)*max(0,min(1,0.5+(i-q/inv)/(8*scale)))
                               for i,v in enumerate(dist))
                if not h:
                    baseline = expected
                assert expected-baseline >= min(1,h/scale)/32-1e-12
                assert expected-baseline+1e-12 >= gain
                gain = expected-baseline
    print("Clipped discrepancy tests passed across five band sizes down to noise 1/4096")


if __name__ == "__main__":
    for s in (2, 4, 8, 16, 32, 64):
        routed(s)
    for s in (2, 4, 8, 16):
        counts = [0]*s
        for w in range(1 << (s-1)):
            counts[selected(w, s)] += 1
        assert counts == [(1 << (s-1))//s]*s
    for q in range(1, 6):
        collision(q)
    print("All address choices through s=16, seed differences through q=5 and local routes through s=64 passed")
    small_summaries()
    partial_visibility()
    rare_noise()

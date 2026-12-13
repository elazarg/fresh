"""ER30–ER33 and ER35. Exact finite checks for rounded paths, composition and schedules."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

from check_tape import group


def layers(M, n):
    rows = [[M]]
    for _ in range(n):
        old = rows[-1]
        new = [a//2+b//2 for a, b in zip([0]+old, old+[0])]
        assert sum(new) <= M
        rows.append(new)
    return rows


def injections(rows):
    for dest, src in zip(rows, rows[1:]):
        for x in (0, 1):
            used = set()
            for r, count in enumerate(src):
                images = [(j, 2*i+(x ^ e)) for e in (0, 1)
                          if 0 <= (j := r-e) < len(dest)
                          for i in range(dest[j]//2)]
                assert len(images) == count
                assert all(i < dest[j] and (j, i) not in used for j, i in images)
                used.update(images)
            assert len(used) == sum(src)


def paths(M, n):
    b = layers(M, n)
    injections(b)
    failures = cases = 0
    for r, count in enumerate(b[n]):
        if not count:
            continue
        cases += 1
        survive = F(count*2**n, M*comb(n, r))
        assert 0 < survive <= 1
        failures += survive < 1
        first = [F(0)]*n
        last = [F(0)]*n
        errors = [F(0)]*n
        for word in product((0, 1), repeat=n):
            if sum(word) != r:
                continue
            ideal = F(1, comb(n, r))
            forward = F(1)
            y = r
            tests = []
            for t, e in enumerate(word, 1):
                old = b[n-t+1][y]
                y -= e
                new = b[n-t][y]
                forward *= F(new//2, old) if old else 0
                tests.append(F(new-new%2, new) if new else F(0))
            pre = post = ideal
            for i in range(n):
                first[i] += pre*(1-tests[i])
                last[-1-i] += post*(1-tests[-1-i])
                pre *= tests[i]
                post *= tests[-1-i]
                errors[i] += forward*word[i]
            assert pre == post == forward*survive
        assert sum(first) == sum(last) == 1-survive
        assert max(last) <= F(2**n, M*comb(n, r))
        assert sum(errors) == r
        assert survive*sum(abs(e-F(r, n)) for e in errors) <= sum(
            2*t*a for t, a in enumerate(first, 1))
    return cases, failures


def handoff():
    M, n = 5000, 10
    b = layers(M, n)
    injections(b)
    p = F(1, 5)
    target = [F(1, 3*size) for size in b[n][1:4] for _ in range(size)]
    assert len(set(target)) == 3 and len(target) % 3 == 0
    width = len(target)
    trit_cost = F(0)
    for _ in range(6):
        target.sort(reverse=True)
        src = []
        mass = miss = false = F(0)
        for i in range(0, width, 3):
            block = tuple(target[i:i+3])
            old, no, yes, _ = group(block, 2 if mass < F(1, 4) else 1, 5, 8)
            mass += sum(block)
            src.extend(old)
            miss += no
            false += yes
        assert sum(src) == mass == 1
        error = max(miss, false)
        beta = max(F(0), 1-F(1, 4)/error)
        assert (1-beta)*error <= F(1, 4)
        trit_cost += beta
        target = src
    assert 0 < trit_cost <= 1
    law = {r: F(1, 3) for r in (1, 2, 3)}
    bit_cost = F(0)
    for steps in range(n, 0, -1):
        new = defaultdict(F)
        error = F(0)
        for r, mass in law.items():
            for e in range(min(r, 1)+1):
                if r-e >= steps:
                    continue
                prob = mass * F(b[steps-1][r-e]//2, b[steps][r])
                if prob:
                    new[r-e] += prob
                    error += e*prob
        assert sum(new.values()) == 1
        beta = max(F(0), (error-p)/p)
        assert (1-beta)*error <= p
        bit_cost += beta
        law = new
    assert law == {0: 1} and 0 < bit_cost <= 1
    print(f"ER30: 6 trits then 10 bits, {width} shared starting slots."
          f" Correction probabilities {float(trit_cost):.6f}, {float(bit_cost):.6f}")


def control(n, trits):
    """Toy reverse walk. A trit allows any move in {-1,0,1} here.

    Record optimal hit probabilities for every incoming score, scaled by
    4**bits. Appending a tick in forward order prepends a reverse choice.
    """
    hits = {0: 1}
    for tick in range(1, n+1):
        for _ in range(trits.get(tick, 0)):
            hits = {s: max(hits.get(s+d, 0) for d in (-1, 0, 1))
                    for s in range(min(hits)-1, max(hits)+2)}
        hits = {s: 3*hits.get(s+1, 0)+hits.get(s-3, 0)
                for s in range(min(hits)-1, max(hits)+4)}
    return F(max(hits.values()), 4**n)


def squares():
    for r in (4, 8, 16, 32):
        n = r*r
        atoms = [comb(n, e)*3**(n-e) for e in range(n+1)]
        bare = control(n, {})
        early = control(n, {1: r})
        spread = control(n, {i*i: 1 for i in range(1, r+1)})
        assert bare == F(max(atoms), 4**n)
        # Spending all moves last in reverse covers an interval of length 2r.
        m = r//2+1
        assert early == F(max(sum(atoms[i:i+m]) for i in range(n+1)), 4**n)
        assert bare < spread < early
        print(f"ER32: toy reverse hit probability at {n} bits,"
              f" bare {float(bare):.5f}, squares {float(spread):.5f},"
              f" all controls last {float(early):.5f}")


def allocations():
    # Exhaust the threshold patterns from a small grid of cumulative counts.
    cases = 0
    J = 6
    for K in combinations_with_replacement([0]+[2**i for i in range(11)], J+1):
        for q in range(1, 5):
            chosen = []
            good = {j for j, k in enumerate(K) if k >= 2**(j+q)}
            for j in sorted(good):
                if not chosen or j >= chosen[-1]+q:
                    chosen.append(j)
            assert len(chosen) <= 1+J//q
            chosen.append(J+1)
            used = 0
            charged = list(range(chosen[0]))
            for j, l in zip(chosen, chosen[1:]):
                used += 2**(j+q-1)
                assert used <= K[j]
                charged.extend(range(j+q, l))
            assert len(set(charged)) == len(charged) and good.isdisjoint(charged)
            cases += 1
    print(f"ER33: {cases} schedules and spacing choices, no trit reused")


def milestones():
    J = 12
    for mask in range(1 << (J-1)):
        bits = trits = 1
        for j in range(1, J+1):
            if j < J and not mask & (1 << (j-1)):
                continue
            batch = 2**j-trits
            length = 4**j-bits
            assert batch > 0 and 4*batch**2 >= length > 0
            bits += length
            trits += batch
            assert trits**2 == bits
        assert (bits, trits) == (4**J, 2**J)
    print(f"ER35: all {1 << (J-1)} milestone sets at horizon 4**{J}")


if __name__ == "__main__":
    counts = [paths(M, n) for n in range(1, 10)
              for M in (7, 23, 42, 93, 174, 263, 523, 1024)]
    total, rounded = map(sum, zip(*counts))
    assert 0 < rounded < total
    print(f"ER31: {total} nonempty starting groups, {rounded} with path loss")
    handoff()
    squares()
    allocations()
    milestones()

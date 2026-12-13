"""Exact small input-source experiments for ER18–20 and ER22."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import ceil, comb, floor, isqrt

M = 3
LETTERS = tuple(range(M))
PERMS = tuple(permutations(LETTERS))


def make_block(width, length, z, base):
    """Use rational tilt z and a fixed grid for a finite routing test."""
    def down(mass):
        # A binary grid gives the same relative rounding guarantee and
        # uses much smaller denominators than powers of (1+1/base).
        unit = 1 << max(0, mass.denominator.bit_length() - mass.numerator.bit_length()+1)
        return F(floor(mass*unit*base), unit*base)

    probs = [F(1, width)] * width
    inactive = set()
    history = []
    for _ in range(length):
        groups = defaultdict(list)
        for i, prob in enumerate(probs):
            if i not in inactive:
                groups[prob].append(i)
        cursor = F(0)
        loads = {k: [F(0)]*len(PERMS) for k in [1, 2]}
        steps = [list(range(width)) for _ in LETTERS]
        sheets = [set() for _ in range(width)]
        old = probs.copy()
        all_values = Counter(probs)
        residuals = set()
        for s in sorted(all_values, reverse=True):
            ids = groups[s]
            used = len(ids)//M*M
            inactive.update(ids[used:])
            for i in range(0, used, M):
                block = ids[i:i+M]
                k = 2 if cursor < F(1, 4) else 1
                cursor += M*s
                # Balance the probability carried by each renaming.
                choice = min(range(len(PERMS)), key=loads[k].__getitem__)
                loads[k][choice] += M*s
                rename = PERMS[choice]
                entry = [down(s*M*(z if j < k else 1)/(M-k+k*z))
                         for j in range(M-1)]
                entry.append(M*s-sum(entry))
                assert 0 < entry[-1] < s
                residuals.add(entry[-1])
                for j, slot in enumerate(block):
                    old[slot] = entry[j]
                    for x in LETTERS:
                        dest = block[(j+rename[x]) % M]
                        steps[x][slot] = dest
                        if j < k:
                            sheets[dest].add(x)
            cursor += s*(all_values[s]-used)
        assert cursor == 1 and sum(old) == 1
        assert len(residuals) <= len(groups)+1
        for step in steps:
            assert sorted(step) == list(range(width))
        assert all(max(load)-min(load) <= M*max(probs) for load in loads.values())
        history.append((steps, sheets, probs))
        probs = old
    return probs, history[::-1], len(inactive)


def forward(incoming, history, exact):
    """Enumerate each fixed actual letter and test all three questions."""
    law = incoming[:]
    peak = F(0)
    for steps, sheets, goal in history:
        averaged = [F(0)]*len(law)
        for x, perm in enumerate(steps):
            errors = [F(0)]*M
            for src, dst in enumerate(perm):
                averaged[dst] += law[src]/M
                for q in LETTERS:
                    if (q in sheets[dst]) != (x == q):
                        errors[q] += law[src]
            peak = max(peak, *errors)
        if exact:
            assert averaged == goal
        else:
            assert all(a <= 2*b for a, b in zip(averaged, goal))
        law = averaged
    return peak, law


def sample(source, target):
    """Map one finite law to another by left endpoints, keeping the old label."""
    result = [F(0)]*len(target)
    current = 0
    left = F(0)
    end = target[0]
    for mass in source:
        while left >= end:
            current += 1
            end += target[current]
        result[current] += mass
        left += mass
    assert sum(result) == 1
    assert all(abs(a-b) <= max(source) for a, b in zip(result, target))
    return result


def sampling_test():
    # A nonuniform source and a target with small atoms to be discarded.
    source = [F(i+1, 15000) for _ in range(5000) for i in range(2)]
    target = [F(1, 2), F(1, 3), F(1, 6)-F(1, 200), F(1, 250), F(1, 1000)]
    retained = [p if p*p >= max(source) else F(0) for p in target]
    normalized = [p/sum(retained) for p in retained]
    result = sample(source, normalized)
    assert all(a <= 2*b for a, b in zip(result, target))
    tv = sum(abs(a-b) for a, b in zip(result, target))/2
    assert tv <= 1-sum(retained) + len(target)*max(source)
    print("ER19: approximate initialization including two discarded atoms")


def run_block(width, length, z, base, prefix, passes):
    start, history, frozen = make_block(width, length, z, base)
    peak, final = forward(start, history, True)
    assert all(p == F(1, width) for p in final)
    # This example has no tiny discarded atoms. The first prefix is stored
    # exactly and gives a uniform index. Its slots remain in the joint state.
    count = M**prefix
    # Equivalently count the lattice points in each target interval.
    cumulative = F(0)
    previous = 0
    random_law = []
    for mass in start:
        cumulative += mass*count
        boundary = ceil(cumulative)
        random_law.append(F(boundary-previous, count))
        previous = boundary
    tv = sum(abs(a-b) for a, b in zip(random_law, start))/2
    assert all(a <= 2*b for a, b in zip(random_law, start))
    actual, final = forward(random_law, history, False)
    assert abs(peak-actual) <= tv
    assert max(final) <= F(2, width)
    assert (peak <= F(1, 4)) == passes
    assert (actual <= F(1, 4)) == passes
    assert frozen > 0 and tv > 0
    if passes:
        assert peak+tv <= F(1, 4)
    verdict = "within bound" if passes else "misses target"
    print(f"ER18–19: {verdict}, {width} slots, {length} ticks, {frozen} set aside,"
          f" exact law {float(peak):.7f}, deterministic {float(actual):.7f},"
          f" total variation {float(tv):.7f}")


def count_test():
    # Explicit complete injections of the nine possible old states.
    sheets = [set(), set()]
    for k, copies in ((1, 3), (2, 2)):
        for subset in combinations(LETTERS, k):
            sheets.extend([set(subset)] * copies)
    assert len(sheets) == 17
    for x in LETTERS:
        step = [i for i, sheet in enumerate(sheets) if not sheet or x in sheet]
        assert len(step) == len(set(step)) == 9
        for q in LETTERS:
            assert sum((q in sheets[i]) != (x == q) for i in step) == 2
    for m in range(2, 10):
        for j in range(1, m):
            for d in range(m+1):
                for h in range(d+1):
                    score = F(2*h, j+1) - F(h*(d-1), j*(j+1)) + F(d-h, m)
                    assert score <= 1
        for n in range(1, 25):
            for f in range((n+1)//2):
                b = 1+F((m-1)*f, n-f)
                j = floor(b)
                width = f
                correct = false = 0
                for k, share in ((j, j+1-b), (j+1, b-j)):
                    copies = (n-f)*share/comb(m-1, k-1)
                    width += comb(m, k)*copies
                    correct += comb(m-1, k-1)*copies
                    if k >= 2:
                        false += comb(m-2, k-2)*copies
                assert correct == n-f and false == f
                prices = [f + F(2*m*(n-f), i+1)-F(m*(m-1)*f, i*(i+1))
                          for i in range(1, m)]
                assert width == max(prices)
                if (m, n, f) == (3, 9, 2):
                    assert width == 17
    print("ER20: 17-state machine and fractional prices for 2 to 9 letters")


def check_precision():
    # Compare a/N+1/(5N²) to sqrt(5)-2 by squaring after adding two.
    for n in range(1, 10001):
        a = isqrt(5*n*n)-2*n
        assert n*n-4*a*n-a*a > 0
        assert (5*n*(2*n+a)+1)**2 <= 125*n**4
        assert (F(1, 4) - F(n//4, n) == 0) == (n % 4 == 0)
    for length in range(101):
        n = 3**length
        assert F(1, 4) - F(n//4, n) == F(3 if length % 2 else 1, 4*n)
    print("ER22: exact precision bounds for 10000 seed sizes and 101 prefix lengths")


if __name__ == "__main__":
    run_block(729, 6, F(9), 32, 17, False)
    run_block(4374, 6, F(9), 32, 17, True)
    run_block(648, 4, F(9), 32, 12, True)
    sampling_test()
    count_test()
    check_precision()

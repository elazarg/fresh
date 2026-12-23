"""Regenerate the five-letter codes and check the tree, distance and box bounds."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product, combinations
from math import comb, cos, log2, pi, prod, sqrt
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
COST = (0, 3, 6, 11, 15, 22, 28, 40, 45)
V = list(product(range(7), repeat=5))


def near(x, y):
    return all((a-b) % 7 in (0, 1, 6) for a, b in zip(x, y))


@cache
def closed(x):
    return tuple(product(*[((a-1) % 7, a, (a+1) % 7) for a in x]))


def grid_completion():
    """Polak and Schrijver, arXiv:1808.07438, Section 3."""
    grid = {tuple(2*((t*7**j + c) % 382)//109
                  for j, c in enumerate((40, 123, 40, 123, 40)))
            for t in range(382)}
    core = {x for x in grid if len(grid.intersection(closed(x))) == 1}
    remaining = set(V).difference(*(closed(x) for x in core))
    assert (len(grid), len(core), len(remaining)) == (382, 327, 71)
    graph = {x: remaining.intersection(closed(x)) - {x} for x in remaining}
    assert sum(map(len, graph.values())) == 170

    @cache
    def maximum(pool):
        if not pool:
            return pool
        # A vertex of degree at most one belongs to some maximum solution.
        x = min(pool, key=lambda v: (len(graph[v] & pool), v))
        rest = pool - {x}
        with_x = maximum(rest - graph[x]) | {x}
        if len(graph[x] & pool) <= 1:
            return with_x
        return max(with_x, maximum(rest), key=len)

    seed = core | maximum(frozenset(remaining))
    assert len(seed) == 367
    return frozenset(seed)


def component(seed):
    """Enumerate every possible single-word replacement, including reverses."""
    pending = [seed]
    seen = {seed}
    for code in pending:
        count = Counter(y for x in code for y in closed(x))
        assert len(count) == 7**5 and all(count[x] == 1 for x in code)
        for y, hits in count.items():
            if hits != 1 or y in code:
                continue
            (x,) = code.intersection(closed(y))
            other = (code - {x}) | {y}
            if other not in seen:
                seen.add(other)
                pending.append(other)
    assert len(seen) == 243
    freq = Counter(x for code in seen for x in code)
    assert Counter(freq.values()) == {243: 357, 162: 10, 81: 10}
    assert max(Counter(y for x in freq for y in closed(x)).values()) == 11
    core = sorted(x for x in freq if freq[x] == 243)
    isolated = set(V).difference(*(closed(x) for x in core))
    assert isolated == set(freq) - set(core)
    inner = sorted(x for x in freq if freq[x] == 81)
    pairs = [(x, y) for x, y in combinations(inner, 2) if near(x, y)]
    q = [x for pair in pairs for x in pair]
    assert len(q) == len(set(q)) == 10
    s = []
    for x in q:
        (end,) = [y for y in isolated if freq[y] == 162 and near(x, y)]
        s.append(end)
    assert len(set(s)) == 10
    # Cross-check the whole induced graph, then its five independent choices.
    for i, j in combinations(range(10), 2):
        assert not near(s[i], s[j])
        assert not near(s[i], q[j]) and not near(s[j], q[i])
        assert near(q[i], q[j]) == (i//2 == j//2)
    paths = [[(s[i], s[i+1]), (s[i], q[i+1]), (q[i], s[i+1])]
             for i in range(0, 10, 2)]
    assert seen == {frozenset(core).union(*p) for p in product(*paths)}
    print("The component has 243 codes, with five disjoint four-vertex paths.")
    return core, s, q


def census(core, s, q, *, exchanges=False):
    index = {x: i for i, x in enumerate(V)}
    words = ' '.join(str(index[x]) for x in core+s+q)
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'census'
        run(['g++', '-std=c++20', '-O3', '-march=native', str(HERE/'census.cpp'),
             '-o', str(exe)], check=True)
        data = run([exe], text=True, input=words, capture_output=True, check=True).stdout
        if exchanges:
            run(['g++', '-std=c++20', '-O3', '-march=native', str(HERE/'exchange.cpp'),
                 '-o', str(exe)], check=True)
            run([exe], text=True, input=words, check=True)
    for k, row in enumerate(data.splitlines()[:8], 1):
        j, shift, signs, use, orient, chosen, *perm = map(int, row.split())
        assert k == j == use.bit_count() and sorted(perm) == list(range(5))
        def move(x):
            y = list(V[shift])
            for i, t in enumerate(perm):
                y[4-t] = (y[4-t] + (-1 if signs >> i & 1 else 1)*x[4-i]) % 7
            return tuple(y)
        side = list(map(move, core + [v for i, v in enumerate(s+q) if chosen >> i & 1]))
        assert len(side) == len(set(side)) == 367
        assert all(not near(x, y) for x, y in combinations(side, 2))
        def contacts(bits):
            transversal = [q[i] if bits >> i & 1 else s[i] for i in range(10) if use >> i & 1]
            assert all(not near(x, y) for x, y in combinations(transversal, 2))
            return {y for y in side if any(near(x, y) for x in transversal)}
        left, right = contacts(orient), contacts(use ^ orient)
        assert left.isdisjoint(right) and len(left | right) == COST[k]
    print('\n'.join(data.splitlines()[8:]))
    assert tuple(map(int, data.splitlines()[-1].split())) == COST+(500, 500)


def star(x, y):
    a, b, c, d = x
    A, B, C, D = y
    return ((a-b)*(A-B)+c*B+b*C, d*B+b*D, c*C, d*D+(c-d)*(C-D))


def tree_bound():
    seed = (367, 8, 367, 322)
    two = star(seed, seed)
    node = star(two, star(seed, two))
    for _ in range(3):
        node = star(node, node)
    M = node[0]
    assert 3258805369885**200 < M*10**2400 < 3258805369886**200
    # If the larger child has >=160 leaves the bonus term is nonpositive.
    assert 4*M**4 >= 5*367**160
    C = [367**i for i in range(320)]
    for b, e in enumerate(COST[1:], 1):
        assert 2*b <= e
        B = [b*(c - (367-2*e)**i)//(2*e) for i, c in enumerate(C)]
        U = [1, 367]
        for n in range(2, 320):
            def split(i):
                j = n-i
                gain = B[i]*B[j] - (U[i]-C[i])*B[j] - (U[j]-C[j])*B[i]
                return U[i]*U[j] + max(0, gain)
            U.append(max(split(i) for i in range(1, n//2+1)))
        assert all(U[i]**40 <= M**i for i in range(1, 320))
        assert b != 8 or U[40] == M
    print("The fixed-profile optimum is M^(1/200) for M =", M)


def filter_checks():
    # Generalized integer binomial for a negative upper argument.
    def choose(x, d):
        return comb(x, d) if x >= 0 else (-1)**d * comb(d-x-1, d)
    for n in range(1, 25):
        for d in range(n):
            def gram(j):
                return sum((-1)**(d-i)*comb(d, i)*comb(j+i, d)*choose(j+i-n, d)
                           for i in range(d+1))
            values = [gram(j) for j in range(n+1)]
            assert values[n] == comb(n+d, d)
            assert sum(x*x for x in values[:n]) == comb(2*d, d)*comb(n+d, 2*d+1)
            for j, v in enumerate(values):
                assert v == sum((-1)**(d-k)*comb(d+k, k)*comb(n-1-k, d-k)*comb(j, k)
                                for k in range(d+1))
    print("Discrete polynomial identities checked through n = 24.")


def check_masks(seed):
    """Numerical regression for the operator bounds on translated codes."""
    a = 1/(2*cos(pi/7))
    b, c = a/2, (1+a)/2
    t = 7/(1+2*a)
    for shift in [(0,)*5, (1, 2, 3, 4, 5), (3,)*5]:
        side = [tuple((u+v) % 7 for u, v in zip(y, shift)) for y in seed]
        weights = [0.0]*32
        for x, y in product(seed, side):
            distances = [abs((u-v+3) % 7-3) for u, v in zip(x, y)]
            mask = sum(1 << i for i, r in enumerate(distances) if r >= 2)
            weights[mask] += prod((1, a, b, c)[r] for r in distances)/len(seed)
        assert min(weights) >= 0 and max(weights) <= 1+1e-11
        for d in range(5):
            error = sqrt(5/(2*d+1)*prod((5-i)/(5+i) for i in range(1, d+1)))
            for s in range(32):
                peak = max(w for m, w in enumerate(weights) if (m ^ s).bit_count() <= d)
                assert len(seed)/t**5 <= error + (12/(b*t))**d * peak + 1e-11
    print("Mask inequalities checked on three pairs of length-five codes.")


def check_ball(seed):
    """Test the polynomial and binomial truncation in (5)."""
    a = 1/(2*cos(pi/7))
    t = 7/(1+2*a)
    counts = Counter()
    for x, y in product(seed, repeat=2):
        distances = [abs((u-v+3) % 7-3) for u, v in zip(x, y)]
        counts[sum(r >= 2 for r in distances), distances.count(1)] += 1
    n = 5
    g = [0.0]*(n+1)
    for (far, adjacent), m in counts.items():
        for i in range(adjacent+1):
            g[far+i] += (m/len(seed) * comb(adjacent, i) *
                         (1-a)**i * a**(adjacent-i))
    assert abs(sum(g)-len(seed)) < 1e-9
    assert all(0 <= v <= comb(n, k)*(t-1)**k + 1e-10 for k, v in enumerate(g))
    for p in (0.25, 0.41, 0.59):
        z = p/((t-1)*(1-p))
        assert sum(v*z**k for k, v in enumerate(g)) >= len(seed)/(t*(1-p))**n
        for lo in range(1, n):
            for hi in range(lo+1, n):
                if not lo < n*p < hi:
                    continue
                tail = sum(comb(n, k)*p**k*(1-p)**(n-k)
                           for k in range(n+1) if not lo <= k <= hi)
                actual = sum(m for (f, _), m in counts.items() if f <= hi)/len(seed)
                assert actual >= z**(-lo)*(1-p)**(-n)*(len(seed)/t**n-tail)
    # Fixed window strictly below the limiting endpoint, to leave slack.
    p, u = 0.00499, 0.00498
    exponent = -u*log2(p/((t-1)*(1-p))) - log2(1-p)
    assert exponent > 0.051
    print("Ball inequality checked. Fixed-window exponent", exponent)


def check_spectrum(seed):
    """Check the two one-letter estimates and their product on a real code."""
    c, d = cos(pi/7), cos(2*pi/7)
    B = 7/(1+c)
    h = 1+B*d
    kernel = [h, 1-B/2, 1, 1, 1, 1, 1-B/2]
    cover = [h, h/2, 1, 1, 1, 1, h/2]
    assert all(abs(k) <= m for k, m in zip(kernel, cover))
    top = B*(c+d)
    q = (h+2)/top
    assert 0.94341078165 < q < 0.94341078166
    for j in range(7):
        value = sum(k*cos(2*pi*i*j/7) for i, k in enumerate(kernel))
        assert -1e-13 <= value <= top+1e-13
        assert (abs(value-top) < 1e-13) == (j in (0, 3, 4))

    # The unshifted spectral projection onto {0,3,-3} is circulant.
    P = [(1+2*cos(6*pi*i/7))/7 for i in range(7)]
    energy = quadratic = 0
    for x in seed:
        row = 0
        for y in seed:
            offsets = [(a-b) % 7 for a, b in zip(x, y)]
            k = prod(kernel[i] for i in offsets)
            row += abs(k)
            quadratic += k
            energy += prod(P[i] for i in offsets)
        assert row <= (h+2)**5 + 1e-8
    assert 0 <= energy/len(seed) <= quadratic/(len(seed)*top**5) + 1e-12 <= q**5
    print("Fourier box bound checked. Base", q)


def box_threshold():
    # c=cos(pi/7) is the root in (4/5,1), where the cubic is increasing.
    c = Fraction(900969, 10**6)
    assert 8*c**3-4*c**2-4*c+1 > 0
    t = Fraction(331767, 10**5)
    assert 7*c/(1+c) < t
    R, u = t/Fraction(32588, 10**4), 2*t/7
    assert R**2*u < 1 and R**749*u**251 < 1
    print("Box relaxation cutoff 749/1000 verified by rational comparisons.")


def union_threshold():
    """Certify the joint-domain tests. All arguments are rational."""
    p = Fraction(331767, 7*10**5)  # from box_threshold
    R, u = 7*p/Fraction(32588, 10**4), 2*p
    assert Fraction(42, 100)*(Fraction(1, 2)+p)+Fraction(58, 100)*R < 1
    assert Fraction(100001, 100000)**1000 * R**749 * u**251 < 1

    def upper_power(x, n, m):
        # Smallest multiple of 10^-9 at least x^(n/m) for 0 < x <= 1.
        lo, hi = 0, 10**9
        target = x**n * hi**m
        while hi-lo > 1:
            mid = (lo+hi)//2
            if mid**m >= target:
                hi = mid
            else:
                lo = mid
        assert lo**m < target <= hi**m
        return Fraction(hi, 10**9)

    # For r = A/B and d = A/(A-B), raise the norm test to power A.
    B0 = Fraction(308, 100)
    intervals = [(790, 940, 12, 1), (940, 984, 9, 1),
                 (984, 995, 33, 4), (995, 1000, 65, 8)]
    for left, right, A, B in intervals:
        for endpoint in (left, right):
            z = Fraction(endpoint, 1000)
            X = upper_power(1-z+p*z, A, A-B)
            Y = upper_power(p*z, A, A-B)
            assert B0**B*(X+Y)**(A-B) < 1
            assert B0**B*(X+6*Y)**(A-B) < 3**A
    print("Joint box count and sparse-domain bounds certified at all endpoints.")


def check_boxes():
    """Compare (3) with its Fourier formula and construct actual local mixtures."""
    c = cos(pi/7)
    p = c/(1+c)
    t, u = 7*p, 2*p
    # Only three letters per word. Composite Simpson integration is exact
    # for the quadratics in (3) and the piecewise polynomial cover weights.
    grid = [(i/4, w/12) for i, w in enumerate((1, 4, 2, 4, 1))]
    words = list(product(range(7), repeat=3))
    zero = (0, 0, 0)
    h = {x: (c+cos(6*pi*x/7))/(1+c) for x in (2, 3, 4, 5)}
    def integral(x, trigger, factor):
        return sum(w*trigger(x[i])*prod(factor(x[j], z) for j in range(3) if i != j)
                   for i in range(3) for z, w in grid)
    F = {x: int(x == zero) + integral(x, lambda a: h.get(a, 0),
                                     lambda a, z: (1-z)*(a == 0)+z*p)
         for x in words}
    assert F[zero] == 1 and all(not v or x == zero or not near(x, zero)
                                for x, v in F.items())
    for freq in words:
        left = sum(v*cos(2*pi*sum(a*b for a, b in zip(x, freq))/7) for x, v in F.items())
        right = t**3*(freq == zero) + integral(
            freq, lambda a: 7/(2*(1+c))*(a in (3, 4)),
            lambda a, z: 1-z+z*t*(a == 0))
        assert right >= 0 and abs(left-right) < 1e-11

    def cover(omitted, z):
        if omitted is not None:
            if omitted != 0:
                yield (0,), 1-z
            for i in (1, 2):
                yield tuple((omitted+j) % 7 for j in range(i, 7, 2)), z*p
            return
        a = 2*min(z, 1-z)
        yield (0,), max(0, 1-2*z)+a*(1-p)/2
        for code in ((0, 2, 4), (0, 3, 5), (1, 6)):
            yield code, a*p/2
        # In these small examples tensor translates of a triple suffice.
        if z > 0.5:
            for j in range(7):
                yield tuple((j+i) % 7 for i in (0, 2, 4)), (2*z-1)*p/3

    # C_lambda = 2 works through j = 3 with triples. Check the full
    # distribution including empty codes and the possible addition of zero.
    a = 1-u
    D = (t-1)/u*(1/a+3/(a*(2-1/u)))
    R = t/3.2588
    for missing in [(None, None, None), (None, None, 1), (None, 0, 6), (4, 5, 6)]:
        free = missing.count(None)
        eta = 1/(2*D*max(1, R**free*u**(3-free)))
        rows = [x for x in words if all(v != m for v, m in zip(x, missing))]
        weights = Counter()
        total = 0
        for i, (z, w) in product(range(3), grid):
            lists = [list(cover(m, z)) for m in missing]
            lists[i] = [((x,), v) for x, v in h.items() if x != missing[i]]
            for term in product(*lists):
                mass = eta*w*prod(v for _, v in term)
                assert mass >= 0
                if not mass:
                    continue
                for code, _ in term:
                    assert all(not near((x,), (y,)) for x, y in combinations(code, 2))
                total += mass
                for x in product(*(code for code, _ in term)):
                    assert not near(x, zero)
                    weights[x] += mass
        assert total <= 1
        if zero in rows:
            weights[zero] = 1
        assert set(weights) <= set(rows)
        for x in rows:
            assert abs(weights[x] - ((1-eta)*(x == zero)+eta*F[x])) < 1e-12
    print("Fourier identity checked at 343 frequencies and mixtures on four boxes.")


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--exchanges', action='store_true',
                        help='also check the longer seven-deletion expansion test')
    opts = parser.parse_args()
    filter_checks()
    tree_bound()
    seed = grid_completion()
    check_masks(seed)
    check_ball(seed)
    check_spectrum(seed)
    box_threshold()
    union_threshold()
    check_boxes()
    census(*component(seed), exchanges=opts.exchanges)

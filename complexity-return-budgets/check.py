"""Independent finite checks for What the Remaining Input Can Repair (standard library)."""
from collections import deque
from itertools import product


def counts_of(total, size):
    if size == 1:
        yield (total,)
        return
    for count in range(total + 1):
        for tail in counts_of(total - count, size - 1):
            yield (count,) + tail


def tour_exists(vertices, edges, counts, initial):
    """Run a directed Euler traversal and validate the returned walk by its edge counts."""
    adj = [[] for _ in range(vertices)]
    for u, v in initial:
        adj[u].append(v)
    for (u, v), count in zip(edges, counts):
        adj[u].extend([v] * count)
    start = next((u for u in range(vertices) if adj[u]), None)
    if start is None:
        return False
    pending, reverse = [start], []
    while pending:
        v = pending[-1]
        if adj[v]:
            pending.append(adj[v].pop())
        else:
            reverse.append(pending.pop())
    if reverse[0] != reverse[-1] or len(reverse) != 1 + len(initial) + sum(counts):
        return False
    available = dict(zip(edges, counts))
    for edge in initial:
        available[edge] = available.get(edge, 0) + 1
    for a, b in zip(reverse, reverse[1:]):
        edge = (b, a)
        if available.get(edge, 0) == 0:
            return False
        available[edge] -= 1
    return True


def raw_widths(vertices, edges, initial, length):
    """Minimize the layered word machine backwards, starting from full arc counts."""
    size = len(edges)
    layer = {c: int(tour_exists(vertices, edges, c, initial)) for c in counts_of(length, size)}
    widths = [len(set(layer.values()))]
    for depth in reversed(range(length)):
        classes, previous = {}, {}
        for c in counts_of(depth, size):
            successors = tuple(layer[c[:i] + (c[i] + 1,) + c[i+1:]] for i in range(size))
            previous[c] = classes.setdefault(successors, len(classes))
        layer = previous
        widths.append(len(classes))
    return widths[::-1]


def charges(vertices, edges, limit):
    zero = (0,) * vertices
    generators = []
    for u, v in edges:
        e = list(zero)
        e[u] += 1
        e[v] -= 1
        generators.append(e)
    layers = [{zero}]
    for _ in range(limit):
        layers.append({tuple(x + y for x, y in zip(b, e)) for b in layers[-1] for e in generators})
    return layers


def balanced_width(before, after):
    repairable = {tuple(-x for x in b) for b in after}
    return len(before & repairable) + bool(before - repairable)


def reaching(start, edges):
    reached = {start}
    while True:
        extra = {v for u, v in edges if u in reached}
        if extra <= reached:
            return reached
        reached |= extra


def test_hosts():
    vertices = 3
    loops = [(v,v) for v in range(vertices)]
    possible = [(u,v) for u in range(vertices) for v in range(vertices) if u != v]
    hosts = cuts = geometry = 0
    for bits in product(range(2), repeat=len(possible)):
        nonloops = [edge for edge, bit in zip(possible, bits) if bit]
        if any(len(reaching(v, nonloops)) < vertices for v in range(vertices)):
            continue
        hosts += 1
        edges = loops + nonloops
        # A circulation visiting every vertex, built without assuming a Hamiltonian cycle.
        walks = deque([(0, [])])
        while walks:
            v, path = walks.popleft()
            if path and v == 0 and len({u for u, _ in path}) == vertices:
                break
            walks.extend((b, path + [(a,b)]) for a, b in nonloops if a == v)
        balls = charges(vertices, edges, 6)
        # Integer dual potentials expose the facets of the directed flow ball.
        potentials = [(a,b,0) for a,b in product(range(-2,3), repeat=2)
                      if all((a,b,0)[u] - (a,b,0)[v] <= 1 for u,v in nonloops)]
        for k, ball in enumerate(balls):
            predicted = set()
            for a,b in product(range(-k,k+1), repeat=2):
                c = (a,b,-a-b)
                if all(sum(x*y for x,y in zip(c,p)) <= k for p in potentials):
                    predicted.add(c)
            assert predicted == ball
            geometry += 1
        for length in range(7):
            observed = raw_widths(vertices, edges, path, length)
            expected = [balanced_width(balls[t], balls[length-t]) for t in range(length+1)]
            assert observed == expected
            cuts += length+1
    return hosts, cuts, geometry


def triangle_live(k):
    return k*k + k + (-1 if k % 3 == 1 else 1)


def equal_triangle_direct(k):
    return sum(max(abs(x+y), abs(x-2*y), abs(y-2*x)) <= k
               for x,y in product(range(-k,k+1), repeat=2))


def cycle_series(vertices, limit):
    """Expand the chain-of-subsets series through both degrees 'limit'."""
    side = limit + 1

    def zeros():
        return [[0] * side for _ in range(side)]

    by_last = {}
    total = zeros()
    total[0][0] = 1
    masks = range(1, (1 << vertices) - 1)
    for mask in sorted(masks, key=int.bit_count, reverse=True):
        p = mask.bit_count()
        q = vertices - p
        coeff = zeros()
        parents = [table for larger, table in by_last.items() if larger & mask == mask]
        for i in range(p, side):
            for j in range(q, side):
                a, b = i-p, j-q
                # Repeat this layer, start a new chain, or shrink its last set.
                coeff[i][j] = coeff[a][b] + int(a == b == 0) + sum(tab[a][b] for tab in parents)
                total[i][j] += coeff[i][j]
        by_last[mask] = coeff
    for i in range(side):
        for j in range(1, side):
            total[i][j] += total[i][j-1]
    for j in range(side):
        for i in range(1, side):
            total[i][j] += total[i-1][j]
    return total


def cycle_tests():
    cases = series_checks = 0
    for vertices, maximum_length in [(2,12),(3,18),(4,9)]:
        edges = [(v,v) for v in range(vertices)] + [(v,(v+1)%vertices) for v in range(vertices)]
        balls = charges(vertices, edges, maximum_length)
        series = cycle_series(vertices, maximum_length)
        for length in range(maximum_length+1):
            observed = raw_widths(vertices, edges, [], length)
            for t in range(length+1):
                h = length-t
                live = series[t][h]
                assert live == len(balls[t] & {tuple(-v for v in b) for b in balls[h]})
                series_checks += 1
                if t == 0:
                    width = 1
                elif h == 0:
                    width = 2
                else:
                    dead = h < (vertices-1)*t or (t >= 2 and h < vertices)
                    width = (live - 1 + vertices + int(t >= vertices)
                             + int(t >= 2 and h >= vertices) + int(dead))
                assert observed[t] == width
                if vertices == 3 and t == h and t >= 3:
                    assert width == triangle_live(t)+5
                cases += 1
    for k in range(61):
        assert equal_triangle_direct(k) == triangle_live(k)
    return cases, series_checks


def scc_tests():
    # Two cyclic components linked in only one direction, plus loops to pad.
    edges = [(v,v) for v in range(3)] + [(0,1),(1,0),(1,2)]
    local = [(0,0),(1,1),(0,1),(1,0)]
    cases = 0
    for n in range(2,9):
        full = raw_widths(3, edges, [], n)
        small = raw_widths(2, local, [], n)
        for t in range(1,n):
            # Inter-component arc supplies the global zero row. Locally a zero
            # row appears precisely when some two-vertex history cannot finish.
            # Test its presence directly via terminal traversal on count pairs.
            h = n-t
            suffixes = list(counts_of(h,len(local)))
            local_dead = any(not any(tour_exists(2,local,tuple(a+b for a,b in zip(c,s)),[])
                                     for s in suffixes) for c in counts_of(t,len(local)))
            assert full[t] == (small[t]-local_dead) + 1 + 1
            cases += 1
    return cases


if __name__ == "__main__":
    hosts, cuts, geometry = test_hosts()
    print(f"{hosts} strongly connected labeled three-vertex hosts, {cuts} cuts, {geometry} flow balls")
    cycle_cuts, coefficients = cycle_tests()
    print(f"{cycle_cuts} unseeded cycle cuts, {coefficients} subset-chain coefficients, triangle polygon for 61 dilations")
    print(f"{scc_tests()} cuts with a one-way link between strong components")

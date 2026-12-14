"""Exhaust small calibrated pair tests, biased walks and local constraints."""
from itertools import product
from check_future import windows


def experiment(moduli):
    points = list(product(*(range(m) for m in moduli)))
    n = len(points)
    index = {x: i for i, x in enumerate(points)}
    add = [[index[tuple((u+v) % m for u, v, m in zip(x, y, moduli))]
            for y in points] for x in points]
    f = [tuple(sum(1-2*(((s >> i) ^ (s >> j)) & 1) for i, j in enumerate(row))
               for row in add) for s in range(1 << n)]
    # Normalize one sign to fix global complementation.
    signs = range(1 << (n-1))
    if n % 2:
        for mask in range(1 << n):
            sites = [i for i in range(n) if mask >> i & 1]
            generated = {0}
            for a in sites:
                row = add[sites[0]]
                v = row.index(a)
                while not (new := {add[x][v] for x in generated}) <= generated:
                    generated.update(new)
            seen = {(f[s], *(f[s ^ (1 << i)] for i in sites)) for s in signs}
            assert (len(seen) == len(signs)) == (len(generated) == n)
    else:
        seen = set()
        for s in signs:
            sig = (f[s], *(f[s ^ (1 << i)] for i in range(n)))
            seen.add(sig)
        assert len(seen) == len(signs) - (n % 4 == 0)
        assert len({(f[s], f[s ^ 1], f[s ^ 2], f[s ^ 3]) for s in signs}) == len(signs)
    # The one-address readings force the reflected parities directly.
    for s in signs:
        for g in range(1, n):
            inv = add[g].index(0)
            assert (f[s][g] != f[s ^ 1][g]) == (((s >> g) ^ (s >> inv)) & 1 == 0)
    if len(moduli) == 1:
        for s in signs:
            def corr(k):
                return sum(1-2*((s >> i ^ s >> ((i+k) % n)) & 1) for i in range(n))
            # Integer weights 3, 1, 2 for clockwise, counterclockwise, idle.
            for h in range(n):
                a, b, c = corr(h+1), corr(h-1), corr(h)
                assert (3*a+b+2*c)-(a+3*b+2*c) == 2*(f[s][(h+1) % n]-f[s][h-1])
                if h == 1:
                    assert (a == b) == all((s >> i ^ s >> ((i+2) % n)) & 1 == 0
                                            for i in range(n))


if __name__ == "__main__":
    for n in range(3, 13):
        experiment([n])
    experiment([3, 3])
    windows()
    print("Pair dials OK: cycles 3–12, the 3 x 3 torus, calibrated steps, prescribed changes")

"""RU24–25. Disjoint parity halves, shared intermediate partitions and cubing."""
from check_negative_gates import multiply


def parity(x):
    return x.bit_count() & 1


def cubes(n):
    poly = {3: 0b1011, 5: 0b100101, 7: 0b10000011}[n]
    return [multiply(multiply(x, x, poly), x, poly) for x in range(1 << n)]


def masks(points):
    return {sum(parity(x & a) << i for i, x in enumerate(points))
            for a in range(1, len(points))}


def disjoint(points):
    size = len(points)
    assert set(points) == set(range(size))
    left, right = masks(range(size)), masks(points)
    all_bits = (1 << size)-1
    assert left.isdisjoint(right | {x ^ all_bits for x in right})


def mixing():
    for n in (3, 5, 7):
        size = 2**n
        image = cubes(n)
        disjoint(image)
        top = max(abs(size-2*(a ^ b).bit_count())
                  for a in masks(range(size)) for b in masks(image))
        assert top*top == 2*size
    # For the 5-cube, test every affine subspace pair by closing
    # the family of parity halves under intersection.
    size = 32
    all_bits = (1 << size)-1
    flats = {all_bits}
    for half in masks(range(size)):
        flats |= {s & u for s in flats for u in (half, all_bits ^ half)} - {0}
    image = cubes(5)
    assert len(flats) == 2451
    for left in flats:
        s = left.bit_count()
        mapped = sum(1 << image[i] for i in range(size) if left >> i & 1)
        for right in flats:
            err = size*(mapped & right).bit_count()-s*right.bit_count()
            assert err*err <= 2*size**3


def grouping():
    sigma = cubes(5)
    basis = {}

    def add(vector):
        while vector:
            j = vector.bit_length()-1
            if j not in basis:
                basis[j] = vector
                return True
            vector ^= basis[j]
        return False

    add((1 << 32)-1)
    for i in range(5):
        for labels in (range(32), sigma):
            assert add(sum((x >> i & 1) << j for j, x in enumerate(labels)))
    choices = [j for j in range(32) if add(1 << j)][:4]
    h = [sum(int(j == x) << i for i, j in enumerate(choices)) for x in range(32)]
    perm = [(sigma[x] << 4) | (z ^ h[x]) for x in range(32) for z in range(16)]
    disjoint(perm)
    groups = [[u << 2 | multiply(u, c, 0b111) for u in range(4)] for c in range(4)]
    groups.extend([[0, u] for u in (1, 2, 3)])
    assert set().union(*map(set, groups)) == set(range(16))
    for group in groups:
        def label(z):
            return sum(parity(z & group[1 << i]) << i for i in range(len(group).bit_length()-1))
        mapping = {}
        for v, w in enumerate(perm):
            x, z = divmod(v, 16)
            y, t = divmod(w, 16)
            cell = (x, label(z))
            target = (y, label(t))
            assert target == (sigma[x], label(z) ^ label(h[x]))
            assert mapping.setdefault(cell, target) == target
            for i, mask in enumerate(group):
                assert parity(i & target[1]) == parity(mask & t)
        assert len(set(mapping.values())) == len(mapping) == 32*len(group)


if __name__ == "__main__":
    grouping()
    mixing()
    print("Shared cells on 512 points, disjoint halves, Gold spectra and affine intersections passed.")

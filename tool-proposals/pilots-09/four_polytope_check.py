"""Exact check of the 5–8 vertex tables linked from https://firsching.ch/polytopes."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import lcm
from pathlib import Path
import re
import sys
from urllib.request import urlopen

URL = "https://raw.githubusercontent.com/mo271/polytope-data/main/classification/all4polytopes{}vertices.txt"
NUMBER = re.compile(r"-?\d+(?:/\d+)?")
DIGESTS = {
    5: "74500c44cd2991564cb3f24db89b91c946f97f78ef4773c8fc55a19f0b9e249d",
    6: "73b2abbc33f003a8b6d2dd11664103ab1b0251ac229e43e84f834953ad77790b",
    7: "4d2c613ab26a366bec9cc601a76b46a17f4e3cab463d7643e0f16dab5a1cd4b4",
    8: "5425c6a10d73bceec05cb4e67cea45479ac1487d8e879f41acb0543b9efd35b2",
}


def det3(a, b, c):
    return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])


def support_facets(points):
    facets = set()
    for i, j, k, m in combinations(range(len(points)), 4):
        origin = points[i]
        rows = [tuple(x-y for x, y in zip(points[s], origin)) for s in (j,k,m)]
        normal = tuple((-1)**col * det3(*(r[:col]+r[col+1:] for r in rows)) for col in range(4))
        if not any(normal):
            continue
        height = sum(x*y for x,y in zip(normal,origin))
        heights = [sum(x*y for x,y in zip(normal,p))-height for p in points]
        if min(heights) == 0 or max(heights) == 0:
            face = sum(1 << v for v,h in enumerate(heights) if h == 0)
            assert face != (1 << len(points)) - 1
            facets.add(face)
    return facets


def face_lattice(facets, n):
    faces = {(1 << n) - 1}
    for facet in facets:
        faces |= {face & facet for face in faces}
    assert 0 in faces
    faces = sorted(faces, key=lambda f: (f.bit_count(),f))
    lower = {f: [e for e in faces if e != f and e & f == e] for f in faces}
    ranks = {}
    for f in faces:
        ranks[f] = 1 + max((ranks[e] for e in lower[f]), default=-1)
    return faces, lower, ranks


def square_root_test(faces, lower, ranks):
    values = {}
    # Store 4**(rank difference) times each square root entry. For rank
    # difference d, the square equation is 2*s[a,b] + sum s[a,c]s[c,b] = 1.
    for d in range(1, 6):
        for b in faces:
            for a in lower[b]:
                if ranks[b]-ranks[a] != d:
                    continue
                residual = 4**d - sum(values[a,c]*values[c,b] for c in lower[b]
                                       if a != c and a & c == a)
                assert residual % 2 == 0
                if residual < 0:
                    return (d,ranks[a],ranks[b]), residual, a, b
                values[a,b] = residual // 2
    return None


def bitset(face):
    return tuple(i for i in range(face.bit_length()) if face >> i & 1)


def read(n):
    # Optionally supply a directory containing the four original data files.
    if len(sys.argv) == 2:
        data = (Path(sys.argv[1]) / f"all4polytopes{n}vertices.txt").read_bytes()
    else:
        with urlopen(URL.format(n), timeout=15) as response:
            data = response.read()
    assert sha256(data).hexdigest() == DIGESTS[n]
    for line in data.decode().splitlines():
        if not line.strip():
            continue
        stats, coords = line.split("[", 1)
        counts = tuple(map(int, NUMBER.findall(stats)))
        rationals = tuple(map(Fraction, NUMBER.findall(coords)))
        assert len(counts) == 5 and len(rationals) == 4*n
        denominator = lcm(*(p.denominator for p in rationals))
        ints = [int(denominator*p) for p in rationals]
        yield counts, tuple(tuple(ints[4*i:4*i+4]) for i in range(n))


def main():
    survivors = []
    for n, expected in ((5,1), (6,4), (7,31), (8,1294)):
        seen = 0
        first_negatives = Counter()
        for number, (counts, points) in enumerate(read(n), 1):
            seen += 1
            facets = support_facets(points)
            faces, lower, ranks = face_lattice(facets,n)
            histogram = Counter(ranks.values())
            assert histogram[0] == histogram[5] == 1
            assert {f for f in faces if ranks[f] == 4} == facets
            assert tuple(histogram[d] for d in range(1,5)) == counts[:4]
            assert sum(f.bit_count() for f in facets) == counts[4]
            result = square_root_test(faces,lower,ranks)
            if result:
                assert result[0][0] <= 4
                first_negatives[result[0]] += 1
                continue
            survivors.append((n,number))
            if n == 6:
                # The join of a quadrilateral and a segment has two pyramids
                # sharing the base and a tetrahedron on each base edge.
                pyramids = [f for f in facets if f.bit_count() == 5]
                assert len(pyramids) == 2
                base = pyramids[0] & pyramids[1]
                assert ranks[base] == 3 and base.bit_count() == 4
                apices = ((1 << n) - 1) ^ base
                tetrahedra = {edge | apices for edge in lower[base] if ranks[edge] == 2}
                assert facets == set(pyramids) | tetrahedra
            print(f"PASS n={n}, source row={number}, flag counts={counts}", flush=True)
            print(" facets and facet 2-face sizes", [(bitset(f), tuple(sorted(
                e.bit_count() for e in lower[f] if ranks[e] == 3)))
                for f in sorted(facets)], flush=True)
            for f in sorted(facets):
                if f.bit_count() == 5:
                    print("  five-vertex facet ridges", [bitset(e) for e in lower[f] if ranks[e] == 3], flush=True)
        assert seen == expected
        print(f"n={n}, total={seen}, first negative (rank difference, lower rank, upper rank)={dict(first_negatives)}",
              flush=True)
    assert survivors == [(5, 1), (6, 1)]
    print(f"PASS list: {survivors}")


if __name__ == "__main__":
    main()

# Order transmission by balanced six-cycle prisms

A balanced signed xyz pattern can transmit the middle label of a triple
between independent axes, with arbitrary overlap of port labels across
constraints on the same axis. It can also force any prescribed order
on an existing pattern, up to separate axis reversals. Applying this
to the 60-point trefoil completion gives a 7,548-point example whose
abstract graph is planar and whose every legal placement contains a
trefoil or its mirror. The example is disconnected. The host remains
one connected component, and all added components are six-cycle prisms.

## The primitive constraint

Write `m(A) ∈ {0,1,2}` for the index of the middle level of an
indexed triple `A` of distinct labels. Let `A,B` be triples in two
different axes and let `π` permute the indices. At each of two
private levels of the third axis put precisely the six marks
`(Aᵢ,Bⱼ)` with `j ≠ π(i)`. Their row-column incidence is a
six-cycle, so sign its marks alternately and reverse the signs on
the second plane. There are two opposite marks on every occupied
line, including the six lines normal to the planes.

In a face plane only the edges on the middle row and the middle column
can cross in their interiors. They do so precisely when their common
cell is omitted. The normal segments meet the face planes only at
their own endpoints, and are mutually disjoint. Consequently this
prism is legal exactly when `m(B) ≠ π(m(A))`. In a legal
placement the extrusion of the simple face polygon is an annulus
carrying the graph. Capping with the two polygon disks gives an
embedded sphere, so every cycle of the prism is unknotted.

## Copying and pinning a middle label

In the following networks an edge with permutation `π` means one
primitive constraint, written from the `A`-side to the `B`-side
regardless of which physical axis is first.

* **Copy on one axis.** Use disjoint triples `A,D,C` on one axis and
  three fresh triples `Y_0,Y_1,Y_2` on a transverse axis. Join every
  left triple to every right triple. The edges from `A,D` have the
  identity permutation. The edge from `C` to `Y_j` adds `j`
  modulo 3. If `m(A) ≠ m(D)`, precisely one of the three shifts
  sends `m(C)` to the remaining index, leaving no value for that
  `Y_j`. If `m(A)=m(D)`, every `Y_j` has at least one available
  index for any choice of `m(C)`. The nine prisms enforce equality.
* **Copy across axes.** On the axis of the destination port `B`,
  make two private copies `D,E` of its middle index, using two
  separate nine-prism networks. From the source port `A`, join to
  `D` by the shift `+1` and to `E` by the shift `+2` modulo 3.
  These last two edges leave exactly `m(B)=m(A)`. Use aligned
  indices for the desired correspondence. The 20 prisms involve no
  direct primitive between the two public ports.
* **Pin a middle.** Use two nine-prism copies `D,E` of `A` on
  its own axis. For each unwanted index `t`, add a fresh transverse
  triple with three incoming edges from `A,D,E`. Their permutations
  are the identity and the two transpositions swapping `t` with
  the other indices. The three forbidden values cover all indices
  exactly when the common input value equals `t`. Pinning an index
  uses 24 prisms, including the two copies.

For example, let `A=(p,a,b)` and `B=(q,c,d)`, with `p,q` used
as end references. Exclude index 0 on each side by using one unwanted
index in the pin construction. Then equality transmits the comparison
of `a,b` in the direction away from `p` to the comparison of `c,d`
away from `q`. Both values of this binary comparison extend, with
either orientation on each axis. The references matter. In every
legal xyz pattern a whole-axis reflection preserves legality, so
even with existential auxiliary levels the sign of a comparison of
two labels on one axis cannot be coupled to the sign on another in
fixed external orientations.

## Why the networks compose

For each gadget use fresh private triples, except for the internal
reuses explicitly specified above. Within a network the triples on
each side are disjoint and each pair occurs in at most one primitive.
This makes the six occupied normal lines of each prism distinct from
those of any other prism in the network. Between networks with the
same normal axis, every mark uses a private level on at least one
of its two in-plane axes. Therefore no normal line is reused even if
public triples overlap arbitrarily. In-plane lines are distinct across
prisms because the flat planes are private. The same argument excludes
reused lines with the host. A naive attempt to implement cross-axis
equality by putting the two shifted primitives directly on the
same public pair would give some normal lines four marks.

For mixed normal axes, put the host and every private in-plane level
in the interior of a single rectangular box whose axes are parallel
to the coordinate axes. For each prism choose its two normal levels
above the box on that axis. Prisms with the same normal axis occupy
disjoint closed slabs. For prisms of different normals, any line
direction leaves at least one of those normals transverse to the line.
On that transverse coordinate one prism is outside the box and the
other is inside. The same observation separates a prism from the
host for lines transverse to its normal. Normal lines of a prism
and the host were already separated by the private in-plane level.
All line counts are thus strict, and the spatial regions also prevent
any intersections between components in the witnessing placement.

For necessity, the line counts preserve every local edge under every
choice of level orders, so a crossing forbidden by a primitive
remains forbidden regardless of the positions of all other components.
For sufficiency, choose the private middle indices from the network
rules and realize them by putting the private triples in the box,
avoiding all other levels. No private triple contains a public label.
The slabs then extend any allowed host placement. This construction
shares level labels as ports and leaves the abstract components
disjoint.

## Standard betweenness and the forced trefoil

A standard betweenness constraint `a<b<c` or `c<b<a` is
exactly a pin of the middle of `(a,b,c)`. Hence any system of
ordinary betweenness constraints on a common order is realized with
linear overhead even when the abstract graph is a disjoint union of
planar prisms. This gives NP-completeness of legality for that class
of signed incidence inputs. Guess the three rank orders and check
pairs of segments for NP membership. The reduction is from
[Opatrný's Total Ordering Problem](https://epubs.siam.org/doi/abs/10.1137/0208008).
Ordinary betweenness is a single-axis restriction. The equality of
middle indices is a relation between axes that permits all six
orders on either port by itself.

For a desired level sequence `ℓ₁, …, ℓₙ`, pin the
middle of each successive triple to its second label. Each pin
makes the two successive differences have the same sign, forcing
exactly the prescribed sequence or its reversal. Apply the pins
on each axis of the [60-point completion](knot_minimum.md), using
its displayed trefoil placement as the target. The host has 10,
10 and 12 levels, giving 26 pins or 624 prisms. The slab construction
gives a legal extension with 60 + 624 × 12 = 7,548 marks. Any
legal placement restricts to the same host order up to reflections.
Product increasing homeomorphisms carry corresponding orders to
one another, so the designated cycle is a trefoil or its mirror.

The abstract host is planar. In the notation of the completion,
the old 20 vertices form the central cycle. The first two added
points per mark form an inner ring with chords. Its perimeter uses
the original row pairings at low heights, the original column
pairings at height 5, and the new vertical edges joining them.
Direct row edges at height 5 are chords. Each shortcuts a separate
three-edge detour, so all can be drawn inside the inner ring.
Each old low turn has an edge to the corresponding inner turn
and the attachments preserve cyclic order. The last two added
points per mark form the transposed outer ring, with chords drawn
outside it and matching attachments at the old high turns. Draw
the three rings concentrically and route the spokes in their
respective annuli. This proves abstract planarity independently of
the geometry of the trefoil placement. Together with the planar
prisms it gives an abstract embedding of the full graph on a sphere.
This example settles forcing with disconnected supports. The
[connected construction](connected-ports.md) splices the components
while preserving the occupied-line counts and the enforced order
constraints.

## Reproducible check

Run the following Python block from the workspace root. The check
exhausts the finite port truth tables, checks the host planarity
certificate, invokes the existing Fox-coloring check, and verifies the full extension by grouping all
points on their occupied axis lines and comparing perpendicular
segments in shared planes.

```python
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path
from runpy import run_path

folder = Path("sources/tool-proposals/pilots-01")
minimum = run_path(str(folder / "knot_minimum.py"))
pilot = run_path(str(folder / "pilot-knots.py"))
host = {}
host_cycles = [set() for _ in range(3)]

def save_host(turns):
    for i, vertex in enumerate(turns):
        host_cycles[(i % 6) // 2].add(vertex[:3])
    host.update((vertex[:3], vertex[3]) for vertex in turns)
    return minimum["verify_realization"](turns)

completion = minimum["verify_sixty_point_trefoil"]
completion.__globals__["verify_realization"] = save_host
completion()
_, graph = pilot["verify_graph"](host)
assert pilot["verify_knot"](graph) == 3

def cycle_order(vertices, chords=()):
    neighbors = {v: {w for w in graph[v] & vertices
                     if frozenset((v, w)) not in chords} for v in vertices}
    assert all(len(group) == 2 for group in neighbors.values())
    start = min(vertices)
    order = [start, min(neighbors[start])]
    while True:
        following, = neighbors[order[-1]] - {order[-2]}
        if following == start:
            break
        assert following not in order
        order.append(following)
    assert len(order) == len(vertices)
    return order

center, inner, outer = host_cycles
center_order = cycle_order(center)
for ring, chord_axis in ((inner, 0), (outer, 1)):
    auxiliary = {v for v in ring if not graph[v] & center}
    chords = {frozenset((v, w)) for v in auxiliary
              for w in graph[v] & auxiliary if v[chord_axis] != w[chord_axis]}
    assert len(chords) == 5
    perimeter = cycle_order(ring, chords)
    shortcuts = []
    for chord in chords:
        start, end = sorted(perimeter.index(v) for v in chord)
        if end - start != 3:
            start, end = end, start + len(perimeter)
        assert end - start == 3
        shortcuts.extend(i % len(perimeter) for i in range(start, end + 1))
    assert len(shortcuts) == len(set(shortcuts)) == 20
    expected = [v for v in center_order if graph[v] & ring]
    actual = [target for v in perimeter for target in graph[v] & center]
    assert len(expected) == len(actual) == 10 and set(expected) == set(actual)
    for orientation in (actual, actual[::-1]):
        offset = orientation.index(expected[0])
        if orientation[offset:] + orientation[:offset] == expected:
            break
    else:
        raise AssertionError("Spokes do not preserve cyclic order")
assert sum(len(graph[v] & outer) for v in inner) == 0
print("Verified the planar host's three cycles and the two cyclic spoke orders.")

indices = range(3)
identity = tuple(indices)

def shift(j):
    return tuple((i + j) % 3 for i in indices)

def pin_permutations(t):
    swaps = []
    for k in indices:
        if k != t:
            swap = list(identity)
            swap[t], swap[k] = swap[k], swap[t]
            swaps.append(tuple(swap))
    return [identity, *swaps]

def available(*values):
    return set(indices) - set(values)

def can_copy(a, d):
    return any(all(available(a, d, shift(j)[c]) for j in indices)
               for c in indices)

for a, b in product(indices, repeat=2):
    assert can_copy(a, b) == (a == b)
    assert any(can_copy(b, d) and can_copy(b, e)
               and d != shift(1)[a] and e != shift(2)[a]
               for d, e in product(indices, repeat=2)) == (a == b)
    assert bool(available(*(p[a] for p in pin_permutations(b)))) == (a != b)

for pi in permutations(indices):
    for xs, ys in product(permutations(indices), repeat=2):
        rows = [[xs[i] for i in indices if j != pi[i]] for j in indices]
        cols = [[ys[j] for j in indices if j != pi[i]] for i in indices]
        crosses = any(min(rows[j]) < xs[i] < max(rows[j])
                      and min(cols[i]) < ys[j] < max(cols[i])
                      for i, j in product(indices, repeat=2))
        assert crosses == (ys.index(1) == pi[xs.index(1)])
print("Verified 216 primitive cases and the copy and pin truth tables.")

marks = dict(host)
private_count = [0] * 3
normal_count = [0] * 3

def private_triple(axis, middle):
    private_count[axis] += 1
    base = 3 * private_count[axis]
    order = [i for i in indices if i != middle]
    order.insert(1, middle)
    return tuple(-99 + Fraction(base + order.index(i), 100000) for i in indices)

def prism(a, b, A, B, pi):
    normal = 3 - a - b
    normal_count[normal] += 1
    height = 100 + 2 * normal_count[normal]
    for i, j, plane in product(indices, indices, range(2)):
        if i != j:
            point = [None] * 3
            point[a], point[b], point[normal] = A[i], B[pi[j]], height + plane
            point = tuple(point)
            assert point not in marks
            marks[point] = (-1) ** ((j - i) % 3 + plane)

def copy(a, b, A, D):
    C = private_triple(a, 1)
    for j in indices:
        Y = private_triple(b, min(available(1, shift(j)[1])))
        prism(a, b, A, Y, identity)
        prism(a, b, D, Y, identity)
        prism(a, b, C, Y, shift(j))

def pin(a, A):
    b = (a + 1) % 3
    D, E = private_triple(a, 1), private_triple(a, 1)
    copy(a, b, A, D)
    copy(a, b, A, E)
    for t in (0, 2):
        perms = pin_permutations(t)
        Y = private_triple(b, min(available(*(p[1] for p in perms))))
        for X, pi in zip((A, D, E), perms):
            prism(a, b, X, Y, pi)

for axis in indices:
    levels = sorted({p[axis] for p in host})
    for A in zip(levels, levels[1:], levels[2:]):
        pin(axis, A)
assert sum(normal_count) == 624 and len(marks) == 7548

segments = {}
line_count = 0
for a in indices:
    lines = defaultdict(list)
    for point in marks:
        lines[point[:a] + point[a + 1:]].append(point)
    line_count += len(lines)
    segments[a] = defaultdict(list)
    for group in lines.values():
        assert len(group) == 2
        left, right = group
        assert marks[left] == -marks[right]
        for normal in indices:
            if normal != a:
                segments[a][normal, left[normal]].append((left, right))
assert line_count == 11322

for a, b in combinations(indices, 2):
    normal = 3 - a - b
    for (axis, level), group in segments[a].items():
        if axis == normal:
            for l, r in group:
                for s, t in segments[b].get((axis, level), ()):
                    if {l, r}.isdisjoint((s, t)):
                        assert not (min(l[a], r[a]) <= s[a] <= max(l[a], r[a])
                                    and min(s[b], t[b]) <= l[b] <= max(s[b], t[b]))
print("Verified 7,548 marks, 11,322 strict signed lines and no unwanted contacts.")
```

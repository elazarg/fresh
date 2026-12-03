# A size bound for the connected trefoil locks

The witness placement in [connected-ports.md](connected-ports.md)
can be realized with at most **77,436 marks**. The only changes needed
are a bounded-length choice of the routing arcs and a subdivision
count. The same construction preserves the old designated cycle and
the upper prism faces used by the order locks.

## Nine segments per route

Perform all endpoint normalizations first. Around each resulting
selected port take a small open box, with the boxes pairwise
disjoint, such that the only segments of the existing placement in
a box are the three incident rays. This is possible since the graph
is finite and legal, and its three incident edges have positive
length.

Use `p=(p_x,p_y,p_z)` and `q=(q_x,q_y,q_z)` for the two ports
of one pair. Choose `a,b,c` near the corresponding coordinates
of `p`, and `d,e,f` near those of `q`. All six levels must
be fresh on their respective axes, distinct from every level of the
normalized old placement and every other new level on the same axis
on any route. Choose `a-p_x` opposite the old x-ray at `p`, and
`f-q_z` opposite the old z-ray at `q`. The strictly one-sided
choices leave open intervals, so all stated inequalities can be
met at once.

Take the route through the following vertices in order.

| Index | Vertex | Incoming axis |
|---:|---|:---:|
| 0 | `(p_x,p_y,p_z)` | |
| 1 | `(a,p_y,p_z)` | x |
| 2 | `(a,b,p_z)` | y |
| 3 | `(a,b,c)` | z |
| 4 | `(d,b,c)` | x |
| 5 | `(d,e,c)` | y |
| 6 | `(d,e,f)` | z |
| 7 | `(q_x,e,f)` | x |
| 8 | `(q_x,q_y,f)` | y |
| 9 | `(q_x,q_y,q_z)` | z |

All segments have positive length. The first three and last three
are inside their own port boxes. At `p`, the first segment goes
along the required opposite ray. The second segment has fresh x
coordinate `a`, so it misses the old y- and z-rays. Its only
possible contact with the old x-ray would be at its starting point,
which is on the opposite ray. The third segment fixes two fresh
coordinates and misses all old edges. At `q`, read the route in
reverse with x and z interchanged to get the same check.

Call segments 4, 5 and 6 the middle segments. Each fixes two fresh
coordinates. Any two axis segments have at least one fixed axis in
common. Thus a middle segment misses every old edge and every
segment of any distinct route. Two staircases at distinct ports
are in disjoint boxes. A staircase does not cross itself, since
its first and third segments fix different y levels. For the
remaining nonadjacent pairs on the same route, the table gives a
fixed axis on which the two levels differ. An entry “join” is an
adjacent pair.

| Middle segment | 1 | 2 | 3 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| 4 | y | z | join | z | z | y |
| 5 | z | x | x | z | x | x |
| 6 | y | x | x | join | x | x |

The nonadjacent middle pair 4 and 6 fixes different y levels.
Adjacent segments use different axes and intersect only at their
designated join. This accounts also for routes whose two original
ports happen to share an old coordinate level.

## At most two links per leg

The sign argument in [connected-ports.md](connected-ports.md)
uses only the parity of the subdivision. Along a straight leg
keep the principal sign and flip both transverse signs at a
subdivision join. One link gives no such flip and two links give
one. Thus one or two links offer exactly the two end sign
possibilities needed in the existing proof, just as two and three
links do. At a bend the incoming principal sign stays and the
other two flip, so choose the preceding leg's subdivision parity
to give the outgoing principal direction. On the last leg choose
the parity for one transverse sign, with the other then forced by
the equality of the initial and final sign products.

With either subdivision each axis is used as a principal direction.
Thus every constant-level run still has at most one fixed endpoint,
and the perturbation by increasing transverse bands and fresh
internal coordinates in the existing routing proof applies. At a
bend the outgoing principal side is longer than the corresponding
short transverse side, irrespective of subdivision count, by choosing
all transverse displacements sufficiently small relative to the
finitely many positive principal lengths. Even when the first or
last leg uses a single link, the inner
corner of its end box is still an internal corner. All three of
its perturbed coordinate levels are fresh. Therefore an end-box
line with two old fixed levels is an incident line through its
original port. Two different end boxes cannot share such a line,
since selected ports are nonadjacent. A shared line involving
fresh levels can only occur in neighboring boxes at their common
internal corner. The remaining nesting,
clearance, opposite-corner star and line-count checks require
neither a minimum of two links nor changes to the endpoints.

There are at most eighteen main-chain cubes and one preliminary
normalization cube per paired connection. A connection with
`k` inserted cubes makes `k+1` vertex sums between the original
components and its cubes. As each sum deletes two marks, the
increment over the disjoint components is `8k−2(k+1)=6k−2`.
The 624 connections start from `60+624×12=7,548` original
marks and give at most `7,548+624×(6×19−2)=77,436`.
Keeping the two/three-link subdivision of the earlier proof
instead gives at most `7,548+624×(6×28−2)=111,132` marks.
These are upper bounds on the size of one legal forcing pattern,
with no assertion of minimality.

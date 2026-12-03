# Shadow realization and forcing numbers of knots

Let $R(K)$ be the fewest marks of a **connected** signed xyz
pattern with **planar abstract graph** having a designated cycle
that realizes $K$ in some legal placement. Each occupied axis
line has exactly two opposite marks. Its straight segment may
meet other segments only at common endpoints. Let $T(K)$ be
the analogous minimum with at least one legal placement and with
the cycle required to be $K$ or its mirror in every legal
placement with free coordinate orders. Neither number prescribes
the metric or the rank order in advance. Both are mirror invariant.
Allowing disconnected or nonplanar hosts changes the definition.

With $\alpha(K)$ the usual grid number or arc index, the bounds
proved or assembled here are
$$
\begin{split}
 R(K)&\le T(K)\le 1489R(K)+6,\\
 R(K)&\le 12(\alpha(K)+2)\qquad(K\ne\text{unknot}),\\
 R(K)&\ge \max\{20,s_L(K),6b(K)\}\qquad(K\ne\text{unknot}),\\
 \alpha(K)&\le \lfloor R(K)^2/3\rfloor-R(K)+2 .
\end{split}
$$
Here $s_L$ is the cubic lattice stick number. The bound 20
uses a finite exhaustive certification. The other bounds use
geometric constructions or the specified classical estimates.
The unknot has $R=T=8$.

## Locking any realization at linear cost

Let the minimizing host have $V=R(K)$ marks. If it needs
a port off the designated cycle and that cycle is Hamiltonian,
splice a tiny cube at one of its vertices $p$. Anchor the
cube at $p$, with all three displacements along the incident
rays. Choose all other coordinate levels fresh and short enough
that the box misses all nonincident edges. Delete the two
coinciding corner marks and pair axis endpoints on each ray.
These three splice intervals are disjoint. The old turn of the
cycle is replaced by the segment leading to the nearest cube
vertex on each of its two rays and the two cube face edges
running through their shared two-coordinate corner. This is
isotopic to the old turn across a tiny disk in that coordinate
plane. Several other cube vertices are available as ports.
This planar vertex sum increases the mark count by six.

Write $V'\le V+6$ for the resulting host size. In the unique
xyz surface map of its connected planar graph, the bicolored
cycles are the faces. There are $V'/2+2$ faces by Euler's
formula and cubicity. A coordinate level contains at least one
bicolored face cycle, so there are at most $V'/2+2$ distinct
levels in total. Pin the consecutive middle labels on each
axis, using at most $V'/2-4$ triple pins in all. This locks
the known legal orders up to the three independent reversals.
Each pin takes 24 prisms. Each prism adds 12 marks, and one
paired join adds at most 112 net marks. The prism assembly and
the connected planar splice preserve the designated cycle and
give at least one legal witness. Hence
$$
 T(K)\le V'+124\cdot24\,(V'/2-4)
       \le1489V+6 .
$$
The count uses only one witnessing placement, and does not
require uniform routing across several target orders.
[Eppstein, Theorem 8](https://arxiv.org/pdf/0709.4087) ·
[Order locks](order-gadget-prisms.md) ·
[Connected port splices](connected-ports.md) ·
[Routed size](routed-size.md)

For the upper bound on $R$, a minimum grid for a nontrivial
knot has at least three rows, and the planar two-ring host
uses two exterior stabilizations and 12 marks per resulting
row. This proves $R\le12(\alpha+2)$. Combined with the
previous inequality, $T=O(\alpha)$ as well. In particular
these two host numbers are equivalent up to universal constant
factors, independently of which procedure first realizes a
particular knot.
[Cromwell](https://bibliotekanauki.pl/articles/1342364.pdf) ·
[Planar two-ring host](all-knots.md)

## Extraction from the designated cycle

A legal cycle of length $s$ has exactly $s$ sticks: each
of its consecutive edges uses a different axis. Replacing
all coordinate levels by their ranks is induced by a product
of increasing homeomorphisms of the lines, and preserves the
cycle's knot. The integer rank placement is a cubic lattice
stick presentation. Thus $R\ge s_L$.

If the three stick counts of this extracted presentation are
$s_x,s_y,s_z$, choose a generic linear projection. Projected
sticks of the same axis are parallel and cannot produce
transverse crossings. At most one crossing comes from each
nonconsecutive pair of different axes. There are exactly $s$
consecutive pairs to exclude, since all turns are orthogonal.
Hence
$$
 c(K)\le s_xs_y+s_ys_z+s_zs_x-s
       \le\lfloor s^2/3\rfloor-s .
$$
By the Bae–Park bound $\alpha(K)\le c(K)+2$, this gives
$\alpha(K)\le\lfloor R(K)^2/3\rfloor-R(K)+2$.
It yields an order-$\sqrt{\alpha}$ general lower bound for
$R$, without a general proportional lower bound in $\alpha$.
In particular one cannot automatically read a grid diagram of
comparable size by projecting an arbitrary xyz cycle along an
axis. The projected over/under information need not obey the
grid convention.
[Bae–Park](https://doi.org/10.1017/S0305004100004576)

The proportional growth does hold on some explicit infinite
families. For $K=T(p,p+1)$, Adams et al. give $s_L(K)=6p$,
and the arc index formula for torus knots gives $\alpha(K)=2p+1$.
So $R$ and $T$ are both $\Theta(\alpha)$ on that family.
This comparison uses a linear lattice stick lower bound there
rather than the quadratic extraction estimate.
[Adams et al.](https://arxiv.org/abs/1205.5256) ·
[Huh–Oh, torus arc-index formula and its attribution](https://arxiv.org/abs/1512.03592)

The bridge number $b(K)$ also gives $R(K)\ge 6b(K)$.
For the unknot this follows from the cube minimum below.
For a nontrivial knot the cycle must use all three axes,
since omitting one confines it to a plane.
For any one coordinate, the portions between successive
sticks of that axis are flat in the corresponding height
function. A small perturbation makes each intervening flat
portion monotone when the adjacent axial sticks point in
the same direction. When they point opposite ways, make
exactly one extremum of the required kind. Such sufficiently
small perturbations preserve the finite polygon's embedding
and knot type. The number of local maxima is then the number
of up-to-down transitions in the cyclic axial-stick list,
at most half the number of those sticks. Apply the same
argument to each axis and add. In particular, for repeated
connected sums of a fixed nontrivial knot, Schubert's
bridge formula gives a linear lower bound in the number of
summands. Cromwell's arc-index formula
$\alpha(K\mathbin{\#}J)=\alpha(K)+\alpha(J)-2$ gives
linear grid growth there too. Dynnikov supplied the missing
step in the original proof of arc-index additivity.
[Schubert](https://geodesic.mathdoc.fr/item/MZ_1954__61_169462/) ·
[Cromwell](https://www.sciencedirect.com/science/article/pii/016686419400087J) ·
[Dynnikov, Proposition 8 and §3.3](https://arxiv.org/pdf/math/0208153)


## Small sizes

If a connected pattern occupies exactly two levels on one
axis, its points on the two corresponding planes are matched
copies. In each plane their two-direction edges form a disjoint
union of rectilinear polygons. Connectedness forces a single
polygon, and the graph lies in its extruded annulus capped by
two polygon disks. So every cycle is unknotted. Every axis
must have at least two levels, hence a knotted planar host
has at least three levels on each axis. The xyz face bound
then gives $V\ge14$. For the unknot, a simple planar cubic
bipartite graph needs at least eight vertices: six would force
$K_{3,3}$ and fewer cannot have degree three. The cube
attains eight and is knotless in every legal placement.

The finite check strengthens the nontrivial lower bound to
$V\ge20$. It considers every ordered integer rank box,
up to permuting axes. For $V=14,16,18$, the dimension sums
are at most 9, 10, 11 respectively, and each dimension is
at least 3. Every allowed occupancy has even parity on all
axis lines. Over $\mathbb F_2$, such occupancies are exactly
the sums of the eight corners of unit boxes: the entries
except on the last plane of each axis are free, and all
remaining entries follow uniquely by parity. Equivalently
the parity arrays of unit-box corners furnish a basis, with
independence seen by triangularity in their least corners.
The checker iterates through these sums, discards lines of
length other than zero or two, and checks connectivity,
bipartiteness, planarity and disjointness of nonincident
closed segments.

| Size | Rank box | Legal planar supports | Sphere certificates | Long cycles in representatives |
|---:|:---:|---:|---:|---:|
| 14 | 3,3,3 | 32 | 32 | 0 |
| 16 | 3,3,3 | 0 | 0 | 0 |
| 16 | 3,3,4 | 56 | 56 | 0 |
| 18 | 3,3,3 | 0 | 0 | 0 |
| 18 | 3,3,4 | 0 | 0 | 0 |
| 18 | 3,3,5 | 0 | 0 | 0 |
| 18 | 3,4,4 | 560 | 528 | 1,254 |

For a sphere certificate, use the cubical boundary associated
with the unit-box sum. Check that every boundary edge has two
incident squares, each vertex link is a circle, and the
boundary is connected with Euler characteristic two. The
boundary square complex is then an embedded sphere. Check that
its sharp edges, after suppressing collinear subdivisions,
match the entire host. The remaining 32 supports fall into three orbits under reflecting
axes and swapping equal-length axes. For each representative the
checker enumerates every cycle of at least 12 sticks. Shorter
cycles are already unknotted by Huh–Oh. It reduces each longer
cycle to a triangle by successive empty-triangle moves:
replace two consecutive edges by their chord only if their
closed triangle misses all the rest of the cycle except
at its two attachment endpoints. The replacement is an
isotopy across that triangle. All intersection tests are exact
rational segment–triangle tests. Each accepted move therefore
certifies that particular knot without relying on failure of
a knot invariant to detect it.
[Huh–Oh](https://arxiv.org/abs/1512.03582)

Run the check with

    .venv/bin/python -B sources/tool-proposals/pilots-01/shadow_number_check.py

For example, $s_L(3_1)=12$ and the existing 60-mark
construction gives
$20\le R(3_1)\le60$, a strict separation from the
lattice stick number, as well as from its grid index five.
The interval does not give the exact trefoil shadow number.
The bound $R\ge20$ likewise separates the figure-eight
realization number from its lattice stick number 14.
[Huh–Oh](https://arxiv.org/abs/1512.03582) ·
[60-mark trefoil](knot_minimum.md)

What remains open here is the general lower dependence on
$\alpha$, the exact smallest nontrivial realization and forcing
numbers, and whether these shadow numbers distinguish particular
knots with equal grid number. The constant-factor comparison
between $R$ and $T$ concerns growth and does not determine
equality, optimality, or separation at a fixed grid index.

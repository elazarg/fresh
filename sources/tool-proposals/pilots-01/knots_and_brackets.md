# Independent priority and feasibility spot-check

## R09 — fund a bounded balanced-completion pilot

**Existence already has an elementary affirmative construction.** The
point-line incidence is exactly the geometric data of an xyz graph, with
two additional requirements: the graph is bipartite and its segments
have no unwanted intersections. Eppstein expressly allows interior edge
crossings, including the three-way crossing in his xyz connected sum.
Thus that operation directly explains why the proposal’s cube splice
crosses. The signs are equivalent to bipartiteness, and the signed arrays
are Latin bitrades: the two classes have the same projection to each
pair of coordinates, injectively within each class. A balanced subset is
a union of components, since inclusion of a point forces each of its
three partners. Connectedness is therefore precisely primarity in this
sense. Switching functions in discrete tomography already let all line
sums vanish; that cancellation alone does not require the specified
two-point lines or the spatial embedding. Grid diagrams provide the
knotted polygon but leave each vertex one direction short of cubic.
[Eppstein, §2 and connected sum](https://arxiv.org/pdf/0709.4087) ·
[Potapov on Latin bitrades](https://old.math.nsc.ru/~potapov/SMJ13.pdf) ·
[Hajdu and Tijdeman on switching functions](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf) ·
[Cromwell on arc presentations](https://bibliotekanauki.pl/articles/1342364.pdf)

The shifted-reflection construction in the other review is valid. Use
a positive-coordinate grid diagram, with one x-directed segment per
row at a distinct low height decreasing in row coordinate and one
y-directed segment per column at a distinct high height increasing in
column coordinate. Join the two heights at each mark. Make four copies
under x and y reflection, and add 1 to low heights only in x-negative
copies and to high heights only in y-negative copies, starting with
integer levels spaced at least 2. Join the two y counterparts of each
low turn and the two x counterparts of each high turn. These bridges
pair each turn in its missing direction. Vertical lines correspond to
distinct signed grid marks. In a low plane, the x reflection has moved
the parallel pair to a distinct level, and the two x endpoints of a
given row produce bridges on distinct y-lines. The high plane is the
transpose of this count. Signs alternate along each lifted cycle and
reverse across a reflection, so all edges join opposite signs. Both
types of bridge occur and the four cycles are joined, giving primarity.

For intersection control, a y-bridge at low level has fixed x and
spans from one reflected row to the other. A different vertical
segment at the same x can reach that low height only if the absolute
value of its row is at least as large, by the decreasing order of
low heights. Thus it meets the bridge only at a designated endpoint
in the equal-row case. A high x-bridge has the same property by
increasing order of high heights. At any low height, planar edges only
come from one absolute row and one x sign; the transverse bridges
meet those edges only at their ends. The high case is analogous.
This also explains why unshifted reflect-and-join would fail: it
leaves four endpoints collinear on lines parallel to the reflection
axis. Thin tubular neighborhoods and Eppstein’s formal graph drawing
convention alone do not establish the exact two-point condition.

**Finite check.** Use the 5-grid with row i marks at columns j=i and
j=i+2 mod 5, indexed from 0. For each mark put points at
x=±(j+1), y=±(i+1), with heights 10−2i+1[x<0] and
20+2j+1[y<0]. Signs are (−1) to the power given by the sum of the
indicators j≠i, high point, x<0 and y<0. Exhaustive line and pairwise
segment checks confirmed 80 points, 120 segments, no unwanted
intersection and connectedness. In the positive quadrant the three
crossings have cyclic Gauss order Ao, Bu, Co, Au, Bo, Cu, with o/u
denoting over/under. The three undercut arcs admit three distinct Fox
colors, giving a nontrivial knot certificate. The grid-lift
construction applies to arbitrary knot types, with 16n points for
an n-grid. This gives a specific embedding of a connected balanced
support with a knotted cycle. It makes no intrinsic knotting assertion
about other embeddings of the same abstract graph. No priority claim
for the shifted-reflection construction.

A short pilot could measure the completion overhead when a *specific*
lifted grid polygon is held fixed. Minimize extra points in a specified
finite box, require that the original segments survive, and compare
against the explicit four-copy completion. For the prescribed lift,
there are 4n original turns lacking their third axis edge. Their
missing-axis lines are distinct, and any added point can serve only
one such line, since all outstanding lines at any given height have
the same direction. This bounds the total between 8n and 16n
points before any finer geometric constraints are used. A certified smaller trefoil
completion or a clean forced-overhead certificate for a small family
would show that the added spatial constraint governs the outcome.
Bare existence and unrestricted line-sum cancellation no longer
distinguish the project.

## R03 — defer the broad pilot and retain a small discriminator

For the proposed four values, the pairing (1,5)|(7,11) remains
disconnected from either other pairing after **every** doubling. Let
m=2^k be the multiplicity of each number. Start with four pure blocks,
each with m equal leaves, and the indicated contracted skeleton. The
first rotation to change that structure can occur in two ways.

- At a pairing node it splits the pure block of value u and combines a
  proper part of a leaves with the whole neighboring block of value v.
  The new mean is integral only if m+a divides m(v−u). Here the right
  side has absolute value 4m, a power of two. There is no such divisor
  strictly between m and 2m.
- At the top node it creates a branch containing three whole blocks.
  Their means are exactly the original three-element means, all
  nonintegral.

Every legal rotation is therefore internal to one pure block. This
argument works with individually named copies as well as with
indistinguishable equal leaves. More generally it works for stranded
pairs whose within-pair differences are powers of two. A direct
unordered multiset-tree BFS exhausts the indicated component in
1, 1 and 16 trees at multiplicities 1, 2 and 4. It never reaches
another original pairing lifted at the same multiplicity.

There is a uniform one-doubling obstruction for all four-value seeds
with three valid pairings and all triple means forbidden. The
four residues mod 3 must use two distinct residues twice each:
the total residue must be absent and the 3+1 or 4+0 distributions
contain it. In either cross-residue pairing the two pure doubled
blocks cannot be broken, since the new branch length is three and
its sum is nonzero mod 3. The top rotations are still forbidden.
Thus neither cross-residue pairing can merge with any other pairing
after one doubling. The third pairing is the only one that may
move, which cannot unite any pair of the three components.

Ordinary binary tree rotation graphs are established, usually with
an order on leaves. Here each tree is unordered, the admissible
clusters are arithmetic, and each duplication is a specified map
of the initial tree. The persistent obstruction uses this last
feature. A worthwhile limited experiment would look for a *healing*
example at a larger multiplicity after screening out the frozen
power-of-two pairs, or find a second structural invariant. The
universal healing question and the proposed witness are already
settled negatively, so the search needs a small predeclared cap and
an exact-positive criterion: a legal path connecting two explicitly
lifted originally stranded trees. [Lucas on tree rotations](https://www.cs.princeton.edu/techreports/1986/021.pdf)

Run the independent checks with
    python3 -B sources/tool-proposals/pilots-01/pilot-brackets.py
    python3 -B sources/tool-proposals/pilots-01/pilot-knots.py

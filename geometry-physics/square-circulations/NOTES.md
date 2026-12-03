# A jump in the cube's wrapped gauge error

**Proved.** Give the edges of the ordinary three-dimensional cube phases
in \(\mathbb R/(2\pi\mathbb Z)\), with a sign change on reversal. For each
outward-oriented face the flux is the sum of its four edge phases. Suppose
each flux has angular distance at most \(b\) from zero. The largest possible
distance from a vertex gradient, measured by the largest angular error
over the edges, is
\[
 \begin{cases}
 b/2 & 0\le b<\pi/3,\\
 5\pi/12 & \pi/3\le b\le\pi.
 \end{cases}
\]
The jump occurs when the sum of the principal face fluxes first reaches
\(2\pi\). This sum divided by \(2\pi\) is the lattice monopole charge, up to
the convention for signs. [DeGrand and Toussaint](https://doi.org/10.1103/PhysRevD.22.2478)

The [one-page figure](phase_error.pdf) shows the jump. The [refined-sphere theorem](spheres.md) takes the threshold down to arbitrarily small angles, and the [real-valued calculation](real.md) gives an exact criterion with different error budgets in different directions.

## Face lifts and cycle bounds

Use units of \(\pi\) for the proof, so phases have period 2. Write \(B=b/\pi\).
Choose representatives \(f_1,\ldots,f_6\in[-B,B]\) and let
\(q=\sum_i f_i/2\). This is an integer because every oriented edge appears
twice with opposite signs in the full boundary. Representatives \(1\)
and \(-1\) of the same endpoint phase may be interchanged.

The distance to a gradient is at most \(r\) if and only if there are real
face lifts \(g_i=f_i+2m_i\) with \(\sum_i g_i=0\) such that
\[
 \left|\sum_{i\in S}g_i\right|\le r\,|C|
\]
for every simple edge cycle \(C\), where \(S\) is either of the face
regions bounded by \(C\). For necessity, subtract a vertex gradient and
lift the resulting edge phases to values in \([-r,r]\). Their real curls
give the \(g_i\). For sufficiency, any real zero-sum face vector \(g\)
is a curl. The dual face adjacency graph is connected and each oriented
edge curl gives opposite contributions on its two incident faces, so its
incidence columns span the zero-sum space. For an edge lift \(h\) with
this curl, the directed arc costs \(h(u,v)+r\) have no negative cycles
by the hypothesis. Shortest-path distances from a vertex give real
potentials with \(h(u,v)-r\le F(v)-F(u)\le h(u,v)+r\). Modulo 2, \(h\)
and the original edge field differ by a gradient because the face
boundaries generate the cube graph's cycle space over the integers.
Indeed, each simple cycle bounds a face region and arbitrary cycles
decompose into simple ones. The real unweighted bound has a corresponding
mod-2 filling inequality on cubes. [Dotterrer, Lemmas 3.1 and 5.2](https://arxiv.org/pdf/1202.5788)

Embedding the cube graph in the sphere shows that each simple cycle
separates two face regions, each connected by face adjacency. The cube
graph is bipartite with eight vertices, so simple cycles have length 4,
6, or 8. A region of one face has boundary length 4. A region of two
faces must have an adjacent pair and boundary length 6. For a region of
three faces, the boundary length is \(12-2a\), where \(a\) is the number
of adjacent pairs within the region. It is 6 for a triangle of faces
(one from each opposite pair) and 8 for a triple with an opposite pair.
Taking complements handles regions of four or five faces.

## Below the jump and at its onset

For \(B<1/3\), \(q=0\) and one may use the original face representatives.
A smaller region has at most one face for length 4, two or three for
length 6, and three for length 8. Its curl per edge is at most \(B/2\).
To attain \(B/2\), give three faces at a corner lift \(B\), and the three
opposite faces lift \(-B\). The separating six-cycle has total phase
\(3B\), whose distance to zero is \(3B\). Such zero-sum lifts are realized
by real edge values.

At \(B=1/3\), the six fluxes may all be \(1/3\). This face assignment is
realizable by first subtracting 2 on any one face and solving for a real
curl. Any zero-sum set of lifts must subtract at least 2 on some face,
which then has absolute curl at least \(5/3\). Four edge errors around
it must have a total absolute value at least \(5/3\). This gives the
lower bound \(5/12\) for every \(B\ge1/3\).

## Upper bound throughout the plateau

Take \(1/3\le B\le1\). A sign reversal permits \(q\ge0\). The only
case \(q=3\) has all representatives equal to 1, so switching three
of them to \(-1\) reduces to \(q=0\). We seek face bounds \(5/3\), six-cycle
bounds \(5/2\), and eight-cycle bounds \(10/3\).

**Charge zero.** Leave all faces unshifted if every triangle of faces has
absolute sum at most \(5/2\). All other cuts already meet their bounds.
Otherwise, a triangle has sum greater than \(5/2\) after a possible reversal,
and its opposite triangle has sum less than \(-5/2\). Every face in these
two triangles has the corresponding positive or negative sign with
magnitude greater than \(1/2\). At least two of each sign have magnitude
greater than \(3/4\), since the third has magnitude at most 1. Choose
an adjacent positive and negative face from these larger magnitudes.
This is possible because each positive face has only one opposite.
Subtract 2 on the chosen positive face and add 2 on the chosen negative
face. The face bounds hold.

A cut with both shifted faces on the same side has its original sum,
and the unique triangle of all positive faces and its complement both
separate the shifts. For a cut separating the shifts, take a side of at
most three faces, reversing signs in the estimate if it contains the
chosen negative face. A two-face side has sum at least \(3/4-1\) before
subtracting 2, and an eight-cycle three-face side has sum at least
\(3/4-2\). These give bounds \(9/4\) and \(13/4\), respectively. For a
six-cycle triangle containing the positive shift but omitting the
negative shift, the opposite of the negative shift must also occur
in that triangle. There are therefore at least two positive faces
in the triangle. Its original sum lies between 0 and 3, so subtracting
2 gives magnitude at most 2. The same estimates apply with signs reversed.

**Charge one.** Subtract 2 on one face. If no triangle has sum greater
than \(5/2\), choose a largest face with flux \(t\ge1/3\). For a
nonfacial cut take the side omitting the shifted face. A side of four
with sum \(S\) has \(S+t\le2+B\) and \(t\ge S/4\), giving
\(S\le4(2+B)/5\le12/5\). If there are triangles with sum greater than
\(5/2\), all their faces have flux greater than \(1/2\). At least one
face has flux at most \(1/2\) because the total is 2. Each such triangle
must contain its opposite, so choose that common face as the shifted
face, with \(t>1/2\). Any four-face side omitting it now has sum
at most \(2-t+B<5/2\).

In either choice, the shifted face magnitude is at most \(5/3\).
A nonfacial side omitting the shift and having \(k\ge2\) faces has
sum at least \(2-(6-k)B\ge-2\). Two-face sides have sum at most 2,
three-face sides of eight-cycles at most 3, and every triangle
omitting the shift has sum at most \(5/2\). This verifies all cuts.

**Charge two.** Some opposite pair has sum at least \(4/3\) since
the total is 4 and the three opposite pairs partition the faces. Each
face of that pair has flux at least \(4/3-B\ge1/3\). Subtract 2 on both.
For a nonfacial cut separating the shifts, use a side of \(k=2\) or 3.
Its original sum lies in \([4-(6-k)B,kB]\), so after subtracting 2 its
magnitude is at most 2. If a nonfacial cut keeps the shifts together,
use the side omitting both. This side has at most three faces, since
four would leave a disconnected opposite pair on the other side.
If it has three faces, these come from only two opposite pairs and
the boundary has length 8. The original sums of two or three faces
are bounded by 2 or 3, respectively. Every shifted face separately
has magnitude at most \(5/3\), completing the upper bound.

## Exact finite check

Run `python3 check_phase.py` from this folder. The checker enumerates
simple cycles directly from the graph and computes both complementary
face regions by comparing edge sets. It tries all integer face shifts
that could meet a proposed edge radius and tests the cycle inequalities
with integer arithmetic. It checks all 402,235 admissible face profiles
on the grid of multiples of \(\pi/6\), using all 28 simple cycles. It also
checks exact examples below and at the jump.

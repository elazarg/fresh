# Connected sums on designated cycles

The 25- and 28-cube splices both realize $K\mathbin{\#}L$ on a natural designated cycle in a suitably separated placement. Both splices also admit a legal placement where the two input cycles are square unknots and the output cycle is knotted. Constant additive overhead for forcing is available when each input has its cycle's coordinate orders certified by edges off the cycle. That condition survives the operation, so it gives a subadditive minimum up to an absolute constant.

## Two strands through a cube

Take ports on the two designated cycles. Name the cycle axes at both ports $x,y$. Inside each connector cube use the two $z$-edges
$$
100\longleftrightarrow101,\qquad 010\longleftrightarrow011,
$$
where $000$ is the entry and $111$ the exit. The strand entering through the $x$-splice leaves through the $y$-splice, and the other strand does the reverse. Use both strands and both $x,y$-splices at each join, and close them with the surviving path of each input cycle. This specifies one simple cycle in the abstract graph. To prescribe an oriented connected sum, choose which incoming and outgoing leg of each oriented input cycle receives the names $x,y$, accounting for the strand exchange in each cube. A signed permutation of axes with determinant $+1$ allows either assignment without changing the knot's handedness.

### A placement that gives the connected sum

Translate the chosen input placements to boxes with disjoint intervals on each axis, with the first box below the second in $z$. Flip one input's entire mark sign convention if needed. Use the [28-cube construction](simultaneous-ports.md) or the [25-cube construction](knot-spectra.md#uniform-planar-connections-for-all-witnesses). Choose a separator $z=t$ strictly between the input boxes. In the nine-leg route the middle $z$-leg, from height $c$ near the first port to height $f$ near the second, can be the sole crossing of this plane. Put any parity detour on a middle horizontal leg on the first side and keep its excursion on that side. In the twelve-leg version choose the intermediate height $W$ on the first side, so only the leg from $W$ to $f$ crosses. Take all adaptor cubes in the input neighborhoods. Choose $t$ away from subdivision corners and make the perturbations small enough that a single link box crosses the plane. Its two retained $z$-edges cross the plane once each.

The two strands in a cube are the vertical sides of a diagonal rectangle. The other two sides are chords in the entry and exit $z$-planes connecting the $x$-neighbor and the $y$-neighbor of the virtual corner. The two chords at a join lie in the same $z$-plane. Draw the two triangles from the virtual corner to its two chords. If the selected rays agree on both axes, the triangles are strictly nested by the splice width inequalities. Their difference, closed along its boundary, gives a quadrilateral between the chords. If one selected ray reverses, the triangles share an interval on the agreeing ray. Their union is a disk. In both cases the boundary consists of the two chords and the two splice intervals.

These rectangles and patches form an embedded disk between the two strands. Consecutive boxes meet in the separating face from the [geometric splice](connected-ports.md#check-the-geometric-contacts), and nonconsecutive route boxes are disjoint. When the face is normal to $z$, their rectangles meet it in disjoint nested chords. When it is normal to $x$ or $y$, they meet it in distinct vertical rails, by strict nesting on the other selected axis. A patch meets its incident rectangles only along the chords, since its height is the common end height. Patches have distinct heights. To check a patch against a rectangle in a neighboring box across the *other* end of a box supporting the patch, a $z$-normal face has the wrong height. On an $x$- or $y$-normal face, the patch can reach only its own chord endpoint. Strict nesting on the other selected axis puts the neighboring rectangle's rail at a different transverse coordinate.

At each old port make the same patch using the two old cycle rays, cut at points in a small port ball beyond any overlapping short cube rays. This ball meets only the old incident edges and can be chosen to miss all main-route boxes except the end box. The patch permits a slide to the old chord. A second slide across the triangle from that chord to the old port restores the old corner arc. If an adaptor first moves the port to its opposite corner, the same patches and its diagonal rectangle give this local replacement inside the port ball. The resulting cycle with the new port is isotopic to the input cycle by sliding across that disk. The main route can then be treated as a join of the normalized input placements.

The separator meets the main disk in a single chord. In each half-space the half-disk shows that closing the cut cycle along that chord gives the corresponding input knot. Its interior misses the surviving input path, by the port ball and route clearances. The plane compactifies to a sphere meeting the cycle in two points, so these are its connected-sum factors.

Let $R(K)$ be the minimum mark count for realizing $K$ on a designated cycle of a connected, abstractly planar signed xyz pattern. A chain of $k$ cubes adds $6k-2$ marks to the two input counts, because each of its $k+1$ joins removes two marks. Thus the 25-cube placement gives
$$
R(K\mathbin{\#}L)\le R(K)+R(L)+148.
$$
The proof applies to arbitrary input realizations.

### Stable realization count

Fix an oriented knot type $K$ with a chosen handedness. Take every summand of $K^{\# n}$ with that orientation and handedness. The port-axis assignments use only orientation-preserving changes of ambient coordinates and arrange that the directed strands continue the prescribed input traversals. The sequence $a_n=R(K^{\# n})+148$ is subadditive. Fekete's lemma gives

$$
\rho(K)=\lim_{n\to\infty}\frac{R(K^{\# n})}{n}
       =\inf_{n\ge1}\frac{R(K^{\# n})+148}{n}.
$$

For a nontrivial input knot with bridge number $b(K)$, each axis contributes at least $2b(K)$ edges to any realizing cycle. To see this, orient the cycle and use that axis as height. Ignore the flat edges temporarily and record the signs of the remaining edges in cyclic order. Slightly change the heights of the cycle vertices so each intervening chain of flat edges has monotone height when the incoming and outgoing signs agree, and exactly one extremum at a transition between opposite signs. An empty flat chain already has the indicated behavior at its vertex. Small changes preserve the knot type and the signs of the nonflat edges. The number of height maxima is the number of positive-to-negative transitions, at most half the number of nonflat edges. Every axis has a nonflat edge, since a cycle lying in a coordinate plane is unknotted. Summing the three bounds yields $R(K)\ge 6b(K)$.

Bridge number satisfies $b(K^{\# n})=n(b(K)-1)+1$. Consequently

$$
6(b(K)-1)\le \rho(K)\le R(K)+148.
$$

For the unknot $\rho=0$ because every power has a cube realization. [Schubert's bridge-number formula](https://geodesic.mathdoc.fr/item/MZ_1954__61_169462/)

## A legal knotted output from two square unknots

Here are exact witnesses for both fixed incidence patterns. The entries in each list are virtual corners $P_0,\ldots,P_{k+2}$. Box $i$ is the cube skeleton on opposite corners $P_i,P_{i+1}$. Take the first and last boxes as the two inputs, with the square in the $xy$-plane of the port as each designated cycle. Remove both copies of every interior join corner and splice like axes. Give every cube the sign convention in which its entry is positive and its exit negative. The deleted signs are opposite at each join.

Use the following base lists.

```text
A = [(0,0,0), (20,11,8), (-11,-16,12), (35,-17,-4),
     (23,-37,10), (-13,-1,-5)]

B = [(0,0,0), (27,21,16), (-12,47,-11), (-14,40,-6),
     (-8,39,-12), (1,58,-3), (-2,46,20)]
```

With zero-based indexing, subdivide $P_1P_2$ of A into 23 boxes and $P_2P_3$ of B into 25 boxes. For a subdivision of $u v$ into $m$ boxes, add corners numbered $i=1,\ldots,m-1$. Take $u+a_i(v-u)$ on the first two coordinates and $u+(i/m)(v-u)$ on the third, with $a_i=i/10000$ for even $i$ and $a_i=1-i/10000$ for odd $i$.

On each axis all virtual corner levels are distinct. At every join the two consecutive displacement vectors have the same sign on exactly one axis, and the side lengths on the other two axes are both larger in the same box. The latter check follows inside a subdivision from the common parameter $a_i$ and distinct same-parity parameters. At its two ends and at the unchanged joins, it follows by substituting the displayed coordinates. The separating face has two nested rectangles, so the splice intervals are disjoint and meet the retained edges only at their designated endpoints. Nonadjacent box skeletons have disjoint level sets, so their axis segments cannot intersect even where the boxes overlap. Each splice interval is contained in the union of the two deleted legs. The stars of a box's opposite corners are disjoint, so the local checks apply simultaneously. The shared lines are precisely the three join lines per join. Each retains two oppositely signed marks. These checks give 164 marks and 246 segments for A, and 182 marks and 273 segments for B.

For an exact knot certificate, project by $(x,y,z)\mapsto(x+2z,y+3z)$, with larger $z$ over. Start at the first input's $x$-neighbor of the deleted port. Follow the strand entering the connector through the $x$-splice, traverse the surviving square path of the last input, and return along the other strand and the first input's surviving square path. Number the undercrossings in traversal order starting at zero and let arc $i$ run from undercrossing $i$ to the next undercrossing. The over-arc indices $o_i$ and colors $c_i$ are

| Chain | $o_i$ in order | $c_i$ in order |
| --- | --- | --- |
| 25 cubes | $0,4,4,5,0,4,3$ | $0,1,0,1,2,2,0$ |
| 28 cubes | $12,6,6,6,12,12,12,6,12,12,12,4,12$ | $0,1,0,1,2,1,2,2,1,2,1,0,0$ |

The crossing data can be checked by enumerating pairs of nonadjacent projected edges. For projected starts $p,q$ and directions $v,w$, test
$$
s=\frac{\det(q-p,w)}{\det(v,w)},\qquad
r=\frac{\det(q-p,v)}{\det(v,w)}
$$
for $0<s,r<1$, then compare the interpolated heights. Both diagrams have distinct transverse interior crossings and no projected vertex at a crossing. The pairs of edge indices (under, over), in the same order as the table, are

```text
25: (0,46) (47,52) (49,53) (50,62) (51,46) (56,53) (105,51)
28: (54,13) (54,62) (54,113) (54,94) (59,1) (61,1) (61,2)
    (113,62) (113,25) (113,53) (113,1) (113,60) (114,117)
```

In both rows the congruences $c_{i-1}+c_i=2c_{o_i}\pmod3$ hold cyclically with nonconstant colors. Fox 3-colorability rules out the unknot. The end boxes in each example are already in disjoint $y$-slabs, so separating the inputs alone still permits extra knotting along the connector. The same incidence pattern also has the placement from the separating-plane proof, which gives an unknot. [Fox coloring invariant](https://arxiv.org/abs/math/0608172)

## Constant overhead when the input cycle orders are certified off the cycles

Call the order of the levels used by a cycle *certified off the cycle* if the following holds. Assign real coordinates injectively to the level labels on each axis, including cycle labels. Require the segments whose two endpoints are off the cycle to have only their intended endpoint contacts. This already implies the three orders of the cycle levels in a specified witness, each up to reversal. The definition uses only visible comparisons among edges with both endpoints retained after removing the entire cycle. The [order-locking prisms](order-gadget-prisms.md) give examples, using their preserved constraint faces and placing their connections off the cycle.

Let $F_{\mathrm{off}}(K)$ minimize marks among connected planar signed xyz patterns with such a certification and a witness of $K$ on the designated cycle. Product homeomorphisms on the axes show that this forces $K$ up to mirror. Every tame knot has an example by taking a host from the [every-knot construction](all-knots.md), pinning its cycle levels, and preserving the pinning faces in the connected construction.

Form the separated sum witness above. Consider the ordering on one axis of the union of the old cycle labels of both factors and the fresh connector labels used by the new cycle. The two old label sets have disjoint intervals in this witness. Their certified within-factor orders are available after the splice. Indeed, each deleted input port was on its designated cycle, and every old edge with both endpoints off that cycle survives and stays off the new cycle. Each old cycle level is still available, since the port shares each of its coordinate levels with at least one retained cycle neighbor.

Take a subsequence of the target order containing the following labels.

- The extreme labels of both old label sets.
- All fresh labels used by the new cycle on this axis.
- For each such fresh label, the nearest predecessor and successor in the union of the old label sets, wherever present.

Pin the middle label of each consecutive triple of this subsequence. The subsequence then has its target order up to reversal. The extreme labels align each old order with that reversal and keep the old sets in separate intervals. The chosen predecessor and successor put each fresh label in its prescribed gap. Together these comparisons recover the full target order. Make the same pins on the other two axes. The number of new pins is bounded by a constant because the chain length is fixed. This also couples the relative axis reversals of the two factors, which controls the relative handedness of a sum of chiral knots.

Add the prism networks for these pins using private labels and the slab placement. Connect the prisms along a path from an unused vertex in a connector cube, for example $001$ in an interior cube. Put the prism ports outside their constraint faces, as in the [connected locking construction](connected-ports.md#applying-the-route-to-the-locks). Both the old off-cycle subgraphs and the new constraint faces survive the attachments and remain off the new cycle. The argument therefore certifies the output's cycle orders off the cycle, allowing the construction to be iterated. It gives
$$
F_{\mathrm{off}}(K\mathbin{\#}L)\le F_{\mathrm{off}}(K)+F_{\mathrm{off}}(L)+O(1).
$$
For the unrestricted forcing minimum, the deleted port can remove edges that participated in the original force, and the two input patterns need not certify any particular order. The cube counterexamples rule out a universal preservation argument for the bare splice. Additive overhead for unrestricted forcing remains open here.

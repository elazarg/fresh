# Ten proposals about what a mathematical object can make into a unit

Three authors started without reading the previous proposals. One borrowed verbs across fields, one invented museum objects with apparently ill-typed labels, and one started from the idea that a space makes its own units. A draw from the workspace's MSC2020 PDF supplied optional subjects for the first prompt, including delay control (93C43), semigroups in automata and linguistics (20M35), sheaves (14F06), and additive questions about primes (11P32). Follow-up prompts asked the authors to change an operation when a pitch reproduced a familiar result. The following ten entries are the edited selections. The first three have separate proofs.

Subsequent investigations recovered [weld angles from controlled changes of height](pilots-08/welded-circles-lengthening.md), classified [truncated branches by their differential orders](pilots-08/branch-derivative-truncations.md), and bounded [the precision cost of fast calibration](pilots-08/ruler-noise.md). The [ink experiment](pilots-08/ink-mixtures.md) now has an exact recovery and stability theorem. There are also [bounds on spare states for three idempotents](pilots-08/projection-workspace.md) and a [sharp count for the integer rulers](pilots-08/ternary-polar.md).

## 1. What sound do several incompatible ways of gluing make?

The single-sheet question eventually produced [two periodic point sets on the real line with identical pointwise distance distributions](pilots-08/welded-circles-single-sheet-collision.md), a counterexample to a published reconstruction conjecture. It also gives two different twist menus that stay isospectral under every single-sheet test with one fixed matching of the sheets.

Take two circles of circumference $2\pi$. For each rotation in a menu, attach a fresh flat cylinder of height one between the circles, rotated by that amount at its far end. Keep all the alternative routes and erase their labels. With at least three cylinders, a surveyor can identify the seams and walk straight across each cylinder to recover the individual twists, up to changing the origins and orientation.

A listener hears exactly the multiset of **differences between twists**. For example, on a twelve-position dial use twists $\{0,1,4,6\}$ or $\{0,1,3,7\}$. Both have one pair at each of the six circular separations, but their cyclic gaps differ. The resulting spaces have identical vibration frequencies with multiplicities and different intrinsic geometries. In angular mode $m$ the seam conditions remember just the magnitude of the phasor sum $\sum_j e^{im\theta_j}$. The proof also explains how to recover those magnitudes when all the frequencies arrive together without mode labels. The pitch pair is a known example from music theory. **Question:** does slightly lengthening a single cylinder let the listener tell these particular welds apart? [Proof, spectral model and literature](pilots-08/welded-circles.md)

## 2. How hard is it to differentiate something vanishing at a point into a unit?

A finite local algebra has a precise test for the order of a linear operator: commute it successively with multiplication by arbitrary elements until every such commutator vanishes. Ask for the least differential order that can send an element with zero constant term to an element with nonzero constant term.

Over an algebraically closed field of characteristic zero, take the plane curves $y^2=sx^2$ and discard every term of degree $m$ or higher, for $m\ge3$. Each specimen has the same dimensions in every degree. For $s\ne0$ there are two distinct branches and the least order is $m$. When they coincide at $s=0$, it drops to **two**. For $m=4$, the truncated cusp $y^2=x^3$ has the same algebra to leading order as the doubled line and gives the intermediate answer **three**. This quantity is the first drop in the differential powers of the maximal ideal. **Question:** which intermediate orders occur while the entire associated graded algebra stays fixed? [Family, classification and cusp calculation](pilots-08/branch-derivatives.md)

## 3. Can two controls pass every first-order calibration and give very different reading times?

Store an unknown state in $A_N=k[x,y]/(x^2,y^N)$. The meter reads just the coefficient of $xy^{N-1}$. On fresh copies of the state one can multiply by either of two controls repeatedly, then combine the readings linearly. The cost is the longest sequence needed. The standard controls $1+x,1+y$ require depth $N$ before one can identify every state.

Change the first control to $1+x+f(y)$ where $f$ starts in degree two. Its tangent calibration is unchanged. A single monomial $f=y^b$ with $b$ near $\sqrt{N/2}$ already brings the cost down to $2\sqrt{2N}+O(1)$ over any field. In characteristic zero a truncated exponential brings it within **one operation of the dimension lower bound**. At depth $d$, two commuting controls supply at most $\binom{d+2}{2}$ independent tests for the $2N$ unknown coordinates. The remaining one-step gap and the effect of small characteristic on optimal choices of $f$ are concrete experiments. The algebraic notion of generating-set length is established. Here the controllable quantity is its dependence on higher-order calibration of a fixed instrument. [Proof and rank checker](pilots-08/ruler-depth.md)

## 4. Can an eraser leave a picture of how ink flowed?

Mix red pigment and an equal dose of eraser from the same initial site using the same doubly stochastic transport matrix. Add blue pigment of uniform density $c>0$. At each site let the eraser consume the two pigments in proportion to their local abundance. If the transported red column is $r$, the *total* pigment left at each site is exactly $c$, whatever the transport. But the total surviving **red** is
$$
F(c)=\sum_i\frac{c r_i}{c+r_i}.
$$
Against blue of density $1/2$ at each of two sites, an unmixed red dose leaves $1/3$ red. Mixing it into proportions $3/4,1/4$ leaves $7/15$. Varying $c$ recovers the unordered positive entries of the column: a distinct entry $a$ gives a pole at $-a$ whose residue is $-a^2$ times its multiplicity. This part reduces to rational-function inversion. **Experiment:** restrict the dye concentrations and measurement precision and ask how close two transport columns can be to indistinguishable even when their mixing rates are very different.

## 5. How old is a carry?

Assemble several binary integers along a binary tree. When decorated values $(a,P)$ and $(b,Q)$ merge, produce $(a+b,zP+zQ+\kappa(a,b))$, where $\kappa$ counts the column carries in that addition. Leaves start with polynomial zero. The root polynomial records how far each carry traveled through the tree. Its value at $z=1$ is always the total leaf popcount minus the final popcount, by telescoping.

The inputs $(1,1,1,6)$ and $(1,1,2,5)$ go further: they have the same sum, the same multiset of leaf popcounts, and the same number of ones in **each bit column**. Yet the last addition can generate exactly one carry only for the second population, through the split $4+5$, where $4=1+1+2$. The first population has only the splits $1+8$, $2+7$, and $3+6$, giving zero, two, and two carries. Thus carry depth retains some of the alignment of bits within leaves after the column totals have forgotten it. **Question:** for leaves with at most two set bits, which different alignments have identical distributions of root polynomials over all labeled binary trees?

## 6. Can a machine made of irreversible instructions borrow a permutation?

Use a fixed alphabet of idempotent maps on a finite set of states. Name a set $A$ of working states. A word implements a permutation if it returns all of $A$ to itself with that action. The same instructions must serve for every requested permutation; spare states can be used en route.

One construction doubles the states. An instruction sends every $a$ to a spare copy $a'$ and fixes the copies. Each of two other instructions fixes $A$ and sends $a'$ to $s_i(a)$ for one permutation generator $s_i$. These three idempotents implement the whole group generated by $s_1,s_2$. In contrast, two available idempotents can give only a cyclic return group: a last letter of any return must fix all of $A$, leaving just repeated alternating pairs as effective return words unless both letters already fix $A$. Individual factorizations of a transformation into idempotents are classical. **Question:** how many spare states does a *reusable* three-instruction machine need to implement every permutation of $n$ named states? [Howie on idempotent factorizations](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/abs/products-of-idempotents-in-finite-full-transformation-semigroups/EE74A9B8FA6A6C6570961158895437A7)

## 7. How few integer rulers can make a whole cube look like one unit?

Let $P$ be a symmetric finite set of integer vectors. Accept as rulers all integer $q$ with $|p\cdot q|\le1$ for every $p\in P$. Ask which integer vectors pass every accepted ruler. This is a lattice version of taking the polar twice. On $d$ coordinates, start with the signed coordinate vectors and the vectors $\pm(e_i+e_j)$ for $i<j$. An accepted ruler has at most one coordinate $+1$ and one $-1$, so the accepted specimens are exactly the two binary cubes $\{0,1\}^d\cup\{0,-1\}^d$.

For a power-of-two dimension a more economical population produces the entire ternary cube: use the signed rows of a Sylvester Hadamard matrix $H$ and the signed coordinate vectors. The bound $\|Hq\|_\infty\le1$ forces $\|q\|_2^2\le1$ by orthogonality. Only the zero ruler and signed coordinate rulers survive. **Question:** what is the smallest number of pairs in $P$ that forces this outcome while generating $\mathbb Z^d$ as an integer lattice? The generation condition prevents paying for few rulers by changing the ambient unit of volume.

## 8. Can the way a machine pays for effort change its unit of displacement?

Move by $\dot x=u,\ \dot y=v,\ \dot z=xv+\varepsilon w$, with $\varepsilon>0$, beginning and ending over $(x,y)=(0,0)$. Vertical displacement comes from direct effort and the signed area of a horizontal loop. At additive cost $\int(|u|+|v|+|w|)$ the least price of displacement $z$ is $\min(4\sqrt{|z|},|z|/\varepsilon)$. A rectangle maximizes the area at fixed coordinate variations, with a square optimal over aspect ratios; splitting the goal between methods minimizes a concave cost at an endpoint.

At Euclidean effort the loop prefers a circle. For $z\ge0$ its optimal area is $\max(0,z-2\pi\varepsilon^2)$: minimize $4\pi|A|+(z-A)^2/\varepsilon^2$, the squared cost. Above threshold the direct actuator supplies the same displacement however far one goes. This is Heisenberg geometry and planar isoperimetry. **Question:** if the direct gain varies across the plane, can a route become cheaper by sacrificing enclosed area to spend its direct effort in a different region?

## 9. Can an integer winding be observable only when two ports are opened together?

Build a specimen with two loop edges $a,b$ and one face imposing $2[a]=3[b]$ in first homology. Thus $[a]=3g,[b]=2g$ for a generator $g$. A cyclic-valued probe assigns values to the edges satisfying the face relation; sealing an edge forces its probe value to zero. Exposing $a$ alone reads at most the parity of $g$. Exposing $b$ alone reads at most its residue modulo three. Every separately obtained reading misses $6g$. With both edges exposed, the single probe $a\mapsto3,b\mapsto2$ modulo five already sees it.

The mechanism is relative cohomology. Writing $I(B)$ for the homology image of a sealed subcomplex, separate exposures miss $I(B_1)\cap I(B_2)$, while joint exposure misses $I(B_1\cap B_2)$ for finite complexes with all finite cyclic probes available. **Question:** on a complex where opening edges has a cost, can one predict which cheap pair of openings gives the largest gain in the rank of observable winding? The two-loop calculation is a baseline.

## 10. Who insures a whole window of Goldbach sums?

For an interval $[L,U]$, list every representation of any integer in it as a sum of two distinct odd primes. A withdrawal of a prime voids all representations using it. What is the smallest withdrawal that knocks out the whole interval? Compare this with fractional premiums $x_p\ge0$ satisfying $x_p+x_q\ge1$ for every representation. For $[8,12]$ the representation pairs are the three edges on $3,5,7$. The integral price is $2$ and the fractional price is $3/2$.

The optimization is vertex cover. Removing primes in $[L/2,U/2]$ makes the remaining representation graph bipartite: any sum in the window must use one smaller and one larger prime. Consequently the additive gap between integral and fractional prices is at most the number of central primes. **Question:** is that estimate ever sharp in order of magnitude across growing windows, or do the many shared outer representations usually remove the gap? No unproved Goldbach assertion is needed to define or compute the prices.

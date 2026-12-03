# Detecting stationary currents with calibrated static fields

Let a connected finite undirected graph support positive jump rates in both directions, with stationary law `p`. The directed stationary current is `J(x,y) = p(x)q(x,y) - p(y)q(y,x)`. It is antisymmetric and has zero divergence. Every real divergence-free current on the graph is realizable with any strictly positive `p`. Choose symmetric edge traffic `T(x,y) > |J(x,y)|/2` and set `p(x)q(x,y) = T(x,y) + J(x,y)/2`.

For a static field `h f`, calibrate the rates by
```
q_h(x,y) = q(x,y) exp[h(f(y)-f(x))/2].
g_h(x) = p(x) exp[h f(x)] / Z_h.
```
Write `p_h` for the actual stationary law. At each vertex, the candidate Gibbs law `g_h` has outward divergence
```
exp[h f(x)] / Z_h * sum_y J(x,y) exp[h(f(y)-f(x))/2].
```
In finite dimension the rates and both laws are analytic near zero. Because the generator at zero is invertible on the space of signed laws of total mass zero, `p_h` and `g_h` agree through Taylor order `r` exactly when
```
sum_y J(x,y) (f(y)-f(x))^k = 0    for all x and 0 <= k <= r.
```
One can apply the generator to the leading Taylor coefficient of the difference to see this. The test observes the full stationary distribution, including its response at each vertex.

## Full response and the invisible cycle space

Color each vertex by its value of `f`. Distinct exponentials in the divergence formula are linearly independent, so agreement on an interval holds exactly when the current from each vertex sums to zero separately over each neighbor color. For each unordered pair of colors, retain just the edges between those colors. Include equal pairs, which retain only edges within that color. The condition is that each restricted current belongs to the cycle space of its own graph. Edge sets partition the original graph, hence the invisible-current space is the direct sum of those cycle spaces. Its dimension is the sum of `edges - vertices + components` over the color pairs. An invisible nonzero current exists exactly when one of the retained graphs contains a cycle. The argument also works for a vector of fields with jointly variable amplitudes, using the vector of vertex values as the color.

For the binary cube and the uniform occupancy field, the retained graphs are the inclusions between levels `k` and `k+1`, for `k=0,...,n-1`. Each is connected, since any two `k`-sets are joined by exchanging one element at a time through a common upper neighbor. Thus the invisible dimension is `n 2^(n-1) - 2(2^n - 1) + n`. For three sites it is one, supported on the hexagon
`100 → 110 → 010 → 011 → 001 → 101 → 100`. Give the displayed directions rate
`1+ε`, their reverses `1-ε`, and the other edges rate one, where `0<ε<1`.
The baseline stationary law is uniform. Its full tilted law agrees with the Gibbs
law for every uniform occupancy field. The hexagon affinity, the log of the
product of the forward rates divided by the product of their reverses, is
`6 log[(1+ε)/(1-ε)]` and diverges as `ε` approaches one. The calibrated field
leaves every cycle affinity unchanged because the field increments telescope. The dimension already holds at first order because each local displacement is either +1 or -1.

## One nonuniform field on the binary cube

Take `f(x) = sum_i b_i x_i` with nonzero, pairwise distinct absolute weights. For vertex `x` set `s_i = 1-2x_i` and `v_i = b_i s_i`, the field increment on the edge flipping bit `i`. The first `n-1` derivatives together with stationarity give a Vandermonde system with the `n` distinct nodes `v_i` at every vertex. It forces all currents to vanish.

For `n >= 2` the `(n-1)`st order is necessary. Define
```
D(x) = product_{i<j} (v_i-v_j)
a(x) = (product_i s_i) D(x)
J(x,x^i) = a(x) / product_{j != i} (v_i-v_j).
```
In the quotient, every factor involving `v_i` cancels, up to a constant sign fixed by `i`. Flipping bit `i` therefore changes only the parity sign, so this is an antisymmetric current. Lagrange interpolation of the polynomial `t^k` on the nodes `v_i`, comparing coefficients of `t^(n-1)`, gives zero for its local moment whenever `0 <= k <= n-2`. The current is nonzero on every edge. At order `n-2` each vertex moment matrix has nullity one. Antisymmetry fixes the relative coefficients of these one-dimensional local vectors across each edge, so connectedness makes the invisible space exactly one-dimensional.

## First order with several additive probe directions

For binary single-site dynamics, `n-1` coordinate probes suffice. Each coordinate probe isolates its own edge current at every vertex. Zero divergence supplies the final edge.

No collection of `m <= n-2` additive probes can suffice, including probes with arbitrary real spatial weights. Let `B` span their weight vectors. Choose a nonzero skew matrix `A` vanishing on `B`, for example the wedge of two independent vectors in its orthogonal complement. Set
```
J(x,x^i) = s_i sum_j A_ij s_j.
```
The zero diagonal gives edge antisymmetry, and skew symmetry gives zero divergence. For a probe vector `b`, its first moment is `b^T A s`, which vanishes. The current is nonzero for some sign vector since sign vectors span the ambient space. This threshold pertains to additive probes. Arbitrary nonlinear observables can change the minimum.

## Mixed Taylor response and minimum current support

Apply `m` independently variable additive fields with site vectors
`b_i ∈ R^m`, so `f(x) = sum_i x_i b_i`. Retain all mixed derivatives of
total order at most `r`. There are `K = binom(m+r,r)` monomials in
the local moment tests, including the constant. Write `M(z)` for their
column of evaluations at `z`. At each vertex the tests require the current
vector to lie in the kernel of the matrix with columns `M(s_i b_i)`.

For generic choices of the site vectors, any set of at most `K` columns
is independent, simultaneously at all vertices. To see this, the evaluations
`M(z)` span the feature space, since a linear functional vanishing on
all of them would give an identically zero polynomial. For each subset
of sites and assigned signs, one can therefore choose the vectors so
the corresponding columns are independent. Some minor is a nonzero
polynomial in the site vectors. The finitely many minor conditions hold
simultaneously on a dense open set. Consequently, `K >= n` is
sufficient to detect every current for generic site vectors.

If `K < n`, take any subcube on exactly `K+1` free sites. Order
those sites and define a current on the edges of the subcube by
```
J(x,x^i) = (product of signs on the free sites)
           * (-1)^(position of i)
           * det(matrix of M(s_j b_j) for the free sites j != i).
```
Set all other edge currents to zero. At each vertex the signed minors
lie in the local kernel by cofactor expansion. Flipping site `i`
changes the parity factor and leaves the minor unchanged, yielding
antisymmetry. Every edge of the subcube carries a nonzero current for
generic site vectors. Its degrees of freedom consist of one overall
scale, since the local kernels are one-dimensional and antisymmetry
propagates the scale through the connected subcube. No choice of
site vectors can detect every current when `K < n`. Approximate any
nongeneric choice by generic ones and take a convergent subsequence of
the corresponding unit-normalized invisible currents on a fixed
subcube. The moment equations depend continuously on the site vectors.

For generic vectors every active vertex of an invisible current has
at least `K+1` incident edges with nonzero current. Simon's lemma applied
to the induced subgraph on the active vertices therefore gives at least
`2^(K+1)` active vertices and at least `(K+1) 2^K` active edges by degree
counting. The cofactor construction attains both bounds. Equality forces
the active vertices to form a `(K+1)`-dimensional subcube and every one of
its edges to be active. The gap theorem further gives at least
`3 * 2^K` active vertices for any larger support. [Ambainis and Vihrovs,
Size of Sets with Small Sensitivity](https://arxiv.org/abs/1406.0073)

The feasibility construction also allows a finite-order invisible current
to have an arbitrarily large cycle affinity. Orient each nonzero edge
along the current. A directed cycle exists by conservation. On one edge
of that cycle, let the symmetric traffic decrease toward half the
current magnitude while keeping the current fixed. Its reverse rate
approaches zero and its log-rate ratio tends to infinity. Keep the
traffic fixed on all other edges. The invisibility tests depend only on
the fixed current. Under symmetric calibration the field adds a
telescoping difference to the log-rate ratios, leaving the affinity
unchanged.

## Rate-ratio calibration

Knowing only how forward-to-reverse rate ratios change admits the same Gibbs response in every direction for every baseline chain. Set `q_h(x,y) = q(x,y) exp[-h f(x)]`. The rate ratio acquires the same factor `exp[h(f(y)-f(x))]` as in the symmetric calibration, and `g_h(x)q_h(x,y)=p(x)q(x,y)/Z_h`. It follows that `g_h` is stationary and all baseline currents persist, up to common scaling.

## Literature

The symmetric potential perturbation is standard in nonequilibrium response theory. The sources below supply that perturbation and its interpretation. A targeted search did not find the cycle-space formula or the cube thresholds stated here.

- [Baiesi, Maes, and Wynants, Nonequilibrium Linear Response for Markov Dynamics I](https://arxiv.org/abs/0909.5306)
- [Maes and Wynants, On a Response Formula and Its Interpretation](https://math-mprf.org/journal/articles/id1201/)
- [Maes, Response Theory: A Trajectory-Based Approach](https://arxiv.org/abs/2005.10503)

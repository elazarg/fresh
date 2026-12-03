# How long a graph's high-order heat kernel stays negative

The triangular prism has a negative high-order heat kernel entry
whose last negative time is of order `α·3^(−α)`, although none
of its individual modes has that decay time. The extra factor
comes from cancellation of slower modes on a pair of vertices.
The Laplacian spectrum alone cannot determine even the exponential
scale of the last negative time. Two explicit unweighted graphs
on 14 vertices below have the same spectrum and different scales.

## Entrywise and uniform times

Take the combinatorial Laplacian `L` of a fixed finite connected
undirected graph, with positive weights on edges if desired.
The eigenvalues here are dimensionless; time is the parameter
of `K_α(t)=exp(−tL^α)` for a real order `α>0`. Rescaling
`L` by a positive constant `c` divides every displayed time
by `c^α`. Let `0=λ₀<λ₁<...<λ_m` be the distinct eigenvalues,
`E_j` their orthogonal spectral projections, and
`P_j=E₀+...+E_j`. Thus `P₀(x,y)=1/|V|` and `P_m=I`.

For a fixed ordered pair of vertices define `T_α(x,y)` as
the supremum of the times at which `K_α(t)(x,y)<0`, with value
zero if there are none. The uniform nonnegativity time is the
maximum over pairs. Each time is finite since the kernel converges
to `P₀`. If some entry was negative, continuity implies it is
zero at its last negative time. An isolated zero can occur later,
so the infimum for eventual *strict* positivity need not be the
same. The bracketing proof below gives the same asymptotics for
both infima, without assuming a unique zero.

Fix an entry and abbreviate `p_j=P_j(x,y)`. If all `p_j≥0`,
then the entry is strictly positive for all `t>0` and all `α>0`.
Otherwise let `k` be the first index with `p_k<0`, and let `j`
be the last index less than `k` with `p_j>0`. As `α→∞`, the
entrywise last negative time satisfies
```
If j=k−1:
  λ_k^α T_α → log(1 + |p_k|/p_j).

If j<k−1, put a=log(λ_k/λ_(j+1))>0:
  λ_k^α T_α = α a − log α + log(|p_k|/(p_j a)) + o(1).
```
For the uniform time, the smallest first-bad index among entries
determines the exponential scale. Among entries at that index,
those with a zero immediately preceding it dominate any without
a zero. For the remaining comparison, take the maximum of the
displayed expansions.

## Proof, including later times

Write `r_i=λ_i^α` and take `r_(m+1)=+∞`. For `t>0`,
summation by parts gives the nonnegative-coefficient expansion
```
K_α(t)=Σ_{i=0}^m (exp(−t r_i) − exp(−t r_(i+1))) P_i.
```
The coefficient of `P₀` is strictly positive. In the first-bad
case, put `s=t r_k` and divide the entry by `exp(−t r_k)`.
It becomes
```
p_k + Σ_{i<k} p_i (exp[t(r_k−r_i)] − exp[t(r_k−r_(i+1))])
    + O(exp[−t(r_(k+1)−r_k)]).
```
The error bound is uniform over `t>0` with a fixed finite constant
from the projections, and decreases with `t`. Each summand
before the first-bad index is nonnegative and nondecreasing in
time: both growth exponents are nonnegative and the first is at
least as large as the second. Thus a strict positive margin over
the error envelope at a bracketing time proves positivity at
every later time, even if earlier crossings are present.

If `j=k−1`, at fixed `s>0` the normalized lower sum tends to
`p_j(exp(s)−1)` while the error vanishes. Bracketing the unique zero
of this limit proves the first formula. Otherwise set
`s=α a−log α+c` with fixed `c`. For the last positive lower term,
`t r_(j+1)=s exp(−α a)`, and
`r_j/r_(j+1)→0`. Its normalized contribution tends to
`p_j a exp(c)`. All earlier terms vanish, since they have an
additional exponentially small ratio of eigenvalue powers.
The higher error also vanishes. Bracketing
`p_j a exp(c)−|p_k|` proves the second formula.

## An unweighted six-vertex example

The triangular prism is the Cartesian product `K₂□K₃`.
Its distinct eigenvalues are `0,2,3,5`. The projection `P₁`
averages separately within the two triangles. At a pair in
different triangles with different triangle labels, its value
is zero. At such a pair `p₀=1/6` and `p₂=−1/6`. All other
entries have nonnegative cumulative projections. The exact
kernel entry at this pair is
```
[1 − exp(−t·2^α) − exp(−t·3^α) + exp(−t·5^α)] / 6.
```
Consequently the uniform time on this graph is
```
T_α = 3^(−α) [α log(3/2) − log α − log log(3/2) + o(1)].
```

## Two simple graphs with identical Laplacian spectra

Use layers A and B with labels 0 through 6, joined by matching
edges between equal labels. In A, the vertices 3, 4, 5, 6 form a
clique. The independent vertices 0, 1, 2 have neighbors
`{3,4,5}`, `{3,4,6}`, `{3,5,6}` respectively. In B all vertices
except 3 form a clique, and vertex 3 has neighbors `{0,1,2}`.
Their two layer Laplacian characteristic polynomials are
```
x(x−7)(x−5)(x²−9x+17)²
x(x−7)³(x−6)²(x−3).
```
Both layer gaps exceed two. The full graph has simple first
nonzero eigenvalue two, with eigenvector +1 on A and −1 on B.
Indeed the matching contributes eigenvalue two to this vector,
and any vector with zero mean separately in both layers has
Rayleigh quotient greater than two from the layer Laplacians
alone. Write `λ₂>2` for the next eigenvalue.

Its `P₁` is the averaging projection within layers. The cross
block of `E₂` is nonzero: otherwise the eigenspace would split
by layer, giving a nonzero eigenvector wholly supported in one
layer. The other layer's eigenvector equation rules this out
because the cross block of `L` is minus the identity. Since all
vectors in this eigenspace have zero mean on both layers, the
cross block of `E₂` has zero row and column sums. Some entry is
therefore negative, giving `p₁=0,p₂<0`. The uniform last
negative time is asymptotic to
`α log(λ₂/2) λ₂^(−α)`.

Now perform Godsil–McKay switching on
`S={A0,A1,A2,B3}`. This set is independent, its four vertices
all have degree four, and the external vertices have 0, 2, or 4
neighbors in it. Among the six external vertices with two
neighbors in `S`, each member of `S` sees exactly three.
Replace the two neighbors of each of those six by the other
two. Degrees are unchanged and the adjacency conjugation is
the orthogonal matrix `J₄/2−I₄` on `S`, identity off `S`.
The degree matrix commutes with it, so this also conjugates the
Laplacian. [Godsil and McKay, Constructing Cospectral Graphs](https://users.cecs.anu.edu.au/~bdm/papers/GodsilMcKayCospectral.pdf)

The same conjugation changes the eigenvector on `S` from
`(1,1,1,−1)` to `(0,0,0,2)`. Its squared norm remains 14.
Off `S` it stays ±1, so the minimum entry of the new `P₁`
is `−1/14`. The switched graph's uniform time is asymptotic
to `log(2) 2^(−α)`, exponentially larger than that of the
first graph.

## When every order stays positive

The expansion proves all-time positivity for all orders if
all the cumulative projections are entrywise nonnegative.
The condition is also necessary. For adjacent positive distinct
eigenvalues, at `t=(λ_j λ_(j+1))^(−α/2)` the kernel converges
to `P_j`, by separating the two adjacent decay scales.
Each nonnegative `P_j` is symmetric, idempotent and stochastic.
On each connected block of its positive support, the fixed
space consists of constants by the finite maximum principle.
It is consequently the uniform averaging projection within
that block. Thus the projections are exactly a sequence of
averaging projections on refining partitions. In particular an
unweighted connected graph with this property must be complete.
Indeed `L=λ_m I−λ₁ P₀−Σ_{i=1}^{m−1}(λ_(i+1)−λ_i) P_i`
has strictly negative off-diagonal entries. Weighted matrices
from nested partitions provide further examples.

The all-order condition belongs to the theory of matrices whose
powers are Z-matrices and to the related Soules-basis constructions.
Graph bilaplacians already provide the classical distinction between
full-time and eventual positivity, and powers in `(0,1)` belong
to the established positive fractional graph Laplacians. The retained
result is the large-order last-negative-time formula and its examples.
The targeted search did not establish priority for this asymptotic
or the cospectral separation. [Gregorio and Mugnolo, Bi-Laplacians on
Graphs and Networks](https://arxiv.org/abs/1712.07370),
[Riascos and Mateos, Fractional Dynamics on Networks](https://doi.org/10.1103/PhysRevE.90.032809),
[Daners, Glück, and Kennedy, Eventually and Asymptotically Positive
Semigroups](https://arxiv.org/abs/1511.05294),
[Friedland, Hershkowitz, and Schneider, Matrices Whose Powers Are
M-Matrices or Z-Matrices](https://people.math.wisc.edu/hans/paper_archive/other_papers/hs075.pdf),
[Devriendt, Lambiotte, and Van Mieghem, Constructing Laplacian
Matrices with Soules Vectors](https://arxiv.org/abs/1909.11282).

## PDF draw and alternatives

Used `pdftotext -layout`, split at form-feed pages and parsed
line-leading leaves with the common round-five regular expression
`^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)`, excluding terminal 99.
The pool was 4,969 leaves across 63 families.
`random.Random("msc2020-sixth-basalt")` samples eight sorted
two-digit families, then chooses a leaf from the sorted leaves
within each family in that order with the same generator.

| Physical page | Code | Description |
|---|---|---|
| 180 | 70E50 | Stability problems in rigid body dynamics |
| 95 | 35K91 | Semilinear parabolic equations with Laplacian, bi-Laplacian or poly-Laplacian |
| 43 | 16E30 | Homological functors on modules (Tor, Ext, etc.) in associative algebras |
| 13 | 05C75 | Structural characterization of families of graphs |
| 82 | 33C90 | Applications of hypergeometric functions |
| 138 | 52C35 | Arrangements of points, flats, hyperplanes (aspects of discrete geometry) [See also 14N20, 32S22] |
| 158 | 58J10 | Differential complexes [See also 35Nxx]; elliptic complexes |
| 113 | 42B15 | Multipliers for harmonic analysis in several variables |

The retained crossing transfers high-order heat multipliers to a
graph structural question. Another trial asked whether ordering
inertia eigenvalues as chambers in a hyperplane arrangement gives
a new stabilization rule for a torque-free rigid body. Away from
the equality planes this reproduces the classical intermediate-axis
criterion; a control torque changes the dynamics and needs its own
hypotheses. A third crossing tried transferring graph heat through
the differential complex to remove cycle obstructions. The formal
intertwining of the differential with its two Hodge Laplacians
immediately shows that harmonic cohomology survives unchanged.
No new topological obstruction appears in that formulation.
[Bloch and Marsden, Stabilization of Rigid Body Dynamics by the
Energy–Casimir Method](https://authors.library.caltech.edu/records/b8pce-f4p80),
[Eckmann, Harmonische Funktionen und Randwertaufgaben in einem
Komplex](https://doi.org/10.1007/BF02566245).

Run the exact graph certificates and numerical prism sign checks with
`.venv/bin/python -B geometry-physics/polyharmonic-sign-time/check.py`.

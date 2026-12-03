# A matrix fluid can stop moving before its wave numbers wrap

The toroidal Euler–Zeitlin model replaces the Fourier Poisson coefficient $k\wedge l$ by a sine and adds wave numbers modulo the matrix size $N$. A continuum vorticity field can become an exact stationary matrix state even when none of its output wave numbers wrap. The first such failure is at Euclidean Fourier radius asymptotic to $\sqrt N$, far below the wrap scale $N/4$. At every odd square $N\ge25$, the first false equilibrium occurs at exactly $\sqrt{N+1}$. Below this threshold, a stronger statement holds: every real matrix trajectory whose support remains confined to the low-frequency disk over an open time interval is stationary and represents a genuine trigonometric Euler equilibrium.

## A fixed comparison model

Let $N\ge3$ be odd, with centered representatives $K_N=\{-(N-1)/2,\ldots,(N-1)/2\}^2$ for $(\mathbb Z/N)^2$. Fix zero mean, real vorticity, and the usual inverse Laplacian weight $|k|^{-2}$ for the nonzero centered modes. Reality means $\omega_{-k}=\overline{\omega_k}$. Write $k\wedge l=k_1l_2-k_2l_1$ and $s_N(d)=(N/2\pi)\sin(2\pi d/N)$. Up to a fixed overall nonzero time normalization, the coefficient at $m$ of the matrix evolution is
$$
 \sum_{\substack{k,l\ne0\\k+l\equiv m\pmod N}}
 s_N(k\wedge l)\bigl(|k|^{-2}-|l|^{-2}\bigr)\omega_k\omega_l.
$$
The ordered terms for $k,l$ and $l,k$ agree. The ordinary Euler equation has exact integer output sum and $k\wedge l$ in place of $s_N(k\wedge l)$. This compares a matrix state with the ordinary trigonometric polynomial having exactly its centered Fourier coefficients. Since $N$ is odd, $s_N(d)=0$ exactly when $N\mid d$. [Zeitlin’s original finite model](https://doi.org/10.1016/0167-2789(91)90152-Y), [explicit torus conventions in Worthington, Dullin and Marangell](https://arxiv.org/abs/1505.01667).

A *false equilibrium* is a real matrix equilibrium whose continuum trigonometric polynomial is not a steady Euler vorticity. Let $R_N$ be the least Euclidean support radius of such a state, taking $R_N=\infty$ if none exists. There are finitely many possible radii for fixed $N$.

## The low-frequency obstruction

First suppose $4R<N$, and that no two nonzero integer vectors of length at most $R$ satisfy
$$
 |k|\ne |l|,\qquad k\wedge l\ne0,\qquad N\mid k\wedge l .
 \tag{1}
$$
Then every real trajectory confined to this disk on an open time interval is stationary and is also a continuum steady flow.

Indeed, two sums of pairs of modes in the disk can have the same residue only if they are equal as integer vectors. Their difference has length at most $4R<N$, whereas any nonzero vector in $N\mathbb Z^2$ has length at least $N$. The same reasoning, with $3R<N$, applies to comparing a pair sum with a single mode, and with $2R<N$ to comparing it with zero. Thus output wrapping cannot cause collisions in this particular calculation.

A pair of vectors is classically nondegenerate if it is nonparallel and the lengths differ. Under the no-pair assumption (1), its matrix interaction coefficient is nonzero. Every classically degenerate pair has zero matrix coefficient too. Now use the elementary support lemma from the proof of Theorem 5.1 of Elgindi, Hu and Šverák. A finite symmetric nonzero planar wave-number set that is neither on a line through zero nor on a circle centered at zero has an integer point outside the support that is the sum of exactly one unordered nondegenerate pair. [Elgindi, Hu and Šverák, statement (*) in the proof of Theorem 5.1](https://arxiv.org/pdf/1511.02530).

Take the union of the actually active supports on the time interval. The matrix ODE has polynomial right-hand side, so its trajectories are analytic. At a generic time every coefficient of this finite union is nonzero. If that union were nondegenerate, the support lemma would select an outside component whose derivative has exactly one nonzero unordered interaction and therefore cannot vanish. The component is outside the union even after reduction modulo $N$, a contradiction. The support must lie on a line or circle, on which every interaction vanishes for both equations.

When $R\le\sqrt N$, Cauchy–Schwarz for the parallelogram area gives $|k\wedge l|\le |k||l|\le N$. Equality forces perpendicular vectors of the same length $\sqrt N$, so cannot give (1). For odd $N\ge17$, $4\sqrt N<N$. This proves confinement rigidity through $\sqrt N$.

## The first false equilibrium is an arithmetic pair

If (1) holds for some pair of centered vectors $k,l$, the vorticity $\cos(k\cdot x)+\cos(l\cdot x)$ is a matrix equilibrium. Every pair of its modes is parallel, equal length, or has determinant $\pm k\wedge l$. The ordinary coefficient at $k+l$ is nonzero because this sum has just one contributing unordered pair. In particular, whenever the smallest radius of a pair satisfying (1) lies below $N/4$, it equals $R_N$. The lower bound holds for arbitrary real supports and coefficients, not only for two waves.

For an odd square $N=m^2\ge25$, take $k=(m,0)$ and $l=(1,m)$. Their determinant is $N$; their squared lengths are $N,N+1$. In particular $N=25$ gives $k=(5,0),l=(1,5)$ and an ordinary interaction at $(6,5)$, with nonzero basic coefficient $25(1/25-1/26)=1/26$ before the Fourier amplitudes and ordered-pair normalization. The matrix interaction vanishes. All four input modes and all their pair sums fit inside centered representatives at $N=25$. No false equilibrium has smaller radius because the squared radius of any lattice support is an integer and every radius through $\sqrt N$ is rigid. Therefore $R_N=\sqrt{N+1}$ for these odd squares.

The square arithmetic is forced as long as the radius is below the no-collision bound. At radius $\sqrt{N+1}$, a pair satisfying (1) must have determinant of absolute value $N$. Since its squared lengths are distinct, both at most $N+1$, and their product is at least $N^2$, they are $N$ and $N+1$. Then
$$
 (k\cdot l)^2=|k|^2|l|^2-(k\wedge l)^2=N.
$$
Thus nonsquare odd dimensions cannot attain $\sqrt{N+1}$ as their first false radius in this range.

For every sufficiently large odd $N$, put
$$
 m=\lceil\sqrt N\rceil,\quad
 a=\lfloor\sqrt{m^2-N}\rfloor,\quad r=m^2-N-a^2 .
$$
For a nonsquare $N$, $a\ge1$, $0\le r\le2a$, and $a<m$. The vectors
$$
 k=(m+a,1),\qquad l=(r,m-a)
$$
have determinant $N$ and unequal squared lengths, because $|k|^2-|l|^2=4ma+1-r^2>0$. Both have radius at most $\sqrt{(m+a)^2+1}=\sqrt N+O(N^{1/4})$, and hence fall below $N/4$ for odd $N\ge65$: then $a\le m/2$ follows from $m^2-N\le2m-2$, and $1.5\sqrt N+2.5<N/4$. Combine this with the universal lower bound to obtain $R_N/\sqrt N\to1$ through **all** odd $N$. This does not require an infinite sequence of primes with any special arithmetic form.

The distinction is between a zero interaction coefficient and a collision of output modes. In the displayed square examples no output mode actually wraps. The false stationary vorticity occurs because a root-of-unity coefficient has become zero at an integer parallelogram area $N$. The cited model and nondegenerate-pair lemma are known; the comparison above uses both to locate the first possible discrepancy in exact dynamics. The targeted search did not establish priority for this threshold.

### Size of the missed continuum interaction

For a newly silent classical pair at $R=(1+o(1))\sqrt N$, its determinant has absolute value $N$ for large $N$. Both squared lengths lie in $[N^2/R^2,R^2]$. The size of the missed ordinary multiplier before Fourier amplitudes is at most $R^2/N-N/R^2$, which tends to zero. At the first square-order example it is exactly $1/(N+1)$.

A fixed factor larger in radius can hide a nonvanishing interaction at fixed cosine amplitude. For any fixed $C>1$ and odd $m\to\infty$, choose $N=m^2$, $k=(m,0)$ and $l=(\lfloor m\sqrt{C^2-1}\rfloor,m)$. Again the determinant is $N$, and the radius is at most $C\sqrt N$, below the wrap scale for large enough $N$. The missed ordinary multiplier at $k+l$ tends to $1-C^{-2}$. For example, $l=(m,m)$ gives exactly $1/2$ before amplitudes and ordered-pair normalization. This compares instantaneous coefficients.

## Draw and other crossings

The retained transfer combines the fluid equation (76A02) with a root-of-unity deformation suggested by $q$-calculus (05A30). One initial guess was that modular addition would be the first cause of a false equilibrium. The $N=25$ witness falsifies that guess before any spectrum reaches the wrap scale.

Two other crossings were set aside. Applying torsion theory (13D30) to Kelvin periods in ordinary embedded fluid domains led back to torsion-free first homology and the standard real-period versus flat-character distinction on abstract manifolds. Applying a braid relation to reversible two-site fluid exchanges led toward the known stochastic Hecke generators. Even the three-site one-particle sector disproves ordinary equal-parameter braid invariance for a strictly positive two-site $01\leftrightarrow10$ exchange. If the leftward and rightward move probabilities are $p,r$ and the particle starts at the left end, the two braid orderings give return probabilities differing by $-r(1-r)(1-p)$. [Bufetov on stochastic Hecke walks](https://arxiv.org/abs/2003.02730).

The draw used `pdftotext -layout msc2020.pdf -`, split on form feeds. On each physical page, extract code and label with multiline regex `^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)` and discard codes ending in `99`. This gives 4,969 codes across 63 two-digit families. Initialize Python `random.Random("msc2020-sixth-opaline")`, sample eight of the sorted two-digit families without replacement, then choose one code from the sorted entries of each sampled family with the same generator. These are the unchanged outcomes and 1-based PDF page indices.

| Code | Page | Description |
|---|---:|---|
| 28A12 | 67 | Contents, measures, outer measures, capacities |
| 05A30 | 12 | q-calculus and related topics [See also 33Dxx] |
| 46M05 | 123 | Tensor products in functional analysis [See also 46A32, 46B28, 47A80] |
| 86A04 | 206 | General questions in geophysics |
| 13D30 | 31 | Torsion theory for commutative rings [See also 13C12, 18E40] |
| 08C20 | 17 | Natural dualities for classes of algebras [See also 06E15, 18A40, 22A30] |
| 76A02 | 188 | Foundations of fluid mechanics |
| 26D07 | 66 | Inequalities involving other types of functions |

Run `python3 geometry-physics/sine-euler-threshold/check.py` for exact pair searches at 89 odd orders, exhaustive checks on 64 low-mode symmetric supports, and rational checks of the missed interaction.

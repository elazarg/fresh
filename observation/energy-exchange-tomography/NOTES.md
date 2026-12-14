# Recovering finite heat-exchange weights from tilted means

Two systems have energy levels $0,\ldots,a$ and $0,\ldots,b$, with $1\le a\le b$, and unknown positive real level weights $A_i,B_j$. At a chosen integer total energy $s$ and real price $p$, observe the exact equilibrium mean of the first system's energy. Its allocation law is
$$
 P_{s,p}(i)=\frac{A_iB_{s-i}e^{pi}}{\sum_{k\in I_s} A_kB_{s-k}e^{pk}},
 \qquad I_s=\{\max(0,s-b),\ldots,\min(a,s)\}.
$$
The price is a stipulated dimensionless field conjugate to the first energy. For example, in units with $k_B=1$, this law maximizes negative relative entropy with respect to the normalized unpriced shell law plus $p$ times mean energy. The model counts queries to an exact-mean oracle.

**Theorem.** A fixed design attains both the minimum $a+b-1$ scalar mean observations and the minimum $\lceil(a+b-1)/a\rceil$ distinct informative totals. It recovers all observationally identifiable information. The exact ambiguity is
$$
 A_i\mapsto c_Ae^{\lambda i}A_i,\qquad B_j\mapsto c_Be^{\lambda j}B_j
$$
for positive $c_A,c_B$ and real $\lambda$. Both lower bounds also hold for deterministic adaptive exact-mean queries. A total is informative if it admits at least two allocations, which here means $1\le s\le a+b-1$.

## Recovering the weights on one shell

Let $E_0<\cdots<E_{m-1}$ be known real energies with positive weights $w_r$. Write $g(p)=\sum_r w_r e^{E_r p}$. The observed tilted mean is $g'/g$. For $m\ge 2$, **any** $m-1$ distinct prices determine the weights up to scale. With fewer prices the mean equations are homogeneous linear constraints on the $m$ weights. Their nullspace has dimension at least two, so a positive solution can be perturbed while retaining positivity and all those means.

To prove sufficiency, set $h_r=e^{E_r p}$. For $1\le k\le m-1$, the Wronskian $W(g,h_0,\ldots,h_{k-1})$ is nonzero everywhere. Expand its first column using $g=\sum_r w_r h_r$. Terms with $r<k$ vanish by repeated columns. Every remaining term has sign $(-1)^k$, since moving $h_r$ to the end leaves an exponential Vandermonde with increasing exponents. Dividing every column by $g$ multiplies the Wronskian by $g^{-(k+1)}$, by the product rule and triangular row operations. Expanding the new first column, corresponding to the constant function $1$, leaves $W((h_0/g)',\ldots,(h_{k-1}/g)')$. Thus the leading Wronskians of this derivative basis are all nonzero.

For any smooth basis with nonvanishing leading Wronskians, a nonzero combination of its first $d$ functions has at most $d-1$ distinct zeros. Induct by dividing by the first function, which is nowhere zero, and differentiating. The derivative basis again has nonvanishing leading Wronskians by the same Wronskian identity. Rolle's theorem finishes the induction, with the constant quotient case immediate. Since $g,h_0,\ldots,h_{m-2}$ span all $m$ exponentials, this bounds the distinct zeros of $(f/g)'$ by $m-2$ unless it is identically zero, for any sum $f$ using the same exponents. Equality of the tilted means of positive $f,g$ is equivalent to $(f/g)'=0$. At $m-1$ distinct prices this forces $f/g$ to be constant.

For reconstruction, solve
$$
 \sum_r (E_r-\mu(p))e^{p E_r} w_r=0
$$
at the selected prices together with $\sum_r w_r=1$. The unique positive solution implies uniqueness over all real vectors with that normalization. A second real solution could be interpolated with the true one to produce another positive solution.

## The optimal joint design

Let $x_i=\log(A_{i+1}/A_i)$ for $0\le i<a$, and $y_j=\log(B_{j+1}/B_j)$ for $0\le j<b$. A shell indexed by $t=s-1$ gives the adjacent log-weight ratios $x_i-y_j$ for $i+j=t$. Interpret each contrast as an edge of a bipartite graph on the increments. The recovered contrasts determine increments up to an additive constant on each component. Integrating the increments gives the stated ambiguity when the graph is connected. The full set of informative shells contains every possible edge.

Choose the diagonals $t=a-1$ and those in $a,2a,3a,\ldots$ with $t\le a+b-2$. The first diagonal pairs every left vertex with one of $y_0,\ldots,y_{a-1}$. The $t=a$ edges connect consecutive pairs, with a final leaf $y_a$ if $b>a$. Thus these diagonals form a path through all left vertices and the first $\min(b,a+1)$ right vertices. For $t=ka$ with $k\ge 2$, the right indices are $(k-1)a+1,\ldots,\min(ka,b-1)$. Each edge introduces a new right vertex and attaches it to a left vertex already in the tree. The full design is a tree with $a+b-1$ edges. When $a=b=1$, the only chosen diagonal is $t=0$, corresponding to total $s=1$. One mean $\mu$ gives $x_0-y_0=\log(\mu/(1-\mu))-p$.

The number of chosen diagonals is $1+\lfloor(a+b-2)/a\rfloor=\lceil(a+b-1)/a\rceil$. A shell with $k$ edges has $k+1$ allocations, so choose $k$ distinct prices on it. Prices can be specified in advance and can be reused across shells. The single-shell result returns the contrasts measured by the edges. Integrate them along the tree after fixing one increment, then recover log weights by summation after fixing their two origins.

## Why the budgets are minimal

Each shell supplies at most $a$ edges. Fewer than $\lceil(a+b-1)/a\rceil$ informative totals leave the graph disconnected. Shifting increments by different constants on its components preserves every mean at every queried total, for all prices. For an adaptive choice of totals, apply this argument to the totals along any realized transcript. The same answers give the same choices on that transcript.

For the scalar bound, fix the two log-weight origins and one increment to eliminate the ambiguity. The remaining parameters form $\mathbb R^{a+b-1}$. Every fixed query is smooth in these coordinates. At each transcript, maintain a nonempty connected smooth submanifold of compatible parameters. If the next query has a nonzero differential somewhere on it, choose the response there and retain a connected piece of its local level set, losing one dimension by the implicit function theorem. If the differential vanishes everywhere, the response is constant on the submanifold. After fewer than $a+b-1$ observations there remains a positive-dimensional fiber, even when later queries depend arbitrarily on earlier responses.

A design may fix prices in advance, but a single common price can itself cause failure. If $a=b\ge 2$ and every query uses one price $p$, choose $A_i=e^{-pi}B_i$. Every allocation law is exchange symmetric, so all the means are $s/2$ as the shape of $B$ varies. For example, varying $\log B_2-2\log B_1+\log B_0$ changes an identifiable curvature without affecting these data. When $\min(a,b)=1$, the construction uses one price per total and a common price suffices.

## How many corrupted energy totals can the full design tolerate?

Suppose all informative totals are measured, with enough distinct prices on each to identify that shell law. Count all readings at a given total as one block. With $1\le a\le b$, the least number $d$ of blocks on which two observationally inequivalent systems can disagree is

$$
d=\begin{cases}
a-1 & a=b\ge2,\\
a & \text{otherwise}.
\end{cases}
$$

Consequently exact recovery up to the common tilt and the two scales tolerates $d-1$ known missing totals or $\lfloor(d-1)/2\rfloor$ arbitrarily corrupted totals with unknown locations. Both guarantees are sharp. For example, levels $0,\ldots,3$ on both sides allow one known erasure. Extending one side to level 4 allows correction of one unknown bad total. This is an identifiability result under whole-shell errors.

To see this, color edge $(i,j)$ by its diagonal $i+j$. Two models agree on a shell precisely when their changes to the vertex log increments agree across every edge of its color. Removing a set of colors can hide a change precisely when the surviving graph disconnects. Indeed, shift all increments in one component by the same nonzero number and integrate to get positive weights. This also works for integer weights by doubling the increment ratios in that component. Thus $d$ is the fewest colors crossing a nontrivial vertex cut. The same argument applies to any connected selection of diagonals. In particular the earlier optimal tree design has distance one. This uses the potential interpretation of exact edge measurements in [Multitubes' additive transport](https://github.com/elazarg/multitubes/blob/a8648f1fd0dca48108305a649b3efd9fe08d4e86/Maths/Multitubes/Additive/Potentials.lean).

Write $I,J$ for the left and right index sets on one side of a cut. Its crossing colors are $(I+J^c)\cup(I^c+J)$, where $+$ denotes an integer sumset. For nonempty finite sets $U,V$ of integers, $|U+V|\ge |U|+|V|-1$, as one sees by increasing first one index and then the other. If all four index sets are nonempty, the two lower bounds sum to $a+b-2$. The larger is at least $\lceil(a+b)/2\rceil-1$. If one set is empty, the cut crosses at least $a$ colors since a vertex then sees the entire opposite part. Isolating one right vertex gives an upper bound of $a$. For $a=b\ge2$, partition vertices on both sides by index parity. Exactly the $a-1$ odd diagonals cross. These bounds give the formula, including the single-edge case.

After fewer than $d$ erasures, the surviving contrasts determine all increments up to their common offset. For $t$ unknown errors, two explanations of one record could disagree on at most $2t$ blocks. When $2t\ge d$, take two systems at distance $d$ and split their differing blocks into two groups of size at most $t$. Choosing one system's readings on each group makes the record ambiguous. For comparison, if one counts individual corrupted contrasts, the distance is the ordinary minimum edge cut of $K_{a,b}$, namely $a$. The distinction matters already for the $3\times3$ increment graph.

## Conditioning

The two-state inverse has exact derivative $1/(\mu(1-\mu))$ for the unit-gap log-weight contrast, since it is $\log(\mu/(1-\mu))-p$. Thus the amplification is asymptotic to $1/\mu$ when the upper allocation is rare and to $1/(1-\mu)$ when the lower allocation is rare.

For every $a,b$, bounded prices and arbitrarily small weights preclude a uniform inverse modulus in the log increments. Fix $c>1$, let $A_i=\varepsilon^i$, and set $B_j=1$. Multiply $A_i$ by $c$ for every $i>0$ to make a second model. The identifiable contrast $x_0-y_0$ changes by $\log c$. Shells excluding level zero have identical distributions. In shells containing zero, for $|p|\le P$ and $\varepsilon e^P\le 1/2$, let $R=\sum_{i\in I_s, i>0}(\varepsilon e^p)^i$ and $M=\sum_{i\in I_s, i>0}i(\varepsilon e^p)^i$. The mean difference is $(c-1)M/[(1+R)(1+cR)]\le 4(c-1)\varepsilon e^P$.

On a compact positive set of normalized shell weights at fixed distinct prices, the inverse is Lipschitz. In the linear mean equations the row at price $p$ has entries $(E_r-\mu(p))e^{pE_r}$. The matrix is injective on the zero-sum weight subspace by the uniqueness just proved, so on this compact set its smallest singular value on that subspace is bounded below. For normalized $w,w'$, applying the matrix made from the means of $w$ to $w'-w$ gives the mean differences multiplied row by row by the partition sums of $w'$, which are bounded above. The log-ratios and the tree solve then have finite Lipschitz constants on positive compact sets. These are fixed-design results and leave open how to choose prices under sampling noise.

## Prior work and scope

- Hilbert, Hänggi, and Dunkel derive the unpriced allocation law and its mean-energy interpretation in the weak-contact microcanonical ensemble. See Eq. 27 and Eqs. 29–30 of [Thermodynamic laws in isolated systems](https://math.mit.edu/~dunkel/Papers/2014HiHaDu_PRE.pdf).
- Mazure's rational extended Chebyshev-space result directly implies the one-shell zero bound for consecutive energies. Shift the first energy to zero and set $u=e^p/(1+e^p)$. Multiplying numerator and denominator of $f/g$ by $(1-u)^{m-1}$ expresses both in the Bernstein basis of degree $m-1$. The denominator has positive Bernstein coefficients and the derivative of the quotient belongs to an extended Chebyshev space of dimension $m-1$. The change of variable has positive derivative. See [Extended Chebyshev spaces in rationality](https://doi.org/10.1007/s10543-013-0432-6) and the explicit restatement in Theorem 5.2 of [Polynomial spaces revisited via weight functions](https://web.ujaen.es/revista/jja/pdf/pre/jja-0006-02-14-2.pdf). The direct Wronskian argument extends the proof to gapped real energies.
- For ratios of exponential sums with coefficient ratios satisfying a unimodality hypothesis, Karp, Vishnyakova, and Zhang derive preservation of unimodality using sign-regular kernels. See Section 3, Example 2 of [Unimodality preservation by ratios of functional series and integral transforms](https://doi.org/10.1007/s00025-025-02431-4).

The experiment design combines single-shell recovery with a spanning tree constrained to shell diagonals. The literature check located the analytic antecedent and the physical allocation law. Priority for the combined design remains unverified.

## Integer degeneracies change the exact query budget

If the allowed weights are positive integers, a single common price $p=1$ identifies each shell law from its exact mean. Write $z=e^p$. Two rational-weight shell models have partition polynomials $F(z)=\sum_i f_i z^i$ and $G(z)=\sum_i g_i z^i$, and equality of means is equivalent to
$$
 F'(z)G(z)-F(z)G'(z)=0.
$$
Here derivatives are with respect to $z$. At $z=e$, transcendence forces the rational polynomial on the left to vanish identically. Then $F/G$ is constant on the positive real axis, so the two shell laws coincide. Every price with transcendental $e^p$ has this property.

The same diagonal design now identifies integer degeneracies up to observational equivalence with one mean per selected total, for a minimum of $\lceil(a+b-1)/a\rceil$ scalar observations and distinct informative totals. To see the lower bound within the integer model, multiply the increment ratios of one component of a disconnected query graph by 2. Each new level weight is its original weight times 2 to the number of preceding increments in that component. All weights remain positive integers, all queried shell laws are preserved, and the change is outside the common-tilt ambiguity. This also yields the deterministic adaptive lower bound. The one-price result is an exact-real identifiability statement. The conditioning example above also applies to unrestricted integer weights after choosing rational $\varepsilon,c$ and clearing each system's denominators.

Run the companion checks with `python3 observation/energy-exchange-tomography/check.py`.

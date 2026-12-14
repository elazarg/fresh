# How far apart can two moment-matched dot plots be?

Compare two lists of $n\ge2$ real observations, repetitions allowed, each entry of mass $1/n$. Assume their raw moments of orders $1,\ldots,n-1$ agree. Sort each list, match entries by rank, and add the distances moved to get $L$. Thus $L=nW_1$ for the two empirical distributions. Let $R$ be the range from the smallest entry of either list to the largest, and let $\Delta$ be the absolute difference of the two **mean** $n$th powers.

**Theorem.** For distinct lists up to reordering,
$$
 R L^{n-1}\ \le\ 4^{n-1}\Delta\ \le\ R^n .
$$
Both constants are sharp. Either equality forces both: up to a common affine change and interchanging the lists, the samples are the roots of $T_n(x)=1$ and $T_n(x)=-1$, counted with multiplicity. Here $T_n(\cos t)=\cos(nt)$. In particular, on $[0,1]$ the greatest possible $W_1$ is exactly $1/n$.

Three observations already realize this on $[0,1]$. Take $(0,3/4,3/4)$ and $(1/4,1/4,1)$. Both have mean $1/2$ and mean square $3/8$. The paired moves have lengths $1/4,1/2,1/4$ and the mean cubes differ by $1/16$.

## What the two cumulative plots look like

Let $P_A,P_B$ be the monic degree-$n$ polynomials with the lists as roots. Newton's identities give $P_A-P_B=\text{constant}$ and $|P_A-P_B|=\Delta$, since the first $n-1$ power sums agree. Thus the samples are two level sets of the same monic polynomial $P$, at levels $\pm M$ with $M=\Delta/2$ after centering. This is the usual polynomial representation in the ideal Prouhet–Tarry–Escott problem when the observations are integral. [Review of the Prouhet–Tarry–Escott problem](https://doi.org/10.3390/math7030227)

The common derivative has $n-1$ real critical points interlacing each sorted list, by Rolle's theorem with multiplicities. These critical points are distinct: if two consecutive ones coincided, both lists would have the intervening entry at the same location, impossible at distinct levels. Each of the resulting $n$ monotone branches of $P$ contains one entry of each list (a critical endpoint may occur on both branches). Within that branch $|P|\le M$ exactly between the paired entries. The sorted transport intervals therefore have disjoint interiors, and
$$
 L=|E|,\qquad E=\{x\in\mathbb R:|P(x)|\le M\}.
$$
In particular $L\le R$. The empirical cumulative plots differ by exactly $1/n$ in absolute value inside the intervals and agree in the gaps, up to endpoints. For every $q>0$, their integrated absolute difference to power $q$ is exactly $L/n^q$.

## Why the diameter improves the moment bound

Let $s_0<\cdots<s_n$ be the extrema of the degree-$n$ Chebyshev polynomial scaled to $[0,L]$. Lift them to $x_0<\cdots<x_n$ in $E$ by requiring $|E\cap(-\infty,x_j]|=s_j$ and choosing the outer endpoints for $j=0,n$. Then $x_j-x_i\ge s_j-s_i$ for $j>i$, and $x_n-x_0=R$. For each interior $j$ at least one of the two distances to the endpoints has stretched by a factor of at least $R/L$, since their sums are $R$ and $L$. For an endpoint use its distance to the other endpoint. Consequently
$$
 \prod_{i\ne j}|x_j-x_i|\ \ge\ (R/L)\prod_{i\ne j}|s_j-s_i| \qquad(0\le j\le n).
$$
Interpolate $P$ at the $x_j$ and compare leading coefficients. This yields
$$
 1\le M\sum_j\frac{1}{\prod_{i\ne j}|x_j-x_i|}
 \le M\frac L R\frac{2^{2n-1}}{L^n}.
$$
The last sum on the original grid is the leading coefficient of $T_n(2s/L-1)$, since the alternating nodal signs agree with the denominator signs in Lagrange interpolation. Substitution of $M=\Delta/2$ gives the first inequality. The standard sharp sublevel estimate uses only the noncontraction of nodal distances. Keeping the span of the two outer nodes supplies the additional factor $R/L$. [Rogers's sharp sublevel estimate and divided-difference proof](https://arxiv.org/abs/math/0311013)

If $R>L$, at any interior node either one endpoint ratio is strictly greater than $R/L$, or both equal $R/L>1$. In both cases the product of those two endpoint ratios is strictly greater than $R/L$, making the sum bound strict. If $R=L$, the union of the closed transport intervals is the entire span. All internal critical points now join neighboring transport intervals, so $P$ alternates between its two extreme levels at $n+1$ points including the outer endpoints. By the Chebyshev alternation characterization, the unique such monic polynomial on an interval is its affinely scaled Chebyshev polynomial. One can also read this off from equality in the interpolation bound when the nodes are the Chebyshev grid itself.

For the second inequality, let $h$ be the left endpoint of the full range. The monic polynomial
$$
 Q(x)=\frac{R^n}{2^{2n-1}} T_n(2(x-h)/R-1)
$$
differs from $x^n$ in lower degree, so the two empirical averages of $Q$ differ in absolute value by $\Delta$. Since $|Q|\le R^n/2^{2n-1}$ throughout the range, $\Delta\le R^n/4^{n-1}$. Equality forces one list entirely at the positive Chebyshev extrema and the other at the negative ones. All $n+1$ extrema must occur, because a signed measure with at most $n$ support points annihilating degrees $0$ through $n-1$ vanishes by interpolation. On these $n+1$ nodes the annihilating signed weights form a one-dimensional space by Vandermonde rank. The two endpoint fibers of $T_n$ (simple outer roots, double roots at its internal extrema) supply exactly those weights by Newton's identities and have total mass one on each side. Their rank intervals fill the entire span, proving the equality assertions.

## Why the exponent $1/(n-1)$ cannot improve at fixed range

Set $d=n-1$ and consider the monic polynomial $P_\varepsilon(x)=(x-1)\varepsilon^d T_d(x/\varepsilon)/2^{d-1}$, for $\varepsilon\downarrow0$. Use the two level sets at $0$ and $2^{-d}\varepsilon^d$. In the scaled variable $y=x/\varepsilon$, their local equations converge to $T_d(y)=0$ and $T_d(y)=-1/2$. Each limiting fiber has $d$ simple roots in $(-1,1)$, so by continuity each fiber supplies $d$ real coordinates of order $\varepsilon$, with corresponding paired displacements of order $\varepsilon$. The last root is near 1 in each fiber: the limiting polynomial $(x-1)x^d$ has a simple root there. The first bound already proved gives $L=O(\varepsilon)$, hence $L\asymp\varepsilon$ and $\Delta=2^{-d}\varepsilon^d$. Rescaling the common span to length one preserves these orders. Thus no exponent higher than $1/(n-1)$ gives a uniform bound on $W_1$ as $\Delta\downarrow0$ at fixed range.

## The arithmetic obstruction

A rational pair attains $L=R$ exactly for the sample sizes $n=1,2,3$ (including the trivial one-point case). For equality all Chebyshev extrema must occur, and an affine normalization of rational outer endpoints to $[-1,1]$ preserves rationality. Hence $2\cos(\pi/n)$ would be rational. It is an algebraic integer as the sum of a root of unity and its inverse. For $n\ge4$ it lies strictly between 1 and 2. For $n=2$ take $(0,1)$ against $(1/2,1/2)$, and for $n=3$ use the opening example.

For $n=4$ rational lists nevertheless approach the optimum. On $[-1,1]$ take $(-1,0,0,1)$ and $(-a,-b,b,a)$ with $a,b>0$, $a^2+b^2=1$ and $a\ge b$. These have equal first three moments. Rational parametrization of the circle supplies $a,b\to1/\sqrt2$, and $L=2(1-a+b)\to2=R$.

Five-entry rational lists can approach their optimum as well. Use $A=(1,a+u,a-u,b+v,b-v)$ and $B=-A$ with $b=-1/2-a$. All even moments and the means agree. Cubes agree on the conic
$$
a u^2+b v^2=K(a),\qquad K(a)=-(1+2a^3+2b^3)/6 .
$$
At $a_*=\cos(2\pi/5)$, $b_*=\cos(4\pi/5)$ the triples of parameters $(a_*,0,0)$ give the Chebyshev fibers, so $K(a_*)=0$. Take rational $a\to a_*$ with $K(a)\ne0$. Since $a>0>b$, each conic has a real point tending to $(0,0)$ (set either $u$ or $v$ to zero according to the sign of $K$). It also has the rational point $u=-1-a$, $v=b$, where the five entries occur as zero and two opposite pairs. The smooth conic is parametrized by lines through this rational point, so rational points approximate the small real point arbitrarily closely. This gives exact moment matching while $L/R\to1$. For an explicit example above 99% of the optimum, choose $a=377/1220$ and take the second intersection of the conic with the line of slope $b/(-1-a)+1/377$ through the displayed rational point. The checker verifies the ratio using fractions.

Six entries admit a construction from the odd cubic $P(x)=x^3-x$. Let $B=(-1,-1,0,0,1,1)$, and let $A$ contain the three values $a,b,-a-b$ and their negatives, where $a,b$ are rational points of $a^2+ab+b^2=1$. The first three values have sum zero and pairwise product sum $-1$, hence form the full root multiset of $P(x)-P(a)$. Their negatives form the opposite level. Thus the two monic root polynomials for $A,B$ are $P(x)^2-P(a)^2$ and $P(x)^2$. Their constant difference proves exact agreement through moment five.

Line slopes $-q$ through $(1,0)$ on the conic give
$$
 a=\frac{q^2-1}{q^2-q+1},\qquad b=\frac{q(2-q)}{q^2-q+1}.
$$
Rational $q\to(1+\sqrt3)/2$ yield $a,b\to1/\sqrt3$. In the scaled variable $y=\sqrt3 x/2$ we have $T_3(y)=(3\sqrt3/2)P(x)$. The limiting $B$-fiber is $T_3(y)=0$, and the limiting $A$-fibers are $T_3(y)=\pm1$. Hence these give the two endpoint fibers of $T_6=2T_3^2-1$ and $L/R\to1$. The rational choice $q=683/500$ already gives $L/R=216489/216500$.

**Open here.** For every $\varepsilon>0$, are there two rational seven-entry lists whose raw moments through order six agree exactly and whose sorted transport satisfies $L/R>1-\varepsilon$? The common range can equivalently be fixed to $[0,1]$ by rational affine normalization.

Run `python3 -B observation/empirical-moment-transport/check.py` for exact integer-list enumeration, rational examples, and polynomial identities. General comparisons between moment error and Wasserstein distance concern broader classes of measures. The two-list result here uses the fixed sample size and equal atom masses. [Rigollet and Weed on moments and Wasserstein distance](https://doi.org/10.1093/imaiai/iaz006)

# Brownian exit times can agree in every moment on disjoint stars

Start a Brownian particle at a junction, kill it at the end of whichever arm it first traverses, and record only the time $T$. If there are at most $r$ distinct arm lengths, the first $2r-1$ moments of $T$ determine every length and its total junction weight. One fewer moment fails in the worst case. On two countable stars, the lengths can be disjoint and *all* the moments can agree. Nevertheless the two exit-time laws differ, and each law determines the entire weighted length distribution.

## Recovering the arms without identifying the exit

Use standard reflected Brownian motion of generator $\tfrac12d^2/dx^2$ as the radial motion. Independently mark each excursion from zero with an arm according to fixed positive junction probabilities. An excursion is killed upon attaining its arm's length. Let $P$ be the distribution of a marked arm length $L$ and assume $L\ge a>0$. Equal lengths contribute their combined mass to $P$. An unknown common duplication of equal-weight arms is consequently invisible. The clock and diffusivity have specified units.

Write $F(u)=\mathbb E\exp(-u^2 T/2)$ for $u>0$. The Walsh-star first-passage formula is
\[
 F(u)=\frac{\mathbb E_P[\operatorname{csch}(uL)]}{C(u)},
 \qquad C(u)=\mathbb E_P[\coth(uL)].
\]
For finitely many arms the backward equation on each arm is $v''=u^2v$ with $v(L)=1$ and common junction value $v(0)=F$. The outward derivative at zero is $u(\operatorname{csch}(uL)-F\coth(uL))$; the junction-weighted sum of the derivatives vanishes. This is the standard forward transform for Walsh Brownian motion. [Dassios and Zhang, *First Hitting Time of Brownian Motion on Simple Graph with Skew Semiaxes*](https://doi.org/10.1007/s11009-021-09884-4)

For countably many lengths, approximate the marks from below by capped, finitely valued dyadic roundings increasing to $L$, with common positive lower bound. The associated exit times increase to $T$. On each bounded time interval the continuous radial path has only finitely many excursions reaching that lower bound, by uniform continuity. An exit along a fixed such excursion persists in the limit only if that excursion actually reaches its limiting length. Bounded convergence gives the displayed transform. Letting $u\downarrow0$ in the ratio after multiplying top and bottom by $u$ gives $F(0+)=1$ because $u\operatorname{csch}(uL)\le1/L$ and $u\coth(uL)\le u+1/L$. Thus exit is almost sure.

**Inversion.** The identity $\operatorname{csch}(v)=\coth(v/2)-\coth(v)$ gives $C(u/2)=(1+F(u))C(u)$. Since $C(+\infty)=1$,
\[
 C(u)=\prod_{j=1}^{\infty}(1+F(2^ju)).
\]
Let $M(s)=\mathbb E_P e^{-sL}$. Expanding the geometric series in $\coth$ yields $C(u)-1=2\sum_{n\ge1}M(2nu)$. Arithmetic Möbius inversion now gives
\[
 M(2u)=\frac12\sum_{n\ge1}\mu(n)\bigl(C(nu)-1\bigr).
\]
Here $\mu$ is the integer Möbius function. The corresponding double sum is absolutely convergent since $M(s)\le e^{-as}$. Summing over divisors leaves just the first term. The Laplace transform $M$ determines $P$ uniquely. This arithmetic inversion also appears in inverse black-body radiation for the same exponential kernel. [Chen, *Modified Möbius Inverse Formula and Its Applications in Physics*](https://doi.org/10.1103/PhysRevLett.64.1193)

The same $C$ has a quantum equilibrium interpretation. Assign to an arm of length $L$ a harmonic oscillator with level spacing $2L$ in fixed units. At inverse temperature $u$ its occupation numbers $h=0,1,\ldots$ have probabilities proportional to $e^{-2uL h}$. Summing the geometric series gives mean occupation $(e^{2uL}-1)^{-1}$. If $N(u)$ is this mean averaged over $P$, then $C(u)=1+2N(u)$ and
\[
  F(u)=\frac{N(u/2)-N(u)}{1/2+N(u)}.
\]
Thus the unlabelled Brownian clock measures an exact change in equilibrium occupation when the temperature doubles.

## Which geometry do the moments measure?

Tilt the arm law by $1/L$ and then square the length. In other words define a probability law $\nu$ by
\[
 \int f(y)\,d\nu(y)=\frac{\mathbb E_P[L^{-1}f(L^2)]}{\mathbb E_P[1/L]}.
\]
This is also the distribution of squared length of the arm through which the particle exits: inserting an indicator of a chosen length at the absorbing boundary in the backward equation and taking $u\downarrow0$ weights the marks by $1/L$. The formula for $P$ is reversible by multiplying $\nu$ by $\sqrt y$, normalizing, and mapping $y$ to $\sqrt y$.

Assume first that $P$ has finite support. Normalize $G(u)=u C(u)/\mathbb E_P[1/L]$. It has constant term one and satisfies
\[
 (1+F(u))G(u)=2G(u/2),\qquad
 [u^{2j}]G(u)=b_j\int y^j\,d\nu(y),\qquad b_j=[v^{2j}]\,v\coth v .
\]
Every $b_j$ is nonzero. Indeed $v\coth v=1+2\sum_{h\ge1}v^2/(\pi^2 h^2+v^2)$ gives $b_j=2(-1)^{j-1}\sum_{h\ge1}(\pi h)^{-2j}$ for $j\ge1$. The expansion is the logarithmic derivative of Euler's product for $\sinh v/v$. At order $2j$ the first identity gives
\[
 [u^{2j}]F=-2(1-4^{-j})[u^{2j}]G
 -\sum_{i=1}^{j-1}[u^{2i}]F\,[u^{2j-2i}]G .
\]
Since $[u^{2j}]F=(-1)^j\mathbb E[T^j]/(2^j j!)$, the first $k$ exit-time moments are equivalent to precisely the first $k$ moments of $\nu$.

This remains true to every finite order for unbounded $L$ whenever $\nu$ has all moments. In the partial fractions above, the geometric remainder after degree $2j$ is bounded in absolute value by $2v^{2j+2}\sum_{h\ge1}(\pi h)^{-2j-2}$ for real $v\ge0$. Integration gives an asymptotic expansion of $G$ at each order. The dyadic identity gives the corresponding expansion of $F$. These coefficients indeed give finite exit-time moments: expand $\mathbb E(1-e^{-sT})^j$ by the binomial theorem using $F(\sqrt{2hs})$ at integers $0\le h\le j$. Terms of degree below $j$ cancel. After division by $s^j$, monotone convergence as $s\downarrow0$ gives $\mathbb E T^j$ and the claimed coefficient. Convergence of an infinite Taylor series at zero is unnecessary.

For example, writing $Y$ for squared exit-arm length under $\nu$, the first two coefficients give
\[
 \mathbb E T=\mathbb E Y,\qquad
 \operatorname{Var}(T)=\tfrac23(\mathbb E T)^2+\tfrac13\operatorname{Var}(Y).
\]
Thus an unlabelled exit clock has coefficient of variation at least $\sqrt{2/3}$. Equality characterizes stars on which every arm has the same length.

## A sharp finite threshold

For probability measures on at most $r$ points, equality of moments through degree $2r-1$ implies equality of measures. The signed difference on the union of the two supports satisfies a square Vandermonde system using at most $2r$ moment equations, starting at degree zero. One reconstruction for exactly $r$ points uses the unique monic polynomial $Q$ of degree $r$ with $\int y^k Q(y)d\nu=0$ for $0\le k<r$. The moment matrix is positive definite, and the polynomial vanishing on the support solves the system. Its roots are the squared lengths, and a second Vandermonde solve gives the weights. The rank of the $r$-by-$r$ moment matrix supplies the true support size when smaller. [Classical Prony reconstruction](https://doi.org/10.1007/s10092-021-00431-8)

For sharpness choose any ordered $0<y_1<\cdots<y_{2r}$, and set $w_i=1/\prod_{h\ne i}(y_i-y_h)$. By the leading coefficient in Lagrange interpolation, $\sum_iw_i y_i^k$ is zero for $0\le k<2r-1$ and one at $k=2r-1$. Signs alternate. Splitting into positive and negative parts and normalizing by their equal total masses gives two $r$-point laws $\nu$ with the claimed collision. Taking $y_i=i^2$ gives integer arm lengths and rational junction weights; repeating arms in those proportions realizes both designs with ordinary uniform routing, even at the same total degree by common replication.

For $r=2$ use lengths $2,4$ with relative junction weights $7,2$, or lengths $1,3$ with weights $7,27$. Both give $\mathbb E T=11/2$ and $\mathbb E T^2=167/3$. Their third moments are $12913/15$ and $24881/30$ respectively.

## Two stars whose exit times agree in all moments

For $e=0,1$ put mass proportional to $2^{-j(j+e)}$ at $X=2^{2j+e}$ for every $j\in\mathbb Z$. Both mass sums are finite. At every integer $k\ge0$ one has
\[
 2^{-j(j+e)}(2^{2j+e})^k=2^{k^2}\,2^{-(j-k)(j-k+e)} .
\]
Reindexing the sum yields $\mathbb E X^k=2^{k^2}$ for *both* laws. This is a discrete lognormal moment construction of the classical Chihara–Leipnik type. [Lin, *Recent developments on the moment problem*](https://doi.org/10.1186/s40488-017-0059-2)

Take $Y=1+X$ as the tilted squared-length law $\nu$, and assign the arm of length $\sqrt{1+2^{2j+e}}$ junction weight proportional to $\sqrt{1+2^{2j+e}}\,2^{-j(j+e)}$. Thus all arms are longer than one, and the length sets for the two stars are disjoint because their powers of two have opposite parity. Their tilted measures have identical moments of every order by the binomial theorem. So do the Brownian exit times. The transform inversion proves that their exit-time *laws* are distinct, since their junction length measures are distinct. In particular both exit-time laws are moment-indeterminate. In fact the same reindexing works with $e=2\theta$ for each $0\le\theta<1$. Distinct shifts give pairwise disjoint length sets, producing uncountably many such exit-time laws with this single moment sequence.

### A certified reversal

Let $F_e(u)=\mathbb E_e[e^{-u^2 T/2}]$. The two explicit stars give the following strict rational enclosures.

| $u$ | $F_0(u)$ lies between | $F_1(u)$ lies between |
|---|---|---|
| $1$ | $0.38132283$ and $0.38132284$ | $0.38135102$ and $0.38135103$ |
| $2$ | $0.09590766$ and $0.09590767$ | $0.09587869$ and $0.09587870$ |

The transforms cross at least once for $1<u<2$ by continuity. The ordering also reverses for ordinary exit deadlines. In fact $\mathbb E[e^{-sT}]=\int_0^\infty s e^{-st}\Pr(T\le t)\,dt$ by integration over $t\ge T$. The two strict separations in the table therefore guarantee a deadline where star 1 leads in exit probability by more than $0.00002818$, and another where star 0 leads by more than $0.00002896$.

For the certificate put $w_j=2^{-j(j+e)}$ and $L_j=\sqrt{1+2^{2j+e}}$. The common normalization of the junction weights cancels, so the numerator sums $w_j L_j\operatorname{csch}(uL_j)$ and the denominator sums $w_j L_j\coth(uL_j)$. For $m\ge9$, $w_mL_m\le4\,2^{-m(m-1)}$ and $w_{-m}L_{-m}\le2\,2^{-m(m-1)}$. Each hyperbolic factor is less than $2$ at the tested arguments. The ratio of successive $2^{-m(m-1)}$ terms is at most $1/2$, giving $24\cdot2^{-72}$ as an upper bound for each omitted sum over $|j|>8$.

For $|j|\le8$ the checker encloses $L_j$ between adjacent multiples of $2^{-80}$ by integer square root. To bound $q=e^{-u L_j}$ at either endpoint, it repeatedly halves the exponent magnitude until it is at most one, bounds the exponential between its degree-23 and degree-24 alternating Taylor sums, and squares back with outward rational rounding. Both $2q/(1-q^2)$ and $(1+q^2)/(1-q^2)$ increase with $q$, so these intervals enclose every summand. Adding the tail bounds and dividing gives the intervals above.

## Deadlines on which the preferred star keeps changing

For each shifted star above write $F_e(u)=\mathbb E e^{-u^2T_e/2}$ and $D_e(t)=\Pr(T_e\le t)$. For **any two distinct shifts** $e,f\in[0,2)$,
$$
\limsup_{u\to\infty}\frac{F_e(u)}{F_f(u)}=\infty,\qquad
\liminf_{u\to\infty}\frac{F_e(u)}{F_f(u)}=0,\qquad
\limsup_{t\downarrow0}\frac{D_e(t)}{D_f(t)}=\infty,\qquad
\liminf_{t\downarrow0}\frac{D_e(t)}{D_f(t)}=0.
$$
Thus two stars can agree on every exit-time moment while their chances of meeting a short deadline favor either star by an arbitrarily large factor. The first two limits concern an **independent exponential deadline** of rate $u^2/2$, since its chance of outlasting $T_e$ is $F_e(u)$. The last two concern deterministic deadlines.

**Exponential deadlines.** With $m=-(2j+e)$, put $L(m)=\sqrt{1+2^{-m}}$. The junction mass at index $m\in 2\mathbb Z-e$ is $L(m)2^{-m^2/4}/Z_e$, where $Z_e$ is the sum over that lattice. The factor $2^{e^2/4}$ coming from $2^{-j(j+e)}$ cancels in normalization. Extend $L$ to real $v$ and define
$$
 H_u(v)=\tfrac14(\log 2)v^2+u\big(L(v)-1\big),\qquad
 u_m=m 2^m L(m)\quad(m>0).
$$
This choice makes $H'_{u_m}(m)=0$. Writing $y=2^{-v}$ gives
$$
 H_u''(v)=\tfrac12\log 2+
 \frac{u(\log 2)^2 y(2+y)}{4(1+y)^{3/2}}>0.
$$
On $|v-m|\le1$ and $m\ge2$, this is at least $c m$ for an absolute $c>0$, since $u_m y\ge m/2$ and $y\le1/2$. Integrating from the minimum yields a gap of at least $cm|v-m|^2/2$ there. Convexity extends the unit-distance bound to
$$
 H_{u_m}(v)-H_{u_m}(m)\ge\tfrac12cm|v-m|
 \quad\text{for }|v-m|\ge1 .
$$

Choose $m\to\infty$ in the first lattice. Every index $k$ of the second is at distance at least $\delta=\operatorname{dist}(e-f,2\mathbb Z)>0$. Since $L(k)/L(m)\le2^{|k-m|/2}$, summing the preceding bounds gives
$$
 \sum_{k\in 2\mathbb Z-f} L(k)e^{-H_{u_m}(k)}
 \le C_{e,f}e^{-c_{e,f}m} L(m)e^{-H_{u_m}(m)}
$$
with $c_{e,f}>0$. Indeed the terms at distance at most one have a gap of at least $cm\delta^2/2$, and those farther away form a geometrically bounded tail on either side.

In the Walsh formula, $\operatorname{csch}(uL)=2e^{-uL}(1+O(e^{-2u}))$ uniformly in $L\ge1$, and $1\le\mathbb E\coth(uL)\le\coth u$. The displayed lattice sums therefore describe the numerator up to the common factor $2e^{-u}$ and the fixed normalization $1/Z_e$ or $1/Z_f$. Keeping the single index $m$ in its own lattice proves $F_e(u_m)/F_f(u_m)\to\infty$. Taking $m$ in the other lattice reverses this limit. The two sequences of positive lattice centers interlace, and $m\mapsto u_m=m\sqrt{2^{2m}+2^m}$ is increasing. Continuity gives a crossing between every sufficiently large pair of consecutive centers from opposite lattices.

**Fixed deadlines.** For $s=u^2/2$, exponential averaging gives $F_e(u)=s\int_0^\infty e^{-st}D_e(t)\,dt$. If $D_e(t)\le C D_f(t)$ throughout some $0<t<\eta$, then
$$
 F_e(u)\le C F_f(u)+e^{-\eta u^2/2}.
$$
Any single arm of star $f$ of length $L_0$ and junction mass $p_0>0$ gives $F_f(u)\ge p_0\operatorname{csch}(uL_0)/\coth u\ge c_0e^{-u L_0}$ for all $u\ge1$. In particular $D_f(t)>0$ for every $t>0$: otherwise $F_f(u)\le e^{-t u^2/2}$, contradicting the arm bound at large $u$. The Gaussian tail term in the displayed inequality is negligible relative to $F_f(u)$. A bounded fixed-deadline ratio near zero would therefore bound the exponential-deadline ratio at large $u$, contradicting the subsequence above. Interchanging the shifts gives the claimed lower limit.

The two probabilities even have the same leading exponential decay. For any such star let $a$ be the infimum of its arm lengths and let $\tau_x$ be the first time the underlying reflected Brownian motion reaches height $x$. For $x>a$, the excursion that first reaches $x$ has an independent arm mark. If its length is at most $x$, the process has exited by $\tau_x$, possibly earlier on a different excursion. Hence
$$
 P(L\le x)\Pr(\tau_x\le t)\le D(t)\le \Pr(\tau_a\le t).
$$
The reflection principle bounds $\Pr(\tau_x\le t)$ between two and four times $\Pr(B_t\ge x)$ for ordinary Brownian motion $B$. Taking $2t$ times logarithms and then $x\downarrow a$ gives $\lim_{t\downarrow0}2t\log D(t)=-a^2$. Every member of the constructed family has $a=1$.

## Sources and verification

The distinction from existing ingredients is the inverse measurement: one unlabelled clock gives the length law via a dyadic product, while differentiating its transform at zero gives the moments of a reciprocal-length-weighted geometry. Priority of these consequences for the star inverse problem has not been established.

Run `python3 -B observation/brownian-star/check.py` from the workspace root. The checker independently solves the Poisson hierarchy on the arms with rational coefficients, compares it with the triangular moment formulas, checks the finite sharpness witnesses through seven distinct lengths per star, and certifies the four transform intervals by rational arithmetic.

# Which phase masks determine a wave?

Give a finite Fourier wave one reference exposure and several exposures in which a known mask changes the phase of each Fourier coefficient. Measure the full spatial intensity in each exposure. There is a sharp test on the masks alone for recovery of **every** wave with at least three occupied frequencies. Failure of the test always supplies a pair of ambiguous three-frequency waves.

For example, suppose the wave propagates freely on a circle and its frequencies lie in $0,\ldots,N$. Five pictures, at times $0,\pi/5,\pi/7,\pi/8,\pi/9$, determine the wave up to overall phase for $N\le100$. The first counterexample, at $N=101$, has just three terms. Two waves can stay indistinguishable to *every* propagation time in two dimensions. With rational quadratic dispersion, exactly as many suitably chosen dispersion matrices as spatial dimensions suffice to overcome that obstruction on every finite aperture.

## The mask test

Let $S$ be a finite subset of $\mathbb Z^h$. A wave has coefficients $a_s\in\mathbb C$, zero outside $S$. For a mask $m:S\to\mathbb T$ (complex numbers of modulus one), its intensity on the $h$-torus is
\[
 I_m(x)=\left|\sum_{s\in S}a_s m(s)e^{i s\cdot x}\right|^2 .
\]
Supply $I_1$ and $I_m$ for each mask in a fixed finite list. These are registered, exact profiles with fixed coordinate origins. In one dimension $2N+1$ equally spaced pixels per picture suffice on the aperture $0,\ldots,N$, by Fourier interpolation.

**Theorem.** Every wave with at least three nonzero coefficients is determined up to multiplication by a constant of modulus one if and only if for every two distinct unordered pairs in $S$ with $b+c=u+v$, some supplied mask satisfies
\[
                       m(b)m(c)\ne m(u)m(v).
\]
A repeated member is allowed in a pair. Equivalently the points $(s,(m(s))_m)$ form a Sidon set in the product of the additive lattice and the multiplicative circles: their unordered pair sums are distinct.

**Necessity.** A failed test gives four indices $b,c,u,v$ with $b+c=u+v$. Choose the pair $b,c$ with distinct entries and put nonzero coefficients on $b,u,c$, with unequal magnitudes at $b,c$. Conjugate the coefficients and reflect their locations through $(b+c)/2$ to obtain a second wave on $c,v,b$. For each mask the two masked fields still have conjugate-reflected coefficients up to the same factor $m(b)m(c)$, because $m(u)m(v)=m(b)m(c)$. Conjugation followed by modulation preserves the intensity at each spatial point. Unequal endpoint magnitudes ensure the fields differ even when $u=v$.

**Reconstruction.** First take $h=1$. For a positive lag $l$ the Fourier coefficient of an intensity profile is
\[
 C_l(m)=\sum_k a_{k+l}\overline{a_k}\,m(k+l)\overline{m(k)} .
\]
The highest nonzero lag of $I_1$ is $d=B-A$ for the lowest and highest occupied indices $A,B$. Here $Q=C_d(1)=a_B\overline{a_A}\ne0$. The ratios $C_d(m)/Q$ distinguish all candidate endpoint pairs of this width: two pairs with the same mask ratios would violate the pair-sum test by cross multiplication.

Normalize the ends separately,
\[
 u_j=a_{B-j}/a_B,\qquad v_j=\overline{a_{A+j}/a_A},
 \qquad u_0=v_0=1.
\]
Induct on $1\le j<d$. At lag $d-j$, divide by $Q$. The reference profile gives $\sum_{k=0}^j u_{j-k}v_k$. All terms except $u_j$ and $v_j$ are known. In a masked profile the same terms carry the known factors $m(B-j+k)\overline{m(A+k)}$. For the two unknowns these are distinct for some mask, precisely because the distinct pairs $(B-j,A+j)$ and $(A,B)$ have equal sum. Thus two linear equations give the two unknowns. If an interior index is outside $S$ its coefficient is known to be zero; if either unknown is absent, the reference equation alone suffices.

Any occupied interior site now gives $a_B/a_A$ by comparing its two normalized values. Together with $Q$ this determines both endpoints and the whole field up to overall phase. If only the two ends are occupied, the data give their product $Q$ and their total squared norm. Exchanging their magnitudes with the relative phase preserved leaves every allowed intensity unchanged. A one-frequency wave reveals only its magnitude. These are inherent ambiguities for phase-only masks.

For $h>1$ choose an integer-valued linear functional that is injective on the finite set of pair sums $S+S$, for example by avoiding finitely many rational hyperplanes. It is also injective on $S$ and does not introduce new equal pair sums. Restrict the profiles to the corresponding line $x=t w$ in the torus. They give precisely the one-dimensional measurements on the projected aperture, so the same argument applies.

## Free propagation and the first invisible width

Use $m_t(k)=e^{-it k^2}$, the free Schrödinger or paraxial propagator on the circle in scaled units. In $0,\ldots,N$ an equal-sum collision compares $a,a+i+j$ with $a+i,a+j$ for positive integers $i,j$, $a+i+j\le N$. The difference of the two sums of squares is $2ij$. An irrational $t/\pi$ therefore resolves every collision. For a list of rational $t_s/\pi$ in lowest terms, let $L$ be the least common multiple of their denominators. The collision survives every exposure exactly when $L\mid ij$. Thus the **first width admitting an ambiguity on three or more modes** is
\[
                 N_*(L)=\min_{r\mid L}(r+L/r).
\]
Indeed for any $L\mid ij$ take $r=\gcd(i,L)$: then $r\le i$ and $L/r\mid j$. The converse uses $i=r$, $j=L/r$. Below this width the mask test proves uniqueness, including against competitors with a different support.

| Denominators in addition to the reference | $L$ | Closest divisor pair | First ambiguous width |
|---|---:|---|---:|
| 100 | 100 | 10, 10 | 20 |
| 101 | 101 | 1, 101 | 102 |
| 5, 7, 8, 9 | 2,520 | 45, 56 | 101 |
| 5, 7, 9, 11, 13, 16, 17, 19 | 232,792,560 | 15,048, 15,470 | 30,518 |

For the third row take coefficients $1,1,2$ on $0,45,101$ and the reflected list $2,1,1$ on $0,56,101$. All five pictures agree. In fact these two waves agree at *every* rational $t/\pi$ with denominator at most ten, because every such denominator divides $45\cdot56=2520$. The last row gives recovery through width 30,517 with nine pictures, each still requiring the specified spatial resolution. Its first ambiguous pair likewise defeats every rational $t/\pi$ with denominator at most twenty.

**Infinitesimal defocus.** One reference profile and its exact time derivative at zero also suffice for every finite one-dimensional wave with at least three occupied frequencies. Indeed $i\dot C_d(0)/Q=B^2-A^2$ identifies the ends since $d$ is known. In each inward step the derivative weights on the remaining two terms differ by $2j(d-j)\ne0$ up to sign. The same two-equation reconstruction therefore works even if the intensity has zeros. This derivative is different data from a finite-difference estimate.

**Conditioning.** No fixed finite list of exposure times gives a bandwidth-independent stable inverse, even on three-frequency waves of fixed amplitudes. Take $i=1$, $j=s\ge2$ in the reflected construction. By simultaneous Dirichlet approximation there are arbitrarily large $s$ with $s t_l/\pi$ arbitrarily close to integers for every exposure (use multiples of an exact common period if it exists). Aligning the two masked fields by conjugate reflection leaves just the interior coefficient with phase error $|1-e^{2ist_l}|$. Their intensities differ in supremum norm by at most $8|1-e^{2ist_l}|$ for amplitudes $1,1,2$, by the difference-of-squares inequality. Before measurement their spectra differ at the two distinct interior sites by magnitudes one, even after global phase alignment. Quantitative recovery on a bounded band depends on the observed phase separations and the wave coefficients.

## How many dispersions in higher dimensions?

For rational symmetric $h\times h$ matrices $H_s$, use free evolutions with phase $e^{-it k^TH_sk}$. Their equal-sum tests on lattice rectangles have exponents $2t u^TH_s v$ for the two nonzero lattice side vectors $u,v$. At any fixed irrational $t/\pi$, one picture per matrix plus the reference separates all finite apertures exactly when these bilinear forms have no common zero on such pairs.

**Theorem.** The smallest number of rational positive definite matrices with this property is $h$, even allowing arbitrarily many exposure times per matrix in the lower bound.

Fix any nonzero rational $u$. Fewer than $h$ rational forms impose fewer than $h$ homogeneous rational linear equations on $v$. Take a nonzero solution and clear denominators in both vectors. The rectangle $0,u,v,u+v$ gives a failed pair-sum test at all times. One may choose a nonzero multiple of $v$ to keep the four positions distinct unless one deliberately wants a three-position witness.

For the upper bound choose a totally real field $K=\mathbb Q(\theta)$ of degree $h$ whose generator has only positive conjugates. For $h\ge2$ one explicit polynomial is $\prod_{j=1}^h(X-4j)-2$. It is Eisenstein at two, and changes sign across each interval $(4j-1,4j+1)$ since the unshifted endpoint products have opposite signs and absolute values at least three. Degree one is immediate. Identify $\mathbb Q^h$ with $K$ in its power basis and take the $h$ forms
\[
                 (u,v)\longmapsto \operatorname{Tr}_{K/\mathbb Q}(\theta^j u v),\qquad 0\le j<h .
\]
They have rational entries and are positive definite by summing over real embeddings. If they vanish simultaneously, then $\operatorname{Tr}(wuv)=0$ for every $w\in K$. For $uv\ne0$ choose $w=(uv)^{-1}$ to get trace $h$. Thus there is no invisible rectangle. In dimension two, $I$ and the matrix with rows $(1,1),(1,2)$ are a small explicit choice: a common invisible rectangle would give a rational eigenvector of the second matrix, whose eigenvalues are $(3\pm\sqrt5)/2$.

The lower bound uses rational dispersion. Positive, rationally independent real combinations of the exhibited forms can eliminate all common lattice rectangles with a single form (choose an exposure time outside the countable set of resonances).

## Optimal phase separation on a fixed aperture

Take $S=\{0,\ldots,N\}$ with $N\ge2$ and $M\ge1$ masks in addition to the reference. Write $m_l(s)=e^{2\pi i\phi_l(s)}$, measuring phase in turns, and let $\|y\|$ be distance to the nearest integer. Define the mask separation
\[
 \Delta=\min_{\substack{b+c=u+v\\\{b,c\}\ne\{u,v\}}}
       \max_{0\le l<M}\|\phi_l(b)+\phi_l(c)-\phi_l(u)-\phi_l(v)\|.
\]
Here the pairs are unordered with repetition, as in the mask test. In chord distance between the two unit mask products the same minimum is $2\sin(\pi\Delta)$. This controls the two mask weights in an inward reconstruction step. Stability for the wave itself also depends on its amplitudes, including the endpoint product $Q$ used to normalize the data.

**Theorem.** For fixed $M$, the greatest possible $\Delta$ has order $N^{-1/M}$. Rational free-propagation times attain this order.

For the upper bound, form the $N$ vectors of adjacent phase increments $(\phi_l(j+1)-\phi_l(j))_l$ for $0\le j<N$ in the unit $M$-torus. Two different indices $j,k$ give the competing pairs $(j+1,k)$ and $(j,k+1)$. Divide each coordinate into $b=\lfloor(N-1)^{1/M}\rfloor$ equal intervals. There are only $b^M<N$ boxes. Two vectors in one box give $\Delta\le1/b$ for every mask design.

For an explicit lower bound choose a prime $N<p<2N$ by Bertrand's postulate. Set $B=\lceil p^{1/M}\rceil$ and take the $M$ times
\[
 t_l=\pi B^l/p,\qquad 0\le l<M .
\]
Every competing pair gives a product $k=ij$ as in the first-width calculation. Since $i,j>0$ and $i+j\le N<p$, this product is nonzero modulo $p$. Its mask separations are $\|kB^l/p\|$. Let $r_l$ be the centered residue of $kB^l$ modulo $p$. If every $|r_l|<p/(2B)$, then $|B r_l|<p/2$, so $r_{l+1}=B r_l$ for $l<M-1$. Consequently $|r_{M-1}|=B^{M-1}|r_0|\ge B^{M-1}\ge p/B$, a contradiction. Hence
\[
 \Delta\ge\frac{1}{2\lceil p^{1/M}\rceil}\ge\frac{1}{4(2N)^{1/M}}.
\]
For example $N=100$ and $M=4$ give numerators $1,4,16,64$ over the common denominator $101$ for the times in units of $\pi$. Every collision then separates by at least one eighth of a turn in some exposure.

## Antecedents and verification

The autocorrelation of a masked signal is the standard object in Fourier phase retrieval. Jaming gives two-transform uniqueness results for other function classes, including finite Hermite expansions. The free-propagation derivative used here is the classical transport-of-intensity measurement. The statements here concern universally identifying phase masks on a specified lattice aperture, the exact first ambiguous rational width, and rational quadratic dispersions. Priority of these formulations has not been established. [Coded diffraction and masked Fourier measurements](https://arxiv.org/abs/1705.09590) · [Jaming on fractional Fourier transforms](https://arxiv.org/abs/1009.3418) · [Transport-of-intensity reconstruction](https://arxiv.org/abs/1412.1943)

Run `.venv/bin/python -B observation/phase-mask-fringes/check.py` from the repository root. The checker reconstructs complex coefficients on 198 signals using exact Gaussian rational arithmetic, verifies both tabulated multifrequency collisions at their exposure times, and compares the first-width formula against direct search for periods through 150.

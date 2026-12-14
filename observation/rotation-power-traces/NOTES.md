# Two power traces of one random rotation

A Haar matrix in $SU(2)$ has eigenvalues $e^{\pm i\theta}$ for $0\le\theta\le\pi$. Compare its angle law $H$ to the uniform angle law $U$. At every power $k\ge3$, the normalized trace $X_k=\tfrac12\operatorname{tr}(M^k)=\cos(k\theta)$ has exactly the same arcsine law under both experiments.

Measure powers 97 and 101 on the **same** matrix. The pair retains the entire total variation distance $1/\pi$ between the two laws. Every polynomial of total degree at most 97 in those measurements has the same expectation under both. At degree 98 an explicit bounded polynomial separates their expectations by $1/4$. This is the longest possible delay with two coprime powers up to 101.

The seed uses the manifold-statistics and algebraic-functions entries in draw 3. The two observed laws live on the same Chebyshev plane curve $T_n(x)=T_m(y)$. Stabilization of the eigenvalue distribution at high powers is classical, as is the geometry of these curves. The questions here concern the least distinguishing moment, its worst case over power choices, and its effect under noise. [Rains on powers of Haar matrices](https://authors.library.caltech.edu/records/013c4-3kf87) · [Chebyshev plane curves](https://arxiv.org/abs/0902.3440)

## Information in the pair

Unit quaternions identify Haar $SU(2)$ with uniform measure on the unit three-sphere. Its polar volume element gives $dH=(2/\pi)\sin^2\theta\,d\theta$, whereas $dU=d\theta/\pi$. Thus $dH-dU=-\cos(2\theta)\,dU$. Every nonconstant Chebyshev moment of $X_k$ is the expectation of $\cos(jk\theta)$ with $j\ge1$. For $k\ge3$ these vanish under both laws by orthogonality. Under $U$ the pushforward is the arcsine measure $dx/(\pi\sqrt{1-x^2})$. Polynomials determine a probability measure on this compact interval.

Fix coprime integers $3\le m<n$. If another $\phi\in[0,\pi]$ gives the same observations as $\theta$, then $m\phi=\pm m\theta\pmod{2\pi}$ and $n\phi=\pm n\theta\pmod{2\pi}$. Equal signs force $\phi=\theta$ by coprimality and the interval restriction. Opposite signs force $\theta/\pi$ to be rational. Off a countable null set the angle therefore has a measurable inverse from the observed pair (one may explicitly select the first matching candidate from the finite $m$-trace fiber). Its two laws have TV distance
$$
\tfrac12\int_0^\pi |\cos(2\theta)|\,d\theta/\pi=1/\pi.
$$

## The first polynomial test

Write $T_a(\cos t)=\cos(at)$ and set
$$
D(m,n)=\min\{a+b:\ a,b\ge1,\ |am-bn|=2\}.
$$
The products $T_a(x)T_b(y)$ for $a+b\le d$, including indices zero, form a basis for polynomials of total degree at most $d$. For positive indices, expand $\cos(am\theta)\cos(bn\theta)$ into half the sum at the difference and sum frequencies. Since $am+bn>2$, the expectation under $H$ minus that under $U$ is exactly $-1/4$ if $|am-bn|=2$ and zero otherwise. Single-coordinate tests have zero difference. Thus $D$ is the exact first distinguishing degree. For the pair $(97,101)$ the witness is $T_{50}(x)T_{48}(y)$.

## Sharp power budget

**Theorem.** For integer $B\ge15$, the maximum of $D(m,n)$ over coprime $3\le m<n\le B$ is $B-3$ if $B$ is odd and $B-4$ if $B$ is even.

Choose the largest odd $n\le B$ and set $m=n-4$. One solution of $am-bn=2$ has $(a,b)=((n-1)/2,(n-5)/2)$. All solutions of that sign differ by multiples of $(n,m)$. The solutions of the opposite sign are their negatives modulo this period, so the two least positive solutions, one for each sign, have sums $n-3$ and $n-1$. This gives the lower bound.

For the upper bound let $h=n-m$. For any coprime pair the positive solution of $am-bn=2$ with $1\le a<n$ also has $1\le b<m$ (indeed $am-2$ is positive and divisible by $n$). The complementary pair $(n-a,m-b)$ solves the opposite sign. Thus $D\le\lfloor(m+n)/2\rfloor$. For $h\ge7$ this is at most $B-4$. For $h=6$, $n$ is odd, so the same bound by $n-3$ suffices for either parity of $B$. The computation for $h=4$ above applies to odd $n\ge9$; the remaining admissible pair $(3,7)$ has $D=4$ by $(3,1)$.

For $h=1,2$, choosing $a=b=2/h$ gives $D\le4$. For $h=3,5$ choose $k\in\{1,\ldots,\lfloor h/2\rfloor\}$ with $kn\equiv\pm2\pmod h$. Set $a=(kn\mp2)/h$ with the appropriate sign and $b=a-k$. These are positive because $km>2$. Then $|am-bn|=2$ and $a+b\le(2kn+4)/h-k$. This is at most $(2B+1)/3$ for $h=3$ and $(4B-6)/5$ for $h=5$, both at most $B-4$ in the stated range.

## How much survives fixed measurement noise?

Add independent $N(0,\sigma^2)$ errors to the two coordinates, with any fixed $\sigma>0$. Write $V_\sigma(m,n)$ for the total variation distance of the resulting laws. Along **any** sequence of admissible pairs with $D=D(m,n)\to\infty$,
$$
\lim \frac{\log V_\sigma(m,n)}{D\log D}=-\tfrac12 .
$$

For an upper bound, write $\Delta_{a,b}$ for the difference between the two signal moments $\mathbb E[X_m^a X_n^b]$. These are zero through degree $D-1$ and bounded by two thereafter. Relative to the centered Gaussian error density $g$, a translate by $(x,y)$ has likelihood ratio $\exp((xz_1+yz_2)/\sigma^2-(x^2+y^2)/(2\sigma^2))$. Its inner product in $L^2(g)$ with the ratio for a translate by $(u,v)$ is $\exp((xu+yv)/\sigma^2)$. Integrate this identity twice against the signed difference of the two signal measures and expand the exponential. Bounded signals justify absolute convergence. By Cauchy–Schwarz the smoothed distance satisfies
$$
4V_\sigma^2\le\sum_{a,b\ge0}\frac{\Delta_{a,b}^2}{a!b!\sigma^{2(a+b)}}
\le 4\sum_{k\ge D}\frac{(2/\sigma^2)^k}{k!}.
$$
Stirling's formula gives a limsup at most $-1/2$.

For a lower bound choose an attaining witness $P(x,y)=T_a(x)T_b(y)$. Put $F(z)=\mathbb E_W P(z+i\sigma W)$ with $W$ a standard real Gaussian vector of dimension two. For an independent standard Gaussian vector $Z$, each coordinate of $Z+iW$ is rotationally invariant in the complex plane, so every positive holomorphic moment vanishes. Coordinate independence gives $\mathbb E_Z F(x+\sigma Z)=P(x)$. Hence the two smoothed expectations of $F$ differ by $1/4$.

For fixed $q>1$, the Chebyshev recurrence gives $|T_j(w)|\le(1+2|w|)^j$. Under either experiment Jensen's inequality and this bound yield
$$
\|F(X+\sigma Z)\|_q\le (C_{q,\sigma}\sqrt D)^D.
$$
Indeed the integrand is bounded by $(3+2\sigma(\|Z\|+\|W\|))^D$, whose $L^q$ norm is controlled by the Gaussian moment bound $\|Z_j\|_{qD}\le C\sqrt{qD}$ (and likewise for $W$). If $\nu$ is the signed difference of the smoothed laws, its variation measure is dominated by their sum and has mass $2V_\sigma$. Hölder's inequality gives
$$
1/4\le(2V_\sigma)^{1-1/q}\,2^{1/q}(C_{q,\sigma}\sqrt D)^D .
$$
The liminf is therefore at least $-q/(2(q-1))$ for every fixed $q>1$. Letting $q\to\infty$ gives the stated limit.

## The critical noise scale for powers four apart

For odd $n\to\infty$ set $m=n-4$. If $n\sigma_n\to\infty$, the noisy TV tends to zero. For every finite $C$, it is bounded below by a positive constant depending only on $C$ whenever $n\sigma_n\le C$.

For the upper bound, use a uniform angle on the full circle, which gives the same experiments after folding. The signed mixing density relative to uniform measure is $-\cos(2\theta)$. Choose $\delta$ to be the nearest multiple of $2\pi/n$ to $\pi/2$, so $|\delta-\pi/2|\le\pi/n$. Shifting $\theta$ by $\delta$ preserves the $n$-trace exactly. It moves the $m$-trace by at most $4\pi/n$, since $m\delta\equiv-4\delta\pmod{2\pi}$. The sum of the two signed mixing densities at $\theta$ and $\theta+\delta$ has absolute value at most $2\pi/n$. Average the signed Gaussian mixture with its shifted-angle representation. Pairing the corresponding terms gives $V_{\sigma}\le O(1/n+1/(n\sigma))$, since two Gaussians with equal covariance $\sigma^2 I$ and means distance $h$ apart have TV at most $h/(2\sigma)$ by Pinsker's inequality.

For the lower bound start with the bounded witness $T_a(x)T_b(y)$ at $a+b=n-3$. Clip both inputs to the interval $[-1+\varepsilon,1-\varepsilon]$ to obtain $f$ on the entire plane. All four one-coordinate marginals are arcsine, so choosing $\varepsilon>0$ sufficiently small and fixed leaves a signed expectation gap at least $1/8$ (each change is supported on the discarded tails). Now $\|f\|_\infty\le1$ and its Lipschitz constant is $O_\varepsilon(n)$ by differentiating $\cos(a\arccos x)$ on the clipped interval.

Choose a real even Schwartz kernel $k$ on the plane with integral one and smooth compactly supported Fourier transform. For $L=Kn$ set $k_L(z)=L^2k(Lz)$. The uniform approximation error $\|f*k_L-f\|_\infty$ is bounded by $O_\varepsilon(n/L)\int\|z\||k(z)|\,dz$. A sufficiently large fixed $K$ leaves a signed gap at least $1/16$. Undo the Gaussian smoothing on this frequency range by defining $h$ via
$$
\widehat h(\xi)=e^{\sigma^2\|\xi\|^2/2}\widehat k(\xi/L)
$$
in the angular-frequency Fourier convention. Its $L^1$ norm is bounded in terms of $K,C,k$ only. Indeed after rescaling frequency by $L$ its multiplier is smooth on a fixed compact support, with derivatives of every fixed order bounded uniformly for $\sigma L\le KC$. Fourier inversion and integration by parts give a uniform integrable bound for the rescaled inverse transform. The bounded statistic $f*h$ after Gaussian noise has the expectation of $f*k_L$ before noise, since convolution with the Gaussian cancels the multiplier. Its supremum norm is at most $\|h\|_1$, proving the asserted lower bound.

**Remaining question.** At $\sigma=c/n$ for fixed $c>0$, is there a limiting TV profile, and how does it depend on $c$? The scale criterion supplies positive lower bounds at every fixed $c$ and an upper bound tending to zero as $c$ increases.

Run `python3 -B observation/rotation-power-traces/check.py` from the repository root. The checker compares against exact Laurent-polynomial moments, verifies the sharp budgets through 250, and tests the Gaussian deconvolution identity on explicit moments. The noisy asymptotic is proved above. Priority for these sharp observation bounds has not been established.

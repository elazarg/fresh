# An averaging schedule that can lose any one meeting round

Seventeen particles start with one unit of heat on particle zero. After five exposures, **every particle except one holds exactly \(1/16\)**. The remaining particle is cold. Its identity follows from the final exposure. This schedule also minimizes the worst effect of losing one exposure among schedules that mix optimally when intact.

## Meetings

Label particles by \(x\in\mathbb F_p\), where \(p\) is an odd prime. In frame \(s\), particle \(x\) is at position \(x^2-2sx\). Distinct particles coincide precisely when their labels sum to \(2s\). Open a shutter at a chosen frame and let each coincident pair share its heat equally. Frames repeat periodically, so any exposure order is possible. Opening at each frame once makes every unordered pair meet exactly once. This gives the circle construction for round-robin matchings, with one player idle at each round. [Circle-method schedules](https://research.tue.nl/en/publications/round-robin-tournaments-generated-by-the-circle-method-have-maxim-2/)

For a schedule \(s_0,\ldots,s_D\), let \(\rho\) be the largest possible ratio of final to initial Euclidean norm of the temperature deviations from the mean. Write \(d_j=s_j-s_{j-1}\). After an exposure the profile \(g\) in coordinates centered at that frame is even. In coordinates centered at the next frame the profile becomes
\[
g_{\rm new}(y)=\tfrac12[g(y+d_j)+g(y-d_j)].
\]
Hence a cosine mode \(k\) is multiplied by \(\cos(2\pi k d_j/p)\). The first exposure projects onto the even functions centered at \(s_0\), and each vector in that subspace is an attainable input. Consequently
\[
\rho=\max_{1\le k\le(p-1)/2}
 \left|\prod_{j=1}^D\cos(2\pi k d_j/p)\right|.
\]

## Optimal intact schedules [proved]

Every schedule satisfies \(\rho\ge2^{-D}\). Some schedule attains equality **exactly when** \(2^D\equiv+1\) or \(-1\bmod p\). Let \(\sigma\in\{+1,-1\}\) denote the sign of that congruence. In centered coordinates every optimal schedule attaining this bound takes the profile \(g\) after the first exposure to
\[
  \bar g+\sigma\,2^{-D}(g-\bar g).
\]
Thus the residual is a small copy of every surviving temperature difference. All its signs can reverse together.

Let \(N_y\) count the \(2^D\) choices giving \(\sum_j\pm d_j=y\). The moving-frame kernel is \(N/2^D\). Write \(2^D=mp+r\), with \(1\le r<p\). Among all integer vectors of this sum, \(\sum_yN_y^2\) is minimized by \(r\) counts \(m+1\) and \(p-r\) counts \(m\). Moving a unit from a larger count to a smaller one decreases the sum of squares whenever their difference is at least two. Parseval for the unnormalized Fourier transform gives
\[
 (p-1)(2^D\rho)^2\ \ge\ p\sum_y N_y^2-2^{2D}\ \ge\ r(p-r)\ \ge\ p-1 .
\]
Equality at \(2^{-D}\) forces \(r=1\) or \(p-1\) and a single exceptional count. Symmetry \(N_y=N_{-y}\) puts the exception at zero. Conversely, increments \(d_j=(-2)^{j-1}\) give signed sums equal as a multiset to \(2t-(2^D-1)\) for \(0\le t<2^D\), by binary expansion. Multiplication by two is invertible, so when \(r=1\) or \(p-1\) the counts are exactly as required. This proof of the intact result works on any odd cyclic ring when the matchings are defined by reflection. The particle collision interpretation uses a field.

For \(p=17\), use frames \(0,1,-1,3,-5\). From a unit mass at zero the exception is the final center, \(-5\), and \(\sigma=-1\).

## One missing exposure [proved]

Fix \(D\ge1\) with \(2^D\equiv\pm1\bmod p\). Among schedules attaining \(2^{-D}\) intact, the smallest possible **worst residual after deleting any one entire exposure** is
\[
 \frac{2^{-D}}{\sin(\pi/(2p))}.
\]
The alternating powers schedule attains this number for *each* deleted exposure. Frames may be revisited. The optimization fixes intact optimality in advance.

Deleting an endpoint removes its neighboring increment. In an optimal schedule every nonconstant mode has intact multiplier of magnitude \(2^{-D}\), by the equality argument. No increment vanishes, since dropping a repeated frame would give the same norm in fewer rounds, violating the lower bound. Thus the largest multiplier after losing the endpoint is \(2^{-D}/\min_{k\ne0}|\cos(2\pi k d/p)|\). Every nonzero \(d\) permutes the nonzero frequencies, and the minimum is \(\sin(\pi/(2p))\). This proves the unavoidable loss. Deleting an interior exposure in the proposed schedule merges successive increments \(d,-2d\) into \(-d\). The multiplier for the merged step equals the original multiplier for \(d\). The deleted schedule therefore has the original multiplier with just the factor for \(-2d\) removed in every mode. Its largest absolute value is the same as after an endpoint loss.

## Same meetings, different order [proved]

For one pass through all \(p\) frames, natural order \(0,1,\ldots,p-1\) gives \(\rho=\cos(\pi/p)^{p-1}\), which tends to one. The order \(0,-1,1,-2,2,\ldots\) gives \(\rho=2^{-(p-1)}\), the optimum. Its successive increments have the form \(\pm j\) for \(1\le j<p\). For \(\zeta=\exp(2\pi i/p)\),
\[
 \prod_{j=1}^{p-1}|2\cos(2\pi k j/p)|
 =\prod_{j=1}^{p-1}|1+\zeta^{2kj}|=1
\]
by evaluating \((X^p-1)/(X-1)\) at \(-1\). At \(p=101\) the two residuals are about \(0.95277\) and \(7.89\times10^{-31}\), despite exactly the same meetings.

**Prior tools and remaining question.** Finite-time symmetric pairwise gossip has a known power-of-two obstruction. The intact arithmetic here reduces to signed subset-sum counts. Equidistribution of nonempty subset sums of units and transformations of finite-sums multisets by doubling orbits have been studied directly. The single-erasure result uses the order of adjacent increments, information the intact subset-sum multiset discards. The optimum when every frame must occur exactly once and any one of them may be lost remains open in these notes. Priority of the scheduling statements is unverified. [Shi et al., finite-time gossip](https://arxiv.org/abs/1206.0992) · [Equally distributed subset sums](https://arxiv.org/abs/2304.14141) · [Glaudo and Kravitz, subset-sum reconstruction](https://arxiv.org/abs/2305.11062)

Run `.venv/bin/python geometry-physics/collision-averaging/check.py` from the workspace root. The checker directly pairs sites using integer counts, exhausts small schedules and compares the erased meeting matrices with their predicted norms.

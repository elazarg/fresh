# How small a change of order can erase the mean of all schedules?

Take \(n\) ticks each of two clocks. Every interleaving of their ticks has equal probability. A dial advances by \(\theta_{ij}\) if the \((j+1)\)-st tick of the second clock precedes the \((i+1)\)-st of the first. Swapping two adjacent ticks of different clocks changes the reading by exactly one assigned angle. Average the unit vectors shown on the dial over all schedules.

Let \(\eta(n,s)\) be the smallest possible maximum absolute angle that makes this mean exactly zero, using at most \(s\) nonzero angles. To see that a minimum exists, restrict all angles to \([-\pi,\pi]\) by reducing modulo \(2\pi\), which preserves feasibility and cannot increase the objective. The support and cancellation constraints give a closed subset of this compact cube. It is nonempty for \(s\ge1\): a single diagonal cell lies below half the paths by transposition, and assigning it angle \(\pi\) gives cancellation. For \(1\le s\le n^2\),

\[
 \eta(n,s)\asymp\max\{1/s,\ n^{-3/2}\}.
\]

The constants are absolute. More precisely, whenever \(s=o(n^{3/2})\) as \(n\to\infty\),

\[
 s\,\eta(n,s)\ \longrightarrow\ \pi .
\]

The construction uses **the same positive angle at every active pair**. The positions of the pairs do the work. If all \(n^2\) pairs must receive one common angle, the first positive zero instead occurs at exactly \(\pi/n\).

The seed was the GRH repository's induction that moves a path across one square at a time. Taking a uniform average of circular readings is the experiment introduced here. The uniform-angle experiment already occurs in the exact directed-path interference calculation of Lin and Nori. I found no result settling the bounded, spatially varying angles with the support constraint above in the sources I sampled. [GRH grid paths and turns](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/GridPaths.lean#L5-L23) · [Lin and Nori](https://arxiv.org/abs/cond-mat/9611226)

## Why every assignment has a minimum cost

Represent the clocks by east and north steps on the \(n\)-square. The phase of a path \(P\) is \(\Phi(P)=\sum_{c\text{ below }P}\theta_c\). Equivalently the center of cell \((i,j)\), \(0\le i,j<n\), is below the path exactly when \(H_k>j-i\), where \(k=i+j+1\) and \(H_k=y_k-x_k\) is the path height after \(k\) steps. Equality is impossible by parity. The objective is \(\mathbb E e^{i\Phi(P)}\).

If \(|\theta_c|\le\eta\), all phases lie in an interval of length at most \(s\eta\), including for signed angles. An open semicircle has positive projection on its midpoint direction. Thus cancellation requires \(s\eta\ge\pi\).

For the second bound compare each path with the alternating path \(P_0\), whose heights have absolute value at most one. In layer \(k\) the cell thresholds are spaced by two, so the number of cells on different sides of the two paths is at most \(|H_k-H_k(P_0)|/2\). The increments of \(H\) are sampled without replacement from \(n\) signs of each kind, whence

\[
 \mathbb E H_k=0,\qquad \mathbb E H_k^2=\frac{k(2n-k)}{2n-1}\le n .
\]

It follows that the expected number of disagreeing cells is at most \(n(\sqrt n+1)\). Using \(|e^{ix}-e^{iy}|\le |x-y|\), a zero mean requires

\[
 1=\big|\mathbb E(e^{i\Phi(P_0)}-e^{i\Phi(P)})\big|
 \le \eta\, n(\sqrt n+1).
\]

This bound on arbitrary fields is why adding active cells beyond order \(n^{3/2}\) eventually ceases to improve the scale.

## A patch whose cells almost always agree

For small \(a,b>0\) consider the cells

\[
 D=\{(i,j): |i+j+1-n|\le an,\quad |j-i|\le b\sqrt n\}.
\]

This patch is long along the diagonal and narrow across it. Its size is \(\asymp abn^{3/2}\) whenever \(an,b\sqrt n\to\infty\) and \(a,b\) are bounded by a sufficiently small absolute constant. Indeed the two displayed integer coordinates fill a rectangle with one parity constraint, inside the board. Transposition preserves the patch.

Let \(I=1_{\{H_n>0\}}\). Uniformly for each cell in \(D\), its below-path indicator disagrees with \(I\) with probability at most

\[
 \delta=\Pr(|H_n|\le 2b\sqrt n)
       +\max_{|k-n|\le an}\Pr(|H_k-H_n|\ge b\sqrt n)
       =O(b+n^{-1/2}+a/b^2).
\]

For the first term the maximum point mass of \(H_n\) is \(O(n^{-1/2})\), by the central binomial estimate applied to \(\binom n{(n+h)/2}^2/\binom{2n}{n}\) at an admissible height \(h\). For the second term the variance of a block of \(l=|k-n|\) increments is \(l(2n-l)/(2n-1)\), and Chebyshev applies. Outside these two events the midpoint and the cell give the same side.

Choose a transpose-invariant subset of \(m\) patch cells. Every \(m\le |D|\) is possible for large \(n\), since the patch contains diagonal cells and the other cells come in pairs. Let \(R\) be the fraction below the path. Then \(\mathbb E|R-I|\le\delta\). Transposing the whole path sends \(R\) to \(1-R\), so the centered mean \(f(z)=\mathbb E e^{iz(R-1/2)}\) is real. Furthermore

\[
 |f(z)-\cos(z/2)|\le |z|\delta .
\]

Indeed the real part with \(R\) replaced by \(I\) is \(\cos(z/2)\) for either value of \(I\). The bound follows from the Lipschitz constant of the cosine. The parameter \(z\) corresponds to assigning angle \(z/m\) to each chosen cell.

First fix \(b\) small and \(a\) small relative to \(b^2\), so \(2\pi\delta<1\) for large \(n\). Then \(f(0)=1\) and \(f(2\pi)<0\). At some intermediate angle the mean cancels **exactly**. Taking \(m=\min(s,|D|)\) gives the upper bound at all supports for large \(n\). For the finitely many smaller \(n\), a single diagonal cell with angle \(\pi\) cancels by transposition, so absolute constants suffice throughout.

For \(s=o(n^{3/2})\), take

\[
 b=\big(\max\{s/n^{3/2},\,n^{-1/4}\}\big)^{1/8},\qquad a=b^3.
\]

Now \(an,b\sqrt n\to\infty\), the patch has room for \(m=s\), and \(\delta\to0\). For every fixed \(0<\varepsilon<\pi\), eventually \(f(\pi+\varepsilon)<0\). Combining this with the semicircle lower bound proves the sharp sparse constant. Each step of the construction uses ordinary uniform sampling of clock schedules.

## A finite comparison

When every cell carries \(\theta\), the unnormalized sum over paths counts paths by the area beneath them. It is the Gaussian binomial \(\prod_{j=1}^n (1-q^{n+j})/(1-q^j)\) at \(q=e^{i\theta}\). No numerator or denominator vanishes for \(0<\theta<\pi/n\), and at \(\pi/n\) precisely the last numerator vanishes. [Area enumeration, Theorem 5.3](https://maths.qmul.ac.uk/~pjc/ec/l5.pdf) · [Directed-path phase calculation](https://arxiv.org/abs/cond-mat/9611226)

The uniform field already produces a measurable loss at the smaller \(n^{-3/2}\) scale. For fixed real \(\alpha\) and \(\theta=\alpha n^{-3/2}\), its centered, normalized mean tends to \(\exp(-\alpha^2/12)\). Indeed, writing the product above as a ratio of normalized sines gives logarithm \(-n^2(2n+1)\theta^2/24+O(n^5\theta^4)\) by the Taylor expansion of \(\log(\sin x/x)\). The central patch produces an exact zero on this same scale. [Lin and Nori, equation (13)](https://arxiv.org/pdf/cond-mat/9611226#page=5)

For \(n=128\), keep only cells with \(|i+j+1-128|\le32\) and \(|j-i|\le5\). These are 358 of the 16,384 possible pairs. Their shared angle gives a zero between **0.0131 and 0.0132 radians**, while the first zero with every pair active is \(\pi/128\approx0.02454\). This patch illustrates the \(n^{-3/2}\) scale. Its rescaled zero \(358\theta\approx4.71\) differs visibly from the limiting constant \(\pi\) in the sparse regime. The interval is certified by counting paths with integer arithmetic and enclosing each endpoint's centered cosine mean by rational Taylor bounds. The checker also enumerates every schedule for \(n\le7\) and compares its histogram with an independent recurrence. [Reproducible check](grid_cancellation_check.py)

This is the patch's first positive zero. On \(0<z<2\pi\), \(f'(z)=-\mathbb E[(R-1/2)\sin(z(R-1/2))]<0\) since \(0\le R\le1\) and some paths have \(R=0\). The figure shows which cells are active and how the mean crosses zero. [Clock paths and mean reading (PDF)](grid_cancellation_figure.pdf)

The leading constant for the unrestricted \(n^{-3/2}\) regime and the shapes of optimal active sets at that scale remain undetermined here.

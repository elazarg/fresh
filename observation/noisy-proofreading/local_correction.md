# When every optimal proofreader leaves an impossible word untouched

Two consecutive entries in [Ideas 2, DL 14–15](../../sources/ideas-2.md) propose revealing a random portion of a word's diacritics, and ask whether judging each proposed mark is easier than supplying the marks. Here is a binary model in which the difference between a judgment and its confidence is decisive.

A clean word \(X\in\{0,1\}^n\) comes from an arbitrary distribution \(P\). Independently flip each bit with known probability \(0<e<1/2\), giving a proposed word \(Y\). A calibrated proofreader returns \(C_i^P(y)=\Pr(X_i=y_i\mid Y=y)\). A yes/no proofreader returns the more probable answer. A block proofreader chooses the single most probable clean pattern on the specified block, given the entire proposed word.

## Two incompatible languages share a perfect decision rule

In one language all even-parity words have equal probability. In the other all odd-parity words do. The two generators have disjoint supports. For both languages, for every proposed word, the unique optimal decision on every block of at most \(n-2\) positions is to **copy the proposed block exactly**. On \(n-1\) positions copying is still optimal, with a tie possible. On the full word the two languages have disjoint sets of optimal answers. In particular for \(n\ge3\) both optimal single-mark judges say “correct” at every position, even when the proposed word is impossible in their own language. Optimality refers to probability of exactly recovering the block.

Write \(a=1-2e\), \(q=1-e\), and let \(\tau=1\) when the observed word has the language's parity and \(-1\) otherwise. For any proposed set of \(d\) flips on a block of size \(k<n\), the posterior probability of that exact correction on the block is

\[
\frac{q^{k-d}e^d(1+\tau(-1)^d a^{n-k})}{1+\tau a^n}.
\]

Indeed the unobserved noise bits outside the block have parity bias \(a^{n-k}\), by the product formula for independent bit parities (Gallager's lemma). Taking the most probable correction is MAP decoding for the block of a single-parity-check code. [Gallager, *Low-Density Parity-Check Codes*](https://dspace.mit.edu/entities/publication/6efcd810-4862-40aa-b4e7-88dc677a413c) Within either parity of \(d\), the most probable correction has the fewest flips. Only zero and one flip compete. For \(\tau=1\) copying wins. For \(\tau=-1\) it wins strictly when \(q(1-a^{n-k})>e(1+a^{n-k})\), or \(a>a^{n-k}\). This gives the stated threshold.

## What is hidden in the confidence?

The two languages' per-bit confidences differ by exactly the same amount at every word and position:

\[
   \Delta_n=\frac{(1-a^2)a^{n-1}}{1-a^{2n}}.
\]

This follows by taking \(k=1,d=0\) in the preceding formula for the two values of \(\tau\). At twenty bits and a one-in-four flip probability, the gap is about \(1.43\times10^{-6}\). A thresholded judgment discards it entirely.

Exact confidence on every candidate determines **every** clean source law. Let \(p\) be the law of \(Y\), which is everywhere positive. Write \(y^i\) for \(y\) with bit \(i\) flipped and \(\kappa=q/e\). Taking the conditional expectation of the changed channel likelihood gives

\[
       \frac{p(y^i)}{p(y)}=\kappa^{-1}C_i^P(y)+\kappa(1-C_i^P(y)).
\]

These ratios determine \(p\) on the connected cube by multiplication along paths and normalization. The binary noise matrix has eigenvalues \(1,a\); its tensor power is invertible and recovers \(P\). This is a discrete score and a channel inversion. Both have extensive precedents. [Meng et al. on discrete scores](https://proceedings.neurips.cc/paper_files/paper/2022/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html) · [De, O'Donnell and Servedio on noisy population recovery](https://theoryofcomputing.org/articles/v016a006/)

**A sharp exponential rate.** Let \(D_n(e)\) be the smallest possible maximum per-bit confidence difference between any two clean source laws with disjoint supports. The maximum runs over *all* proposed words and positions. Then

\[
 \frac{\log(1+a^n)}{n(\kappa^2-1)}\ \le\ D_n(e)\ \le\ \Delta_n,
 \qquad \lim_{n\to\infty} D_n(e)^{1/n}=1-2e.
\]

The upper bound is the parity example. For the lower bound, let \(p,p'\) be the two noisy laws. The inverse of the one-bit channel has induced \(\ell_1\) norm \(1/a\) (both absolute column sums equal \(1/a\)). The tensor inverse has norm \(a^{-n}\). Hence \(\mathrm{TV}(p,p')\ge a^n\), since the clean laws are at total variation one. If the proofreader confidences are within \(\delta\), their adjacent ratios differ by at most \((\kappa-\kappa^{-1})\delta\). Each ratio is at least \(\kappa^{-1}\), so the log likelihood ratio \(\log(p/p')\) changes by at most \((\kappa^2-1)\delta\) per edge. The cube has diameter \(n\), so its total oscillation is at most \(M=n(\kappa^2-1)\delta\). Normalization puts zero between its extreme values. Thus \(\mathrm{TV}(p,p')=\sum_{p>p'}(p-p')\le\exp(M)-1\), proving the bound. Taking \(n\)-th roots gives the limit. The [finite-noise refinement](proofreader_extrema.md) proves global optimality of uniform parity at sufficiently high noise and for two bits, and gives a general lower bound within a factor of two asymptotically at fixed noise.

## What if some clean marks are supplied?

For the parity pair, revealing clean bits simply fixes the required parity of those still hidden. If \(m\) bits remain hidden, their confidence gap is exactly \(\Delta_m\). Condition on a particular target remaining hidden, and reveal each other bit independently with probability \(\rho\). Then \(m-1\) is binomial with parameters \(n-1,1-\rho\). Since \((1-a^2)a^{m-1}\le\Delta_m\le a^{m-1}\),

\[
(1-a^2)[\rho+(1-\rho)a]^{n-1}
\le \mathbb E[\Delta_m]\le [\rho+(1-\rho)a]^{n-1}.
\]

Revealing any fixed fraction below one leaves an exponentially small gap. A bounded expected number of remaining hidden bits keeps the gap bounded away from zero for fixed noise. These conclusions concern Bayes decisions and ideal confidence precision in this binary experiment. Training cost or natural-language diacritics would require an empirical model.

The [exact checker](local_correction_check.py) enumerates clean words, noise patterns and all proposed words on small cubes. It checks block decisions, confidence gaps, random hints, and recovery of an asymmetric distribution from its single-mark confidences. Priority for the minimax rate in this proofreader formulation is unverified.

For two source laws, the high-noise limit also determines the fewest coordinates whose joint distributions differ. On affine languages this equals the width of an optimal reversible safety invariant. [Proof and exact coefficient](ideas_connections.md)

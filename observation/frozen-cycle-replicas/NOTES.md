# How long must the disorder stay frozen to detect a frustrated loop?

Take a ring of \(L\ge3\) Ising spins. Its bond signs \(B_e\) are sampled uniformly subject to a fixed product \(\tau=\prod_e B_e\in\{+1,-1\}\). The negative product represents a frustrated loop. Equivalently, start with one sign pattern of product \(\tau\) and independently flip the sign convention at each site. A batch consists of independent snapshots conditional on these frozen signs. Between batches redraw the signs, keeping the same unknown \(\tau\).

At each snapshot **one** uniformly selected bond is active; its identity is hidden. Given active bond \(e=ij\), the spin vector \(x\) has density \(1+a B_e x_i x_j\) relative to uniform spins, where \(0<a\le1/2\). This is the equilibrium law of a single Ising coupling with \(a=\tanh(\beta |J|)\); all other bonds are inactive for that snapshot. The full spin vector is observed. Frustration here describes the signs across the schedule of activations.

**Theorem.** Suppose no batch may exceed \(R\) snapshots. If \(R<L\), the two products of signs give identical data at every total sample size. For \(R\ge L\), the least total number of snapshots in a deterministic choice of independent batches required for optimal equal-prior error at most \(1/4\) satisfies
\[
  T_*(a,R)\asymp_L a^{-2}\max\{1,(Ra^2)^{1-L}\}.
\]
Constants depend only on the fixed ring size. With the minimum useful batch of \(L\), detection costs order \(a^{-2L}\). Keeping the same signs for order \(a^{-2}\) snapshots brings the total down to order \(a^{-2}\). For a **single** batch of size \(r\) with \(a\downarrow0,\ ra^2\to s\in(0,\infty)\), the exact limiting total variation distance is
\[
                  \bigl(2\Phi(\sqrt{s}/L)-1\bigr)^L ,
\]
where \(\Phi\) is the standard Gaussian distribution function.

## Two comparisons remove the hidden bond label

In an auxiliary experiment observe a uniform edge label \(e\) and a bit \(Y\) with conditional mean \(uB_e\). The original experiment can be simulated from this labeled experiment at \(u=a\): choose \(x\) uniformly subject to \(x_i x_j=Y\), then discard \(e\). Conversely, from an original snapshot, choose a *new* independent uniform edge \(f\) and return its label with the bit \(x_{f_1}x_{f_2}\). Distinct edge characters \(\chi_e(x)=x_ix_j\) are orthogonal under uniform spins. The original conditional density is \(1+(a/L)\sum_e B_e\chi_e(x)\), so the new bit has mean \((a/L)B_f\). These independent operations on each snapshot bound the information in a whole batch between the labeled experiments at \(u=a/L\) and \(u=a\).

## How much one batch reveals

In the labeled experiment let \(n_e\) count samples of each edge. Under a reference law let all \(L\) signs be independent fair bits. Given the labeled data, the posteriors for different signs are independent. On an edge with \(n\) outputs and sum \(S\), the posterior sign mean is \(m=\tanh(S\,\operatorname{artanh}u)\) by the likelihood ratio. Thus, relative to the reference output law, the two parity-conditioned likelihoods are \(1\pm\prod_e m_e\). In particular, missing even a single edge erases all distinction.

Write \(h=1-\rho\), where \(\rho=\int\sqrt{dP_+\,dP_-}\) is the affinity. Conditional on the labels one has
\[
 \tfrac12\prod_e\mathbb E_0[m_e^2\mid n_e]\ \le\
 h\ =\mathbb E_0[1-\sqrt{1-\prod_e m_e^2}\mid(n_e)]\
 \le\ \prod_e\mathbb E_0[m_e^2\mid n_e].
\]
Here the two factors per edge reduce to one scalar because different edges receive independent observations given the labels under the reference law. The conditional TV is exactly \(\prod_e\mathbb E_0[|m_e|\mid n_e]\). At \(r=L\), each edge appears once with probability \(L!/L^L\), giving labeled TV exactly \(L!(u/L)^L\).

For \(n\ge1\), \(\mathbb E_0 m^2\asymp\min(1,nu^2)\) uniformly in \(0<u\le1/2\). Indeed \(\mathbb E_0[m S]=\mathbb E_0[B S]=nu\) and \(\mathbb E_0 S^2=n+n(n-1)u^2\). Cauchy–Schwarz yields the lower bound \(nu^2/(1+(n-1)u^2)\). For the upper bound use \(|m|\le\min(1,2u|S|)\) in these same second moments. The empty edge has \(m=0\).

Because labels share a common law under both hypotheses, the full labeled affinity deficit is the mean of its conditional deficits. For \(r\ge L\) this gives \(h\asymp_L\min(1,(ru^2)^L)\). For the upper bound each \(n_e\le r\). For the lower bound there is probability bounded below solely in terms of \(L\) that every \(n_e\ge r/(4L^2)\). Indeed, use \(L\) disjoint chunks of \(\lfloor r/L\rfloor\) draws, one per edge. Its count \(X\) of that edge has mean \(m_0=\lfloor r/L\rfloor/L\) and second moment at most \(m_0+m_0^2\). The second moment bound gives \(\Pr(X\ge m_0/2)\ge m_0^2/(4\mathbb E X^2)\ge1/(4(L+1))\). Multiply over the independent chunks. Finally, affinity increases under random post-processing by Cauchy–Schwarz. The two simulations therefore give the original unlabeled deficit
\[
 h_r=0 \ \ (r<L),\qquad h_r\asymp_L\min(1,(ra^2)^L)\ \ (r\ge L).
\]

## Budgeting snapshots

For independent batches the affinities multiply. TV lies between \(1-\rho\) and \(\sqrt{1-\rho^2}\), so reaching TV at least \(1/2\) requires the sum of the batch deficits to exceed a universal positive constant. For each \(r\le R\),
\[
 h_r/r \ \le\ C_L\,a^2\min(1,(R a^2)^{L-1}).
\]
This proves the total sample lower bound. For the reverse bound take
\(r=\min(R,\max(L,\lceil a^{-2}\rceil))\) and repeat this batch independently \(\lceil(\log2)/h_r\rceil\) times. The joint affinity is at most \(1/2\); the estimate on \(h_r\) gives the claimed total. Repetitions with fewer than \(L\) shots each have affinity one.

## The limiting experiment at the transition

Use the uniform spin law for all \(r\) snapshots as reference. For fixed \(B\), the joint likelihood is the product of \(1+(a/L)B\cdot\chi(x_j)\). The \(L\) coordinates of \(\chi\) have mean zero and covariance the identity. For \(ra^2\to s\), the multivariate central limit theorem and the law of large numbers applied to the first and second terms of the logarithm give joint convergence of the likelihoods, for all \(2^L\) patterns, to
\[
 \exp\!\left(\frac{\sqrt s}{L}\, B\cdot Z-\frac{s}{2L}\right),
        \qquad Z\sim N(0,I_L).
\]
The log expansion has remainder \(O(ra^3)=o(1)\), since \(|B\cdot\chi|\le L\). Each likelihood has reference second moment \((1+a^2/L)^r\), uniformly bounded in this limit. Consequently the expectation of the absolute difference of the two parity-mixture likelihoods converges too.

The limiting likelihoods describe independent coordinates \(N(B_e\sqrt{s}/L,1)\) given \(B\). Under the independent-sign reference mixture, the posterior edge means again factor. For a single edge the expected absolute posterior mean equals the TV of \(N(\sqrt{s}/L,1)\) and \(N(-\sqrt{s}/L,1)\), namely \(2\Phi(\sqrt{s}/L)-1\). The parity TV is the product of these \(L\) one-edge numbers. This proves the claimed transition profile without assuming the active labels are observed.

**The cost of hiding the active bond.** In the labeled experiment at \(u=a\) the limiting TV at the same \(s\) is \((2\Phi(\sqrt{s/L})-1)^L\). Indeed \(n_e/r\to1/L\) in probability; conditioned on the labels, each edge is a simple binary test based on \(n_e\) independent biased bits, with optimal threshold at zero sum. The central limit theorem gives one-edge TV \(2\Phi(\sqrt{s/L})-1\) since \(n_e a^2\to s/L\). The conditional product formula and bounded convergence in probability give the assertion. Hiding the labels thus costs a factor **exactly \(L\)** in the limiting batch size needed for any specified nontrivial testing accuracy.

This has a sharp long-ring consequence. Take the weak-contrast limit above first, at each fixed \(L\), and then let \(L\to\infty\). Set \(v_L=2\log L-\log\log L+c\) for a fixed real \(c\). At \(s=L^2 v_L\) without labels, or at \(s=L v_L\) with labels, the one-batch TV converges to
\[
                \exp\!\bigl(-e^{-c/2}/\sqrt\pi\bigr).
\]
In fact \(2L\Phi(-\sqrt{v_L})\to e^{-c/2}/\sqrt\pi\) by the Gaussian tail asymptotic. Substituting in the two product formulas proves the limit. The order of limits is part of this assertion.

Gauge-invariant loop products are classical in spin glasses. The posterior product is the usual parity-check rule in binary inference. Moment degree and sample complexity for random group actions are also established topics; here the batch size controls how long several snapshots share one gauge, with an explicit sample-budget law and limiting testing curve in the single-active-bond experiment. Priority for these statements is unverified. [Nishimori on gauge invariance](https://academic.oup.com/book/5185/chapter/147830066) · [Parity-check inference](https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/1a3ad00d83d1d042da3328a8edd9edc2_chap13.pdf) · [Bandeira et al. on orbit recovery from invariants](https://doi.org/10.1016/j.acha.2023.06.001)

**Open here.** If two randomly selected bonds are active together in each snapshot, what batch-size law replaces the exponent \(L-1\), especially when the active bonds can overlap?

Run `python3 -B observation/frozen-cycle-replicas/check.py` from the workspace root. The checker computes hidden-label TV by direct averaging over spin records, compares both labeled bounds with exact arithmetic, and tests the critical-profile likelihood second moment.

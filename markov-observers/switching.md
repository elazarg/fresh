# A retrospective ranking that reverses under reversible dynamics

Start in state 1 or 2 with equal odds. At the end of period \(m\), learn that the system is in state 3. Which start is more likely? If \(P\) is the transition matrix for one period, compare \(F_m=(P^m)_{13}-(P^m)_{23}\). The posterior contrast is \(F_m/((P^m)_{13}+(P^m)_{23})\).

On three states, one fixed symmetric continuous-time generator gives a constant sign at positive times. Even alternating two such generators cannot reverse the sign when observed at period boundaries. **Three phases suffice for infinitely many reversals**, with strictly positive transition rates throughout. Each phase preserves the same uniform distribution and has zero instantaneous probability current across every edge at that distribution.

There is a further restriction near equal rates. For a fixed schedule of phases perturbed linearly by strength \(\eta\), the first nonzero power governing the oscillation angle is always even. **Every even power is possible with three states and four choices of generator.**

The first twenty observations of an exact three-phase example show how quickly the evidence decays even as its sign keeps changing. [One-page figure](switching_figure.pdf)

## The first negative observation can be calculated

Each phase lasts one time unit. Put \(J=\mathbf1\mathbf1^T/3\), \(\Pi=I-J\), and let \(R\) send states \(1\to2\to3\to1\). Start with

\[
H=\tfrac13\begin{pmatrix}1&-2&1\\-2&1&1\\1&1&-2\end{pmatrix},
\qquad Q_j=-\lambda\Pi+\eta R^jH R^{-j},\quad j=0,1,2.
\]

When \(\lambda>2\eta>0\), each generator has one slow undirected edge of rate \((\lambda-2\eta)/3\) and two faster edges of rate \((\lambda+\eta)/3\). The slow edge changes at each phase. Use row transition matrices and sample after each product \(P=e^{Q_0}e^{Q_1}e^{Q_2}\).

On the two-dimensional contrast plane \(\mathbf1^\perp\), the three conjugates of \(H\) are reflections with axes rotated through \(120^\circ\). Write \(c=\cosh\eta,\ s=\sinh\eta\). On this plane \(U=e^{3\lambda}P\) is the product of the three matrices \(cI+sH_j\), each of determinant one. The trace of a single reflection or a product of three reflections is zero. Each product of two different reflections has trace \(-1\). Therefore

\[
 \tfrac12\operatorname{tr}U=c^3-\tfrac32cs^2=\tfrac12 c(3-c^2).
\]

For \(1<c<2\) this decreases strictly from \(1\) to \(-1\). Define \(\theta=\arccos(c(3-c^2)/2)\). Direct multiplication gives \(e^{3\lambda}F_1=s^2(c+s)>0\). Cayley–Hamilton, together with \(F_0=0\), yields

\[
 F_m=e^{-3\lambda m}s^2(c+s)\frac{\sin(m\theta)}{\sin\theta}.
\]

The sampled ranking has both signs infinitely often. For rational \(\theta/\pi\) the sine sequence repeats and includes exact ties. For irrational \(\theta/\pi\) the angles are dense modulo \(2\pi\). Every angle in \((0,\pi)\) occurs by choosing \(0<\eta<\operatorname{arcosh}2\) and then taking \(\lambda>2\eta\). With \(\eta=\log 2,\ \lambda=3\log 2\), all three transition matrices have rational entries, \(F_1=9/4096\), and \(\cos\theta=115/128\). The first six observations favor state 1 and the seventh favors state 2. When \(\lambda\) is fixed and \(\eta\) is small, \(\theta=(\sqrt3/2)\eta^2+O(\eta^4)\).

Two phases cannot do this. On the contrast plane the two matrix exponentials \(A,B\) are symmetric positive definite, so \(AB\) is similar to the symmetric positive definite matrix \(A^{1/2}BA^{1/2}\). Thus for a nonzero contrast with \(F_0=0\) its sampled score is proportional to \(\rho_1^m-\rho_2^m\) for positive, distinct eigenvalues. A repeated eigenvalue makes the operator scalar and the score zero. Both statements concern sampling at a fixed phase of each full period.

## Why oscillation starts at an even power

Consider any fixed word \(U(\eta)=\prod_{j=1}^b\exp(\eta H_j)\) on the contrast plane, with real symmetric, traceless \(H_j\). This is a three-state Markov protocol after extending each \(H_j\) by zero on constants and adding \(-\lambda\Pi\) to each phase generator. At \(\eta=0\) every off-diagonal rate equals \(\lambda/3>0\), so all rates stay positive for sufficiently small \(|\eta|\). The true period operator on the plane is \(e^{-b\lambda}U(\eta)\).

Near zero, \(L(\eta)=\log U(\eta)\) is real analytic and traceless. Transposing the word and inverting gives \(U(-\eta)=U(\eta)^{-T}\), hence \(L(-\eta)=-L(\eta)^T\). Every odd Taylor coefficient is symmetric and every even coefficient is skew-symmetric. Suppose the first nonzero coefficient has degree \(r\). If \(r\) is odd, a nonzero symmetric traceless \(2\times2\) matrix has negative determinant, so \(L(\eta)\) has real distinct eigenvalues at small positive \(\eta\). If \(r\) is even, the leading skew matrix has positive determinant, giving conjugate imaginary eigenvalues of \(L(\eta)\) and a rotation angle of order \(\eta^r\). The case \(L\equiv0\) has no oscillation. The linear dependence of the stage perturbations on \(\eta\) is part of this statement.

## Building every even order

Take the orthonormal basis \((e_1-e_2)/\sqrt2,\ (-e_1-e_2+2e_3)/\sqrt6\) of the contrast plane and set

\[
A=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
B=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
K=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

Start with \(W_1=e^{\eta B}\). Recursively use the word

\[
 W_{r+1}= e^{\eta A}W_r e^{-\eta A}W_r^{-1}.
\]

To implement the inverse in the normalized plane, reverse the word and flip every perturbation sign. Each physical phase still includes the usual damping \(-\lambda\Pi\) and runs forward in time. The only perturbations used are \(A,-A,B,-B\), and the number of phases is \(b_r=3\cdot2^{r-1}-2\).

If \(W_r=I+\eta^r C_r+O(\eta^{r+1})\), conjugating by \(e^{\eta A}\) and multiplying by \(W_r^{-1}\) gives \(C_{r+1}=AC_r-C_r A\) at degree \(r+1\). Indeed the next Taylor coefficient of \(W_r\) cancels against that of the inverse, or equivalently one may subtract \(W_r\) from its conjugate before multiplying by the inverse. Since \([A,B]=2K\) and \([A,K]=2B\), at every even \(r\) the leading coefficient is \(2^{r-1}K\). The trace-log argument gives the eigenangle

\[
 \theta_r=2^{r-1}\eta^r+O(\eta^{r+1}).
\]

In this basis the observed contrast is \(2/\sqrt3\) times the upper-right entry. The one-period normalized score is positive to leading order. As in the three-phase example, the first strictly negative period is \(m_-=\lfloor\pi/\theta_r\rfloor+1\). Thus

\[
 m_-\sim\frac{\pi}{2^{r-1}\eta^r}.
\]

**How much evidence survives that long?** Let \(D(\eta)=\sup_{m\ge1}(-F_m)_+\). The sine formula bounds it above by a bounded prefactor times \(e^{-b_r\lambda m_-}\). At \(m_-+1\) the phase lies between \(\pi+\theta_r\) and \(\pi+2\theta_r\), where the absolute sine is at least \(\sin\theta_r\) for small \(\theta_r\). The prefactor before \(\sin(m\theta_r)\) tends to \(2/\sqrt3\). Consequently

\[
\lim_{\eta\downarrow0}\eta^r\log D(\eta)
=-\frac{\pi b_r\lambda}{2^{r-1}}.
\]

The posterior denominator tends to \(2/3\) uniformly over these late periods, so the same log limit holds for the largest posterior gap favoring state 2. The period count grows polynomially in inverse perturbation strength, while the contrary evidence becomes exponentially small on that scale.

## How many phases are needed?

The word above has a simpler description than the shortest schedule we can construct. A balanced split gives an upper bound of \(2(r^2-2)\) phases for each even \(r\ge2\), using the same four rate choices. To see this, take commutators of two words with leading orders \(a,b\). The resulting leading matrix at order \(a+b\) is the bracket of the two leading matrices, provided it is nonzero. The brackets \([A,B]=2K\), \([K,B]=2A\), and \([A,K]=2B\) give both directions \(A,B\) at odd orders and the direction \(K\) at even orders. Inverses allow either sign. To build an even order, split it into two odd orders as close as possible and use \(A,B\). To build an odd order, split it into the closest odd and even orders and use \(K\) together with the appropriate symmetric direction. Every bracket doubles the product of the leading coefficient magnitudes, so the same \(2^{r-1}\) coefficient and reversal-time asymptotic hold. The evidence formula uses the length of the chosen word.

With unit cost for a single phase, the length recursion is \(N_r=2(N_a+N_b)\). The first five lengths are \(1,4,10,22,28\). The lengths at orders \(2,3,4,5\) satisfy \(N_r\le2(r^2-2)\), with respective bounds \(4,14,28,46\). This induction uses the bound at both parities. For \(r\ge6\) both children have order at least two and \(|a-b|\le2\). Therefore \(N_a\le2(a^2-2)\) and \(N_b\le2(b^2-2)\) imply \(N_r\le2(r^2-2)\). At order eight this uses 76 phases.

There is also a lower bound for any equal-strength schedule, including arbitrary choices of reflection axes. If every \(H_j\) has eigenvalues \(1,-1\), a word of length \(b\) has matrix entries that are linear combinations of \(e^{(b-2j)\eta}\) for \(j=0,\ldots,b\). For an angle asymptotic to \(c_0\eta^r\) with \(c_0>0\), the function \(\operatorname{tr}U-2=2(\cos\theta-1)\) has a zero at the origin of multiplicity \(2r\). It is a sum of at most \(b+2\) distinct real exponentials, so its zero multiplicity is at most \(b+1\), by the same Rolle argument used in the [fixed-generator ranking problem](postselection.md). Thus \(b\ge2r-1\). The explicit three-phase protocol attains this lower bound for \(r=2\). A [lossless-filter construction](switching_filters.md) attains this lower bound at every even order when the reflection axes may be chosen freely. The optimum with only the four specified rate choices remains open here. Short words deep in the lower central series of a free group are related; transferring those bounds would require checking their leading matrices in this particular representation. [Elkasapy and Thom](https://arxiv.org/abs/1311.0138)

Periodic stochastic oscillations, products of positive definite matrices, and the commutator construction each have prior literature. The calculation here connects their orders to the first reversal and the strength of a specified posterior comparison under a common equilibrium. Priority for that combination is unverified. [Oberreiter, Seifert and Barato, *Subharmonic oscillations in stochastic systems under periodic driving*](https://arxiv.org/abs/1902.01963) · [Ballantine on positive definite products](https://msp.org/pjm/1967/23-3/pjm-v23-n3-p02-s.pdf) · [Childs and Wiebe on commutator products](https://arxiv.org/abs/1211.4945)

The [exact checker](switching_check.py) multiplies the three stochastic matrices at the rational example and checks the leading matrix coefficients of both word constructions through order eight.

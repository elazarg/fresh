# Recovering a hidden quitting clock from best payoffs

An unknown clock stops on a date \(t\in\mathbb N\) or never. A tester can quit on any date or never. Whoever quits first ends play, and all ties are recorded as a labelled coalition. Rewards depend only on the terminal coalition. For each choice of rewards we learn just the tester's **best expected payoff**. The other clocks keep their specified laws as rewards vary. There is a unique live history at each date, so mixing or reacting while play remains live gives a mixture of pure date-or-Never payoffs. The observed number is their supremum.

One opponent can conceal even the order of two unequal atom masses. Against two independent samples of the same clock, with the second switched off permanently by an independent fair coin, these observations determine **every positive atom mass in order**, including repetitions, and the Never probability. Even the four rewards assigned to coalitions containing the tester suffice, with payoff zero in every other outcome. The second clock is independent of the first and has law \((\mathrm{law}(T)+\delta_{\mathrm{Never}})/2\). The gate contributes no observed data.

The two-player collision table in `PositiveDebtTerminalSemanticNonattainment.reward` lets a tester single out the largest atom. Here the tester varies the reward table and adds a replica while holding the clock law fixed. [Terminal nonattainment example](../../../UniformEquilibrium/UniformEquilibrium/Diagnostics/Quitting/PositiveDebtTerminalSemanticNonattainment.lean) · [Independent clocks and first-stopping coalitions](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Paths/CounterfactualStoppingLaw.lean)

## What one clock hides

Consider these masses at four consecutive dates, with zero Never probability.

| Clock | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| A, in thirteenths | 2 | 2 | 3 | 6 |
| B, in thirteenths | 2 | 3 | 2 | 6 |

Quitting on a date gives an outcome governed by two numbers, the mass of earlier dates and the mass tied on this date. Every payoff is an affine function of these two numbers. For both clocks their convex hull, in thirteenths, is the triangle with vertices \((0,2),(7,6),(13,0)\). The two intervening date points are inside. Waiting forever agrees with waiting past the last date. Thus the maximum of *every* reward table agrees, including tables rewarding the opponent's earlier exit.

## A reward table that detects any specified atom

Now call the ordinary copy 1 and the copy subject to the coin 2. Put \(p=\Pr(T=t)\), \(S=\Pr(T\ge t)\), counting Never as later than every finite date. If the tester quits at \(t\), its four winning or tied outcome probabilities are the entries of

\[
 (v_{ab})_{a,b=0,1}
 =\begin{pmatrix}S-p\\p\end{pmatrix}
   \begin{pmatrix}(1+S-p)/2 & p/2\end{pmatrix}.
\]

Index \(a=1\) means copy 1 ties, and \(b=1\) means copy 2 ties. The factorization follows from independence. Its asymmetry matters. A linear reward table can measure each of

\[
 p=2(v_{10}-v_{01}),\quad p^2=2v_{11},\quad
 pS=2(v_{01}+v_{11}),\quad S^2+S=2\sum_{a,b}v_{ab}.
\]

Test for a proposed mass \(A>0\) at survival \(S_0\), where \(A\le S_0\le1\). Put \(B=S_0+1/2\). There is a table whose pure-date score is

\[
 \frac54 A^2-(p-A)^2-\bigl(A(S+1/2)-Bp\bigr)^2.
\]

Indeed its constant term cancels on expansion and the four terms left are among the measurements just listed. In order \(00,01,10,11\), the rewards are

\[
 (-2A^2,\;-2A^2-4A+2AB,\;-2A^2+4A+2AB,\;-2-2(A-B)^2).
\]

They are bounded in absolute value by \(7\). The largest possible score \(5A^2/4\) is attained precisely at \((p,S)=(A,S_0)\). Never scores zero. For infinite clocks, \(p_t\to0\) and \(S_t\to\Pr(T=\infty)\), so the limiting score is nonpositive. Hence observing the threshold identifies a genuine finite-date atom even when the instrument reports only a supremum.

A known activation probability \(\alpha\in(0,1)\) also suffices. With \(d=(1-\alpha)/\alpha\), the four-vector gives \(p=(v_{10}-v_{01})/(1-\alpha)\), \(p^2=v_{11}/\alpha\), \(pS=(v_{01}+v_{11})/\alpha\), and \(S^2+dS=\sum_{a,b}v_{ab}/\alpha\). The corresponding score
\[
 (1+d^2)A^2-(p-A)^2-\bigl(A(S+d)-(S_0+d)p\bigr)^2
\]
again expands into these four measurements and has a positive unique maximum at the target atom. The concrete reward bound and accuracy estimates below use the fair gate.

Survival falls strictly from one positive atom to the next. Sort the identified pairs by decreasing \(S_0\) and read off their masses. The unspent mass is the Never probability. If all masses are multiples of \(1/D\) for known \(D\), the \(D(D+1)/2\) tests on \(A,S_0\in\{1/D,\ldots,1\}\), \(A\le S_0\), suffice. In the table above a single simple bet distinguishes the clocks. Pay one if the tester ties only copy 2 and zero otherwise. Its pure-date score is \(p(S-p)/2\). The best payoffs are \(11/169\) and \(12/169\).

**What remains observable about idle dates.** At \(p=0\) the four-vector is \((S(1+S)/2,0,0,0)\). Such vectors lie on the segment from zero to the one with largest \(S\), including the tail limit at the Never mass. Varying the reward \(v_{00}-K(v_{01}+v_{10}+v_{11})\) and letting \(K\to\infty\) recovers that segment's largest first coordinate. To see this, take a convergent subsequence of maximizing vectors in the compact closure of pure-date vectors together with zero. Its penalty tends to zero and its limiting objective is bounded by the largest zero-penalty first coordinate. Conversely that first coordinate is feasible in the closure for every \(K\). Conversely, the ordered atom list determines each positive atom's survival and thus every active four-vector. A linear reward on the idle segment takes its supremum at zero or at the largest idle vector, both available in the closure. Every limit of infinitely late dates is the vector at the Never mass. The active list and the largest idle survival therefore determine every four-payoff test. For example, inserting extra empty dates into an existing idle interval changes none of them.

## Why switch off the second copy?

With \(k\) ordinary independent copies, a date's tester-containing vector is \(S^k\) times a vector depending only on its hazard \(h=p/S\) whenever \(S>0\). If the same hazard occurs again, its new vector is the old one scaled toward zero. Since Never supplies zero, the repeat cannot change a best payoff. Take successive hazards \((a,b,a,b)\) or \((a,b,b,a)\) for distinct \(0<a,b<1\), followed by no further quitting. The first appearances of both hazards and the eventual Never mass agree, while the ordered atom lists differ. This pair is indistinguishable for **every** \(k\) under tester-containing rewards. The separate one-copy counterexample allows opponent-only terminal rewards. With several ordinary copies and those rewards allowed, the question remains open here.

## Accuracy of the inference

If two clocks' best payoffs differ by at most \(\varepsilon\) on every four-payoff test with rewards in \([-1,1]\), a positive atom \((A,S_0)\) of the first with \(7\varepsilon<A^2\) has a matching positive atom of the second satisfying

\[
 |p-A|\le\sqrt{7\varepsilon},\qquad
 |S-S_0|\le\sqrt{1+B^2}\,\sqrt{7\varepsilon}/A .
\]

Use the exposing table divided by seven. Its unscaled best score in the second clock is within \(7\varepsilon\) of the threshold and is positive, so it is achieved at a finite date. The sum of the two squared errors is at most \(7\varepsilon\). Cauchy–Schwarz applied to \(A(S-S_0)=A(S+1/2)-Bp+B(p-A)\) gives the survival bound.

The exact inverse cannot be uniformly continuous in total variation on the ordered atom lists. Give each clock an initial empty date and then uniform mass on \(N\) or \(2N\) dates. Their ordered laws have total variation \(1/2\). For either clock, every test with unit reward bound has best payoff between \(\max(0,r_{00})\) and \(\max(0,r_{00})+3/(2N)\). Quitting at the empty date or Never gives the lower bound. A tie with either copy has probability at most \(p+p/2\), giving the upper bound. The hard-to-recover mass can spread over arbitrarily many small atoms.

The mechanism is quadratic scoring made possible by independent products. Quadratic scoring and the use of independent grouped observations in identification have established theories. Here the measurement is the maximum over a private choice of dates, and the second clock's private coin makes the needed four terms observable in that maximum. Priority for this particular reconstruction is unverified. [Gneiting and Raftery on scoring rules](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) · [Vandermeulen and Scott on grouped samples](https://arxiv.org/abs/1502.06644)

The checker enumerates plays directly, verifies the equal one-copy hull and the distinguishing payoffs, reconstructs 329 rational law instances on three dates plus Never, and compares the active vectors and idle endpoints for all instances with the same recovered data. Run it with Python 3. [Exact check](quitting_clock_recovery_check.py)

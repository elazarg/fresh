# A larger gap for bounded-payoff quitting-game padding

Adding \(n\) passive players to a finite quitting game with zero Never payoffs can preserve at least \(1/(1+n)\) of the terminal exploitability gap while keeping every reward in the original symmetric payoff box. Production padding guarantees \(1/(1+2n)\) uniformly in that box when the penalty equals the box radius. The improvement comes from paying fresh players a positive reward whenever the game terminates without penalizing them. Both fractions are sharp for the pointwise comparison under projection. Both symmetric-box factors are attained at profiles for every \(n\ge1\). For the general positive-reward bound, the construction for the endpoint branch approaches equality when \(n\ge2\).

## Model and production padding

Let \(I\) be a finite nonempty set of old players, and let \(J\) be a disjoint set of \(n\ge1\) fresh players. Play ends at the first date with a Quit, and the reward depends on the coalition of quitters at that date. If everyone continues forever, every player receives zero. Write \(r_i(S)\) for old player \(i\)'s reward at old coalition \(S\).

The only live history at date \(t\) consists of \(t\) rounds of everyone continuing. A behavioral profile therefore induces independent stopping clocks \(T_i\in\mathbb N\cup\{\infty\}\). If \(p_i(t)\) is the Quit probability at that live history, then
\[
\Pr(T_i=t)=p_i(t)\prod_{s<t}(1-p_i(s)).
\]
Absorption occurs at the minimum finite clock and includes all players tied at the minimum. A unilateral behavioral deviation replaces only the deviator's clock law. Every deterministic date and Never is feasible. The payoff of any randomized clock is the average of its deterministic-date payoffs against the fixed opponent laws. [quittingBehaviorStoppingLaws_update and quittingTerminalPayoff_update_eq_expect_behaviorStoppingLaws](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Paths/CounterfactualStoppingLaw.lean)

For each old coordinate \(i\), choose endpoints \(L_i\le 0\le H_i\) with \(L_i\le r_i(S)\le H_i\) for every nonempty \(S\). The canonical choices are the minimum and maximum over the terminal rewards and zero. Put \(U=\max_i H_i\) and \(W=\max_i(H_i-L_i)\). Production padding with penalty \(K>0\) keeps \(r_i(S)\) on any first coalition whose old part \(S\) is nonempty, and pays each old player \(H_i\) on a fresh-only first coalition. A fresh player \(j\) receives \(-K\) when it belongs to a fresh-only first coalition, and zero otherwise. The production pointwise factor is \(K/(K+nW)\). [quittingPassivePaddingReward](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Terminal/PassivePlayerPadding.lean) · [HasTerminalExploitabilityGap.passivePlayerPadding_canonical and canonical endpoints](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Terminal/PassivePlayerPaddingCanonical.lean) · [retractionFactor_mul_quittingTerminalExploitability_project_le](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Terminal/PassivePlayerPaddingExploitabilityRetraction.lean)

## Positive terminal rewards for fresh players

Keep the old coordinates of production padding. For \(b\ge0\), pay each fresh player \(j\) the amount \(-K\) if it belongs to a fresh-only first coalition, \(b\) at every other terminal outcome, and zero at Never. The case \(b=0\) recovers production padding.

Define exploitability as the maximum over players of the supremum over unilateral behavioral deviations of the gain in expected payoff. For an arbitrary padded profile, let \(\widehat E\) be its exploitability and let \(E\) be the exploitability of its projection obtained by dropping the fresh clocks. Then
\[
\boxed{\widehat E\ge\frac{E}{1+nD},
\qquad D=\max\left\{\frac{U}{K},\frac{W}{K+b}\right\}.}
\]

Use the same old clocks in both games. Let \(A\) be the event of a fresh-only first coalition and \(O\) the event that some old clock is finite. Put \(m=\Pr(A)\) and \(q=\Pr(A\cap O)\). Off \(A\) the old player's rewards coincide under this coupling, including when old and fresh players tie. On \(A\cap O\), the padded payoff \(H_i\) replaces a terminal old payoff at least \(L_i\). On \(A\setminus O\), \(H_i\) replaces zero. The increase \(B_i\) in the prescribed payoff of old player \(i\) thus satisfies
\[
0\le B_i\le H_i(m-q)+(H_i-L_i)q\le U(m-q)+Wq.
\]
Lift any raw old behavioral deviation by using its Quit probabilities at the padded live histories and retaining all opponent strategies. Use the same old clock realizations in the two deviating profiles, including the changed old clock. Off the resulting fresh-only event the deviating payoffs coincide. On that event the padded payoff \(H_i\) bounds every possible old payoff, including Never. The padded deviating payoff therefore weakly exceeds the raw old deviating payoff. Subtracting the prescribed payoffs shows that the padded deviation gains at least the raw old gain minus \(B_i\), regardless of its effect on the fresh-only event.

Let \(A_j\subseteq A\) be the event that \(j\) belongs to the first coalition. Against fixed opponents' clocks, replacing \(j\)'s clock by Never leaves its reward unchanged off \(A_j\). On \(A_j\), this changes \(-K\) to \(b\) if some other clock is finite and to zero otherwise. Since this comparison holds for every clock choice, Never is optimal and gives the exact fresh exploitability
\[
d_j=K\Pr(A_j)+b\Pr(A_j\cap\{\text{some other clock is finite}\}).
\]
On \(A\) at least one \(A_j\) occurs. On \(A\cap O\) every charged fresh player has another finite clock. Consequently
\[
\sum_{j\in J}d_j\ge K(m-q)+(K+b)q,\qquad
B_i\le D\sum_{j\in J}d_j\le nD\widehat E.
\]
The lifted deviation comparison bounds every raw old gain by \(\widehat E+B_i\). Taking suprema and maximizing over old players proves the claim.

Adjoining fresh Never clocks preserves every old payoff and deviation payoff, and each fresh player plays an optimal strategy. This lift preserves exploitability exactly. For old and padded exploitability infima \(g\) and \(\widehat g\) over all behavioral profiles, the pointwise bound and the lift give \(g/(1+nD)\le\widehat g\le g\). If all old rewards lie in \([-B,B]\) for \(B>0\), choose canonical endpoints and \(K=b=B\). Then \(U\le B\), \(W\le2B\), and \(D\le1\). Every padded reward remains in \([-B,B]\). The terminal-gap equivalence for finite quitting games transports nonexistence inside the same box. [`not_exists_uniformEquilibriumPayoff_iff_exists_terminalExploitabilityGap` and `quittingGame_not_exists_uniformEquilibriumPayoff_of_terminalExploitabilityGap`](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Terminal/ExploitabilityGap.lean)

## Pointwise sharpness

In the examples a total fresh first-exit mass \(m\in(0,1)\) is split equally without ties. Give fresh player \(k\in\{0,\ldots,n-1\}\) its own distinct date in increasing order. It Quits at that date with probability \(h_k=(m/n)/(1-km/n)\) and otherwise plays Never. By induction the survival probability among the fresh clocks before its date is \(1-km/n\), so its chance of being the first fresh quitter is \(m/n\).

**Production padding.** A single old player has sole terminal reward \(-W\), \(W>0\), and is prescribed to Quit surely after all fresh dates. The projected exploitability is \(W\), attained by Never. In production padding, the old payoff is \(-W(1-m)\) and the old cap is zero, attained by Never. Each fresh debt is \(Km/n\). At \(m=nW/(K+nW)\), both equal \(KW/(K+nW)\). For sharpness in the symmetric payoff box, use two old players and set \(r_1(\{2\})=-B\), \(r_1(\{1,2\})=B\), and all other coordinates to zero. Prescribe Never for player 1 and sure Quit for player 2 after the fresh dates. Player 1 can join the sure Quit to obtain \(B\) with or without fresh preemption, so its projected and padded debts are respectively \(2B\) and \(2B(1-m)\). Player 2 has zero debt. The same balance at \(W=2B\) yields the box fraction. Ties can only strengthen the participation charge. When \(m>0\), the profile-specific value \(\lambda=\max_j\Pr(A_j)/m\) gives the factor \(K\lambda/(K\lambda+W)\) by retaining both lower bounds \(E-Wm\) and \(K\lambda m\). The distinct-date example attains the smallest possible \(\lambda=1/n\).

**Width branch of the general factor.** Take \(W>0\) and \(0\le U\le W\). Give player 1 old rewards \(r_1(\{2\})=U-W\), \(r_1(\{1,2\})=U\), and \(r_1(\{1\})=0\). Give player 2 zero. Prescribe Never for player 1 and sure Quit for player 2 after the fresh dates. The projected gain is \(W\). Player 1 can join the sure Quit to obtain \(U\) even under padding, since preemption also pays \(U\). Its padded gain is \(W(1-m)\). Every charged fresh player has another finite clock, so its gain is \((K+b)m/n\). Balance by taking \(m=nW/(K+b+nW)\) to attain the pointwise factor \(1/(1+nW/(K+b))\). This proves sharpness whenever the width branch binds. In the symmetric box choose \(U=B, W=2B, K=b=B\). The two branches then tie, and this profile attains the box factor \(1/(1+n)\) for every \(n\ge1\).

**Upper-endpoint branch of the general factor.** Let \(U>0\), \(W\ge U\). Take two old players with all rewards zero except \(r_1(\{1,2\})=U\) and \(r_2(\{1\})=-W\). The latter reward sets the canonical width without affecting any deviation at the prescribed profile, since player 1 plays Never when player 2 deviates. Player 1 plays Never, and player 2 Quits at date zero with probability \(\delta>0\) and otherwise plays Never. Player 1's projected payoff is zero and its cap is \(U\delta\), attained by quitting at date zero. Player 2 has zero gain. Put all fresh dates after date zero. The padded payoff of player 1 is \(U(1-\delta)m\). Quitting at date zero earns \(U\delta\). Quitting later can only remove some of the fresh-only payoff received under Never. The full padded cap is therefore \(U\max\{\delta,(1-\delta)m\}\).

For sufficiently small \(\delta\), set
\[
m=\frac{U\delta}{(1-\delta)(U+K/n)}.
\]
Player 1's padded gain is \(U\delta/(1+nU/K)\). Each fresh player is charged with probability \((1-\delta)m/n\). Given its charge, both old clocks and all earlier fresh clocks are infinite. Later fresh clocks retain their independent laws, and the probability that any are finite is at most \(\sum_k h_k\le m/(1-m)\). Hence
\[
d_j\le (1-\delta)\frac{m}{n}\left(K+\frac{bm}{1-m}\right)
=\frac{U\delta}{1+nU/K}\left(1+\frac{bm}{K(1-m)}\right).
\]
Since \(m\to0\) with \(\delta\), the ratio \(\widehat E/E\) tends to \(1/(1+nU/K)\). When \(n=1\) there is no later fresh clock and the balance is exact. In the symmetric box take \(U=W=K=b=B\). This shows sharpness of the uniform box factor, which holds for canonical endpoints on every table in that box.

The games in these examples have zero global exploitability infima. Their sharpness concerns the comparison at a prescribed profile and its projection. The positive-reward theorem and sharpness arguments are ordinary proofs. The linked Lean declarations cover production padding and the behavioral stopping-law semantics.

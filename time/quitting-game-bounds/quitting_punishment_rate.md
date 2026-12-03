# Sharp finite-menu punishment deficit

Fix a finite nonempty player set and a player $i$. Write $r(S)$ for the $i$-coordinate of the terminal payoff when the nonempty set $S$ quits first. Suppose $|r(S)|\le M$ for every such set. Never absorbing pays zero. Let $p$ be the infimum over behavioral opponent plans of $i$'s unrestricted terminal best-reply payoff, and let $V_n$ be the punishment value when the opponents and the responder all use the same menu of dates $0,\ldots,n-1$ and Never. Opponents mix independently on this menu and the responder maximizes over it. Thus $V_0=0$.

Then
$$
(p-V_n)_+\le \frac{2M}{n+2}\qquad(n\ge 0).
$$
The bound is sharp for every $n$ with two players. When $p>0$ and the own singleton payoff $a=r(\{i\})$ exceeds $p$, the proof also gives a table-specific geometric bound.

The completion theorem `exists_finiteMenu_samePrefix_completion` assumes a finite-menu Nash error $\varepsilon$, joint survival below $\rho$ before the last $n$ dates, and positive punishment slack $\sigma$. Maximizing our bound over players makes the resulting unrestricted exploitability estimate explicit:
$$
\varepsilon+2M\rho+\max\{2M\sqrt{\rho},\,2M/(n+2)+\sigma\}.
$$
The existence of finite-menu profiles with the required early absorption is still a separate hypothesis. [Finite-menu completion theorem](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Punishment/FiniteMenuCompletion.lean)

Equivalently there is a quantitative restriction on any hypothetical counterexample. Suppose the infimum of unrestricted terminal exploitability is $g>0$. Take any finite-menu $\varepsilon$-Nash profile, $\varepsilon<g$, at any deadline at least $n$, and let $P$ be its actual joint probability of still playing before the final $n$ dates. Taking $\rho\downarrow P$ and $\sigma\downarrow0$ in the completion bound gives
$$
 \frac{g-\varepsilon}{2M}\le P+\max\{\sqrt P,1/(n+2)\}.
$$
In particular if $n+2\ge 4M/(g-\varepsilon)$, every such profile satisfies $P\ge ((g-\varepsilon)/(4M))^2$. Indeed, for $u=(g-\varepsilon)/(2M)\le1$, assuming $\sqrt P<u/2$ would make the right side at most $u^2/4+u/2<u$. Thus a positive gap would force a definite amount of play to survive until a fixed number of dates before the deadline, however late the deadline, even for exact finite-menu Nash profiles.

## Bellman proof

At a product root let $U$ be the random set of quitting opponents and define
$$
h=\Pr(U\ne\varnothing),\qquad
Q=\mathbb E[r(U\cup\{i\})],\qquad
C=\sum_{S\ne\varnothing}\Pr(U=S)r(S).
$$
The one-row cap is
$$
B(v)=\max\{Q,C+(1-h)v\}.
$$
The finite-menu value satisfies $V_{n+1}=F(V_n)$, where $F(v)$ is the minimum of $B(v)$ over product roots. The stationary cap is $\max(Q,C/h)$ when $h>0$ and $\max(a,0)$ when $h=0$. The unrestricted punishment value $p$ is the infimum of these stationary caps. The operator $F$ is monotone. Its iterates from zero converge to a fixed point, and that limit equals $p$ by the cited convergence declarations, so $F(p)=p$.

If $p\le 0$, then $V_n\ge p$ by monotonicity, yielding zero deficit. Thus assume $p>0$. The always-Continue opponent root gives $a\ge p$, while $V_n\le p$ by monotonicity. Set
$$
e=p-v,\qquad s=a-p,\qquad D=a-\min_{S\ni i}r(S).
$$
For each root, $Q\ge a-Dh$. If $Q\ge p$, the row value is at least $p$. If $Q<p$, then $h>0$ and the stationary cap inequality implies $C/h\ge p$. Hence in this second case
$$
B(p-e)\ge \max\{a-Dh,p-e+eh\}.
$$
If $D\le s$, all roots satisfy $Q\ge p$ and $F(v)=p$ for $v\le p$. If $D>s$, the two affine functions in the display intersect at $h=(s+e)/(D+e)\in[0,1]$. For $e\ge0$ the first is decreasing and the second is nondecreasing. Their maximum is at least their intersection value $p-e(D-s)/(D+e)$. This bound also holds for the first case $Q\ge p$. Taking the root minimum gives
$$
p-F(p-e)\le \frac{e(D-s)}{D+e}\le \frac{2Me}{2M+e}.
$$
Here $D\le 2M$. The case $M=0$ follows from zero rewards. For $M>0$, the recurrence and $p\le M$ give $e_n\le 2M/(n+2)$ by induction using monotonicity of $e\mapsto 2Me/(2M+e)$. When $D>s>0$, the first inequality gives $e_n\le p(1-s/D)^n$.

## Two-player sharp example

Take $M>0$ and set $r(\{i\})=r(\{j\})=M$, $r(\{i,j\})=-M$. The other player's payoffs may all be zero. With $h$ the probability that $j$ quits, the stationary cap is $M$ at every $h$, so $p=M$. The exact menu row is
$$
\max\{M-2Mh,v+h(M-v)\}.
$$
For $0\le v<M$, minimization intersects the two branches at $h=(M-v)/(3M-v)$. The resulting deficit recurrence is $e_{n+1}=2Me_n/(2M+e_n)$, with $e_0=M$. Thus $p-V_n=2M/(n+2)$.

The following direct payoff calculation also proves sharpness without using the recursion. If the opponent puts mass $x_t$ on finite date $t$, choosing that date earns $M(1-2x_t)$, because only an exact tie costs $2M$. Choosing Never earns $M(1-x_\infty)$. To minimize the best payoff the opponent gives each finite date mass $1/(n+2)$ and Never twice that. This equalizes all replies. Raising every loss fraction above $2/(n+2)$ would require more than one unit of probability. Quitting one date after the menu earns $M=p$ against every menu law, so the responder's menu restriction matters.

## Exact attainment

An unrestricted behavioral opponent plan attains $p$ if and only if a stationary opponent plan attains $p$.

For the forward implication, let \(b\) denote the plan's terminal best-reply cap at a live date and \(b'\) the continuation cap from the next date. Choosing Quit or Continue and then optimizing the continuation gives
\[
 b=\max\{Q,C+(1-h)b'\}.
\]
Apply this recursion along the unique live history of an attaining plan. Each continuation is itself a legal opponent plan, so its cap is at least $p$. Before the first root with positive opponent absorption hazard, all roots have $h=0$. At such a zero-hazard root the cap is the maximum of $a$ and its continuation cap. Consequently every preceding zero-hazard root passes the value $p$ to its continuation. At the first positive-hazard root, the equation $p=\max(Q,C+(1-h)b)$ with suffix cap $b\ge p$ gives $Q\le p$ and $C/h\le p$. Repeating that root attains $p$ by the stationary cap formula. If all hazards are zero, the plan already has the always-Continue stationary cap. The reverse implication follows because stationary plans are behavioral plans.

For a two-player nonattainment example, reverse the signs in the sharp table. At $h>0$ the stationary cap is $-M+2Mh$. At $h=0$ it is zero. Thus $p=-M$ and no behavioral plan attains it. The exact menu row for $-M<v\le 0$ is
$$
\max\{-M+2Mh,v-h(M+v)\}.
$$
The minimizing hazard is $(M+v)/(3M+v)$, giving $V_n-p=2M/(n+2)$. This example concerns the punishment infimum of one player's best-reply value.

## Upper error for negative punishment values

When $p<0$, the finite-menu values satisfy
$$
0\le V_n-p\le \frac{6M}{n+6}.
$$
For the upper bound, write $v=p+e$ with $0<e\le M$ and take stationary rows whose caps tend to $p$. Their hazards are eventually positive because the zero-hazard cap is nonnegative. Pass to a subsequence whose hazards tend to $h_*$. Along this subsequence, $Q$ and $C/h$ are each bounded above by $p+o(1)$.

If $h_*\ge e/(6M)$, evaluating the Bellman operator on these rows and taking the limit superior gives $F(p+e)\le p+(1-h_*)e\le p+e-e^2/(6M)$.

If $h_*<e/(6M)$, let $t$ be the minimum reward $r(\{j\})$ over opponents $j$. There is at least one opponent because $p<0$. The inequalities $Q\ge a-2Mh$ and $C/h\ge t-2Mh$ give $a,t\le p+e/3$. For the second inequality, order the opponents and condition on the first quitting index. By independence, the probability that any later opponent quits is at most $h$. Thus conditional on nonempty $U$, the event $|U|\ge2$ has probability at most $h$. On the singleton event the reward is at least $t$, and on the other absorbing events it is at least $-M$.

Now let one opponent attaining $t$ quit with probability $h'=e/(4M)$ while the rest continue. The quit branch is at most $a+2Mh'\le p+5e/6$. The continue branch is at most
$$
p+e-(2e/3)h'=p+e-e^2/(6M).
$$
Since $e\le M$, the quit branch satisfies the same bound. This proves $F(p+e)-p\le e-e^2/(6M)$ in both cases.

Monotonicity and $F(p)=p$ give $V_n\ge p$. The iteration begins with $V_0-p=-p\le M$, and the one-step bound keeps the error in $[0,M]$. For a positive error followed by another positive error, the reciprocal increases by at least $1/(6M)$. If any iterate has zero error, every later iterate also has zero error. This gives the stated rate. The sign-reversed example shows the order $1/n$ is optimal uniformly. The best uniform constant on this negative side remains open here.

## Lean interfaces and checks

- The stationary normalization, including the zero-hazard division convention, is `quittingStationaryUnilateralCap_eq_max_div`. The infimum identification is `quittingPunishmentValue_eq_stationaryPunishmentValue`. Both are in [Stationary/MinMax.lean](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Stationary/MinMax.lean).
- The one-row cap is `quittingFiniteRootWordCap_singleton_eq_fixedOpponents`. The root minimum, `monotone_quittingFiniteMenuPunishmentOperator`, and `exists_quittingFiniteMenuPunishmentOperator_iterate_limit` are in [Punishment/FiniteMenuPunishmentOperator.lean](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Punishment/FiniteMenuPunishmentOperator.lean). The limit identification `operator_iterate_limit_eq_quittingPunishmentValue` is in [Punishment/FiniteMenuPunishmentConvergence.lean](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Punishment/FiniteMenuPunishmentConvergence.lean).
- `quittingFiniteMenuPunishmentDeficit` defines the maximum positive deficit used by completion. The identity `quittingFiniteMenuPunishmentValue_eq_operator_iterate` connects the recursion to the actual independent mixed date-or-Never menus in [Punishment/FiniteMenuPunishmentRecursion.lean](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Punishment/FiniteMenuPunishmentRecursion.lean). The cap formula with a literal finite prefix and arbitrary behavioral suffix is `quittingContinuationBestResponseValue_literalRootStack_eq_capFold` in [Root/CommonPrefixCapStability.lean](../../../UniformEquilibrium/UniformEquilibrium/Quitting/Root/CommonPrefixCapStability.lean).

These interfaces were read from the sibling source. The new results above are mathematical proofs. The companion script checks the exact signed two-player recurrences with rational arithmetic. No Lean checks were run for this note.

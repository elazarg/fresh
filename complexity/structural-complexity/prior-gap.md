# Knowing the prior changes the best simulation

**DT37.** The two optimization orders in [DT34](experiment-ratio.md#where-symmetry-enters)
give different numbers already for three binary probes and six rows.
In particular, optimizing the hidden arrangements separately for every
prior cannot in general yield a single equally good simulation.

There is a bit $C$ and a pair $(L,R)$ taking values $00,10,01$.
Read any of the three individual bits. The answer is
$Y=C\mathbin{\mathrm{xor}}[L=R=0]$. Call $00$ the center.

Let $\pi$ be the probability of answer one and $\lambda$ a pair
of conditional row laws. As before, $H(\pi,\lambda)$ maximizes
transcript total variation divided by expected cost under $\pi$,
over all nonempty adaptive stopping experiments. The two values are

$$
 \begin{aligned}
 \max_\pi\min_\lambda H(\pi,\lambda)
     &= a=(\sqrt{137}-11)/2\approx0.352350,\\
 \min_\lambda\max_\pi H(\pi,\lambda)
     &= b=(\sqrt{21}-1)/10\approx0.358258.
 \end{aligned}
$$

These bracket the intrinsic replacement ratio divided by the
erasure device's expected read cost. This calculation alone does
not determine that ratio.

## Lower bounds from three experiments

For any fixed target bound on $H$, the constraints on the row laws
are linear after testing every binary marking of the terminal leaves.
Hence one can average any feasible pair of laws over symmetries
preserving the relevant set of priors. Always exchange $L,R$ with
probability half. For a fair prior, or for a constraint holding for
all priors, one can also flip $C$ and exchange the answers. Thus in
these cases assume center probability $x$ at each answer with equal
mass on the two side rows.

Reading $C$ alone gives variation $|2x-1|$. Reading $C$, then $L$,
then $R$ if $L=0$, gives variation one at cost $(5+x)/2$.
At the fair prior the larger of these ratios is at least $a$,
by intersecting $2x-1$ with $2/(5+x)$.

For a bound at every prior consider also reading $C$ and only
finishing the experiment when $C=0$. Its variation for $x\ge1/2$
is $x$. At answer zero the two side cases trigger the continuation
so the mean cost is $1+3(1-x)/2$. The maximum of $2/(5+x)$
and $x/(1+3(1-x)/2)$ is minimized on this range at
$x=\sqrt{21}-4$, giving $b$. Below $1/2$ the full read alone
already exceeds $b$.

## Matching laws and exact verification

For the simultaneous bound take $x=\sqrt{21}-4$ at both answers.
It suffices to check priors zero and one, since the expected cost
is affine in the prior.

For the prior-dependent bound take $0\le\pi\le1/2$ and use the
following center probabilities at answers zero and one respectively,

$$
 x=1-\frac{4a^2\pi}{2-3a-a\pi},\qquad y=1+a-x.
$$

Split each remaining mass evenly between the two sides. For
$\pi>1/2$ exchange the answers using the flipped prior. One way
to find these formulas is to make the one-probe experiment and
the conditional continuation above both tight. The former needs
$x+y-1=a$, and the latter needs
$y=a(1+3(1-\pi)(1-x)/2+2\pi y)$.

The [exact checker](check_prior_gap.py) recursively lists the
50 distinct depth vectors with leaf partitions, including the
empty experiment. It suffices to split only on probes with
both replies possible. Enumerating every binary marking gives
the inequalities

$$
 \Pr(\mathrm{mark}\mid 1)-\Pr(\mathrm{mark}\mid 0)
 \le \alpha((1-\pi)c_0+\pi c_1).
$$

The maximum left side is transcript variation. After multiplying
by common positive denominators the checker asks for **any**
violation, including negative masses or failed normalization,
by exact polynomial arithmetic over the reals. The positive
roots of $a^2+11a=4$ and $5b^2+b=1$ specify the constants.
Both searches are unsatisfiable, over the entire half interval
for the first family and at the two endpoints for the second.
Together with the lower bounds this proves the two values. $\square$

## When the smaller bound already suffices

For **any** binary source, suppose a total search task has a hard
distribution on replacement inputs with independent answer signs.
The blank positions may be correlated. Then the replacement ratio
on that task is at most $\mu\max_\pi\min_\lambda H(\pi,\lambda)$.

Indeed, for each coordinate choose its row laws using its own
marginal prior. Use the [common-mass simulation](experiment-ratio.md#upper-bound--pay-only-when-the-two-laws-separate).
When a sign is bought, ignore the pattern of blanks and the cost
of finding it in all subsequent decisions. Conditional on the sign
vector, the simulated replies therefore use only the signs and
fresh private randomness. Fix all other signs, the other reply
simulators' coins and the caller's coins. The remaining stopping
experiment is fixed and its sign still has the original prior.
Apply the prior-dependent bound and sum over coordinates. Random
order costs $\mu$ per purchased sign on every fixed placement.
The virtual bill averages at most the source optimum, and the
hard distribution lower-bounds the replacement optimum for this
particular algorithm.

Consequently a task exceeding the smaller bound would require
**correlated answer signs in every hard distribution**. The
independence of the legal input domains by itself says nothing
about this property. This identifies a concrete place to look
for an operational separation.

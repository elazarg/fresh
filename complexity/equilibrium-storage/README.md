# How much can an equilibrium experiment read?

KFOL's grid stores a freely chosen bit at every point. One more
public choice turns the set of equilibrium laws into **exactly**
the selected points plus one fixed law. This removes the additional
mixed outcomes from the observable set. It makes every possible
one-use experiment a group test, even if its internal game is large.

**ES1–4.** Fix $K\ge3$ players. Count binary experiments asking
whether one fixed observer can win with positive probability in
some sequential equilibrium of a disclosed game placed once in
a context. Each returned bit is independently flipped with
probability $0<\eta<1/2$. The context may depend on previous
answers and private coins. Charge a worst-case bound on answers,
with any fixed required probability of success $s\in(0,1)$ on
every game. For Hausdorff error $\varepsilon$ in total variation,
the optimal order over all games is

$$
\boxed{\Theta_{K,\eta,s}
 \left(\varepsilon^{-(K-1)}\ln(1/\varepsilon)\right).}
$$

The logarithm persists under adaptivity. For the filtered grid
with $d$ points the sharp cost of recovering the entire subset is

$$
(1+o(1))\frac{d\ln d}{D},\qquad
D=(1-2\eta)\ln((1-\eta)/\eta).
$$

The same sharp cost holds for estimating its law set within less
than half the mesh. Computation of the equilibrium answer from an
explicit tree and the size of an experiment are separate costs.

In a [second experiment](addresses.md) the game arrives as an
input symbol before a point is named. There we count states and
trials for deciding one common bit.

## Source and conventions

This takes up question 5 of the [KFOL programme](https://github.com/elazarg/KFOL/blob/fab08ecf1f335d2a7e33765f6d47f5dfb7e99113/PROGRAMME.md).
The baseline results are the [packing](https://github.com/elazarg/KFOL/blob/fab08ecf1f335d2a7e33765f6d47f5dfb7e99113/KFOL/Rounds/Packing.lean),
[exact point experiments](https://github.com/elazarg/KFOL/blob/fab08ecf1f335d2a7e33765f6d47f5dfb7e99113/KFOL/Rounds/PointTests.lean)
and [precision list](https://github.com/elazarg/KFOL/blob/fab08ecf1f335d2a7e33765f6d47f5dfb7e99113/KFOL/Rounds/Precision.lean).
The local report at `../KFOL/overleaf`, revision `addac68`,
gives the round recursion in `sections/appendix-sealed.tex`
and the grid in `sections/round-precision.tex`. We use independent
mixing, winner rewards, public disclosure after every round and
a single occurrence of the unknown game per answer. No secret
state persists between experiments.

Sharp results for noisy group testing in the linear regime
already exist. See [Hintze, Krieg, Scheftelowitsch and Zhu,
COLT 2025](https://proceedings.mlr.press/v291/hintze25a.html)
and [Scarlett on adaptive noisy tests](https://arxiv.org/abs/1803.05099).
We give a self-contained argument for the all-subsets worst-case
form needed here. The game-specific step is to constrain every
experiment through the shape of its equilibrium set.

## ES1 · A public choice removes every unwanted law

For each allocation $a$ of $m\ge1$ units among the $K$ players
use KFOL's point, choosing distinct $i,j,k$,

$$
h=\frac1{3m+4},\quad M=(2m+2)h,\qquad
p(a)=h(a+(m+2)(\delta_i+\delta_j)).
$$

There are $d=\binom{m+K-1}{K-1}$ points, separated by at least
$h$ in total variation. Each pays both $i,j$ between $M/2+h$
and $M$. For a subset $S$, start with $\delta_k$ and add a
coordination round for each selected point. The old game is at
$00$, a forced rational lottery for the new point at $11$, and
mismatches pay $\delta_k$. Players $i,j$ choose the two bits.
Use KFOL's rational lottery construction with at most two active
players per round.

In fact, **both** deciding shares of every law other than the
selected points are at most $M/2$. To see this, keep the stronger
inductive invariant that the old law either pays both zero or
pays both strictly positively, with both payments at most $M$.
In the zero case, positive probability of playing one by either
player makes one strictly optimal for the other. Only the pure
matches remain. In the positive case each pure action has a
unique matching best reply, so every other equilibrium mixes
fully. Each player is indifferent between matching either bit,
hence earns at most $M/2$ by considering the less likely bit
of the opponent. Both payments are positive. Pure matches
preserve the earlier dichotomy between grid and low laws.

Now let $i$ choose publicly between that game and the fixed
lottery $b=\tau\delta_i+(1-\tau)\delta_k$ for
$\tau=M/2+h/2$. Denote the resulting game by $H_S$. For each
continuation equilibrium the decision is strict. The original
$\delta_k$ continuation is always available, including off path.
Consequently

$$
\mathcal E(H_S)=\{b\}\cup\{p(a):a\in S\}.
$$

The $j$ share separates $b$ from every grid point by at least
$h$. Distinct subsets are therefore separated by at least $h$
in Hausdorff distance. Each game still uses only Boolean choices
and at most two active roles per round.

### Every experiment is an OR

Fix one context and let $A$ be the set of continuation laws for
which some choice of all other continuations and stage equilibria
gives the observer positive winning probability. This is well
defined for an individual law. At the parent of the hole the
Nash conditions use just one continuation law there, even off
path. Induction up the unique path shows that the answer is
exactly whether the component set meets $A$. Equivalently the
round recursion distributes over unions in any one argument.

If $b\in A$ the answer is constant one. Otherwise it is the OR
of membership bits for the positions $a$ with $p(a)\in A$.
For the lower bound we can grant every OR. For the upper bound
KFOL's exact point experiments give the singletons. We need
no realization result for arbitrary pools.

The restriction to a single occurrence matters. The original
unfiltered packing also needs separate analysis. For example,
in the three-player game with just two available positive points,
the mixed law from the pair tests their conjunction by exact
point membership. Monotonicity of the sets alone would miss this.

## What the group testing thresholds already imply

The leading ES2 lower bound is a consequence of
[Hintze et al., Theorem 3](https://arxiv.org/pdf/2411.03839#page=6).
Their prior includes each point independently with a fixed probability
$\alpha$ and their adaptive threshold is $\alpha d\ln d/D$ for the
symmetric channel here. Fix any proposed saving $\gamma\in(0,1)$
on $d\ln d/D$. Choose a **fixed** $\alpha$ strictly between
$1-\gamma$ and 1. Then choose their error parameter strictly below
both $s$ and $1-(1-\gamma)/\alpha$. Their theorem bounds average
success below $s$ for all sufficiently large $d$, contradicting
the required guarantee on every subset. Randomized algorithms
are covered by averaging over their fixed seeds. No limit theorem
uniform in $\alpha$ is needed.

**If the experiments must all be fixed before seeing any replies,**
the analogous sharp cost on the filtered grid is
$(1+o(1))d\ln d/\beta$, with
$\beta=-\ln(2\sqrt{\eta(1-\eta)})$. Indeed the binary channel
in [equation (2.1) and Theorem 1](https://arxiv.org/pdf/2411.03839#page=5)
has its crossing at $1/2$ and exponent $\beta$. Take $\alpha=1/2$
in their equation (2.2). For pool size $g\ge1$, the denominator is
$-g\ln(1-2^{1-g}(1-e^{-\beta}))$. Convexity of $-\ln(1-x)$ bounds
this by $g2^{1-g}\beta\le\beta$, with equality at $g=1$.
This supplies the lower bound. For the upper bound repeat every
singleton $\lceil(\ln d+2\ln\ln d)/\beta\rceil$ times and take
a majority. For $r$ repeats the probability of a wrong majority,
including a possible tie, is at most $e^{-r\beta}$ by the binomial
Chernoff bound. Sum over all points. Thus the ratio of the two
optimal leading costs is $D/\beta$.

These deductions use only the reduction in ES1 and the cited
group-testing results for the lower bounds. The direct proof
below also gives a finite layer estimate used in ES4, where the
experiments can go beyond OR tests.

## ES2 · A sharp noise cost across all subsets

Let the unknown subset be $S\subseteq[d]$. Consider an adaptive
algorithm with at most $B$ noisy OR tests. Constant queries
are harmless. Include its private seed in the transcript, pad
short runs and write $P_S$ for the resulting law. For $i\in S$
define the log likelihood ratio against deleting $i$,

$$
L_i=\ln\frac{dP_S}{dP_{S\setminus\{i\}}},\qquad
Z=\sum_{i\in S}L_i,\qquad a=\ln((1-\eta)/\eta).
$$

Given a common history, a pool distinguishes at most one such
deletion. It must meet $S$ in that single item. Thus at each
step $Z$ gains either zero or a signed $a$ of conditional mean
$D$ under $P_S$. Subtracting the predictable means gives a
martingale of second moment at most $Ba^2$ by orthogonality.
For any $u>0$,

$$
P_S(Z>BD+u)\le Ba^2/u^2.
$$

Write $E_S$ for the event of outputting $S$. For $|S|=k$,
change of measure and convexity give

$$
\sum_{i\in S}P_{S\setminus\{i\}}(E_S)
=\mathbb E_S[{\bf1}_{E_S}\sum_{i\in S}e^{-L_i}]
\ge k e^{-(BD+u)/k}\big(P_S(E_S)-Ba^2/u^2\big).
$$

Sum over this layer. Each set of size $k-1$ contributes at
most one on the left because its possible outputs are disjoint.
The average success on the $k$ layer is therefore at most

$$
\frac{Ba^2}{u^2}+\frac{e^{(BD+u)/k}}{d-k+1}.
\tag{1}
$$

Take $k=d-\lfloor d/\ln d\rfloor$ and $u=d$. For any fixed
$\gamma>0$, if $BD\le(1-\gamma)d\ln d$ this tends to zero.

Conversely test one coordinate at a time. Start its log odds at
zero, add $+a$ on a reported one and $-a$ on a zero, and stop
when the absolute sum reaches $T=\ln d+2\ln\ln d$. Choose its
sign. For either true bit the probability of a wrong exit is at
most $e^{-T}$ by comparing probabilities of the stopped strings
to those under the opposite bit. Their union over all $d$ bits
has probability $o(1)$.

Impose a total cap $B=\lceil d(T+a+1)/D\rceil$. Orient each
step toward its true bit for analysis. Until completion these
signed increments are independent, with mean $D$ and variance
at most $a^2$. Extend with dummy increments after completion.
If the cap interrupts recovery, their sum is at most $d(T+a)$
by the overshoot bound on each coordinate. Chebyshev gives
probability at most $Ba^2/d^2=o(1)$ for this event.
This proves the sharp worst-case asymptotic.

## ES3 · Unrestricted reconstruction

For $\varepsilon<h/2$ any successful estimate uniquely identifies
$S$. Choose $m=\lfloor1/(12\varepsilon)\rfloor$ for sufficiently
small $\varepsilon$, giving $d=\Theta_K(\varepsilon^{-(K-1)})$.
ES2 proves the lower bound even on the filtered games. Conversely
KFOL's precision list of $\Theta_K(\varepsilon^{-(K-1)})$
questions works for every game with noiseless answers. Apply
the same sequential procedure to those bits. Their true values
need no independence, since the noise is fresh. This gives the
claimed order. On the filtered family recovering $S$ returns
the exact law set, giving the sharp constant there. $\square$

## ES4 · Charging for repeated uses

Let each answer use at most $r$ occurrences of the game with
independently selectable continuation equilibria. Truth is
monotone in $S$. For any yes answer, fix a witness, including
off-path choices. It mentions at most $r$ selected points.
Deleting any other point preserves that witness. A no answer
is unchanged under all deletions. Consequently the increment
of $Z$ is now a signed $a$ multiplied by the number $c\le r$
of sensitive deletions, or zero. Its conditional mean is $cD$
and its variance is at most $c^2a^2$. The same argument yields

$$
\frac{Br^2a^2}{u^2}+\frac{e^{(BrD+u)/k}}{d-k+1}
$$

as the upper bound on average success. For fixed $r$ the
order is unchanged. Even for $1\le r\le\ln d$, taking $u=d$
gives the lower bound $(1-o(1))d\ln d/(rD)$. Independently,
counting transcripts gives $B\ge d+\log_2 s$, since the
decoder with fixed randomness outputs at most $2^B$ subsets.

## Reproduction and next question

[Finite checks](check_storage.py) enumerate the equilibrium
outcomes and audit likelihood ratios on adaptive query trees.
Can logarithmically many occurrences per answer achieve linear
query cost? The issue is which tests with short positive witnesses
can actually be implemented as games.

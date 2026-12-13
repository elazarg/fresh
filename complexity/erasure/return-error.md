# How much can an almost returned register do?

[One known bit](one-clean-bit.md) · [Explore the width threshold](return-width.html) · [Checks](check_return_error.py) · [Related work](../LITERATURE.md#reversibility-and-noise)

Start a reversible computer with a known bit and a uniform label
in $[m]$. Guess the latest input bit after any of $n$ ticks.
The [ER63 conventions](one-clean-bit.md) apply. Each input selects
a permutation, time is public, the reader sees the whole state and
an independent random program is free. Bias is twice success
probability minus one. Every fixed input prefix and tick must meet
the prediction guarantee.

A future user can make two different tests at the end.

* **Identity.** Compare the final label to a saved copy. The
  probability of disagreement must be at most $d$ for every word,
  averaging over label and program.
* **Distribution.** For each fixed word and program, inspect the
  final label law induced by the uniform starting label. Require
  total variation distance at most $e$ from uniform. In fact the
  upper bound needs this only on average over words and programs.

There is no cost for changing the first bit. The saved copy is
inaccessible during computation. Write $B_m(n,d,e)$ for the
optimal bias. All bounds below concern finite classical machines.

**Result.** Put $S_n=\sum_{j=1}^n\epsilon_j$ for independent fair
signs. For $0\le p\le1$ let $T_n(p)$ be the unnormalized integral
of the largest fraction $p$ of the values of $S_n$, splitting ties.
So $T_n(1/2)=\mathbb E|S_n|/2$. Define

$$
 u=\min\{e,d(1-d)/(1+d)\},\qquad
 F_n(d,e)=2d\,T_n\left(\frac{d-u}{2d}\right)
       +(1-d)\,T_n\left(\frac{u}{1-d}\right)
$$

with zero-size terms omitted. Uniformly over both budgets, if
$m/n\to\infty$,

$$
                 n B_m(n,d,e)=(1+o(1))(1+F_n(d,e)).
$$

The upper bound works at **any** width. The constructions can
meet the distribution budget even at intermediate times.

| Permission | Leading expression for $n B_m$ |
|---|---|
| Exact return | $1$ exactly at any width |
| Return error $d$, uniform law | $1+d\,\mathbb E|S_n|$ |
| Return error $d$, unrestricted law | $1+(1+d)T_n(d/(1+d))$ |

For small $d$ the two gains differ by a growing factor. To double
the bias from $1/n$ takes error of order $1/\sqrt n$ under the
uniformity test. Without it, order $1/\sqrt{n\ln n}$ suffices.
In both cases the register can pass the identity test with
probability tending to one.

## ER69 · A single trajectory and a reverse walk

Fix a deterministic program and feed it a uniform word. Start
from a chosen **terminal** state and invert the permutations
using the word in reverse order. At each tick the readout is
already determined before we expose that input. Its signed score
is therefore a fair sign, independently of previous scores in
this reverse order. The sum has exactly the law of $S_n$.

Here is a useful refinement. Let $R$ indicate that a specified
initial state $i$ goes to a specified terminal state $z$. Let $A$
be a walk formed by multiplying each fair input sign by **any**
sign determined by the strictly later inputs, then summing.
The signs may come from reversing the computation from an
entirely different terminal state. For every 1-Lipschitz $f$,

$$
 \left|\mathbb E[R f(A)]-\Pr(R)\mathbb E f(S_n)\right|
 \le C_n=4K+\sqrt{3n}/K,\qquad K=\lceil n^{1/4}\rceil .
$$

Thus one endpoint event has vanishing absolute covariance with
every such Lipschitz statistic on the diffusive scale. The bound
is independent of the width. It need not be small **relative**
to the probability of a rare event.

**Proof.** Let $p_t$ be the forward law from $i$ at time $t$
on fair input. After revealing the suffix beyond $t$, let $Z_t$
be the state reached by reversing that suffix from $z$. Then
$M=p_t(Z_t)$ is the reverse conditional expectation of $R$.
The reverse conditional expectation of $f(A)$ changes by at
most one per step. Indeed the two next signs shift the argument
by two relative to each other and the unexposed increments still
have the fair walk law. Orthogonality of martingale differences
bounds the desired covariance by the expected total variation
$\mathbb E\sum|\Delta M|$.

At a reversed tick the two possible predecessor probabilities
are $a,b$, with current value $(a+b)/2$. The conditional expected
absolute increment is $|a-b|/2$. Split the difference at $1/K$.

* For the part above the cutoff, sum over all destination states
  instead of just the visited one. The resulting sum over ticks
  is at most $4K$ by the [ER52 large-probability potential](threshold.md#two-accounts-for-one-update).
  The same argument works if $K$ exceeds the number of states
  by padding with zeros.
* Let $L=\min(M,1/K)$ in reverse time. It is a nonnegative
  supermartingale by concavity. The lower part of the difference
  is half the distance between the two child values of $L$,
  at most the conditional expected absolute increment of $L$.
  Expanding the square gives
  $\sum\mathbb E(\Delta L)^2\le 1/K^2+2(1/K)\sum\mathbb E[-\Delta L]\le3/K^2$.
  Here the second term bounds the drift contribution using its
  conditional sign. Cauchy–Schwarz finishes the proof.

There is a useful sharper case. If a start can end at just one
or two states, the support size never exceeded two. It can only
increase under averaging permutations. There is at most one
split from a point to two equiprobable states. Before and after
that split the predecessor differences vanish at every state.
Summing the covariance bounds over its possible endpoints costs
at most **one** in total, even for different tests at the two
endpoints. At the split the two reverse trajectories might visit
the same state, but each contributes at most $1/2$.

## ER70 · Counting slots for failed returns

For all widths,

$$
             n B_m(n,d,e)\le 1+F_n(d,e)+16d C_n .
$$

Fix the program. Call a label reliable if it returns on every
word. Every other label has failure probability at least $1/4$
under fair inputs. Indeed, until support size first exceeds two,
the forward law is a point or a uniform pair. On exceeding two,
at least $1/4$ lies outside any pair. The sum of the two largest
entries cannot increase thereafter. If support never exceeds
two, any failure costs at least $1/2$. Thus the fraction of
unreliable labels averaged over programs is at most $4d$.

Group terminal states by label $j$, two slots each. For a fixed
word a slot $z$ is occupied if its reverse trajectory starts with
the known bit zero. Write $A_z$ for that trajectory's total
signed score, defined even for unused slots. Let $R_z$ indicate
that its start is precisely $(0,j)$, and $R=\sum_z R_z$ within
the pair. Let $N$ count occupied slots in this pair other than
the returning one, and $D$ indicate double occupancy. Across all
pairs $\sum N$ is the number of failed returns and $\sum D/m$
is exactly the terminal total variation distance, since each
slot carries mass $1/m$ when occupied.

Take $0\le a\le b$, write $f_c(x)=(x-c)_+$ and
$h_c=\mathbb E f_c(S_n)$. The sum of scores on occupied slots
of one pair is at most

$$
 aN+(b-a)D+\sum_z\left[
 (1-R) f_a(A_z)+R f_b(A_z)+R_z\min(A_z,b)\right].
$$

If the original label is absent, charge $a$ per occupied slot.
If it is present, count its score exactly and charge $b$ for
the possible extra slot. The displayed bound can only overpay.

Take expectations. For an unreliable label use ER69 to replace
products by products of means. For each event $R_z$ the term at that
same slot combines to $\min(A_z,a)$ after taking out the two
baseline hinges $f_a$. The other slot contributes $f_b-f_a$.
These are two 1-Lipschitz functions, so the total cost is at
most $4C_n$ per unreliable pair. For reliable pairs $R=1$
identically, leaving only the truncations. Their cost is at
most one by ER69.

Since $\mathbb E\min(S_n,b)=-h_b$, summing over labels and
dividing by $m$ gives the bound

$$
 1+16d C_n + ad+(b-a)e+2d h_a+(1-d)h_b .
$$

Using $d$ in place of the actual mean failure is valid because
$a+2h_a-h_b\ge0$. The sum of mean signed scores upper bounds
$n$ times the worst bias.

To minimize the last four terms use
$T_n(p)=\min_c\{pc+h_c\}$, by taking a threshold at the top
$p$ fraction. For any $0\le v\le e$ think of $v$ failed returns
per label going to second slots beside a returning label, and
$d-v$ going to the $2d$ slots in pairs missing their own label.
The two fractions are equal at $v=d(1-d)/(1+d)$. At $v=u$,
the second-slot fraction $u/(1-d)$ is at most the other fraction
$(d-u)/(2d)$, itself at most $1/2$. Choose nonnegative thresholds
$b\ge a$ for these two fractions respectively, equal when the
fractions agree. Then $(b-a)(e-u)=0$. Substitution gives exactly
$F_n$. For $d=0$ use $a=b=n$ and for $d=1$ take $a=b=0$.

## ER71 · A construction in two disjoint blocks

First consider a block of $W$ states, initially uniform on $k$
of them with $0<k\le W/2$. Let $Q_n(W,k)$ denote $nk$ times
its best uniform bias. Then

$$
 (1-n/k)_+ W T_n(k/W)-n/2\ \le Q_n(W,k)\le W T_n(k/W).
$$

Moreover one may pair off ranks $i,W+1-i$ and ensure that no pair
ever has two occupied states on a fixed word and program when
$W$ is even.

**Proof.** By [ER55](wagers.md) the weighted optimum is the
prefix sum of the first $k$ coefficients divided by $k$, hence
the betting game from $k$ with cap $W$ and stakes normalized by
$k$. For even $W$ the [ER63 symmetric construction](one-clean-bit.md#er63--preserving-a-uniform-law)
works at every such $k$. Start with at most one occupied rank
per pair and preserve that property under both permutations.
As there, mixtures and independent masks turn fair averages
into simultaneous guarantees on every prefix.

For any betting strategy, the sum of expected stakes equals
$\mathbb E[K_n S_n]$ by orthogonality, where the final fortune
$K_n$ lies in $[0,W]$ and has mean $k$. This proves the upper
bound by filling the highest walk values first.

For a real-valued strategy use a terminal payoff $W$ on the highest $k/W$ fraction of
walk values and zero on the rest, giving the same fractional
payoff on every tie at the threshold. Its conditional expectations
form a martingale from $k$. Each increment is the next sign
times a nonnegative stake by monotonicity. The expected stake
is the same at each tick by symmetry and sums over time to
$WT_n(k/W)$ by correlation with the walk.

If $k\le n$ the asserted lower bound is trivial. Otherwise shrink
the martingale towards its starting point by multiplying all
stakes by $1-n/k$. The target capital stays at least $n$ from
both boundaries. Round each stake to the nearest integer using
the same history of signs. The cumulative error is at most
$n/2$ on every path, so both children always remain feasible.
The expected stake at each tick is at least the shrunk target
minus $1/2$. This proves the finite bound. We need two sharper
approximations for the asymptotic result.

**Interior fractions.** If $p=k/W$ tends to a value in $(0,1/2]$
and $W/\sqrt n\to\infty$, then $Q_n(W,k)\sim W T_n(p)$.
Repeat the [ER65 argument](one-clean-bit.md#er65--the-width-for-near-equality)
with the quantile payoff above. Specifically take a longer
horizon $N=\lceil(1+\delta)n\rceil$ and use the first $n$ stakes.
Each is at most $C W/\sqrt{\delta n}$, by differencing the
payoffs at the two children and bounding the largest binomial
mass on the remaining steps. Shrink by $1-\eta$ and round.
Stop if accumulated error exceeds $\eta k-1$ in absolute value
before a step. This has probability at most
$n/(4(\eta k-1)^2)=o(1)$ by the stopped second moment. For
fixed $\delta,\eta>0$ the rounding and stopping losses per
tick are $o(W/\sqrt n)$. Now $T_n(p)/\sqrt n$ tends to the
strictly positive upper tail integral of the standard normal
at the limiting fraction, by the central limit theorem and
uniform integrability from the second moment. Thus the ratio
has limit inferior at least $(1-\eta)/\sqrt{1+\delta}$.
Let both parameters decrease to zero.

**Small fractions.** When $k/W\to0$ use the short initial gamble
proved in [ER73](#er73--how-many-labels-must-be-available)
below. It needs only the real-valued strategy above and the walk
tail estimate in ER72.

**Allocation.** Choose fractions $d',s,v$ that are multiples of
$1/m$, with $d'\le d$, $s\le1-d'$, $v\le\min(d',s/2,e)$.
Use $d'm$ labels as the labels allowed to fail. Of the rest,
$s m$ labels stay fixed in their starting state and lend their
unused second slots. The remaining labels each use their two
states to achieve bias $1/n$ by storing one randomly chosen bit.

* In the $2d'm$ slots belonging to labels allowed to fail, run
  the paired construction with $(d'-v)m$ occupied states, one
  per selected pair initially.
* In the $sm$ spare slots run the ordinary block construction
  with $vm$ occupied states.

An initial permutation moves $vm$ of the allowed starts to the
spare slots. Fold it into the first update. Outside these two
blocks the initial states stay in their own labels. Zero-size
or empty blocks contribute zero. The reader knows the block
from the state. At each tick exactly $vm$ pairs are doubly
occupied, all beside fixed starts. This proves

$$
 n B_m \ge 1-d'-s
 +\frac{Q_n(2d'm,(d'-v)m)+Q_n(sm,vm)}{m}.
$$

A random simultaneous renaming of labels also makes the
identity bound hold separately for each initial label, if
desired. The lower bound uses only finite distributions and
does not require a copy of the initial label.

## ER72 · The two budgets have different scales

Here are details showing that the bounds give the stated uniform
equivalent. The upper error is negligible since $F_n\ge
d\mathbb E|S_n|$ (take $v=0$ in the two-block objective, which
increases until the fractions agree by concavity of $T_n$).
Thus $d C_n=o(1+F_n)$.

First replace $Q_n$ by its real-valued upper bound in the
construction. We check the integer loss below. Take $d'=d$, $v=u$ before rounding. Rounding
$d',s$ down to multiples of $1/m$, then $v$ down to a multiple
obeying the rounded constraints changes the right side by
$O(n/m)$. Indeed $W T_n(k/W)=\min_{0\le c\le n}(kc+W h_c)$
on $0\le 2k\le W$, with both coefficients bounded by $n$.
This also covers vanishing blocks.

When $d$ stays bounded below, use $s=1-d$. This realizes the
whole $F_n$ term, losing at most one in the baseline, negligible
here. When $d\to0$ we want to keep that baseline. Use
$s=1/\ln(1/d)$ for sufficiently small positive $d$, so $s=o(1)$
and $s\ge 2u$. If $u<1/n$ the lost spare-slot term is $o(1)$ by
$T_n(p)\le p\sqrt{2n\ln(1/p)}$, from Jensen on the selected
fraction and $\mathbb E e^{t S_n}\le e^{nt^2/2}$. Otherwise

$$
 T_n(p)\sim p\sqrt{2n\ln(1/p)}
 \qquad (p\to0,\ p\ge1/n).
$$

For the lower estimate fix $0<\eta<1$ and put
$x=(1-\eta)\sqrt{2\ln(1/p)}$. Sum the binomial masses on
$[x\sqrt n,(x+1/x)\sqrt n]$. Stirling's formula gives a lower
bound of constant times $e^{-x^2/2}/x$ since $x=O(\sqrt{\ln n})$
and the pointwise error in the log normal approximation is
$O((1+x^4)/n)$. This exceeds $p$ eventually. Let $\eta$ tend
to zero. Apply the estimate at $p=u/s$ and $p=u/(1-d)$.
Their logarithms are asymptotic because $u\le d$ and
$\ln(1/s)=o(\ln(1/d))$. Hence the two spare terms agree up to
relative $o(1)$. These cases cover all sequences by subsequences,
including $d=0$ by exact return.

**Integer loss.** Work on subsequences where the fractions
converge. Ignore any block with contribution $o(1+F_n)$.
For a remaining block with $p=k/W$ bounded away from zero, we
must have $W\sqrt n/m$ bounded below since $T_n(p)\le\sqrt n$.
Thus $W/\sqrt n\to\infty$ and the interior estimate applies.
The first block with $p\to0$ contributes $o(d\sqrt n)+o(1)$
by Cauchy–Schwarz, $T_n(p)\le\sqrt{np}$. When $d$ stays bounded
below, the same small-fraction estimate makes the spare block
negligible relative to $F_n$ if its fraction tends to zero.

It remains to handle the spare block for $d\to0$ with
nonnegligible gain. In this case $k/m$ is at least a constant
times $1/\sqrt{n\ln n}$, by the exponential moment bound on
$T_n$ above. Also $W\sim m/\ln(1/d)$ and $k/W\to0$.
Raise $k$ by doubling to $H\ge\sqrt n\ln n$ if necessary, as
in ER73. When doubling occurs $H/k=O((\ln n)^{3/2})$ and
$\ln(W/k)\ge(\tfrac12-o(1))\ln n$, so
$\ln(W/H)\sim\ln(W/k)$. With no doubling the logs are equal.
The short gamble and rounding estimate below therefore give
$Q_n(W,k)\sim W T_n(k/W)$ in this last case as well.

For example, with $m/n\to\infty$ and fixed $c>0$,

$$
 \begin{aligned}
 n B_m(n,c/\sqrt n,0)&\to1+c\sqrt{2/\pi},\\
 n B_m(n,c/\sqrt{n\ln n},1)&\to1+c,\\
 n B_m(n,c/\sqrt{n\ln n},0)&\to1 .
 \end{aligned}
$$

The scarce resource behind the logarithm is visible in the
construction. Each dormant label can lend a slot. An observer
checking the final law detects each occupied loan as a double
occupancy. A check of individual identity sees only the small
fraction of starts allowed to change labels.

## ER73 · How many labels must be available?

At the scale where the unrestricted gain first doubles the
baseline, there is an entire range of intermediate gains. Let
$d=c/\sqrt{n\ln n}$ for fixed $c>0$, $e=1$ and $\ln m/\ln n\to\alpha\ge0$.
Then

$$
 n B_m(n,d,1)\longrightarrow
 1+c\sqrt{\min\{1,\max\{0,2\alpha-1\}\}} .
$$

[Explore this curve](return-width.html). With $c=1$, $m=n^{5/8+o(1)}$ gives $3/2$. For the full limit
of two it is necessary and sufficient that
$\liminf\ln m/\ln n\ge1$. Widths far above this scale are also
covered by ER72. This result concerns the number of labels
available to a machine with just **one** bit of entropy deficit.

### Upper bound from each starting point

On fair words, reliable starts have total expected score at
most one each by ER64. For the others we may give the reader
the initial label. Apply the [ER52 split](threshold.md#two-accounts-for-one-update)
to the forward law $p_t$ separately from each such start. Take
$K=\lfloor\sqrt n/\ln n\rfloor$ for large $n$, padding to width
$W=\max(2m,K)$ if needed. Above $1/K$ the total gain per start
is at most $4K$. The fraction $r$ of unreliable starts (including
the random choice of program) is at most $4d$, so this contributes
$o(1)$.

For the lower part put $\ell(x)=\min(x,1/K)$,
$M_t=\sum_i\ell(p_t(i))$. This mass is nondecreasing by concavity.
At the end $M_n\le d_i+2/K$, where $d_i$ denotes failure
probability for that start and program, since only two slots
return it. Write $M$ for the average of $M_n$ over the whole
population **counting reliable starts as zero**. Then
$M\le d+2r/K$.

For clarity, the clipped entropy used in ER52 is
$G(p)=\sum_i \ell(p_i)(\ln(K\ell(p_i))-1)$, with zero terms
interpreted by continuity. At a tick, let $a_i,b_i$ be the two
conditional destination laws,
$s_i=(\ell(a_i)+\ell(b_i))/2$ and $v_i=|\ell(a_i)-\ell(b_i)|/2$.
The drop in $G$ is at least $\sum_i v_i^2/(2s_i)$ by the
clipped midpoint inequality in ER52. The low part of the bias
is at most $\sum_i v_i$. Across all ticks and unreliable starts
the total weight of $s_i$ is at most $nM$. By concavity of
entropy the averaged drop is at most the average of $-G(p_n)$,
at most $M(1+\ln(rW/(KM)))$ by spreading the clipped mass
uniformly. Cauchy–Schwarz therefore bounds the low contribution by

$$
 M\sqrt{2n(1+\ln(rW/(KM)))} .
$$

The expression is zero at $M=0$. Replacing $r$ by $4d$ and
$M$ by $d(1+8/K)$ only increases the bound for large $n$, by
monotonicity. It tends to $c\sqrt{\max(0,2\alpha-1)}$. ER70
also caps the limiting gain at $c$. With the additional
uniformity requirement $e=0$, ER70 and exact return give
$nB_m\to1$ for every width.

### A short initial gamble

Suppose $\alpha>1/2$ is finite. Use $k=\lfloor dm\rfloor$
allowed starts and $W=\lfloor m/\ln n\rfloor$ spare states
as in ER71. All $k$ starts go into the spare block. The
remaining labels except for the lenders give the baseline
$1-o(1)$. In the betting representation of the block start at
$k$ and bet the entire fortune repeatedly until either ruin or
reaching

$$
 H=2^b k,\qquad b=\min\{j\ge0:2^j k\ge\sqrt n\ln n\}.
$$

For all large $n$, $2H\le W$ and $b=O(\ln n)$. The following
argument also applies to the spare block in ER72. In both
applications $H/W\to0$ and $H/W\ge 1/(n-b)$ eventually. Each early
tick has expected stake $k$, including trajectories already
ruined. Survival probability is $k/H$. Thus on the remaining
$N=n-b$ ticks the normalized expected stakes equal those from
a game starting at $H$, normalized by $H$.

Use the ER71 quantile martingale with cap $W$ and start $H$,
shrunk by a factor $1-\eta$, $\eta=(\ln n)^{-1/4}$. Round each
stake to the nearest integer and stop before any tick if the
absolute accumulated error exceeds $\eta H-1$. The same
feasibility argument as [ER65](one-clean-bit.md#er65--the-width-for-near-equality)
applies. Here we need a smaller tail bound. Before stopping,
the error is the sum of predictable rounding errors of magnitude
at most $1/2$ times fair signs. For the unrestricted error at
any fixed time its exponential moment at $t$ is at most
$\exp(Nt^2/8)$ by iterating the elementary cosh bound. A union
bound over both signs and all times gives stopping probability
at most $2N\exp(-2(\eta H-1)^2/N)$, smaller than any inverse
polynomial. Even multiplying by the normalized cap $W/H\le N$
makes this negligible. The rounding loss per normalized tick is
at most $1/(2H)$ before stopping.

Consequently the normalized block bias is at least

$$
 (1-o(1))\,\frac{T_N(H/W)}{N(H/W)}
 \sim\sqrt{\frac{2\ln(W/H)}n}.
$$

Here $H/W\to0$ and $H/W\ge k/W\ge 1/N$ eventually, so ER72
applies. Since $\ln(W/H)/\ln n\to\min(\alpha-1/2,1/2)$,
multiplying by $nk/m$ gives the desired extra gain. When
$\alpha\le1/2$ exact return already suffices. The subsequence
criterion follows by taking convergent subsequences of the
log width ratio in $[0,\infty]$.

**Next question.** What is the least width that captures the
first correction to $n B_m=2+o(1)$ at this error? The proof
loses logarithmic factors to the number of dormant labels and
to rounding the walk. A second-order bound would distinguish
these two costs.

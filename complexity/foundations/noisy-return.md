# The price of keeping a reference to a calculation

[Foundations](README.md) · [Ring model](../erasure/one-record.md) · [Checks](check_noisy_return.py)

A strip of fair random bits is borrowed to shift data around a ring.
Another room keeps a noisy copy of this strip. The borrower returns
the strip with its **entire original distribution**. What can a
later experiment reveal about the motion?

At fixed nonzero correlation and fixed positive noise, keeping
the distinguishing advantage below a sufficiently small constant
requires depth of order $\sqrt n$ when only the strip and copy
are compared. If the reviewer can also consult the data, the required depth rises to
order $n$. Even $O(\log n)$ carefully selected bits from the data
and returned strip can force linear depth.

The machine in both experiments is a **deterministic permutation**.
There are no external coins. It can use information that remains
inside the output as randomness relative to a restricted reviewer.

## What may the reviewer keep?

Use the [ER171 ring](../erasure/one-record.md). Each of $n$ sites
has a data bit and an auxiliary bit. A layer consists of disjoint
arbitrary reversible gates on single sites and adjacent pairs. No
extra wires are available. An exact clockwise shift $D'=SD$ is
required on every input, with the auxiliary output $A'$ unrestricted.
Initially $D,A$ are independent uniform bit strings. A distant
reference is $B=A+E$, where $E$ consists of independent Bernoulli
bits of parameter $p\in[p_0,1/2]$, $p_0>0$, independent of the inputs.
Write $\gamma=1-2p$.

Compare the law of

$$
                 (A', B, Y(A',D'))
$$

with its ideal law under $(A',D')=(A,SD)$. The reviewer knows the
circuit and chooses any $b$-bit summary $Y$ **before seeing $B$**.
The same summary rule is applied in both worlds. The reference is
never available to the circuit. We charge depth, permit unrestricted
computation of the summary and use total variation distance, the
largest difference of event probabilities. Minimize the worst
distance over deterministic depth-at-most-$d$ circuits. Call this
value $V_b(n,d,p)$.

This timing is essential. The data custodian sees both returned
strips and must decide what to retain before the reference arrives.
If the custodian already saw the reference, a single bit could
communicate the outcome of the full distinguishing test.

## FC78 · What the shifted data reveal

For $64\le d\le n/12$, the optimum with no summary is
$\Theta(\min\{1,\gamma\sqrt n/d\})$. With the full data it is
$\Theta(\min\{1,\gamma\sqrt{n/d}\})$. The constants may depend
on $p_0$. Both statements follow from the summary theorem below. At $p=1/2$ every
permitted circuit has distance zero because the reference is
independent of everything accessible.

At the other endpoint $p=0$, outside the positive-noise assumption,
the distance at any budget is exactly the probability that at least
one auxiliary bit changes. The actual law on the event $A'=B$
is a submeasure of the ideal law since the returned strips are
uniform, and the rest is singular. Independent disjoint windows as
below imply distance at least $1-2^{-\lfloor n/(6d)\rfloor}$.
Here the central change events depend on disjoint initial
neighborhoods. The construction below has distance $1-2^{1-M}$
for $M=\Theta(n/d)$, since the selected bits must all agree.
Thus $1-V_b=\exp(-\Theta(n/d))$ at zero noise in this depth range.

## The entire dependence on the summary budget

**Theorem.** For $64\le d\le n/12$ and integer $b\ge0$, with $p\in[p_0,1/2]$, put

$$
 g_d(b)=
 \begin{cases}
    2^b/d & b\le\log_2 d,\\
    \min\{n/d,b/\log_2 d\} & b>\log_2 d.
 \end{cases}
$$

Uniformly in this range, with constants depending only on $p_0$,

$$
 V_b(n,d,p)=
 \Theta\left(\min\left\{1,\ \gamma
              \sqrt{n/d^2+g_d(b)}\right\}\right).
$$

The same construction attains the upper bounds against every summary budget.

For fixed $0<p<1/2$ consider the least depth giving total variation
at most a fixed sufficiently small $\epsilon>0$. For $b$ up to
$\log_2 n$ this depth is
$\Theta_{p,\epsilon}(\max\{\sqrt n,2^b\})$. For larger $b$ it is
$\Theta_{p,\epsilon}(n)$. Indeed the formula gives the lower
bound wherever it applies, and depth is monotone. For the upper
bound use a sufficiently large constant multiple of
$\max\{\sqrt n,2^b\}$ or, when that exceeds $n/12$, use the
$n-1$ layer data-only shift.

### A forced change in every window

Reversibility makes $(A',D')$ uniform in both worlds. Conditional
on these strips the actual reference is an independent bit-noise
copy of the **inverse** auxiliary input $A$, while the ideal
reference is a copy of $A'$ at the same noise level.

In each of $\lfloor n/(6d)\rfloor$ disjoint windows of length
$6d$, the central $2d$ auxiliary positions include a change
with probability at least $1/2$. Here is the needed
[window argument](../erasure/one-record.md#one-window).
Freeze all inputs outside the central band and number the
window from $-3d+1$ through $3d$, with the cut between 0 and 1.
Of the $2^{4d}$ possible middle inputs, group together those
with equal right-half output of the circuit truncated to the
window and equal $d-1$ input data bits at $-d+1,\ldots,-1$.
The right outputs determine the fixed outer $2d$ sites on
the right by inverse locality. Uniform output of the truncated
permutation has uniform inverse. Hence those fixed $4d$ bits
allow only $2^{2d}$ right-output words of length $6d$.
There are at most $2^{3d-1}$ groups.

In one group all middle data agree since the missing ones are
readable at shifted sites $1,\ldots,d+1$ where truncation has
no effect. If the band's auxiliaries are unchanged, their right
$d$ input bits are fixed too. Only $2^d$ successful choices
remain per group. This proves the claimed probability bound
even with an arbitrary exterior.

### Reading noisy changes

For $q$ positions chosen as a function of the returned strips,
let $h$ of them differ from their original auxiliary bits.
The ideal disagreement count with the reference on those positions
is $\operatorname{Bin}(q,p)$. The actual conditional count has
$h$ trials changed from parameter $p$ to $1-p$.

A **single** test of the count gives a difference at least
$c\min\{1,\gamma h/\sqrt q\}$ for every such $h$, with the
same sign. Use the function
$1/2+(x-qp)/(8\sqrt q)$ clipped to $[0,1]$. Its expected gain
when changing the next trial equals $\gamma$ times the expected
increment of this function on the other $q-1$ trials. For as
long as at most $\sqrt q/\gamma$ trials have changed, the other
count has mean within $\sqrt q$ of $qp$ and variance at most
$q/4$. By Chebyshev it lies within $3\sqrt q$ of $qp$ with at
least constant probability. There the increment is $1/(8\sqrt q)$.
Later changes never reduce the expectation. The case $\gamma=0$
is immediate. Differences of expectations of $[0,1]$-valued
tests are bounded by total variation.

First take all $n$ positions. There are $\Omega(n/d)$ changes
with probability bounded below, by the window bound and the
fact that a count of successful windows is at most their
number. This proves the term $\gamma\sqrt n/d$ up to saturation.

When $b\le\log_2 d$, split one central band into $2^b$ nearly
equal groups. The custodian can invert the known circuit and
name a group containing a change whenever possible. Use the
count on the named group, with the test adjusted to its known
size. This gives the term $\gamma\sqrt{2^b/d}$.

When $b>\log_2 d$, use $\lceil\log_2(2d)\rceil$ bits per
window to name one changed site, choosing any site on failure.
This gives $\Theta(\min\{n/d,b/\log_2 d\})$ sites, a constant
fraction changed with at least constant probability. For the
possible one-bit shortfall in naming even one site, use the
preceding group test at $\lfloor\log_2 d\rfloor$ bits.
The disagreement test proves the lower bound.

### A deterministic way to hide which sites moved

Choose a power of two $s$ in $(d/32,d/16]$. Partition the
ring into $M=\lfloor n/s\rfloor$ blocks of size $s$, appending
the remainder to the last. In each block select one uniform
position $I_j$ among the first $s$ positions, using only the
data in that block. The positions are independent over blocks.

To implement this reversibly, combine candidate auxiliary bits
in a balanced binary tree. At a merge of two adjacent
intervals of combined length $l$, the candidates are at the two
first sites $a$ and $c=a+l/2$. Route the left auxiliary to $c-1$
by swaps, exchange the auxiliaries at $c-1,c$ conditional on
the data bit $D_c$, and reverse the routing. These are permitted
gates. Different merges use distinct midpoint controls. Thus
the candidate arriving at the first site is uniform among the
$s$ positions. Each level costs at most $l$ layers and the
whole selection takes at most $2s$.

Now rotate the selected slots by one block counterclockwise
while shifting the data clockwise using the
[boundary swaps of ER173](../erasure/one-record.md#er173--when-a-linear-record-leaves-room-to-move).
The slots are at the first site in each block. Swap each with
the preceding block's last data bit, then rotate the list
(slot, data bits of the block in order) one place right in
each block. This costs at most $2s+3$ layers.

Finally undo the selection permutation using the shifted data.
For the inverse merge the control now sits at $c+1$.
Exchange the data bits at $c,c+1$ just before the conditional
swap and restore them just after. For $l\ge4$ the extra site
is still inside the merged interval. For $l=2$ run three
batches by coloring cyclic neighbors of these intervals.
The inverse costs at most $4s+9$ layers. The full circuit
has depth at most $8s+12\le d$.

The net action permutes only the selected auxiliary sites,
sending the value from $I_{j+1}$ to $I_j$ with cyclic indices.
Given the returned auxiliary word $a'$, the $I_j$ are still
independent and uniform because each fixed-data auxiliary
action was a permutation. Write $P$ for the ideal conditional
law of $B$. Under the actual law only the bit at $I_j$ in
block $j$ may differ in its center from $P$. The indicator
of that change is a function of $a', I_j,I_{j-1}$. Number
the blocks in reverse order henceforth so this dependence
is on $I_j,I_{j+1}$.

### Short summaries and a projection bound

Keep $a'$ fixed. For each candidate reference bit let $v_{ji}$
be the likelihood ratio for switching its center minus one.
Under $P$ these variables are independent, mean zero, with
common second moment
$\lambda=\gamma^2/(p(1-p))$. Given the address tuple $I$,
the likelihood ratio of the actual reference is
$$
               L_I=\prod_{j=1}^M
                    (1+\delta_j(I_j,I_{j+1})v_{j,I_j})
$$
for some zero-one functions $\delta_j$. Unused coordinates
do not contribute. A summary can depend on the whole data,
not only the addresses. Average here over uniform returned
data with $a'$ fixed.

For any mean-zero real function $f$ of those data, expand
$\mathbb E[f L_I]$ in products of the independent centered
variables. A nonempty subset $S$ of blocks contributes to
the squared $L^2(P)$ norm at most
$$
   (\lambda/s)^{|S|}
       \|\mathbb E[f\mid I_{S\cup(S+1)}]\|_2^2.
$$
Indeed, square the coefficients
$\mathbb E[f\prod_{j\in S}\delta_j\,1_{\{I_S=i_S\}}]$,
sum over addresses, and apply conditional Jensen on the
event $I_S=i_S$ of probability $s^{-|S|}$. The factors
$\delta_j$ use only the indicated enlarged set.

For fixed size $u$ the sum of these conditional squared norms
is at most $2\binom{M-1}{u-1}\|f\|_2^2$. To see this expand
$\mathbb E[f\mid I]$ in an orthonormal product basis with one
constant per address. Each nonconstant term has some
nonconstant coordinate $j$. Projection retains the term
only when $S$ contains $j$ or its predecessor. Summing gives
$$
 \|\mathbb E[fL_I]\|_{L^2(P)}^2
 \le 2(\lambda/s)(1+\lambda/s)^{M-1}\|f\|_2^2.
$$
With $f=1$ the same direct expansion of the nonconstant
terms gives $\|\mathbb E L_I-1\|_2^2\le(1+\lambda/s)^M-1$.

Apply the mean-zero bound to an orthonormal basis of centered
functions of the summary, of dimension at most $2^b-1$.
Together with the constant this bounds the chi-square
divergence of the joint observation by
$$
        (1+\lambda/s)^M-1+
            2(2^b-1)(\lambda/s)(1+\lambda/s)^{M-1}.
$$
Indeed the joint likelihood is $\mathbb E[L_I\mid Y]$ as
a function of $B,Y$ under the ideal independent conditional
law. The sum of squared coefficients is exactly this
divergence after removing the constant 1. If $\lambda M/s$
is larger than one the claimed upper bound already follows
from total variation at most one, with constants depending
on $p_0$. Otherwise Cauchy–Schwarz gives the desired bound
for short summaries. It is uniform in $a'$.

### Long summaries and the cost of locating a changed site

Apply the chain rule for relative entropy to the reference
blocks in order, conditional on the summary and $a'$. Given
the past reference blocks $B_{<j}$, let
$r_i=\Pr(I_j=i\mid Y,B_{<j},a')$ under the actual law.
The conditional likelihood for the next block has form
$1+\sum_i u_i v_{ji}$ with $0\le u_i\le r_i$. Thus the
conditional relative entropy to its ideal law is at most
its chi-square divergence, at most $\lambda\sum_i r_i^2$.

By Jensen, the expected squared norm increases if we
additionally condition on the preceding addresses $I_{<j}$.
Given those addresses and $Y,a'$, observing $B_{<j}$ changes
each posterior address probability for $I_j$ by a factor
at most $(1-p_0)/p_0$. Indeed the only new dependence on
$I_j$ is whether one known position in block $j-1$ switched
center. This is why the order of blocks was chosen. For
$j=1$ there is no past. It suffices to bound, up to a
constant, the expected squared norm of
$q_i=\Pr(I_j=i\mid Y,I_{<j},a')$.

For any probability vector $q$ on $s\ge2$ letters, with
uniform law $U$, one has
$$
              \sum_i q_i^2\le C\left(s^{-1}+
                              D(q\Vert U)/\log s\right).
$$
For example the terms with $q_i\le e^2/s$ sum to at most
$e^2/s$. For the others put $x=sq_i>e^2$.
Then $x\log x-x+1\ge x\log x/2$ and $x/\log x\le s/\log s$.
Sum the resulting bound using
$D(q\Vert U)=s^{-1}\sum_i(x_i\log x_i-x_i+1)$.

The expected divergences of these address posteriors sum
to the mutual information of $I$ with $Y$ at fixed $a'$,
at most $b\log 2$ by independence of the addresses before
the summary. Hence the joint relative entropy is at most
$$
       C_{p_0}\gamma^2\left(M/s+b/\log s\right).
$$
It is also at most $\lambda M$ directly. Pinsker's inequality,
$s=\Theta(d)$ and $M=\Theta(n/d)$ prove the long-summary
bound and finish the theorem.

### Scope and a further test

The window bound uses arbitrary local reversible circuits
with exact data motion. The two upper bounds use one
deterministic circuit, even though an observer who sees
only a part of its output encounters a mixture. Allowing
a secret external seed that never has to be returned would
change the full-data question. No work bound is imposed
on the reviewer. [FC79](private-addresses.md) lets the reviewer retain
a summary of the shifted data **alone**, with the returned
auxiliary strip unavailable until the reference arrives.
The dependence on the summary length changes from exponential
to linear in the depth needed at fixed positive noise and
correlation.

There is a statistical comparison to
[Bloch's square-root scale in noisy communication](https://arxiv.org/abs/1503.08778)
and to [chi-square contraction in distributed inference](https://proceedings.mlr.press/v99/acharya19a.html).
Here the quantity to hide is the disturbance forced by a
local reversible translation. The communication constraint is
on a single summary of the entire output with a known data
shift. No priority claim is intended.

## FC83 · When does a nearly perfect copy act like a perfect one?

The constants in FC78 depended on a positive noise floor.
Here take $0<p\le1/4$ with **no** floor. For $64\le d\le n/12$
and any joint summary budget we have uniformly

$$
 V_b=\Theta\left(\min\left\{1,
             \sqrt{\frac{n}{pd^2}+\frac{2^b}{pd}}\right\}\right).
$$

The least depth at a fixed sufficiently small tolerance is

$$
                 \Theta\left(\min\{n,\sqrt{n/p}+2^b/p\}\right).
$$

Without a summary the transition to linear depth is at
order one expected errors in the reference. With a record,
linear depth can already be required when the number of
possible messages reaches the order of the expected errors.

**Proof.** For the upper bound use the projection argument
of FC78 without the long-summary step. Here $\lambda=O(1/p)$.
When $\lambda M/s\le1$ the chi-square estimate directly
gives the bound. Otherwise $n/(pd^2)$ already exceeds a
positive constant.

For the lower bound the clipped count test on $q$ positions
now uses scale $a=\max\{1,\sqrt{qp}\}$ in place of $\sqrt q$.
Each trial still has variance $p(1-p)$ after switching.
While fewer than $a/\gamma$ trials have switched, the other
count has mean within $a$ of $qp$ and variance at most $a^2$,
so it lies within $3a$ of $qp$ with probability at least
$3/4$. The test gains at least a constant times
$\min\{1,h/a\}$ when $h$ positions differ, using
$\gamma\ge1/2$. On all $n$ sites this gives the first
term up to saturation. On a reported group of at most
$\max\{1,\lceil 2d/2^b\rceil\}$ sites containing a change
with probability at least half it gives the second one.
The same lower bounds work down to depth one by the window
argument. Above $n/12$ the depth lower bound holds directly.
For sufficiency switch to the exact data-only shift whenever
the upper estimate calls for depth above $n/12$.

### Partial access at small noise

In either access model of [FC81](private-addresses.md#fc81--how-much-of-the-auxiliary-strip-must-the-writer-inspect),
with $0\le b,r\le n$, the corresponding depth is

$$
       \Theta\left(\min\{n,\sqrt{n/p}+b+\min(r,2^b/p)\}\right).
$$

The no-summary lower bound remains. A message containing
$4d$ data positions already allows the reviewer to identify
a change with probability at least half. Comparing one
identified site costs constant variation since $\gamma\ge1/2$.
Thus $d=\Omega(b)$ unless already linear. If $r\ge4d$
the writer can carry out the group test above, forcing
$d=\Omega(2^b/p)$ at sufficiently small tolerance. Otherwise
$d=\Omega(r)$.

If $r>2^b/p$ use the joint-summary construction. Otherwise
choose $d$ a large constant multiple of $\sqrt{n/p}+b+r$,
switching to the direct shift as before. In the hashed
construction of FC81 each conditional address has expected
variation $O(1/s)$ from uniform, for $s=\Theta(d)$.
The sequential coupling therefore has probability $O(n/d^2)$
of **any** discrepancy by a union bound. Use identical bit
noise when the addresses coincide. The comparison with
uniform addresses has variation $O(\sqrt{n/p}/d)$ by the
same no-summary projection bound with these block sizes.
Both terms are small enough without a positive noise floor.

### How much can weak correlations reveal?

In the other limit, $p$ tends to $1/2$. FC78 and FC79
give the two endpoints with all or no access to the returned
strip. With $r$ probes or communicated bits, many different
changes may have to be located to make a test effective.
Do the two access models still have the same optimal depth
uniformly in this regime?

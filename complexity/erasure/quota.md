# Planning the number of mistakes

**ER31 and the bit lemma of [ER30](order.md).** Fix $0<p<1/2$,
$c=\ln2+p\ln p+(1-p)\ln(1-p)$, $\lambda=\ln((1-p)/p)$,
and any fixed $d>0$. We allow a free random program. Use the
following parameters for sufficiently large $n$ and any $k\ge0$.

$$
r_0=\lfloor np\rfloor,\qquad w=\lfloor\delta\min(k,\sqrt n)\rfloor,
\qquad h=2w+1,\qquad
M=\left\lceil R e^{nc+kd}\sqrt n/h\right\rceil .
$$

The machine starts in one of $h$ groups, each equally likely.
Within group $r$, where $|r-r_0|\le w$, the slot is uniform
among $N_r$ choices. We will construct the sizes with
$\sum_r N_r\le M$ and

$$
\ln(hN_r)=\ln R+kd+\lambda(r-r_0)+O(1).
\tag{1}
$$

It suffices for this law to hold for each fixed past, with the
future program choices independent. Width $3M$ suffices to
predict each new bit just after reading it with error at most
$p$ at every fixed prefix. The constants in (1) are uniform
for sufficiently small $\delta>0$ and sufficiently large $R$.

At $k=0$ one can sample the starting slot directly. Together
with [the counting bound](last-bit.md) this gives minimum free
program width $\Theta_p(e^{nc}\sqrt n)$. For bounded $n$ store
the bits literally, with a constant factor depending on $p$.

## Count backwards from the last tick

With $\ell$ bits left let $b_\ell(r)$ count slots planning
exactly $r$ more mistakes before a final correction described
below. Start at the end with $b_0(0)=M$. Use zero outside
$0\le r\le\ell$. Set

$$
b_\ell(r)=\left\lfloor b_{\ell-1}(r)/2\right\rfloor+
           \left\lfloor b_{\ell-1}(r-1)/2\right\rfloor .
$$

The total at each cut is at most $M$. Take $N_r=b_n(r)$
for the requested starting groups.

In each destination group divide the slots equally into predictions
zero and one, leaving one unused if the size is odd. For input $x$,
map the old group $r$ bijectively to the slots predicting $x$ in
group $r$ and those predicting $1-x$ in group $r-1$. The recurrence
gives the exact size, and different old groups have disjoint images.
Complete to permutations on $M$ slots by padding. No reachable
path takes a spare slot on entry to a group.

Choose uniform random bijections independently for each time, letter
and source group. Thus given $r$ and the past, for either input the
chance of error indicator $e\in\{0,1\}$ is

$$
\frac{\lfloor b_{\ell-1}(r-e)/2\rfloor}{b_\ell(r)} .
$$

Each starting group spends exactly its planned number of mistakes.
The difficulty is their distribution in time. Rounding could put
too many mistakes at particular ticks.

## A comparison experiment

The corresponding real sizes are $A_\ell(r)=M2^{-\ell}\binom\ell r$.
Put $q_\ell(r)=2\lfloor b_\ell(r)/2\rfloor/b_\ell(r)$ when the
denominator is positive and zero otherwise.

For a chosen starting $r$, take a uniformly random binary **error**
word of length $n$ with exactly $r$ ones. Write $u_t$ for the sum
of its first $t$ indicators. At every $t=1,\ldots,n$, independently given the word,
pass a test with probability $q_{n-t}(r-u_t)$. Run every test even
if some have failed.

The probability all pass is $b_n(r)/A_n(r)$. Indeed the ideal first
step to remaining count $r-e$ has probability
$A_{n-1}(r-e)/(2A_n(r))$. Multiply by the pass probability and the
suffix survival ratio, then sum over $e$ to get the claim by
induction. The same calculation gives precisely the machine's
transition law conditional on all tests passing. Only the proof
uses conditioning. The register never retries.

Stirling's estimate, or its expansion about $p$ with
$(r-np)^2/n=O(1)$, gives

$$
A_n(r)\asymp R e^{kd+\lambda(r-r_0)}/h
           \ \ge\ c_0 R e^{kd/2}
$$

where $c_0>0$ can be chosen uniformly by taking
$\lambda\delta\le d/4$ and bounding $h\le 1+2\delta k$.

## Use the last failure to control the first

Conditional on $u_t=u$, put $y=r-u$. The chance that $t$ is
the **last** failed test is

$$
(1-q_{n-t}(y))\frac{b_{n-t}(y)}{A_{n-t}(y)}
\le \min(1,1/A_{n-t}(y)).
$$

Here the lost integer count is at most one. On the support of
$u_t$, cancellation gives

$$
\frac{\Pr(u_t=u)}{A_{n-t}(r-u)}
=\frac{\binom t u\binom{n-t}{r-u}}{\binom n r A_{n-t}(r-u)}
=\frac{2^{-t}\binom t u}{A_n(r)} .
$$

Summing gives a bound $1/A_n(r)$ for the last failure at $t$.
We need decay with $t$ too. Fix $p<p'<s<1/2$, so $r/n\le p'$
for large $n$. For $u\le st$ the last display sums to at most
$e^{-a t}/A_n(r)$ by a fair binomial tail bound. For $u>st$
use the raw probability $\Pr(u_t>st)\le e^{-a t}$, decreasing
$a>0$ if needed. Indeed for $z>0$, with falling factorials,

$$
\mathbb E(1+z)^{u_t}
=\sum_{j=0}^t\binom t j z^j\frac{(r)_j}{(n)_j}
\le (1+p'z)^t .
$$

Apply Markov's inequality for small fixed $z$.
Taking the geometric mean of the two bounds for the last
failure at $t$ gives, for some $\gamma>0$,

$$
\Pr(\text{last failure at }t)
\le C R^{-1/2}e^{-kd/4}e^{-\gamma t}.
$$

A first failure at $t$ requires a last failure at or after $t$.
The geometric sum therefore gives the same bound with a new
constant for the **first** failure. In particular survival is
at least $1/2$ for large $R$. This proves (1).

## From the total error to every deadline

Conditional on the first failure at $t$ and the prefix of the
error word through $t$, the suffix is still uniform with
$r-u_t$ ones. Compare the vector of conditional error probabilities
with the constant vector $r/n$. The first $t$ entries contribute
at most $t$ to their absolute difference summed over coordinates.
The rest contribute $|tr/n-u_t|\le t$ in total, including when
the suffix is empty.

Decompose the unconditional vector by survival and first failure.
The sum of absolute deviations of the surviving vector from $r/n$
is thus bounded by

$$
\frac{\sum_{t=1}^n 2t\Pr(\text{first failure at }t)}
     {\Pr(\text{survival})}\le C R^{-1/2}.
$$

Average over the equally likely starting groups. Their ideal
mean is $r_0/n\le p$. The actual error probabilities $e_t$ are
the same for every fixed input word, and satisfy

$$
\sum_t(e_t-p)_+\le C R^{-1/2}\le p
$$

for large enough $R$. Independently select one time $t$ with
probability $(e_t-p)_+/p$, or none with the remaining probability.
At the selected tick swap blank with the bit in a separate
three-state register and answer from it. Leave it untouched
thereafter. The error at each tick is now at most $p$.
The main permutations never change and the auxiliary operation
is reversible for each letter. $\square$

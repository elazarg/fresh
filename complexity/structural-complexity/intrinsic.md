# What belongs to the problem itself?

**Standing question.** How much of computational complexity is
intrinsic to solving a problem, and how much arises from arranging
the circumstances under which a useful distinction can actually
be exploited?

One way to separate the two is to keep **all** possible tasks on
the answer, even search problems, but charge for how much other
information can enter the task. Then change that allowance without
changing the devices. A second axis is whether solving one instance
can remove obligations on another. [DT29](shared-budget.md) varies
the second axis. Here we vary the first.

## DT30 · What hard inputs must look like

Take $k$ independent copies of [DT26](accessibility.md). On the sign
itself the replacement is cheaper. In a suitable context the source
saves $1/8$ per copy. Could some ingenious task on just the vector of
signs recover that entire saving?

**No.** More generally, let $z$ be the independent external input.
Call $z$ universal if some output at $z$ works for **every** answer
vector. This refers to existence. Finding such an output using the
available probes can still be costly.

For any client let $e=k/8-(R_{B^k}-R_{A^k})$ be the total deficit.
Under **every** hard distribution for the replacement,

$$
 \Pr(z\text{ is not universal})\ \le\ 16(32/25)^k e.
$$

Thus at exact attainment all the replacement's hard inputs admit
a solution ignoring every sign. With no external input this would
give a constant solution on the entire domain, contradicting a
positive gap. In particular a task on the signs alone loses at
least $(25/32)^k/16$ in total. For [DT21](unattained.md) the same
argument gives $1/2$ on any nonuniversal input with no external data.

### Proof

By finite minimax a hard distribution forces cost at least $R_{B^k}$
on every correct algorithm. Simulate an optimal source tree mixture
using independent balanced simulations from DT26. For each fixed
replacement input the virtual transcript has the law of independent
compatible source rows. This remains true under interleaving by
conditioning on the caller's coins and multiplying the probabilities
of the prescribed local traces at each leaf.

Let $N$ count coordinates on which at least two distinct device
questions were asked. The expected excess on coordinate $i$ is at
most $1/8$ minus $1/16$ times its probability of being counted.
Indeed fix all other simulators' random tapes, the input and the
caller's tree. This gives a stopping policy for the remaining
simulator, to which the strict continuation saving of DT26 applies.
Summing, the expected virtual cost is at most $R_{A^k}$ and

$$
 e\ge \mathbb E N/16 .
$$

The same calculation for DT21 uses its saving of at least $1/2$
conditional on continuing to a second distinct question. Cache
repeated probes throughout.

Now fix a nonuniversal $z$, all true signs and a correct source
tree. Follow the virtual experiment until the first request for a
second distinct question on any coordinate. If every first reply
so far was ordinary, the tree **cannot finish** before this event.
Each ordinary sign separately has an explanation at either true
sign, so the transcript would allow every vector and its leaf
would give a universal output.

At a fresh coordinate the balanced law gives a certificate with
probability at most $(7/8)/4=7/32$, even given the history.
There are at most $k$ first replies. Thus with probability at
least $(25/32)^k$ we get a second question before any certificate.
For DT21 this probability is one and the saving is $1/2$ per counted coordinate. Averaging proves the bound.
A universal input with no external data gives gap zero, which
also meets the DT26 deficit bound. $\square$

### How many external probes must be available?

Suppose the external menu has $m$ unit probes. Identify external
inputs giving identical complete replies, intersecting their
allowed output sets pointwise. This leaves all algorithms and
costs unchanged. Apply the theorem on this quotient.

At exact attainment B can read the whole external menu and
choose a universal output where one exists. Elsewhere it can
buy the signs and solve the task. Under its hard distribution
the latter branch costs nothing in expectation. Hence $m\ge R_{B^k}$.
Furthermore the same excess calculation charges $1/8$ for each
untouched coordinate against the deficit, so every coordinate
is touched almost surely on simulated hard runs. The virtual
source cost must equal $R_{A^k}$ in expectation at equality.
Consequently

$$
 m\ \ge\ R_{A^k}+k/8\ \ge\
 \max(k,24S-3)+k/8
$$

by [DT27](forced-law.md) applied to the first replacement.
[DT29](shared-budget.md) uses $12k+M+3k$ external probes of at
most four possible replies each. So the minimum **menu size**
for full advantage is $\Theta(k+F_n)$ too. This counts available
probes, independently of how many an execution reads.

## DT31 · The intrinsic comparison

Let $G_k$ be the maximum advantage on any relation on $k$ signs
with **no external input**, for the fixed pair in DT21.
The maximum exists because an output is specified by the subset
of sign vectors accepting it and duplicates can be merged.
Products make $G_k$ superadditive by the direct sum in
[DT23](rate.md). Thus $\lim G_k/k=\sup G_k/k$ by repeating
any fixed block and ignoring a remainder. We know $G_k=0$ through $k=4$ and
$0\le G_k\le\max(0,k/8-1/2)$. Does **any** finite block give $G_k>0$?

**Yes.** [Noisy addressing](noisy-address.md) constructs a finite
block and attains ratios arbitrarily close to $9/8$. This gives
a positive asymptotic saving by repetition. The minimum block
size and the limiting advantage per copy remain open.
[DT32](experiment-ratio.md) computes the sharp ratio on a
larger class of devices.

A finite search can restrict outputs to *subcubes*. Replace
each output by all maximal subcubes of its acceptance set.
For either device the compatible answer vectors at a leaf form
a subcube by independence of the hidden rows. Each correct leaf
can therefore choose a refined output without extra probes,
and forgetting the refinement recovers the original solution.
The resulting problem is a cover of the Boolean cube by subcubes,
with nested redundant outputs removable.

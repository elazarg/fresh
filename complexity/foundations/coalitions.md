# How many controls have to meet on one state?

[Foundations](README.md) · [Two walks](class-readers.md) · [Clocks sharing observations](../../time/blind-sampling/sharing.md) · [Exact checks](check_coalitions.py)

Suppose we test a replacement in every laboratory with up to four
different buttons. In each laboratory we can press the buttons as
often as we like, in any order, reading one lamp whenever we like.
Every transcript has exactly the right probability. Could a fifth
button expose the replacement?

**Yes, with only four hidden states.** Even the button that changed
can be used without limit during the smaller tests. If every button
satisfies detailed balance, three buttons already suffice to expose
any difference on four states. The direction in which a control can
carry a distinction matters.

## Experiment

Compare two menus with the same labels. Each runs on $n\ge2$ hidden
states. In each menu a preparation $\pi$ has full support and is
stationary for every button. Each press applies its Markov kernel
with fresh randomness. A nonconstant deterministic bit $b$ can be
read without disturbing the state. The two menus may have different
preparations and lamps. Assume the mean $m$ of the bit agrees,
or a reading alone distinguishes them.

A set of buttons **distinguishes** if some finite experiment using
only these buttons gives different transcript laws. Adaptation and
randomization are allowed. One fixed sequence suffices whenever
there is a difference. Condition on the experimenter's coins and
follow one branch with different probability, fixing its calls and
reading times. Count the **distinct labels available**. Compare
[FC4](replacement.md), which counts readings with a group of
controls available at no charge, and [FC20](class-readers.md),
which starts at a known position.

| Assumption | Largest possible size of an inclusion-minimal distinguishing set |
|---|---:|
| Common equilibrium within each menu | $2n-3$ |
| Each button also satisfies detailed balance | $n-1$ |
| Each button commutes with its own stationary time reverse | $n-1$ |
| Each button comes with access to its stationary time reverse, counted together | $n-1$ |

All four maxima are attained with strictly positive rational
doubly stochastic kernels, the same uniform preparation, the same
single marked state and a change to just one button. Subtract one
from the maxima to count the **other** controls required to test
that button.

## FC24 · The directed bound

Work on real functions with the $\pi$-weighted inner product. Kernels
act on column functions. Let $J$ project onto constants by averaging,
$P=I-J$, $D$ multiply by $b$, and $u=b-m\mathbf1$. Each kernel
preserves constants and the centered space $H=P\mathbb R^n$ by
stationarity. On $H$ retain its restriction $A_a$ and the free
operator $B=PDP|_H$.

**Reduction.** Two menus agree for a given set of labels exactly
when they agree on all numbers

$$
                          \langle u,Wu\rangle
$$

for words $W$ in the allowed $A_a$ and $B$, including the empty word.
Indeed a branch probability is the matrix element between constant
ones of a word in kernels and $D,I-D$. Insert $I=P+J$ between
factors. Each visit to the constant space separates a product.
A passage into or out of $H$ uses a reading and contributes $\pm u$
or its dual. Inside $H$ the factors are $A_a,B,I_H-B$. The remaining
scalars depend only on $m$. Conversely expand each $P$ in a centered
moment as $I-J$, including the projections in $u=P D\mathbf1$.
Each $J$ cuts a word into two ordinary experiments. Thus the moment
is a linear combination of products of branch probabilities, with
no additional buttons. None of these formal subtractions need be
performed by the device.

Pair the two representations on $H\oplus H'$ of dimension $2n-2$.
Start at $(u,u')$, apply letters in parallel, and test the functional
$(x,x')\mapsto\langle u,x\rangle-\langle u',x'\rangle$.
The span through length zero has dimension one. If the span stops
growing it is invariant under every letter. Thus a nonzero value
occurs by length $2n-3$ if it occurs at all. This is the standard
[weighted automata bound](https://arxiv.org/pdf/2009.01217#page=4)
after centering. It bounds the number of different buttons too.
Apply it inside any minimal distinguishing set.

**A bound from observations alone.** For each menu form the matrix
indexed by two words with entries $\langle u,VWu\rangle$. Its rank
$d$ is at most $n-1$. Each column is the list of future tests on
one word vector. Prepending a letter to $W$ is well defined on
column spans, since each new entry is an old entry indexed by a
longer $V$. Evaluation at the empty row recovers the moment.
The same proof therefore bounds the number of required labels by
$d+d'-1$ for the two ranks. These ranks describe the linear space
of predictions accessible to this apparatus.

## FC25 · What access to the reverse buys

Suppose the letters available with any button include their adjoints
in both menus, with the same naming rule. Detailed balance is the
case where each kernel is its own adjoint. The reading compression
$B$ is always self-adjoint. Statistical reversal here uses the
stationary law. It need not undo a particular press.

For a distinguishing set $S$, let $V_T$ be the span of $Wu$ in
the first menu for $T\subseteq S$, including the free letter.
Choose $T$ starting empty. While $V_T\ne V_S$, some button of $S$
takes $V_T$ out of itself, since otherwise it would already contain
every word vector. Add it. This takes at most $n-2$ additions.

If $T$ distinguishes, stop. Otherwise equality of moments gives
equality of the whole Gram matrix of the word vectors, since

$$
                \langle Wu,Zu\rangle=\langle u,W^*Zu\rangle .
$$

Matching words therefore defines an isometry onto the corresponding
span in the second menu. It intertwines all available letters.
If every $T\cup\{a\}$ for $a\in S$ also passed, the same reasoning
would give an extending isometry for each. Its domain cannot grow,
because $V_T=V_S$. Each extension must thus be the very same map
and its range cannot grow either. That one isometry intertwines
all of $S$, a contradiction. At most $n-1$ buttons suffice.

Here the rank $d$ above equals $\dim V_S$ when measured using all
words on $S$. Reversing words supplies rows giving every word
vector's inner products, so the rank is that of the Gram matrix. Starting with the smaller span therefore gives the
bound $\min(d,d')$. This conclusion also applies when every
reverse word is a linear combination as below.

This proof gives a practical certificate when the models are known.
Find the small spanning set on one side. Test it alone and with
each remaining button separately. Passing those tests certifies
all combinations. No commutation of different buttons is assumed.

### A reversal the experimenter cannot perform

The same $n-1$ bound holds if each button is **normal** in its own
equilibrium inner product, meaning $K_aK_a^*=K_a^*K_a$. This allows
stationary currents, and the tester need have no reverse button.
On the finite union of the two spectra for label $a$ interpolate
a polynomial $q_a(z)$ with values $\bar z$. The coefficients can
be taken real by conjugation symmetry. The spectral theorem gives
$K_a^*=q_a(K_a)$ on both sides, hence also on their centered spaces.
Every reverse word in the Gram argument can therefore be expanded
in forward words on the same labels, with the same coefficients
for both menus. No physical negative probabilities are required.

In particular a permutation preserving the preparation qualifies.
There its reverse is already a positive power. Permutation buttons alone
attain $n-1$. Mark one end of an $n$-site line, use each adjacent
swap as a button and compare the final swap with idle. Omitting
an earlier edge disconnects the marked site from the changed edge.
The dynamics in its component agree and everything outside stays
dark. Using all the earlier swaps to reach the last edge, trying
it and undoing the earlier swaps distinguishes with two readings.

## Attaining both bounds

Take the uniform law and mark the first state. Choose an orthogonal
integer basis of the centered space with $r=n-2$,

$$
 v_0=(n-1,-1,\ldots,-1),\qquad
 v_j=(0,\underbrace{1,\ldots,1}_{j},-j,0,\ldots,0)
 \quad(1\le j\le r).
$$

Here $u=v_0/n$ and $B$ preserves its line and kills all other
basis vectors. Draw a line of vertices $0,\ldots,r$, representing
these **directions of functions** on the states. For each oriented
edge $i\to j$ between neighbors provide a different button

$$
                    J+\epsilon v_jv_i^\top .
$$

In the detailed balance version combine the two orientations into
one button by adding both perturbations to the same $J$. The last
button changes from $J$ to $J+\epsilon v_rv_r^\top$. All matrices
have row and column sums one. For example $\epsilon=1/(4n^3)$
makes all entries positive.

On centered functions a button transports a basis direction along
its edge, with a positive multiplier, and kills directions without
a matching outgoing edge. The changed button adds a loop. Read
matrix products from right to left. A difference in a moment needs
a walk from zero to the loop and back. Each available reading in
the middle either leaves the direction at zero or kills the term.
Consequently **every** button is necessary. Going out, using the
loop and returning gives a positive difference with only the two
endpoint readings, since the constant part contributes $m^2$ to
both. This uses $2r+1$ calls in both versions, with $2r+1$ or
$r+1$ distinct labels respectively. For $n=2$ only the loop remains.

**Even simple positive spectra allow the larger bound.** In the
directed example with $n\ge3$, first add to every button the same
symmetric centered matrix

$$
                 R=\sum_{i=0}^r \lambda_i
                    \frac{v_iv_i^\top}{v_i^\top v_i},
$$

with small distinct positive rationals $\lambda_i$. Choose the
edge and loop perturbations still smaller so all entries stay
positive and the shifted last eigenvalue stays below one and
distinct. On the centered basis each button is diagonal or
triangular with just one additional entry. Hence each has simple
positive real spectrum and is diagonalizable. The new terms
only allow a walk to wait at its current vertex. The proof still
requires all $2n-3$ buttons. This can happen arbitrarily close to
the same strictly positive symmetric matrix $J+R$. The distinction
is about *exact* agreement. The signal can tend to zero.

## FC26 · Which sets can detect a change?

[BS4](../../time/blind-sampling/sharing.md) encodes arbitrary
upward-closed families by pooling observers' clocks on a single
continuous-time chain. Here the participants **act** on a common
state. Every upward-closed family on finitely many labels excluding
the empty set also occurs with detailed balance. For its collection
$\mathcal M$ of minimal distinguishing sets, it suffices to take

$$
                     n=2+\sum_{M\in\mathcal M}(|M|-1).
$$

Give each $M$ a private path of $|M|-1$ edges out of the common
root zero and a loop at its end. Assign its labels bijectively to
the edges and loop. Use the symmetric construction above, summing
the perturbations of every edge assigned to the same label in
one matrix. Omit all terminal loops in the first menu and include
them in the second. Take $\epsilon$ smaller by a factor of one plus
the total number of edges and loops, to maintain positivity.

In the chosen basis every contribution to a moment has nonnegative
weight. A difference requires a closed walk using some added loop.
Reaching it requires every edge on its own path, even if labels
recur on other paths. Conversely every complete path with its
loop contributes strictly. This also covers singletons and the
empty family. If one fixed button belongs to every minimal set,
use it on all loops. Only that button changes. For one minimal set
the size bound is optimal by FC25.

## FC27 · How much of a long test survives random erasure?

The [clock experiment BS9](../../time/blind-sampling/contrast.md)
also loses its signal when a reset separates the observations.
Here a reset can interrupt an adaptively chosen computation.

Suppose every set of fewer than $k$ labels passes. Each press
independently keeps its intended dynamics with probability $p$
and otherwise replaces the state by a fresh equilibrium draw.
The reset is hidden. Equivalently the actual kernels are
$pL_a+(1-p)J$, with $0<p\le1$. The assumption about smaller
sets may be made on the **actual** kernels.

For any adaptive experiment of at most $T$ calls, the total
variation distance of transcript laws is bounded by

$$
 \Pr(\text{a run of at least }k\text{ successes in }T
              \text{ independent Bernoulli}(p)\text{ trials}).
$$

For $T\ge k$ this is at most $[1+(T-k)(1-p)]p^k$, by counting
possible run starts. For $T=k$ the sharp bound is **exactly $p^k$**.

**Proof.** Agreement on smaller sets transfers to the kernels $L_a$
by substituting $L_a=(K_a-(1-p)J)/p$ in branch probabilities,
where $K_a$ is the actual kernel. As before each $J$ splits a
probability into a product. Now condition on a common reset
schedule, padding unused calls. On any fixed transcript branch the
probability factors across the resets. Without a run of length $k$,
each segment uses fewer than $k$ labels. Its probability agrees
in both menus, even when the next segment's buttons depend on
earlier readings. Summing over schedules gives the bound.

**Equality at $k$ calls.** Take $k-1$ independent uniform hidden
bits and a uniform readable bit, $2^k$ states in total. Button $i<k$
adds hidden bit $i$ to the readable bit modulo two. Button $k$ adds
the parity of the hidden bits in one menu and its complement in the
other. These are involutions. Every proper subset sees independent
fair switch values at each preparation, held fixed until the next
reset. Thus even unlimited reuse of a proper subset passes. Press
each button once. Without a reset the lamp certainly returns in
one menu and certainly changes in the other. With any reset the
two endpoint bits are independent and fair. The difference in
the return probabilities is $p^k$. For rational $0<p<1$ this again
uses positive rational symmetric matrices.

At fixed $0<p<1$ a constant distinguishing advantage therefore
requires exponentially many calls in $k$, regardless of memory
or adaptivity in the tester. This cost comes from loss of a shared
past. The bound does not say how long it takes to recognize that
a useful past survived.

## FC28 · Recognizing a history that survived

[FC30](hidden-resets.md) subsequently removed the extra factor $k$
in the upper bound here and the iterated logarithm in FC32 below.

For fixed $0<p<1$, let $T_k(p)$ be the fewest calls for transcript
distance at least $1/2$, minimizing over **both** the tester and
the pair of menus first distinguishable with $k$ labels. Allow
independent fresh runs and count total presses across them. First
we give a bound that holds even if each new preparation also
costs one unit. In particular

$$
               c_1(p)p^{-k}\le T_k(p)\le c_2(p)k p^{-k}
$$

for some positive constants depending only on $p$. Subscripts on
order bounds below denote this same dependence.

So $\lim_{k\to\infty}T_k(p)^{1/k}=1/p$. The lower bound
follows from FC27, since extra fresh starts only break runs.
Averaging the previous endpoint test directly would take order
$kp^{-2k}$ calls for a fixed confidence by ordinary sampling.
The upper bound here uses a different pair. It needs only $O_p(k)$
states, one lamp, symmetric kernels and one changed button.

**Construction.** Take $k\ge3$ and $n=ck$ with $c$ a sufficiently
large integer depending only on $p$. Arrange two copies of a
$k$-cycle, with vertices $(i,s)$ for $0\le i<k$ and $s\in\{0,1\}$.
Give each vertex a private auxiliary state, and fill the rest with
idle states. Use uniform equilibrium. Light the lamp on every
cycle vertex except $(0,1)$, and nowhere else.

Give each base edge a button. Its intended permutation swaps the
two ends on each copy, with one exception. On the closing edge
the second menu crosses the copies, pairing $(k-1,s)$ with
$(0,1-s)$. Each button also swaps every cycle vertex **outside**
its edge with its private auxiliary. Other states stay put.
Mix each involution with the uniform reset as in FC27.

Every proper set of edges gives a forest. Relabel the two copies
at vertices along each tree so that all the available edges
match, starting with no exchange at vertex zero. Exchange the
corresponding auxiliaries too. This preserves the lamp, preparation
and reset. Even arbitrary adaptive reuse of that set passes.

**The event.** Traverse the edges in order from zero around the
cycle, asking for light initially and after every call. Stop at the
first dark reading. With no reset, to pass the first two edges
one has to start at vertex zero. The other possible endpoint
of the first edge goes dark on the second press. Only $(0,0)$
can succeed, and it succeeds exactly in the uncrossed menu.
With at least one reset every uninterrupted piece uses a proper
set, so its law agrees. The difference in event probabilities is
exactly $p^k/n$.

**False alarms.** The key is that the event itself has probability
$O_p(p^k/n)$, even though no reset flag is supplied. In either
menu, let $f_i$ be the probability of light throughout the first
$i$ calls divided by $p^i$, with $f_0=\mu=(2k-1)/n$. Put $a=(1-p)/p$
and $b=4/n$. From a uniform start any prescribed nonempty segment
without a reset has success probability at most $b$, since only
the four endpoints of its first edge can keep the light on.

Separate schedules by the **last reset**. If none occurred the
normalized contribution is at most $b$. A reset at the end gives
the factor $a\mu$ and any earlier last reset gives at most $ab$.
Thus for $1\le i\le k$,

$$
               f_i\le b+a\mu f_{i-1}+ab\sum_{j=0}^{i-2} f_j .
$$

Choose $c\ge4$ so that $a(\mu+kb)\le 1/2$. Summing yields
$\sum_{i=0}^k f_i\le 2(\mu+kb)=O_p(1)$. Substituting this back
gives $f_i\le O_p(b)+f_{i-1}/2$, so $f_k=O_p(1/n)$.

**Cost.** The success indicator has variance at most its mean.
In $N=\lceil C_p n p^{-k}\rceil$ independent trials the expected
counts differ by at least $C_p$ with variance $O_p(C_p)$ in each
menu. Thresholding halfway gives error at most $1/8$ on each side
for a sufficiently large constant. The expected calls per trial
are bounded by $\sum_i p^i f_i=O_p(1)$ thanks to stopping early.
Truncate the whole procedure at a fixed multiple of $N$ calls so
that the chance of truncation is at most $1/8$ on either side by
Markov's inequality. This proves the claimed total variation bound
under a hard call budget. Counting the $N$ preparations as well
leaves the order unchanged.

## FC32 · When fresh preparations cost nothing

There is a catch in counting only calls. If the initial reading on
each fresh run is also free we can select a very rare preparation.
Then the upper bound improves to

$$
                      T_k(p)=O_p((1+\log^* k)p^{-k}),
$$

where $\log^* k$ counts base-two logarithms until at most one
remains. This uses $4k+1$ states, detailed balance, and
exponentially many preparations **per accepted start**. FC28 still
gives the stronger guarantee on total work when preparations cost
a unit. Here is the trade.

Keep the same intended permutations, with the $2k$ cycle vertices,
their $2k$ auxiliaries and one more idle state. Choose observation
times starting at $t_0=0,t_1=1,t_2=2$. Until we reach $k$, put

$$
 t_{j+1}=\min\{k,\max(2t_j,\lceil p^{-t_j/2}\rceil)\}.
$$

There are $O_p(1+\log^* k)$ times. Indeed once $t$ exceeds a fixed
threshold, two untruncated steps give at least $2^t$. Moreover

$$
                 \sum_{j:\ t_j<k}(t_{j+1}-t_j)p^{t_j}=O_p(1)
$$

because, after the first two steps, each summand is bounded by
$(2t_j+1)p^{t_j}+p^{t_j/2}$ and the times are distinct integers.

Light $(0,0)$ and both copies of every positive checkpoint vertex
$t_j<k$, with no other lights. Write $m$ for the number of lit
states. Give each cycle vertex and auxiliary the same mass
$w=p^k/(100 k m^2)$ and the idle state all remaining mass. This
equilibrium $\pi$ is positive and preserved by all the involutions.
Use $\pi$ for resets too. The relabelling on any proper set of
edges still preserves the lamp and the preparation.

**Trial.** Obtain a fresh lit start by rejection, then follow the
same edge sequence. Require light only at checkpoints, including
the final return. Stop on the first failure. Conditional on the
lit start, without a reset the first two steps still force the
start to be $(0,0)$, of conditional probability $1/m$. That state
passes all checks in exactly the uncrossed menu. With at least
one reset before a specified checkpoint, the marginal at that
time under the fixed word is $\pi$. Requiring all checks up to
then only reduces the joint probability. Hence the chance of
passing through time $t_j$ is at most $p^{t_j}+\mu$, where
$\mu=mw$. Early stopping costs at most the displayed sum plus
$k\mu$ in expectation per accepted start.

The final event has probability at least $p^k/m$ in one menu and
at most $\mu$ in the other. Take $\lceil 4m p^{-k}\rceil$ accepted
starts and test whether the event ever occurred. The two error
probabilities are at most $e^{-4}$ and $5/(100k)$ respectively.
As in FC28 truncate the press budget at a sufficiently large
multiple of its expectation. Rejection sampling takes $1/\mu$
preparations on average per accepted start. It too can be capped
at a large multiple of its total expectation with arbitrarily
small constant loss. This gives a finite experiment and the
stated press bound. For rational $p$ all probabilities are rational.

## What remains after the exponential rate?

**Update.** [FC30](hidden-resets.md) closes the gap. With visible
reset flags the parity experiment can wait for $k$ uninterrupted
calls, in expected $(1-p^k)/((1-p)p^k)$ presses by the run
recurrence. A different pair attains the same order with hidden
resets, even paying for preparations and readings. FC28 and FC32
use linearly many states. The new construction uses quadratically
many. Whether both costs can be minimized together is open.

There can be no uniform testing upper bound over *all*
distinguishable pairs. For example,
make the loop perturbation in the symmetric construction arbitrarily
small, keeping all the other matrices fixed. A fixed number of calls
then has arbitrarily small chance of separating two coupled runs.

[Replay](check_coalitions.py) searches the span of **ordinary
transcripts**, independently of the centered proof. It also checks
which sets distinguish in small examples and enumerates the reset
experiment. These are finite checks. No priority claim is made.

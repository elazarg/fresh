# What is a visible reset flag worth?

[The common history bound](coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure) · [Foundations](README.md) · [Exact checks](check_hidden_resets.py)

Suppose every test missing even one button gives identical results
on two machines. At each press the machine independently forgets
its state with probability $1-p$. A test can see a difference only
if all the buttons acted in one uninterrupted stretch. Does it
also have to *know* which stretch survived?

**FC30.** The optimal order of cost is the same with or without
a flag reporting resets. This holds even when we charge for every
fresh preparation and every reading of the single binary lamp.
The tester sees an ordinary pattern of lights. A sufficiently long
piece of the pattern specifies the checks that the rest must pass.
A reset in the middle leaves two independent pieces that are
unlikely to agree. We have to account for **all** ways this can
happen, including many short pieces.

## The precise comparison

Use the equilibrium experiment of [FC24–28](coalitions.md).
Fix $0<p<1$. A press with label $a$ has kernel $pL_a+(1-p)J$,
where each intended kernel $L_a$ preserves the preparation and
$J$ draws afresh from it. The reset replaces that call. A free
observation of the reset coin, when available, reveals nothing
about the new state. A fresh start discards the old state.
There is one nondisturbing binary lamp. Every set of fewer than
$k$ labels gives identical transcript laws even under adaptive
reuse. The full menu must distinguish.

Minimize the budget for transcript total variation at least $1/2$
over **both** pairs of machines and testers. The result with flags,
even counting just presses, and the result without flags, even
counting presses, preparations and readings, are both

$$
                            \Theta_p(p^{-k}).
$$

Constants can depend on $p$. This describes the least possible
overhead imposed by the requirement of $k$ different controls.
Arbitrarily close machines can still cost arbitrarily much more.
The tester knows the two candidate models. The theorem gives a
hard budget and does not assume that extra internal computation
can replace an intervention.

The lower bound is [FC27](coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure).
Agreement on smaller sets transfers to the intended kernels by
expanding $L_a=(K_a-(1-p)J)/p$ for the actual kernels $K_a$.
Condition on the entire list of independent reset coins for the
press budget. Whenever this list has no run of $k$ survivals,
every fixed transcript factors into experiments that each use
fewer than $k$ labels. This remains true if the tester knows the
coins as it goes. For $T$ presses the chance of such a run is
at most $Tp^k$.

The construction below uses exactly $k$ buttons, changes just
one, and has uniform preparation and symmetric kernels. The
actual matrices are strictly positive, rational for rational $p$.
[FC33](#fc33--how-much-hidden-memory-does-the-test-need) gives
$O_p(k^2)$ states, or only $O_p(\log k)$ bits. We describe $k\ge3$,
which suffices for the asymptotic statement.

## Carry one answer around a ring

Start with $k$ independent fair bits $X_0,\ldots,X_{k-1}$ on a ring.
Button $i$ for $1\le i\le k$ swaps positions $i-1$ and $i\bmod k$.
In the second machine the closing swap also complements **both**
transferred bits. We can optionally redraw all bits outside the
chosen pair independently and fairly at each intended press.
Use this version for the small implementation below. The swap,
including any complements, is an involution. The independent
redraw off the edge commutes with it and is symmetric.

Only $X_0$ will enter the lamp. On any proper set of edges we
can complement a fixed subset of the bits, leaving position zero
unchanged, so the two machines act identically in the resulting
coordinates. Indeed the remaining graph is a forest. Assign
complement flags along each tree so they differ across just the
twisted edge if present. Start with flag zero at site zero. The
redraws and equilibrium are unaffected. This proves equivalence
for arbitrary reuse, including the extra independent controls on
the lamp described next.

In one run press $1,\ldots,k$ in order. Without a reset the bit
originally at position zero travels with the successive edges.
It returns unchanged in one machine and complemented in the
other. Its initial location is known on **every** preparation.
The problem is how to tell whether the correlation survived. A
comparison of the two endpoint readings alone can be very noisy.

## A record of continuity in the same lamp

Write $N=k+1$, $d=\lceil\log_2 N\rceil$ and $M=2^d$. Give the
machine three more independent uniform variables.

* An enable switch has $D$ settings. Just one enables the lamp.
  Write $\alpha=1/D$, a small **constant** chosen below.
* A phase $s$ takes values modulo five.
* A word $z$ consists of $d$ bits indexed from zero.

These variables are part of the hidden state. Each reset redraws
everything. A disabled lamp is dark. When enabled its reading is

| Phase | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Reading | $X_0$ | 1 | 0 | 0 | $z_0$ |

Pair consecutive buttons $(1,2),(3,4),\ldots$ in the given test
order. For pair $(2j+1,2j+2)$ give **each** button the same
additional involution

$$
        s\longmapsto j-s\pmod 5,\qquad
        z_0\longleftrightarrow z_{\lfloor j/5\rfloor\bmod d}.
$$

If $k$ is odd the last unpaired button leaves these variables
alone. No intended press changes the enable switch. The actions
are part of the fixed button definitions, including in experiments
using some other order. They preserve symmetry and stationarity.

Read initially, after the first button of each pair and at the end.
Require the endpoints to **differ**. In the middle require the
successive blocks of five readings

$$
            (*,1,0,0,z_0),\quad (*,1,0,0,z_1),\quad\ldots
$$

cycling through the $d$ letters of **some** binary word, truncating
at the available length. A star is ignored. The tester records the
first occurrence of each unknown letter and then checks repetitions.
It can abandon the trial at the first contradiction.

Without any reset the phase and word return after every pair.
Different endpoints require enablement and starting phase zero.
In the twisted machine every such start passes. In the other
machine none passes. The contribution to the probability gap is
therefore $\alpha p^k/5$. With at least one reset, all pieces use
proper sets of buttons and have identical laws. The gap is exact.

## Bounding every accidental match

We show that the event itself has probability $O_p(p^k)$ in
either machine. Only the middle conditions will be used for this
upper bound. Think of the $N$ instants including both endpoints,
with untested instants marked by stars. Fix a candidate word
among the $M$ possibilities. The required ones occur at fixed
positions every ten presses, with bounded end effects.

A reset cuts the list just before the new reading instant.
Condition on these cuts and imagine playing the whole word of
buttons without stopping. Each piece starts from equilibrium
and follows the intended dynamics. Pieces are independent.

**One piece.** Call a piece marked if it contains a required one.
For any marked piece of length $\ell$ the probability of matching
its prescribed readings is at most

$$
            \alpha f(\ell),\qquad
            f(\ell)=C(2^{-\ell/10}+1/M)
$$

for an absolute constant $C$. It must start enabled. At odd
checkpoints in the piece the phase has the form $j-s'$ for a
single offset $s'$. If the piece starts halfway through a button
pair, use the inverse of the missing first involution to define
the virtual pre-pair phase and word. They are still uniform.
Every complete five-check block forces $s'=0$. For offsets
$1,2,3,4$ one of the required constant bits would be wrong,
since the differences of positions 2 and 3 from position 1
and their negatives exhaust the nonzero residues modulo five.
With offset zero each complete block fixes one successive letter
of the uniform virtual word. There are at least
$\lfloor\ell/10\rfloor-2$ complete blocks. The bound follows by
counting distinct letters, increasing $C$ for short pieces.

We need only two consequences, uniform for $N\le M<2N$,

$$
             \sum_{\ell=1}^N f(\ell)\le B,\qquad
             \max_{1\le\ell\le N}\ell f(\ell)\le B .
$$

**All cuts.** Divide the probability by $p^k$. Each cut now
contributes a factor $a=(1-p)/p$. Take $k$ large enough to have
a required one. Suppose there are $h\ge1$ marked pieces, in order.
The unmarked pieces between them and at either end have combined
length at most a constant $b$ **per gap**, say $b=20$, by the
spacing of required ones. For each gap there are at most $2^b$
choices of its length and its division into unmarked pieces
including the empty choice. Give such pieces matching probability
one. The number of cuts is at most $h+b(h+1)$. All gap choices
and reset factors can thus be bounded together by $A_p^h$,
where $A_p=2^{2b}\max(1,a)^{1+2b}$ works.

For fixed gaps, the lengths of the $h$ marked pieces must sum
to the remaining length. One of them is at least
$N/((1+2b)h)$, since all have length at least one. Choose its
index in at most $h$ ways. After choosing all other lengths,
this length is forced. Its $f$ value is at most
$B(1+2b)h/N$. Summing the other factors freely costs at most
$B^{h-1}$. Thus the normalized probability for one candidate
word is at most

$$
             \frac{1+2b}{N}\sum_{h\ge1}h^2(A_p B\alpha)^h .
$$

Fix an integer $D>2A_pB$. The sum is bounded. A union bound
over $M<2N$ words proves the estimate. Large constants here
serve to establish an order of growth. They would make poor
experimental design parameters.

**Stopping cost.** The expected number of presses per trial is
bounded independently of $k$. At each required one, conditional
on reaching its press, there is probability at least
$(1-p)(1-\alpha)$ of resetting to a disabled state. These
opportunities recur every ten presses. Counting the initial
preparation and all readings still gives bounded expected cost.

Run $\lceil C_p p^{-k}\rceil$ independent trials. The expected
counts differ by at least $C_p\alpha/5$ and the variance on
each side is $O_p(C_p)$, by the accidental match estimate.
Choosing $C_p$ sufficiently large and thresholding halfway gives
error at most $1/8$ on each side by Chebyshev. Truncate at a
fixed multiple of the total expected cost bound, losing at most
another $1/8$ on each side by Markov's inequality. This achieves
transcript distance at least $1/2$ within a hard budget. The
finitely many shorter lengths can use [the parity example](coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure)
with enough repetitions.

## FC33 · How much hidden memory does the test need?

The description so far uses a full independent bit at every
vertex. We now compress it while preserving **all** transcript
laws, including tests with a different order, many extra readings
or repeated buttons. Use the version redrawing everything off
each edge.

At a given instant, the preceding edge supplied two bits. The
next edge will take two bits. The lamp can ask about position zero.
Thus it suffices to realize the correct joint distribution for
the union of **two edges and site zero**. Here is an explicit
small sample space.

Choose binary strings $u_1,\ldots,u_{k-1}$, all distinct, such
that the successive sums $u_i+u_{i+1}$ are also all distinct.
A space with between $2k$ and $4k$ elements suffices. Choose
greedily, avoiding previously used strings and each previous sum
translated by the last string. Fewer than $2k$ choices are banned.
On a uniform binary seed vector use the linear forms with rows

$$
                v_0=(1,0,0),\qquad
                v_i=(0,1,u_i)\quad(i>0),
$$

where the last field has the string length. This uses fewer than
$16k$ seed values. The distinct rows on the specified union are
independent. The row at zero has its own pivot. Among up to four
other rows, a dependence must have even size and cannot use two
distinct rows. Four such rows must be two disjoint consecutive
pairs away from zero. A dependence would equate their sums.

To press a button, read the two linear forms on its edge, perform
the prescribed swap and possible complements, and resample a
uniform seed conditional on these two updated form values. This
kernel is symmetric because the pair transformation is an
involution and all four fibers have the same size. At every step
the new seed is conditionally uniform given the supplied pair,
regardless of earlier history. The independence just proved gives
the identical conditional law for the next edge and lamp as in the
full model. This proves equivalence by induction, also conditioning
on any resets and the auxiliary clock variables.

The independent clock and enable variables multiply the number
of states by $5MD=O_p(k)$. Thus $O_p(k^2)$ states suffice. FC25
requires at least $k+1$ for symmetric kernels. The orders in bits
agree. [FC77](folding.md#fc77--how-much-order-choice-can-replace-hidden-states)
proves the quadratic count necessary for a prescribed order per attempt.

## Do we need two separate memories?

The construction spends one factor of $k$ on routing the bit and
one on verifying continuity. [FC37](folding.md) does both
with $O_p(k)$ states by choosing the order from earlier
lamp readings. [FC80](order-memory.md) gives the whole
tradeoff between orders, states and time. The
[finite replay](check_hidden_resets.py) compares small ordinary
transcript laws, the compressed forms and the schedule sum.
The general bounds come from the proofs above.

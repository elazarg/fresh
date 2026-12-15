# Paying for a second visit only when a bit matters

[ER166–170](two-orders.md) · [ER189–191](explicit-orders.md) · [Checks](check_visit_counts.py)

**ER169 has a positive answer for every pair of orders.** With
sublinear working memory, choosing addresses from previous replies
can save half the second pass. This includes the typical orders
where ER191 forces essentially two passes for every fixed schedule.

| Task on $n=2m+3$ bits | Layers | Working bits |
|---|---:|---:|
| Both answers, exact, arbitrary overwrites | $3m+3$ | $O(\sqrt n)$ |
| XOR, reversible, worst-input success at least $3/4$ | $3m+3$ | $O(\log n)$ |
| Both answers, reversible, worst-input error $o(1)$ | $3m+3+o(n)$ | $O(\log n)$ |
| XOR, typical orders, fixed schedule, constant advantage on uniform inputs | at least $(2-o(1))n$ | $o(n)$ assumed |

The working space bounds include any terminal garbage. The exact
algorithm uses overwrites. [ER190](explicit-orders.md#er190--saving-half-the-second-pass)
gives the same exact layer bound with just one garbage bit and
linear temporary memory in a reversible program. Whether one can
combine exactness, sublinear working space and this layer bound
reversibly for every pair is a further question.

## ER192 · The parity that cancels half the visits

Each layer may query one input bit at an address determined by
the old state, or perform an unconditional move. Any function of
the state and reply is allowed. There is no charge for local
computation. A reversible layer acts by a permutation of states
for each whole input.

Use two lists $A,B$ of $m$ bits each, and three leading bits
$z_1,z_2,z_3$. The first task visits the leading bits then
alternates $A,B$ starting with $A$. The second visits the same
leading bits then alternates $B,A$ starting with $B$ in arbitrary
permutations of both lists. Mark the leading bits and the first
member of every pair in each order. Return the sum modulo two of
the products of each marked bit with every later bit, plus $z_1$
in the first task or $z_2$ in the second.

Write the core pairs of either order as $(u_i,v_i)$ with $u_i$
marked. For the moment set aside the leading bits. The answer
on this core is
$$
  \sum_{i=1}^m p_{i-1}u_i+\sum_{i=1}^m p_i v_i,\qquad
  p_i=\bigoplus_{j\le i}u_j,\quad p_0=0.
$$
Thus every core bit plays two roles. As a marked bit it must
be available to update a parity in one order. In the other,
its coefficient is a bit of a parity sequence.

**Exact algorithm.** For any $1\le b\le m$, $3m+3$ layers and
$O(b+\lceil m/b\rceil)$ working bits suffice for both answers.
Taking $b=\lceil\sqrt m\rceil$ gives the first line of the table.

Partition each order separately into chunks of at most $b$ pairs.
Process the first order, then the second. In each chunk $I$ of
length $d$ do the following.

1. Read all its marked bits in order, adding $p_{i-1}u_i$ to the
   answer before updating the running parity. Buffer the $d$
   coefficients $p_i$. The parity continues across chunks.
2. Choose $c_I\in\{0,1\}$ so that at most $\lfloor d/2\rfloor$
   coefficients differ from it. Read the unmarked bit $v_i$ only
   at these positions, adding it to the answer. Pad this part to
   $\lfloor d/2\rfloor$ layers. Discard the buffer.

This leaves the correction
$$
 c_I\bigoplus_{i\in I}v_i .
$$
In the first pass store the flags $c_I$. For every marked bit of
the second pass add it to the first answer if the flag of its
first-pass chunk as an unmarked bit is set. In the opposite
direction, accumulate all second-pass chunk parities of unmarked
bits during the first pass's marked reads. When a second-pass flag
is chosen its correction is already available. Each bit belongs
to a known chunk of the other order, regardless of how the orders
are related. The corrections take no extra probes.

Read the leading bits once at the start and include their internal
products and the corresponding linear terms. At each mandatory
marked read, add the product of its core bit with the parity of the
three leading bits to **both** answers. Every core bit gets exactly
one such read. All calculations at a chunk boundary can be folded
into its last transition, including when $d=1$. There are $2m$
mandatory core reads and at most $m$ additional slots. This proves
the bound. The same algorithm can accumulate the XOR alone.

## ER193 · Reversible schedules with a small chance of running late

There is a different way to choose which bits to skip. Read a
marked bit, update its parity, and visit the following unmarked
bit only if the updated parity is one. This gives the exact
core formula above, but the time depends on the input. With
$w$ ones across the two parity sequences it takes $2m+3+w$
layers.

**Reversibility.** Keep a position in the two orders, separate
parities for the two passes, answer registers and the three leading
bits. At a marked position, add to the answer as above, update
the current parity and go either to the optional position or
straight to the next mandatory position. At an optional position,
which is used only with parity one, add that bit and advance.
All layers inspect one bit, including on a transition that skips
an optional position. At a join the retained parity distinguishes
arrival from a marked position with parity zero from arrival via
the optional position with parity one. This applies at the end
of each pass too, since the old pass's parity is retained.

For any fixed input, each possible next state therefore determines
its predecessor position. Answer changes are XORs and parity
changes are invertible given that input. Keep the leading bits
by XOR into fresh zero cells. When finished, advance along a
chain of distinct idle positions long enough to reach the deadline.
At the deadline unfinished states can report a guess, retaining
their state. These rules give partial injections on legal states.
To see that they extend to layers of the model, for each old
state the successor is a function of its one addressed bit.
An unused optional position with parity zero can be avoided by
using only parity-one states there. The marked transition has
exactly one predecessor for each target at a join with parity zero
and each optional target with parity one, for every input. The
optional transition fills the parity-one part of the join.
All other ordinary transitions are fixed bijections between
consecutive position registers. The missing initial and final
ends of the chain can be connected by a fixed bijection, closing
a cycle long enough that no run uses the added transition.
One can take full registers at every mandatory, leading and idle
position, preserving the unused parities and leading cells until
needed. Thus there is no need for an input-dependent completion
using extra queries. The number of positions is $O(n)$ and all
other registers have constant size.

**Two random bits for the XOR.** Run this schedule on a virtual
input $x+r$. The first coin chooses $r=0$ or the mask toggling
only the first marked core bit of each order. These are distinct
bits, one in each list. Each parity sequence is complemented by
the nonzero choice. Thus for every actual input the two values of
$w$ sum to $2m$. At least one execution finishes in $3m+3$ layers.

For every quadratic Boolean answer $f$, $f(x+r)+f(x)$ is affine
in $x$ for fixed $r$, by expansion. Include its constant with
the initialization and add the linear terms during the one
mandatory read of each bit, using actual bits for the correction.
Every finished run reports the correct answer. On timeout report
the second independent fair coin for the XOR. This gives at least
$3/4$ success for **every** input.

**Both answers with small error.** For any $\ell>0$, a deadline
of $3m+3+\lceil\ell\rceil$ gives worst-input error at most
$m/(2\ell^2)$ with $\lceil\log_2(2m+1)\rceil$ random bits.
Choose distinct nonzero binary vectors of this length for the
$2m$ parity positions. Take their dot products with one uniform
seed to get pairwise independent fair bits $R_i$ across the two
sequences. Realize these parity masks by toggling the corresponding
marked bits by $R_i+R_{i-1}$, starting afresh with $R_0=0$ in each
order. The perturbed parities at fixed input are pairwise independent,
so $w$ has mean $m$ and variance $m/2$. Chebyshev's inequality and
the same affine correction give the claim. For example take
$\ell=m^{2/3}$. Coins choose a whole program as in ER166. Even
counting their storage costs only $O(\log n)$ bits.

## ER194 · How much variation in visit counts is essential?

ER191 charges variation in the sets of addresses visited in time
blocks. We can forget all the block identities and much more.
The obstruction below uses the embedded rectangle idea of
[Beame, Saks, Sun and Vee, Sections 4.1 and 4.5](https://homes.cs.washington.edu/~beame/papers/randomts.pdf#page=11).
Here an address's own value and a short common message are free
to predict its visits.

Fix $0<\varepsilon<1$. With probability $1-o(1)$ over the
independent permutations of $A,B$ in the second order, there
are constants $K,\gamma,\xi>0$ depending only on $\varepsilon$
with the following property. Consider any deterministic adaptive
program with at most $(2-\varepsilon)n$ layers and at most
$\gamma n$ working bits. Split its layers into $K$ consecutive
blocks as equally as possible. For each core bit $i$ record a
symbol $d_i$ by **either** of these conventions, used throughout.

* Its total number of reads, with no timing data at all.
* The number of distinct blocks reading it, reduced to one of
  four cases. The cases are zero, one, positive even, and odd
  at least three. This forgets every within-block multiplicity.

A prediction rule is a list of functions $f_i$ giving a prediction
$f_i(x_i)$ for each symbol using only that bit's value. Let
$\mathcal L$ be any collection of at most $2^{\gamma n}$ rules.
Write $\delta$ for the probability on uniform inputs that **none**
of them predicts every symbol correctly. Then
$$
 \left|\mathbb E_x(-1)^{h(x)+\mathrm{answer}(x)}\right|
 \le \delta+2^{-\xi n}. \tag{2}
$$
One may take a different list for each setting of public coins
and average the bound. In particular, any constant advantage in
sublinear working space on these orders requires linear Shannon
entropy of the symbol word conditional on public coins. List the
words of conditional probability at least $2^{-\gamma n}$ as
constant rules. Unlisted words each have at least $\gamma n$
bits of surprise. The same conclusion holds for any message
from which each bit can predict its symbol exactly using its own
value, by listing the high-probability messages.

### Proof

Use the property of the two orders in
[ER191](explicit-orders.md#a-property-of-the-two-orders), with
$a=\varepsilon/4$ and constants $K,\rho$. Every cross submatrix
between at least $am/K$ bits of one color and all but at most
$5m/K$ bits of the other has rank at least $\rho m$. We may
decrease $\rho$ if necessary.

Fix a small $\eta>0$, with $\eta\le\min(\varepsilon/8,1/(4K))$.
Inputs omitting more than $\eta n$ core bits contribute only
$2^{-\Omega_\eta(n)}$ to the absolute correlation. Partition
them by their full transcripts. Each leaves a linear-size free
clique, whose quadratic has exponentially small bias even after
fixing the other bits, as in ER191. We sum over whole transcripts
here, without imposing any prediction test.

Otherwise at least $n-3-\eta n$ core bits were visited. At least
$2(n-3-\eta n)-(2-\varepsilon)n$ of them were visited exactly
once. Choose the **first** block with at least $am/K$ core bits
of one color visited exclusively there, allowing repetitions
within it. Such a block exists by averaging. Call it the inside,
and call the prefix and suffix together the outside.

Partition these inputs by the following data.

1. The chosen block, its two boundary states and the reported bit.
2. The leading bits, the omitted core set $Z$ and its values.
3. The sets $P,Q,S$ of core addresses read only inside, only
   outside, or on both sides, and the values on $S$.

Each part is an embedded rectangle on $P,Q$ with the remaining
bits fixed. The inside simulation checks its boundary states and
that its visited core set is exactly $P\cup S$. The outside
simulation checks its boundary states, final answer and set
$Q\cup S$. These checks factor because the shared bits are
fixed. The outside simulation can also check that no earlier
block qualified, since it knows all other blocks' sets and
exactly which addresses occur inside. Thus the rectangle
partition does not require the prediction rules to succeed.

The cut matrix between $P,Q$ has rank at least $\rho m$.
Use the qualifying color in $P$ and the opposite color in $Q$.
The omissions and the entire chosen block together account for
at most $\eta n+\lceil(2-\varepsilon)n/K\rceil\le5m/K$
missing opposite-color addresses for large $m$.

Write $\tau=\rho/8$. If both legs of the rectangle have densities
at least $2^{-\tau n}$ on their respective cubes, its absolute
mean sign is at most $2^{-\rho m/2+\tau n}$ by the bilinear
spectral estimate in ER191. Summing by rectangle mass gives
the same bound over all such rectangles.

### Why a short prediction list cannot hide small legs

Fix just items 1 and 2 of the partition. Expose the full outside
transcript, running the prefix from the initial state and the
suffix from the specified exit state of the block. This fixes
the addresses seen outside and their values. On compatible
transcripts the other core addresses except $Z$ are exactly $P$,
and conditional on the exposed transcript and the values in
item 2, the bits of $P$ are still uniform. Here we only fix the
parameters for the simulations. We have yet to test whether
the inside run is consistent with them.

For every successful prediction rule the outside transcript
determines which of its addresses also occur inside. With total
counts, subtract the observed count. With block symbols, the
outside knows the total parity and the parity of the number of
outside blocks visiting the address. Their difference tells
whether it also occurs inside the one remaining block. Thus
there are at most $|\mathcal L|$ choices of $Q,S$ and their
required shared values among inputs covered by the rules.
The probability of reaching any covered input with a $P$-leg
of density below $2^{-\tau n}$ is at most
$|\mathcal L|2^{-\tau n}$ for the fixed parameters.

For the $Q$-leg expose the inside transcript instead. Among
addresses seen there the block symbol needs only to distinguish
one visiting block from more than one. This determines $P,S$
and the shared values for each rule. The same bound follows.
There is no need to assign inputs to rules disjointly.

The number of choices in items 1 and 2 is at most
$$
 16K\,2^{2\gamma n}\sum_{j\le\eta n}\binom nj 2^j .
$$
Choose $\eta$ still smaller so that $H_2(\eta)+\eta<\tau/4$
and take $3\gamma<\tau/4$. A union bound gives exponentially
small mass of covered inputs in rectangles with either small
leg. The remaining small-leg mass is at most $\delta$.
Together with the earlier estimates this proves (2).

### A computation that escapes this obstruction

Take ER193 with no shift and a deadline of
$3m+3+\lceil m^{2/3}\rceil$. Under uniform inputs it finishes
with probability $1-o(1)$ since all $2m$ prefix parities are
independent fair bits. Fix the values of the $B$ bits. The
optional visits to these bits in the first pass still have a
uniform $m$-bit pattern, since prefix parities are an invertible
transformation of $A$. On finished runs every $B$ bit gets
exactly one further visit in the second pass.

Hence any one local rule matches even just their total counts
on finished runs with conditional probability at most $2^{-m}$.
For the block symbols a second visit can be hidden only when
both visits fall in the one block straddling the pass boundary,
affecting at most $\lceil(3m+3+\lceil m^{2/3}\rceil)/K\rceil$
bits. Take $K$ sufficiently large as permitted by ER191. A
Hamming ball bound still gives probability $2^{-\Omega(m)}$,
even without conditioning on the finish time. This verifies
directly that a small memory can generate the required variation.
The addresses need no external log. They depend on the running
parity of bits in the opposite list.

## ER195 · Which tasks admit the same saving?

The upper bounds use a general property of two computations.
Take two disjoint lists of $m$ bits. One procedure reads the
first list once in a fixed order, emitting a bit after each
read and a final bit. The other does the same on the second
list. Each uses at most $s$ working bits. With $u,v$ denoting
the lists in their own procedures' orders, the desired answers are
$$
 g(u)+\sum_{i=1}^m c_i(u)v_{\pi(i)},\qquad
 k(v)+\sum_{j=1}^m d_j(v)u_{\sigma(j)}
$$
for arbitrary permutations $\pi,\sigma$. Here $c_i,d_j$ are
the successive emissions, and $g,k$ the final bits. The procedures
and the permutations need not agree in any other way.

* ER192 gives exact joint computation in $3m$ layers with
  $O(s+\sqrt m)$ working bits. Buffer each chunk's emissions and
  apply the same complement and correction procedure.
* Suppose each procedure updates its state by a permutation for
  each input bit, with each emission readable from the state
  **after** the corresponding update and the public index. The
  bounds of ER193 then hold with $O(s+\log m)$ working bits,
  dropping the three leading layers.

For the second claim one can mask the emissions directly. Choose
public bits $a_i,b_j$ and make an optional visit if $c_i+a_i=1$
or $d_j+b_j=1$, respectively. Correct the resulting change by
adding
$$
 \sum_i a_i v_{\pi(i)}\quad\text{and}\quad
 \sum_j b_j u_{\sigma(j)}
$$
to the respective answers during mandatory visits in the other
pass. Use one shared random bit for all mask positions to obtain
the two complementary schedules, or pairwise independent bits
for the small-error version. The corrections and final bits
can be added to answer registers without altering the procedure
states. At each join those states and the public index determine
whether the optional position was taken, even with masking.
Use only the corresponding subset of states at the optional
position. As in ER193 this yields a permutation on all positions
and registers. The two procedures are kept in separate registers
through the end.

For example a procedure can add each bit to a counter modulo
three and emit whether the new residue is zero. These coefficients
need not be affine functions of the input. The requirement on
when an emission is readable matters to the reversible construction.
An output recoverable only from the old state and the current
input might require an extra query to distinguish the two incoming
routes at a join.

## Where is the next threshold?

With arbitrary overwrites, can a typical pair save **more** than
half of the second pass? With at most $3m-\Omega(m)$ probes any run
visiting almost all bits must have linearly many singly visited
bits in **each** list. A possible lower bound would have to use
the interactions between those two sets even when both are
selected from the input.

[ER198–200](sparse-cuts.md) narrow this gap to four thirds
versus three halves of a pass. They count many small subsets
of the addresses read in one group of intervals, weighting
each choice using only the other intervals.

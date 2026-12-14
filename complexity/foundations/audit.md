# What a preparation can hide

[Theory and scope](README.md) · [Notebook experiment](../erasure/one-record.md) · [Finite checks](check_audit.py)

## What the notebook argument establishes

I checked ER171–174 for the stipulated finite ring. The proof of ER172
needs the inverse circuit to be local, and the signs to be summed on
the good *data* inputs before conditioning on any notebook value.
Both hold. In ER173, a window filling the ring must still be cut
open into a line for the label argument. The cut is too far from
the tested outputs to matter. In ER174, rotating just the even
subsequence works because the arc length is even. I found no error
in these proofs.

The two notebooks use the same hardware and initial machine law.
They distinguish **requirements** on the operation. The expensive
one is also expensive to check. A single local detector at a fixed
site reading a newly supplied strip needs depth at least
$\lfloor n/2\rfloor$ to compute *either* note exactly by nearest-neighbor
gates. Every bit of the strip is essential to the Boolean function.
This detector bound assumes no preprocessing of the new strip.
It does not apply to the intervening operation timed in ER172.

Here is a different test. Require **exactly the same operation**,
including restoration of every auxiliary bit, in all experiments.
Vary only which preparations of the auxiliary strip are possible.
Is the existence of a locally compressible part necessary for fast
transport? Does it also tell us how soon that part can be used?

## When exact return permits a fast shift

Keep the gates, fixed readers and two bits per site of ER171. Draw
$A$ from any known law $\mu$ on $n$ bits. Draw $D$ uniformly and
independently. Define $p_d$ as the best probability, within depth
$d$, of the simultaneous events

$$
                 D'_i=D_{i-1}\ \text{for every }i,\qquad A'=A.
$$

A fixed circuit suffices to optimize this probability since
mixtures have the average performance of their constituents.
Circuits and the law can depend on $n$. No sample from $\mu$ other
than the actual $A$ is available during the run.

For $1\le b\le n$ let $\gamma_b$ be the greatest $\mu(S)$ over sets
$S$ of auxiliary strings for which **each** cyclic interval of $b$
sites sees at most $2^{b-1}$ distinct words among strings in $S$.
The same $S$ has to work in every interval.

**Theorem.** For an absolute function $f(b)=2^{O(b)}$,

$$
 \gamma_b\le p_{f(b)},\qquad p_d\le\gamma_{18d}\quad (1\le 18d\le n).
$$

The first circuit works for **every** $D$ on the selected $S$.
In the other direction we even obtain separate lists on disjoint
windows of length $6d$, each accepting at most half the words.
The set passing *all* those lists has mass at least $p_d$.

Thus for a growing family, a fixed success target is attainable in
bounded depth iff some fixed $b$ attains that target in $\gamma_b$
for all sufficiently large rings. Finitely many smaller rings can
always use the data-only shift. This converts success averaged over
data into success for every data string on a common set of preparations,
at the cost of redesigning the circuit.

### Necessity

Take any length-$w$ window, $w=6d$, and require both output conditions
only on its middle $4d$ sites. This event depends just on the window.
If the window inputs were all independent fair bits, its probability
would be at most $1/2$.

To see this, number the window from $-3d+1$ through $3d$. Freeze all
inputs except the middle $2d$ sites $-d+1,\ldots,d$. Cut away gates
outside the window and those crossing its ends. The middle $4d$
outputs are unchanged by this cut. Label the $2^{4d}$ choices by
the truncated outputs on sites $1,\ldots,3d$ together with the
$d-1$ data inputs just left of site zero. There are at most
$2^{3d-1}$ labels, as in [ER172](../erasure/one-record.md#er172--a-lower-bound-from-incompatible-motions).
Indeed the inverse on the right outputs determines the frozen inputs
on sites $d+1,\ldots,3d$. Each such pattern arises for exactly $2^{2d}$
right outputs by bijectivity. On local success the label fixes all
varying data, since $D_0,\ldots,D_d$ appear at sites $1,\ldots,d+1$.
It also fixes the auxiliary inputs at $1,\ldots,d$ by exact return.
Only $d$ bits remain, giving at most $2^{3d-1}2^d$ successes. This
works even when the window fills the ring.

Tile the ring by disjoint length-$w$ windows, leaving a gap shorter
than $w$. Write $q_j(a)$ for the probability of the local event
in window $j$ over its uniform data when its auxiliary input is $a$.
The preceding count says

$$
                   0\le q_j(a)\le1,\qquad \sum_a q_j(a)\le 2^{w-1}.
$$

Given the full auxiliary strip, these local events are independent
because the data in their windows are independent. The probability
of global success is bounded by

$$
              \mathbb E_{A\sim\mu}\prod_j q_j(A|_{W_j}).
$$

With all other factors fixed, this expression is a nonnegative
linear combination of the entries of $q_j$. Put a one at the
$2^{w-1}$ entries with largest coefficients and zero elsewhere.
This can only increase the expression. Repeat for every window.
The product now tests membership in one set $S$ of at least the
claimed mass. Every $3w$-site interval contains a complete window,
so its projection of $S$ realizes at most half the words. No
independence between parts of $A$ was used.

### Sufficiency

Take a maximizing set $S$. Partition into consecutive blocks of length
$b$, appending any remainder to the last. In each block of length
$k<2b$, the projected set occupies at most half the words by looking
at its first $b$ sites. Apply a permutation of the $k$ auxiliary
bits' **configurations** sending those words into the half with
first bit zero. Do this for all blocks in parallel.

The first auxiliary slots are now all zero on $S$. Across each
boundary swap the preceding last data bit with the following first
slot. In each block rotate the list consisting of that slot followed
by its data one step right by successive swaps from the end. The
data have shifted. The slots have also rotated among blocks, so all
are still zero. Undo the block encodings. For a single block, use
the direct data-only shift. The routing takes $O(b)$ layers as in
[ER173](../erasure/one-record.md#er173--when-a-linear-record-leaves-room-to-move).

**Why these encodings are legal.** Borrow one data bit in a block
in its unknown state. A transposition of words differing at one
position is a bit flip controlled on all other positions matching
a pattern. Negate the controls that require zero before and after.
Up to two positive controls fit a three-bit gate. For more controls
split them into groups $U,V$ with $|U|=2$ and $|V|\ge1$. With helper
$t$ and target $y$, execute the following pair of operations twice.

$$
             t\gets t\oplus\prod U,\qquad
             y\gets y\oplus t\prod V .
$$

The old $t$ cancels and returns unchanged. Each smaller controlled
flip can borrow an excluded wire and restore it recursively. This
is the construction of [Barenco et al., Lemma 7.3](https://arxiv.org/pdf/quant-ph/9503016#page=19).
Each elementary three-bit gate can be routed within the block by
swaps, applied on two sites and unrouted. For $k=1$ only a single
bit flip may be needed. The full permutation repeats for both
values of the borrowed bit, avoiding an odd-permutation obstruction.

A transposition between distant words can be carried out along
a path of at most $k$ single-bit changes, swapping forward and then
back except for the last edge. Every permutation uses at most
$2^k-1$ transpositions. Even the direct recursion above gives a
$2^{O(b)}$ depth bound. All data bits are intact at the end of
encoding, and again at the end of decoding.

### The exact case has a simpler test

Bounded depth for all inputs in a family of allowed preparations
is equivalent to the following condition for all sufficiently
large rings. There exists a fixed $r$ such that every $r$-interval
has at least **one missing word**. Necessity follows by taking
$\mu$ positive on the entire allowed set. Conversely concatenate
$k$ such intervals with $(1-2^{-r})^k\le1/2$. The number of possible
words on each $kr$-interval is at most $(2^r-1)^k$, so the preceding
construction applies.

For example, a single global parity promise allows every proper
interval to see every word. Making a separate parity promise on
each neighboring pair instead exposes a zero in each pair by
one XOR. Both experiments permit exact return. The first requires
linear time even at success $2/3$ under the uniform law on its
parity class, by the local fair-window bound.

## Equal interval entropies can hide exponentially different costs

**Theorem.** There are two sequences of preparations with blocks
of length $b=\Theta(\log n)$ and the following properties.

* All sets of up to $(b-1)/2$ auxiliary sites are independent fair
  bits in both preparations.
* Every interval of length at most $n/2$ has the same entropy and
  number of possible words in both. This also holds for the whole
  strip. Both have $\gamma_{2b}=1$.
* At success $2/3$ or for exact return on all allowed preparations,
  the optimal depths are $\Theta(b)$ and $\Theta(n)$ respectively.

**Construction.** For integers $s\ge2$ set $b=2s+1$,
$d=b\,2^{\lfloor s/4\rfloor}$, $n=6d$, and $M=n/b$.
In each of $M$ independent blocks choose independent fair $s$-bit
strings $x,y$. Set the remaining bit to

$$
                     z=\operatorname{parity}(y)\oplus h_j(x),
$$

where $j$ indexes blocks. Place a bit of $y$ at each endpoint and
$z$ inside. All tables $h_j$ are fixed and can be known to the circuit.

Every proper contiguous piece of a block omits an endpoint. The
missing independent bit masks $z$, so the piece is uniform. The same
holds for any set of at most $s$ sites since seeing $z$ leaves at
least one $y$ unseen. Each full block is uniform on $2^{b-1}$ words.
An interval up to half the ring meets each block in a contiguous
piece or the entire block. Its entropy in bits is its length minus
the number of whole blocks and its law is uniform on its support.
Every interval of length $2b$ contains a whole block.

Set all tables to zero for the easy case. XOR the parity of $y$
into $z$ in linear depth within a block and move the resulting
zero to the first site. One can move $z$ along the block, updating
it as it meets each $y$, then undo the wire permutation. Route and
decode as above. A proper block piece of size $6d'$ is uniform,
forcing depth greater than $d'$ for success above half. This gives
the matching order of growth.

For the hard case, choose all $MN$ table entries independently fair,
where $N=2^s$. Fix any depth-$d$ circuit. Averaging its success
$F$ over tables makes the strip exactly uniform. Hence
$\mathbb E F\le1/2$ by the one-window argument. Changing one entry
affects only inputs with one specified value of $x$ in that block.
Thus $F$ changes by at most $1/N$. Revealing entries successively,
each change in the conditional expectation is equiprobably
$\pm u$ with $|u|\le 1/(2N)$. Using
$\cosh(\lambda u)\le\exp(\lambda^2u^2/2)$ conditionally and
multiplying bounds gives

$$
 \Pr[F>1/2+\epsilon]
 \le \inf_{\lambda>0}\exp\!\left(-\lambda\epsilon+
                       \frac{M\lambda^2}{8N}\right)
 = \exp(-2\epsilon^2 N/M).
$$

There are at most $(16!+4!+1)^{nd}$ circuits, by recording a
permutation on a site or on its clockwise edge or an idle marker
per site and layer. With $\epsilon=1/s$, the negative exponent
grows in magnitude as $\Theta(2^{3s/4}/s^2)$, whereas $nd$ is
$O(s^2 2^{s/2})$. Hence for all large $s$ some tables give success
at most $1/2+1/s$ for **every** circuit of depth at most $d$,
including mixtures. Sequential adjacent swaps give the linear
upper bound.

**A distinguishing experiment.** In the easy preparation,
$z\oplus\operatorname{parity}(y)$ always vanishes. In at least one
block of any hard preparation it is one with positive probability.
Thus a difference in marginal laws appears at $s+1$ sites, and
none can appear sooner. This is a distributional distinction.
A single sample need not identify the preparation.

## What survives this test

The bounded-depth theorem permits a concrete alternative to the
claim that a fast return requires movable *physical* spare bits.
Local restrictions on preparations can supply encoded blanks even
when all original bits are fair. In the other direction, the second
theorem rules out predicting running time from the local size of
that opportunity alone. A conditional relation can be expensive
to exploit even when its variables lie close together.

The hard example is nonuniform. Finite enumeration finds tables
with the required property, but this proof gives no efficient
preparation procedure. If a short reversible block circuit generated
the strip from fair inputs and one known zero per block, its inverse
would already be the desired encoding. The hard case explicitly
rules out such a preparation at small depth. The timing of preparation
therefore matters to the interpretation.

[Schulman and Vazirani](https://users.cms.caltech.edu/~schulman/Papers/heat-engine.pdf)
studied reversibly concentrating an initial bias into nearly pure
bits. The question here is whether **every** successful shift with
pointwise restoration implies the availability of a compatible set
of local encodings, for arbitrary correlated laws. The proofs use
a finite classical gate model and make no claim of priority or
generalization to all physical computation.

[Finite checks](check_audit.py) exercise the window bound, conversion
of conditional scores into lists, reversible synthesis and the
statistics of the table family. The asymptotic counting argument
is mathematical. Small examples are not claimed to be hard.

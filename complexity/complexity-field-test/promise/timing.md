# When does a computation need memory?

Give me any monotone yes/no rule about which times a computer can have
extra memory. I can build a binary stream with a one-bit output that
can be computed exactly when that rule permits it. **At every interior
cut, considered in isolation, the necessary and sufficient message is
exactly one bit.** This is true even of the cuts where the actual
machine may need a million bits.

This extends the [earlier incompatible encodings](tradeoff.tex).
It is a statement about promised inputs, a publicly known position,
one pass in a specified order and unrestricted local transitions.
The machine must be correct on every legal word. Its width at a time
is the number of state names available there. Memory in bits is the
ceiling of the base-two logarithm of width. The question at an isolated
cut gives the sender the entire prefix and the receiver the entire
suffix, with no charge for how either of them computes.

## A nine-bit example

Read a flag $z$ and two blocks of four bits each. In a block read
$x_1,x_2,y_1,y_2$ and define its bit as $x_1 y_1\oplus x_2 y_2$.
If $z=1$, every continuation is legal and the answer is one.
If $z=0$, promise the two block bits agree and output their common value.

At a cut in the first block send the flag. The receiver can use the
second block. In the second block send the answer already determined
by the flag and the first block. Different flags followed by all zeros
show one bit is always needed.

A streaming machine can pick either block to compute. It uses five
states, one for immediate acceptance and four to store $x$. After
$y_1$ the four working states store $x_2$ and the partial parity.
**Four states throughout cannot work.** One state reached with $z=1$
must accept every suffix. On the zero-flag branch, all four $x$ values
can still lead to rejection. So two of them merge after the first $x$
block. Choose a common $y$ making their parities differ. The histories
are still merged. Repeat this in the second block, matching the two
parities to the previous ones. This gives two legal words with opposite
answers ending in the same state.

There are seven possible nonempty choices of active blocks if we expand
to three blocks. The next construction lets us decide which choices
work, subject only to monotonicity and a restriction on the individual
cut costs explained below.

## TM1 · Prescribe the times

Take $r$ blocks. In block $i$ read $m$ bits of $x_i$ followed by $m$
bits of $y_i$. Write $N=2^m$, with $m\ge1$, and
$q_i=\langle x_i,y_i\rangle\bmod 2$. Let $\mathcal H$ be a nonempty
family of nonempty subsets of $[r]$. Use the following promise.

* If the initial bit $z=1$, output one on every continuation.
* If $z=0$, the support $\{i:q_i=1\}$ is either empty or a member of
  $\mathcal H$. Output zero in the empty case and one otherwise.

At each block offer low capacity (two states) or high capacity
($N+1$ states). The designated checkpoints are just after each $x_i$.

**Exact rule.** The computation is possible if and only if the
high-capacity blocks meet every member of $\mathcal H$. In fact it
suffices to bound width at the checkpoints for the lower bound.
The upper bound respects the block capacities throughout, using only
two states at the boundaries. Equivalently with arbitrary checkpoint
caps $w_i\ge2$ and unrestricted width elsewhere, the exact condition is
$$
        \max_{i\in E} w_i \ge N+1\quad\text{for every }E\in\mathcal H .
$$

For sufficiency, compute the OR of $z$ and the chosen block bits.
Skip low blocks. In a chosen block one state remembers a previous
success. Otherwise store $x_i$, then replace consumed coordinates by
a rolling parity. This never needs more than $N$ working states.

For necessity suppose $w_i\le N$ throughout some $E\in\mathcal H$.
Build a rejecting and an accepting history, both starting at $z=0$,
keeping their states identical at each block boundary. Off $E$ feed
both the zero block. At $i\in E$, the first history has all earlier
block bits zero. After any $x_i$ it can still reject by taking zeros
to the end. Thus it cannot use a state reached at this checkpoint by
any history beginning with $z=1$. Such a state exists and must accept
every suffix. At most $N-1$ names remain for $N$ possible $x_i$.

Pick a colliding pair. A unit vector $y_i$ at a differing coordinate
gives block bits zero and one in some order. Give the former $x_i$ to
the rejecting history and the latter to the accepting history. Since
their incoming states agree, both still leave the block in the same
state. At the end the two supports are empty and $E$, a contradiction.

### Which rules have identical one-bit cuts?

Given any upward-closed family of sufficient schedules, excluding the
empty schedule and including the full schedule, take the complements
of the maximal insufficient schedules as $\mathcal H$. Hitting every
such complement is equivalent to sufficiency. This works for every
such rule. The promise description may be exponentially long.

If every $E$ has at least two members, **every interior cut costs
exactly one bit**. Ignore the block split by the cut. Send the OR of
the flag and the completed block bits. The receiver ORs in all the
remaining complete blocks. No legal nonempty support can be lost by
dropping just one block. At a boundary drop none. The two flag values
followed by zeros prove necessity.

This condition means that no single block is mandatory. If $\{i\}$
is allowed, fixing all other blocks to zero leaves an ordinary inner
product at $i$. At its checkpoint the isolated cost is $N+1$ states
by distinct inner-product rows and the constant-one row. More
generally a mandatory checkpoint with all others unrestricted cannot
have a cheap isolated message, since unrestricted memory elsewhere
lets one implement precisely that message.

For example, on three blocks the rule “any two” uses all three pairs
as $\mathcal H$. The rule “any one” uses just the triple. Both have
the **same length, same cut costs and same minimum peak memory**,
but keeping extra memory at the first block alone works for only one.

### Linear memory from one-bit cuts

For two blocks and $\mathcal H=\{\{1,2\}\}$ the length is $4m+1$ and
the exact peak is $N+1$ states, or $m+1$ bits. The growth is linear
in stream length, the largest possible order since storing the stream
always works. Even with the initial flag omitted, the same example
needs $N$ states by the collision proof without a reserved state.
With the flag retained, more than half of all words are legal.

Reordering each block as $x_{i1},y_{i1},x_{i2},y_{i2},\ldots$ permits
constant memory. Carry the earlier success flag, a parity and a
single pending input bit. The function on labeled positions and the
promise are unchanged.

[Bounded error and fractional covers](fractional.md) ·
[Checks](check_timing.py) · [Complexity map](../../README.md)

# One reversible program for all stopping times

[All thresholds](all-jumps.md) · [Checks](check_jumps.py) · [General results](../GENERAL.md)

## ER131 · The horizon need not be announced

In ER125 the number of permitted states was chosen knowing the
maximum input length. Suppose instead that a **single** machine
must meet the same fixed success requirement on all finite words.
Its state set can grow with the tick. For each letter and program
the update is an injection from the previous set into the new one.
Equivalently pad to the new size and extend to a permutation.
The tick and an input-independent stream of random choices are still
free. The machine receives no deadline.

At every threshold $F_r$ of ER125 this model attains the same
$\Theta_g((n+1)^{r+1+k/(k+1)})$ peak width through tick $n$.
The lower bound follows by restriction to a finite horizon.
The upper bound needs to pay for mistakes made when memory was
still small. Sampling only the last exceptional entry as in ER128
could give a tiny bonus long after the first sketch was used.

### Sample the first exception

Number ticks from one. In epoch $2^j\le t<2^{j+1}$ use
$$
       H_j=2^{\lfloor j/(k+1)\rfloor},\qquad
       h_j=2^g H_j.
$$
Split the epoch into consecutive blocks of $H_j$ ticks. Independently
mark one uniform tick in each block. Thus the probability of a mark
at tick $t$ is $1/H_j$ and through tick $n$ there are at most
$O_g((n+1)^{k/(k+1)})$ marks, even for the worst random choices,
by summing the geometric series over epochs.

Use fair independent defaults. Keep default sums as in ER128, now
modulo $h_j$ with fresh uniform increments. When the modulus grows,
include each old residue by its ordinary integer representative,
so zero stays zero and nonzero stays nonzero. At the last addition
to a nonempty sum it is uniform at the then-current modulus. Its
probability of being zero persists until another addition.

Keep the rules of ER128 with the following changes.

* If the **first exception** enters at a marked tick, give it a
  sampled count. Increment it only at marks. Otherwise give it a
  full count. Remember the choice. Every other exception receives
  a full count.
* Up to $r$ exceptions enter as usual. Allow entry $r+1$ only
  if the first count was sampled and all remaining sums are zero.
  Delete these known zeros. Only defaults are then permitted on
  the ordinary copies, without tracking their sums.
* Let full counts and the failure counter grow with time, without
  wraparound.

New full counts enter at one and old ones increment on the same
opener. For the sampled count a new entry can occur only on a mark,
when old sampled counts increment as well. The type tag separates
the two kinds of count. This gives the same partial injection as
before, including at size changes. Complete the record map on
undefined inputs into unused output states, and add one to the
failure counter on these inputs. The record inverse tells whether
to subtract one. Size bounds can use a full epoch's mark count at
its start, so capacities never decrease.

With $a\le r$ exceptions, record size through $n$ is at most
$O_g((n+1)^a h_j^{g-a})$ at the current epoch. With $r+1$ exceptions
there are at most $r$ full counts and one sampled count. The extra
factor for the failure counter gives the required bound.

### Why the guarantee holds even after a very long wait

If the longest valid prefix contains at least one opening, let $j$
be the epoch of its **first opening anywhere**. At the first real
violation any relevant nonempty sum was last updated in epoch $j$
or later. Missing a conflict therefore costs at most $1/h_j$.
If there were no openings, structural violations are detected exactly.

When at least $r+1$ copies open, guess precisely the first $r+1$
active copies as exceptions. This additional assignment, of probability
at least $2^{-g}$, enters its first exception on that first opening.
If that tick is marked then all requirements for entry $r+1$ will
hold, since no ordinary copy has opened before it. The bonus is
at least $2^{-g}/H_j=1/h_j$, as needed. With fewer active copies
the baseline success on the valid prefix is one and the loss is
at most $2^{-g}\le1-F_r$.

Thus a single choice of the update rules works at all deadlines.
Even on a fixed infinite input the event of being correct forever
has probability at least $F_r$, by continuity from above of the
nested prefix events. The construction uses a free random tape.
[ER130](reliability-window.md#er130--how-much-of-the-random-program-must-be-sampled)
bounds the index length for a separate list at each horizon.

## ER132 · Two input letters suffice

A general reduction applies whenever the original language $L$ has
an idle letter that fixes every state of its minimal DFA. List its
alphabet, including the idle, as $0,\ldots,D-1$. Define a language
$B$ on bits by keeping a pointer initially zero. A zero bit rotates
the pointer modulo $D$ and feeds the idle to $L$. A one bit feeds
the pointed letter to $L$ and leaves the pointer unchanged. Report
$L$'s answer after every bit. All bit strings have a meaning. If
$L$ is regular then so is $B$.

For any fixed success requirement,
$$
        W^L_\alpha(\lfloor n/(D+1)\rfloor)
            \le W^B_\alpha(n)\le D W^L_\alpha(n).
$$
The upper simulation keeps the pointer. Either bit's action can be
inverted, and the simulated stream has exactly the same length.
For the lower simulation encode letter $a$ as $0^a1 0^{D-a}$.
The pointer returns to zero and at the end of each block the
original report is required. Compose the $D+1$ reversible steps
and ignore intermediate reports. Both reductions also work without
a deadline, and use the same random choices as their source.

Consequently unbounded reduced denominators occur for **binary
regular languages** even without a known horizon. The number of
states of the language grows across examples. Nothing here removes
the free clock.


## ER133 · One growing random index for all deadlines

The tables below have polynomial size through tick $n$ for fixed $g$,
though finding them by the given search can be very expensive. Even so, a single **nested**
random seed suffices, with at most
$$
           (1+1/(k+1))\log_2 n+O_g(1)
$$
bits revealed by tick $n$. This also improves the index bound of
ER130 at equality. We count bits read from a fair random tape.
As usual they remain freely readable for inversion.

Double $h_j$ in ER131. Use $S_j=16\cdot 2^j h_j$ equally likely
indices in epoch $j$, given by the first $\log_2 S_j$ random bits.
Each index has a unique parent obtained by truncation. Use the
first $\log_2 H_j$ bits for the marked offset in **every** block
of that epoch. Use separate bits for the $g$ default choices.

For a set of opening ticks through epoch $j$ meeting that epoch,
consider the sum of their increments, using the successive residue
inclusions above. Require that at most a fraction $2/h_j$ of the
indices give zero. A single table can be used for every copy.
We prove by induction that each epoch's table can be chosen after
fixing all past ones.

Temporarily fill the current table with independent uniform increments
for each tick and current index. For any fixed set meeting the epoch,
its sum is uniform for each index, independently over indices, since
at least one current increment is used and the old residue is fixed.
The expected number $\mu$ of zeros is $S_j/h_j=16\cdot 2^j$.
The chance of more than $2\mu$ zeros is at most $(e/4)^\mu$ by
applying Markov's inequality to two raised to the zero count.
There are fewer than $2^{2^{j+1}}$ sets of ticks. The union bound
is below one. Choose the first satisfactory table by finite search
and continue. This is effective with unrestricted program generation.

For each fixed input and defaults the sum in question is taken on
a fixed set through its last update. Its zero probability is at
most twice the reciprocal of the enlarged modulus there, exactly
the allowance in ER131. The bonus uses the marginal probability
of a mark. We subtract the loss unconditionally, so no independence
between marks and sums is needed. The same proof gives the anytime
guarantee. Neither the working space to generate the tables nor
the size of the read-only program is included in the statement.

[A shorter index](seed-algebra.md) · [Research priorities](../FRONTIERS.md) · [Exact calculator](check_forks.py)

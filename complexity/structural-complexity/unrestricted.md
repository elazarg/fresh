# Turning search into a single bit at fixed extra cost

**DT18.** When several outputs are acceptable, the freedom to
choose one can matter. Can we expose exactly the same cost with
a unique Boolean answer and ordinary independent bits?

Yes. The first external block the algorithm chooses to read
will name a solution. The Boolean value itself is independent
of that choice.

## An exact transformation

Let a hidden input $x$ determine a nonempty set $C(x)$ of
acceptable outputs among $a$ names. The search task is to
return any member. Take any finite probe menu for $x$ with
at most $m$ unit questions whose full replies determine $C(x)$.
Write $e$ for its optimal deterministic worst-case search cost.
Fix $W>2m$ integral.

For each name $i$ supply an independent $W$-bit block with
parity $z_i$. For each possible size $1\le c<a$ also supply an
independent block of length

$$
L_c=(a-c)W-m
$$

with parity $b_c$. All strings are legal. Writing $C=C(x)$
and $c=|C|$, require the single bit

$$
F(x,z,b)=
\begin{cases}
 b_c & c<a\ \text{and}\ z_i=0\ \text{for all }i\in C,\\
 \bigwedge_{i=1}^a z_i & \text{otherwise}.
\end{cases}
$$

Then the exact cost is

$$
\boxed{D(F)=aW+e.}
$$

The formula and all the new bits are identical for all menus
within the same bound $m$. In particular the transformation
preserves **differences**, even when different devices realize
the same possible answer sets on different hidden domains.

### Upper bound

Spend at most $e$ to find $i\in C$ and read $z_i$. On a one
the answer is the AND. Finish it for total cost at most $aW+e$.

On a zero the AND is zero. Complete all original probes, for
at most $m$ in total, to learn $C$. If $c=a$, return zero.
Otherwise check the other $c-1$ members and take $b_c$ if
necessary. This costs at most $m+cW+L_c=aW$. The first
block counted toward the $c$ blocks because the search was
successful.

### Lower bound

Use the [parity simulation](online.md#the-external-input) to
work with weighted reads. The argument concerns the first
**completed** block, so it permits sampling every block.

Take an optimal algorithm, of cost at most $aW+e$. Before
reading any external block it has a set of possible $x$.
For each such $x$ the answer on all ones with all tails zero
is one, and changing any one $z_i$ makes it zero. Hence on
that continuation it must read every $z_i$. It can have spent
at most $D(F)-aW$ original queries before the first block. It
cannot start with a tail, since every $L_c>m\ge e$.

Suppose its first block is $z_i$ and some still possible $x$
has $i\notin C$. Fix that input. Set precisely the $z$ bits in
$C$ to zero. At this point the answer is $b_c$. If $c=1$
choose $b_c=0$, otherwise choose $b_c=1$. Flipping **any**
$z$ bit in $C$ changes the output. For $c=1$ it makes the AND
one, and for $c>1$ the AND remains zero while the tail ceases
to apply. Changing the tail itself also changes the output.

Thus this run must pay for the chosen block, all $c$ member
blocks and the tail. Even ignoring original probes, that costs

$$
W+cW+L_c=aW+W-m>aW+e.
$$

This is impossible. The first block names a valid solution for
every remaining input. Stop just before reading it and output
its index. This solves search in at most $D(F)-aW$ queries,
proving equality. $\square$

## Consequences for replacement

* An additional probe giving some member of $C(y)$ can reduce
  search cost from $e$ to at most one. If its reply can be any
  member independently of the old hidden input with answer
  $y$, the full replacement cost is $\max(0,e-1)$. Use the
  search algorithm once and cache its reply to simulate the
  extra probe. The bit above witnesses the matching lower
  bound. Dependence on later probes could break that simulation.
* Apply the theorem to the **entire** [DT10 conversation
  client](online.md#a-single-client-for-every-replacement).
  Here $x$ combines the device input and the unrestricted
  external string from DT10. The set $C$ contains all accepted
  output transcripts given $y$ and that string. Both menus
  determine it, since they can recover $y$ and the string.
  Take $p=|Q_B|$ there and let $m$ bound the larger combined
  menu. The extra $aW$ cancels. Thus **one Boolean task with
  no external promise attains the full replacement cost for
  every fixed pair**. All external probes read individual
  coordinates and every external string is legal.

## One fixed test for all replacements

Even the choice of B can be postponed. For the
[threshold-$p$ client](online.md#a-single-client-for-every-replacement)
write $T$ for its cost on A. Choose $m$ at least the size of
the combined A menu and at least $T+p$. Make the Boolean
transformation just once.

The cost on A is $aW+T$. Suppose an arbitrary B solves the
Boolean task within $aW+T+k$, where $0\le k\le p$. The lower
bound proof only needs the excess to be at most $m$. It
extracts a search algorithm of cost at most $T+k$ on B,
even if B has many more than $m$ probes. By DT10 this implies
$\Delta(A,B)\le k$. Conversely any such simulation works on
the Boolean task itself. In particular a **single total
Boolean test per A** detects every positive replacement cost.
It need not measure the magnitude above the chosen threshold.

## How long is the string?

The added length is $aW+\sum_{c=1}^{a-1}L_c=O(a^2W)$.
One can even use a single tail string of length $L_1$ when
$a>1$, defining $b_c$ by the parity of its first $L_c$ bits.
This gives fewer than $2aW$ bits. To check the lower bound,
use weighted reads only for the $z$ blocks and answer individual
tail reads with zero until the first $z$ block. The all-ones
continuation with zero tails again forces all $a$ blocks,
so at most $m$ tail coordinates could have been read. Every
$L_c>m$ leaves room to set the desired parity. On the bad
choice completion, sensitivity forces all $L_c$ coordinates
to be read, including those already paid for. The same cost
contradiction follows. In extracting the search algorithm,
simulate the early zero replies for free.

A transcript can have polynomial bit length while the number
$a$ of names for transcripts is exponential. This proves
existence without the promise. [DT13](boolean-test.md) achieves
polynomial length with a promise. [DT16](short-test.md) now gets
both simultaneously by compressing the search output before
applying the reduction here.

A tempting shortcut is to allocate a block per reply per
round. The lower bound above would have to charge for choosing
a reply inconsistent with **all past choices**. If a block is
zero, a computation may be able to restart from a different
earlier reply. Charging for that restart on one menu while
allowing the other to assume a single path would invalidate
the comparison. The one-block-per-transcript construction
avoids that issue.

[Finite checks](check_online.py) compare the separate-tail formula with
minimax costs for three possible answers and three output
names. A [smaller example](replacement-cost.md#dt17--two-unrestricted-parities)
requires just two parity blocks.

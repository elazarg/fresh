# The price of keeping the same row

[DT50](rectangle-transfer.md) bounds the cost of changing a device
inside a computation with a unique Boolean output. Here are witnesses
for both parameters of the bound, followed by a two-output relation
where the bound fails. All choices are finite and can be made by
exhaustive search. We charge probes and allow free local computation.

## DT52 · An equality test

For $N\ge8$, take $q=2^{4N}$ labels $y$. Each has a public Boolean
$N\times N$ matrix $G_y$ with a one in every row. Arrange that every
consistent prescription on at most $2N$ cells **including a prescribed
one in every row** is realized by at least $2^N$ labels.

To do so, sample $2^{3N}$ independent fair matrices. A particular
prescription is missed with probability at most $\exp(-2^N)$.
There are at most $(1+2N^2)^{2N}$ prescriptions, by listing cells
with their values and allowing padding. The union bound is below one
since $1+2N^2\le 2^N$ and $2N^2<2^N$ for $N\ge8$.
Replace matrices with empty rows by all-ones matrices. None of
the needed witnesses is lost. Give every matrix index $2^N$ tags.
Different tags count as different labels even if the matrices agree.

### Devices with identical standalone costs

* A has a private fixed row $r$. A unit probe specifies a vector
  $j$ of one column per row. It returns $r$ and, if $G_y(r,j_r)=1$,
  the entire label $y$. On a miss it returns $r$ and a blank.
* B accepts a table $J$ of $u$ columns per row at price $u$,
  $1\le u\le N$. Each table has its **own** private row $r_J$,
  fixed across repeats. All choices are legal. The reply gives
  $r_J$ and the label if any listed cell in that row is one,
  otherwise $r_J$ and a blank.

Both can recover $y$ for $N$. A can simulate any B algorithm by
using $r_J=r$ for every table and probing its columns successively.
Conversely, take an A algorithm for a standalone relation costing
$u\le N$. Zero cost transfers trivially. For each possible row,
trace the algorithm on that row with every gate blank. Record the
columns tested there in a single B table, padding to length $u$.
Complete impossible branches arbitrarily. On a hit we know $y$ and
can return any legal output. On a miss the reported row makes the
recorded blank path genuine, so return its output. Thus **every**
standalone search cost agrees.

Integer prices can be implemented by unit probes. Store the reply
as a sum of $u$ arbitrary shares modulo its alphabet size, independently
for each table conditional on the private input. Read them all to
decode. In reverse, answer zero until the last distinct share, then
pay $u$ and complete the sum. Every partial transcript extends for
every reply. Repeated reads use the same values.

### The independent input

Let $z=(x,k)$ consist of a label and one column per row with
$G_x(i,k_i)=1$ for all $i$. Unit external probes read $k_i$ or
test $[x=v]$ for a named label $v$. All pairs $(y,z)$ are legal.
Compute the unique bit $[y=x]$.

A learns its row, asks for $k_r$, then probes the indicated cell.
A blank proves inequality. A hit permits one equality probe.
This costs at most four. B can spend $N+1$ by recovering $y$.

**Lower bound.** Against total cost below $N$, answer every equality
test negatively. For a new B table choose a row untouched by earlier
tables or column lookups. Return that row and a blank. Prescribe
zeros at its listed cells and reserve a column $k_i$ outside the list
for a one. On a column lookup return its reserved column, or choose
one and reserve it if the row is fresh. Honor repeats. A fresh row
always exists because every touched row has cost at least one.

Finish reserving one cell per row. Fewer than $N$ zeros and exactly
$N$ ones have been prescribed. Choose a matching $x$ avoiding the
fewer than $N$ guesses, and another matching label $y'\ne x$.
The same transcript works for $y=x$ and $y=y'$, with **the same**
external input. Thus the cost is at least $N$.

This attains order $\log q$ at constant source cost, even for
equality. Taking $N=2^n$ gives exponential cost in the index $n$.
A successful gate carries a long reply. The table descriptions,
private storage and work to construct the menus are also uncharged.
There is no claim about running time on explicitly given inputs.

## DT53 · Binary replies

Here is a general way to change the unit of account while controlling
partial reads. Suppose every probe of price $u$ has a fixed encoding
of its reply in at most $uL$ bits. Use the same positive integer $L$
throughout. Replace that probe by $8d$ binary probes for $d=uL$.

Choose a binary $d\times 8d$ matrix $H$ with every nonzero combination
of its rows of weight at least $d$. For a random fair matrix the
weight $W$ of any fixed nonzero combination is binomial. The union
bound for failure is at most

$$
 2^d\,2^d\,\mathbb E[2^{-W}]
 = (4(3/4)^8)^d < 1.
$$

Encode the padded reply $v$ by an arbitrary vector $c$ with
$Hc=v$ over the binary field. Each probe reads one coordinate of
$c$. Allow all such choices independently across logical probes.
Any assignment to fewer than $d$ coordinates extends to **every**
reply. Otherwise the remaining columns fail to span, giving a
nonzero row combination supported inside the assigned coordinates.

For any task on the underlying answers with original optimal cost
$C$, the new optimum satisfies

$$
                       LC\ \le C_{\rm binary}\le 8LC.
$$

Read whole blocks for the upper bound. For the lower bound simulate
a binary algorithm, answering zero on each block until its $d$-th
distinct coordinate is requested. Then buy the logical reply and
fix a compatible extension. Each purchase is covered by $uL$ reads
of that block. Partial blocks left at termination can all be completed.
The proof works for several devices together, including the unchanged
external menu, when all use the same scale.

Apply this directly to the priced version of DT52, including the
external probes, with $L=4N+1+\lceil\log_2 N\rceil$. Standalone
search costs agree within factor eight in both directions. The
equality test costs $\Theta(N)$ on binary A and $\Theta(N^2)$ on
binary B. Hence the quadratic bound of DT50 is sharp in order under
constant-factor standalone transfer. For exact agreement a different
[table construction](private-paths.md) removes the factor eight
in both binary examples.

## DT54 · Two permissible outputs

Allow a relation with output alphabet $\{0,1\}$. Take an arbitrary
Boolean board $y$ of size $N\times N$. A has a stable private row
$r$. A unit column probe $j$ returns $(r,y[r,j])$.
There is also a fallback revealing the board at price $N^2$.

On B, submit any fixed decision tree of at most $u$ column probes
along a path, for price $u$ between one and $N^2$. Receive the path
of replies on its own private stable row, chosen independently per
submitted tree. Include the same fallback. Standalone costs agree
exactly. A replays each submitted tree on its row. B submits an
entire optimal A strategy once and reads its output from the path.
If the strategy needs the fallback, B can use the fallback directly.

The independent input is an unrestricted vector of columns $k$,
with unit lookups. Return **any bit occurring among**
$y[i,k_i]$ for $i=1,\ldots,N$. A needs at most three probes by
learning $r$, looking up $k_r$ and reading that cell.

Against cost below $N$, assign each new submitted tree a fresh
row untouched by earlier trees or lookups. Run its path with all
cell replies zero. Reserve $k_i$ outside the columns reached on
that path. Handle lookups and repeats as in DT52. None of the
selected cells has been touched. They can all be zero or all be
one, forcing opposite answers. Reading a whole row by a submitted
tree and then looking up its selected column costs $N+1$.

Use DT53 with $L=1+\lceil\log_2 N\rceil$. This fits each step in
a transcript, the external lookups and the fallback at its price.
With binary probes all standalone costs still agree within eight,
yet this task costs $\Theta(\log N)$ versus $\Theta(N\log N)$.
For $N=2^n$ the latter is exponential in the former.

The change from DT53 is small in the output specification. On a
mixed selection, two correct computations may have no common choice
of bit across their respective sets of possible inputs. That is
precisely the intersection used in [DT50](rectangle-transfer.md).

# What actually has to be large to postpone a choice?

[DT113](choice-budget.md) matches every standalone search optimum
with binary probes. One independent lookup between calls then makes
one implementation slower by a factor linear in the label count $q$.
It used large blocks, exponentially many independent lookups and
an even larger collection of plans.

We can remove three possible explanations of this gap at once.
The following bounds hold **in the same example**.

| Resource | Bound |
|---|---|
| Source and helper probe menus | Polynomial in $q$ |
| Stored private bits on each device, including B | Polynomial in $q$ |
| Source and replacement costs of the joint task | Polynomial in $q$, with ratio $\Theta(q)$ |
| Bits to name a B probe | $2^{\Theta(q)}$ |

The last line is intrinsic to this implementation. Even keeping
a carefully selected subset of its plans requires that many bits
in the worst address. **DT114 remains open for other designs.**
We count probes throughout. An algorithm paying for writing its
requests could have very different costs.

## DT118 · A binary plan that fits in polynomial space

Use the stable A of [DT113](choice-budget.md#the-stable-device).
Take $q\ge 8$ and $3\le k\le q/2$. All $k$-subsets of $[q]$ are
rows. A can read any membership bit of its private row $S$.
For each label $a$, it can read a block of length $m$ with parity
$[a\in S,\ y=a]$ or one of length $km$ with parity $[y=a]$.
All compatible sharings are legal.

Take $m$ the smallest power of two at least $2^{16}q^6$, and put
$H=\lfloor m/(8q)\rfloor$. Use the same plans as DT113. A plan
is a decision tree on row bits with an ordered list of distinct
blocks at each leaf. Row questions do not repeat on a path. Its
length $T$ is the maximum over leaves of the number of row questions
plus the sum of listed block lengths. Omit plans with no block
anywhere. Thus $m\le T\le 2q^2 m$. A plan has its own row and
a $T$-bit string encoding its leaf and first hit, if any. A B
probe reads any one position of any one plan.

### Hide the leaf until late and the last hit until the end

We need two guarantees, even if the caller chooses the order of reads.

1. After any $T-H$ zeros, every message is still possible.
2. A miss can still become a hit on the last listed test by
   flipping **any one** of the remaining positions of a miss encoding.

Here is an elementary code. Divide the string into bins of length
$256q^3$, allowing a shorter final bin. Encode a base message in
$2q$ bits. Use the row path padded to $q$ bits and the first
hit index in $q$ bits, with zero denoting a miss **or** a last
hit. The path determines where its padding starts.

When $H$ positions remain free at least $2q$ bins have six or
more free positions. Otherwise their total free capacity is at most

$$
       5\lceil T/(256q^3)\rceil + 2q\cdot256q^3 < H .
$$

Take $2q$ such bins in order. Set three free bits for a zero and
six for a one in the respective bins, leaving everything else zero.
These strings represent their base message with no last hit.
For a last hit flip any one bit of a miss string. Permit precisely
these encodings, including every choice of bins and positions.
The decoder ignores bins of weight zero or one. Weights 2 through
4 give a zero, 5 through 7 a one. The parity of the total weight
compared with the reconstructed base weight detects the flip.
Thus a single flip anywhere preserves the base message and changes
the last-hit flag. In the first guarantee flip a free bit if needed.

### Why every standalone optimum still agrees

To run an A algorithm on B, defer each parity until its last bit
by answering earlier reads with zeros. Trace the resulting tree
on misses, collecting completed blocks along each row path, and
stop impossible histories immediately. This gives one plan within
budget. Read the whole plan. A hit identifies $y$, enough for a
standalone output. Otherwise the recorded leaf output works.
A tree with no tests of blocks has a constant legal output.

Conversely, simulate B on A. Answer zeros through $T-H$ distinct
reads of a plan. At that point follow the plan on A's row, testing
all listed blocks except the last. This costs at most $T-m$ for a
nonempty list or $q$ otherwise, covered by reads already made.
Exit on any hit. Otherwise fix the base miss string as above.
Reply from it until the final unread position. Only then perform
the last listed test, if present, bringing the cost to at most $T$.
An unfinished plan is legal even if this test would hit, since
one remaining position can absorb the flip. A completed plan
is legal on a miss, and any actual hit lets the simulator stop
and solve the standalone task. This argument allows arbitrary
interleaving, caching all repeated reads.

### A small private input even with a large address space

The argument so far allowed independent strings and rows per
plan. A can identify $y$ within $P=qkm$ probes by fallback
blocks. So can B, using a single plan. It suffices that every
assignment to at most $P$ plans can be realized simultaneously.
Then the feasible transcripts of length at most $P$ are exactly
the same. This also preserves every joint lower bound below $P$.

Encode each plan by a fixed-length string of length
$2^{O(q)}$, using an array of all binary tree positions down
to depth $q$ with the question or leaf list in each record.
To distinguish any $P$ specified plans, take one differing
address bit for each pair. Store the indices of these bits and
a dictionary keyed by their values. **Each index costs only
$O(q)$ bits.** Each entry specifies a row and a legal encoding
for its plan. For an unrecognized key or an entry incompatible
with the queried plan, use a canonical row and legal encoding
instead. The label $y$ is stored privately. The default and
validity check are functions of the plan and private input,
with no transcript dependence. Thus even a collision with an
unlisted plan is harmless. The entire private input has polynomial
length. Evaluating a probe may inspect a long address.

## DT119 · A polynomial helper with exponentially many possible lookups

Use a binary array with $m^2$ cells indexed by pairs in the field
of order $m$. For each row $S$ take the graph $L_S$ of the
polynomial with the $q$ membership bits as coefficients in
ascending order. Such a field exists since $m$ is a power of
two. Distinct graphs meet in at most $q-1$ cells by the root
bound. A lookup $z_S$ is the member of $S$ whose **zero-based**
index in sorted order is the sum of the $m$ bits on $L_S$
modulo $k$. The helper input is an arbitrary array, independent
of the device. The individual lookups can be strongly correlated.

The client must return any row $R$ with $y\ne z_R$. On A read
the row, compute its lookup, and test that member at total cost
at most $q+2m$. On a hit, return a row avoiding $y$.

### Making commitments as cells are read

Suppose a B solver costs less than $km/4$. Activate a plan on its
$(T-H)$-th distinct read, returning zeros until then. Activate a
lookup when half of its graph has been **queried** by the caller.
One probe can activate several lookups. Use a fixed order for ties.
Reserve array values privately as follows.

* A plan with maximum list length $r$ costs at least
  $rm-H\ge rm/2$ to activate. No plan containing any fallback
  can activate. Choose a fresh row avoiding all reserved lookup
  values. Add to $E$ all labels on its actual list belonging to the
  row. Commit its remaining string to the miss encoding. Reserve
  a lookup for that row immediately, even if no cell there was read.
* On a graph activation, reserve its lookup unless already reserved.
  On every new reservation choose a member outside $E$. Fix **all**
  the graph's still free cells to implement it. Give zero on reads
  of unassigned cells and keep those answers fixed.

Here are the counts justifying these rules. The first $k$ graph
activations alone would require at least
$km/2-\binom{k}{2}(q-1)>km/4$ distinct reads, by pairwise overlap.
More precisely every activated graph contributes at least $m/4$
queried cells outside all previously activated graphs. Together
with the plan cost, the number of graph activations plus the sum
of maximum list lengths of activated plans is less than $k$.
So $|E|<k$ and fewer than $k$ lookup values have been reserved.
The fresh row exists since $q\ge2k$. It excludes all prior values,
so no reservation ever falls into $E$.

At reservation, at most $m/2$ cells of that graph have been read.
Previous reservations fix fewer than $kq$ additional cells in it.
At least $k-1$ free cells remain, enough to realize **any** index
by adding between zero and $k-1$ ones. Thus reservations work
even when the caller targets intersections deliberately.

At termination take the proposed output $R$. If unreserved it
has fewer than $m/2$ queried cells, so reserve it now outside $E$.
There is no need to set every unqueried lookup independently.
Choose $y=z_R$ and complete all other data. The plan misses are
valid, the unactivated plans can represent their required messages,
and the helper is a single fixed array. This defeats the output.

For $k=\Theta(q)$ this proves the linear ratio with polynomial
source menu, helper menu and private storage. The upper bound
on the ratio is [DT45](exclusion.md).

## DT120 · Why pruning the plans cannot finish the job

One might retain only a small library of plans and let standalone
algorithms combine them adaptively. Even that library needs
**doubly exponentially many plans** to preserve all standalone
optima of this A. The statement holds with the compressed private
inputs above, and even if a library exposes only selected positions
in each plan.

Take $k\ge24$ divisible by four, $t=k/4$ and $q=1025k$. Split the labels
into $X$ of size $1024k$ and $D$ of size $k$. There are $2^k$
special rows $S_i\subset X$ with pairwise intersection smaller
than $t-1$. Indeed for a fixed row, a uniform $k$-subset of $X$
meets it in at least $t-1$ places with probability at most
$\binom{k}{t-1}1024^{1-t}\le 2^{10-3k/2}<2^{-k}$ by a union bound over
$(t-1)$-subsets. Greedily avoid the previously chosen rows.

### Programming one independent bit per special row

Split each $S_i$ into equal halves and color its $t$-subsets by
the parity of their intersection with the first half. No $t$-set
gets two colorings. For a bit vector $b$ of length $2^k$, let
$\mathcal F_b$ contain

* all $t$-subsets of $D$,
* all uncolored $t$-subsets of $X$,
* just the color $b_i$ among the $t$-subsets of each $S_i$.

No mixed set is allowed. The standalone task asks for a member
of $\mathcal F_b$ **not containing** $y$.

Every $k$-row contains an allowed set. Otherwise it has fewer
than $t$ elements of $D$, so its part in $X$ has at least
$k-t+1$ elements. If this part contains an uncolored $t$-subset
we are done. Otherwise any two of its $t$-subsets
can be connected by single-element exchanges. Consecutive ones
share $t-1$ elements, so the packing puts them in the same special
row. Thus the whole part belongs to that row. At least $t+1$
elements from each half remain, so both colors occur.

A can therefore solve each task within $tm+q$ by learning its row
and testing one allowed set there. A hit identifies $y$, after
which an allowed set avoiding it exists.

### Why every task needs a different first plan

On B answer zeros up to the activation of each plan as in DT119.
At budget $tm+q$, no fallback can activate. The sum of the maximum
list lengths of activated plans is at most $t$, since
$(t+1)(m-H)>tm+q$. Use actual miss strings on activation.
A legal output must be contained entirely in the tested labels
belonging to their respective rows. Otherwise some member of the
output could be $y$ with precisely these replies. The unactivated
strings can still encode any message.

The first activating plan is determined by the task and the
algorithm alone, since all replies so far are zero. At least one
must activate. Give this plan any special row $S_i$ and every
later activating plan the row $D$. If the first maximum list
length is strictly less than $t$, neither side can supply $t$
labels. If it is $t$, no later plan can activate. Thus for **every**
$i$ the first plan on row $S_i$ must test $t$ distinct members of
that row, spelling out the required color $b_i$. The same plan
cannot serve two different vectors, even in algorithms reading
its positions in different orders. Consequently the library
needs at least $2^{2^k}$ plans.

The obstruction is about representing **all possible requests**.
A particular input only needs polynomial storage and a particular
run only makes polynomially many probes. A different architecture
that lets partial probes across programs cooperate might evade
this argument. Deciding whether it can do so while preserving the
linear ratio is the remaining [DT114 question](../FRONTIERS.md).

[DT126–128](library-loss.md) strengthen this conclusion to
constant-factor approximation and quantify the loss when addresses
have polynomial length.

## DT121 · Which standalone programs require that library?

The separation survives a different restriction. Fix a polynomial
bound $L(q)$ on program size and running time. Give B **polynomial
length** addresses. The number of possible probes can still be
exponential. We can have all three of the following at once.

1. No standalone optimum improves on B.
2. Every standalone optimum on A achieved by a strategy within
   the description and time bounds agrees exactly on B.
3. The joint ratio is still $\Theta(q)$ for $k=\Theta(q)$.

This is a restriction on which *tests of equivalence* must pass.
DT120 uses a vast collection of different tests. Here we only
ask for transfer of costs witnessed by bounded programs. No time
bound is imposed on the solver in the joint lower bound.

**Construction.** A plan address now specifies a deterministic
program, a declared probe budget $m\le T\le P$ and a bit position.
The program controls an A decision tree. Clock it for $L$ steps.
On each private row generate only the actual path, answering
membership questions truthfully and all block bits by zero.
Stop at the clock or probe budget, at an invalid instruction,
or on termination. Record first reads of row coordinates and
list each parity block when its last distinct position is read.
This implicitly describes a row tree and leaf list of cost at
most $T$ on **every** path. Permit empty lists even everywhere.
Use length $T$ for the encoding and include the one fixed fallback
plan testing every global equality. The bounds on $T$ make this
a polynomial-time evaluator of a single probe. The dictionary
in DT118 also works, using the program and budget as plan identity.
Separate descriptions may induce identical trees on different
private rows.

The B-to-A simulation of DT118 only needs the upper bound $T$.
Conversely, if a standalone A strategy attains optimal cost $T$
within the bounds, submit its program with this budget. The
clock and truncation cannot interfere with a feasible all-miss
execution. On a hit, recover $y$ and run the original solver locally
on a canonical A representation with that label. On a miss replay
the program from the returned row path and zeros. A positive
standalone optimum below $m$ is impossible since all block replies
can be zeros at every label. The fallback covers the upper endpoint.
A budget can be supplied for each size, with no requirement that
an optimizer be efficiently discoverable. This proves the first
two claims. DT119 still applies because activation is charged
against an upper bound on every path, independently of how the
program chooses the tests.

The helper is effective as well. For example, a field of size
$m$ can use an irreducible polynomial of degree $\log_2 m$
over the binary field, found by trial division in time polynomial
in $m$. Writing the request is separate from the number of probes.
We have not bounded that writing time by the probe count.

[Finite checks](check_compact_rows.py) · [Resource comparison](../RESOURCES.md)

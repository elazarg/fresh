# Every isolated table can agree while memory differs by a linear amount

[General guide](../GENERAL.md) · [Checks](check_total_cuts.py) · [A rank law across models](three-blocks.md)

Take two total Boolean functions on the same binary stream. At every
position, write out the **entire table** with prefixes as rows and
suffixes as columns. Suppose the tables of one function can be turned
into the other's by permuting rows and columns, separately at each
position. How differently can the two functions behave?

* For deterministic exact streaming with unrestricted overwrites they
  have identical minimum widths. Count distinct rows at each cut and
  update the [residual](../what-crosses-the-cut/README.md).
* With public coins and worst-case error $1/3$, one can take three
  bits even with reversible updates, while the other needs linear
  bits even with unrestricted overwrites.
* For every fixed $k$ this gap can persist when we replace the
  two-dimensional tables by **all** tables obtained by cutting the
  input in up to $k$ places at once.

The renamings are local to the pieces of the partition. They need
not agree from one partition to the next. Requiring a single
consistent change of coordinates would be a different hypothesis.

## TM44 · Hide a computation from every small partition

Choose $r\ge2$. A slot consists of an $m$-bit string, a tag bit,
and another $m$-bit string. Interpret slots alternately in the orders

$$
   (x_1,t_1,y_1),\quad(y_2,t_2,x_2),\quad
   (x_3,t_3,y_3),\quad\ldots
$$

Call the input consistent if all $x_i$ agree and all $y_i$ agree.
For any Boolean $f$ on a pair of strings, return one iff the input is
consistent and $\bigoplus_i t_i=f(x_1,y_1)$. Inconsistent inputs
**must** return zero. Denote the function by $G_f$.

**Local equivalence.** Fewer than $r$ cuts leave some slot $j$
intact. In the piece containing it flip $t_j$ by $f(x_j,y_j)$.
This is a permutation of that piece alone, indeed an involution.
On consistent words it takes the test for $f$ to the test for
zero. On inconsistent words both tests still reject. Thus every
such partition has the same table as $G_0$, up to local bijections.
This holds for every $f$, even one with an expensive truth table.

$G_0$ uses a parity bit and two public linear fingerprints of the
vector of copy disagreements. Each fingerprint is the inner product
with an independent uniform binary mask. Each can be accumulated
by XOR as input bits arrive, including contributions from earlier
copies. For any fixed nonzero disagreement vector the chance of
passing both tests is $1/4$. Updates are permutations. A player
with a whole piece can simulate its bits and send these three
bits on, so every partition just considered also admits a cheap
one-way protocol for $G_f$.

**What a trajectory exposes.** Mark one checkpoint per slot
immediately after its tag. Fix the tags to have parity one and
copy the same $x,y$ through the word. Between checkpoints all
nonconstant input belongs to just one party, alternating between
the holder of $x$ and the holder of $y$. Simulate the machine and
send its state at each checkpoint. This computes $f(x,y)$ with
the original error in $r$ alternating messages. The same reduction
works for an arbitrary interactive protocol between the $r+1$
pieces by pooling the odd pieces and the even pieces. No restriction
on local computation or on the ability to erase is needed.

Take $f(x,y)=x\cdot y$ over $\mathbb F_2$. Let $C$ be the total
number of bits sent in any ordinary binary protocol tree, in the
worst case. Then for error $\epsilon<1/2$,
$$
              C\ \ge\ m+2\log_2(1-2\epsilon).
$$
Indeed fix the coins. Each leaf is a rectangle $A\times B$ and
the output sign may depend on the final party's input. The signed
sum against $(-1)^{x\cdot y}$ on this leaf is at most
$2^{m/2}\sqrt{|A||B|}$ in magnitude by orthogonality. Sum over at
most $2^C$ leaves using Cauchy–Schwarz and divide by $2^{2m}$.
The correlation is at most $2^{(C-m)/2}$, also after mixing. This
proves the bound. For fixed message alphabets one can substitute
the logarithm of the product of their sizes for $C$.

For $r=k+1$ this gives the claimed separation. The exact peak
for the hard function up to constant bits is $m/r+O(1)$, even
with reversibility, by TM46 below. For growing $r$ the input
length is $r(2m+1)$ and the bound is in terms of $m/r$.

## TM45 · Prescribing which partitions detect the cost

Fix $r$ checkpoints and a nonempty family $\mathcal H$ of nonempty
subsets of $[r]$. Add to **each** slot a header of
$h=\lceil\log_2|\mathcal H|\rceil$ bits naming a set $E$ by a fixed
surjection. Require identical headers, rejecting disagreements.
Only the slots in $E$ participate in the preceding copy checks
and alternating order, numbered by **selected** position. Ignore
the other payloads. Use the XOR of **all** tags. When $h=0$
there is one predefined selection. Take $f$ to be inner product.

For a subset $S$ of the marked checkpoints, cut exactly there.

1. If no $E\in\mathcal H$ lies inside $S$, the table is locally
   equivalent to that for zero. For each possible header choose an
   intact selected slot. In each intact slot consult its own header
   to decide whether to apply the flip. These operations are
   disjoint involutions even on malformed words. When the headers
   agree exactly one flip is prescribed. This reasoning works
   for arbitrary bit cuts whenever every selection has an intact slot.
2. If $E\subseteq S$, impose that selection, fixing unused payloads
   and all tags with total parity one. Pool pieces as in TM44,
   ignoring the additional boundaries inside the two parties.
   Any serial protocol must therefore send at least
   $m+2\log_2(1-2\epsilon)$ bits **on the boundaries in $E$ alone**.
   The zero task costs $h+3$ bits per boundary by fingerprinting
   both header equality and the selected copy equations with the
   first header retained. Thus for fixed $\mathcal H,r$ and large
   $m$ the tables cannot be locally equivalent.

In particular every upward-closed family of detecting partitions
on the marked cuts, excluding the empty partition and including
the full one, occurs. Use its minimal elements for $\mathcal H$.
If every minimal set has at least two elements, every single bit
cut stays cheap. The input header selects a test. This is a worst-case
requirement on all words, including words that fail the test.

## TM46 · What survives when overwriting is allowed?

Charge bits at the marked checkpoints, with free time-dependent
local transition tables. Let $b_i$ be nonnegative integer budgets.
Between checkpoints $i,i+1$ allow the machine to lose at most
$d_i$ bits, meaning that for any **fixed** intervening letters
and program at most $2^{d_i}$ reachable starting states can reach
the same ending state. One deletion of $d_i$ bits at a chosen time in
that gap is allowed. Use $d_i=0$ for reversible updates or
$d_i=\infty$ for unrestricted overwrites. Define
$$
 c_r=b_r,\qquad c_i=\min(b_i,c_{i+1}+d_i).
$$
At error $1/3$ the following are necessary up to a constant
and sufficient with additive overhead $h+3$ bits per checkpoint.
$$
                       \sum_{i\in E} c_i\ \ge\ m
                    \qquad (E\in\mathcal H).
$$
More precisely, necessity has right side $m-2\log_2 3$.
Sufficiency holds as written with budgets $b_i+h+3$ and the
same loss bounds. Peak memory in the construction is at most
$\max_i c_i+h+3$ throughout the binary stream.

**Necessity.** For fixed coins every reachable state at one cut
can be followed by the same intervening word, since the task is
total. Counting preimages backwards bounds reachable width at
cut $i$ by $2^{c_i}$. Apply the transcript bound of TM44 to each
selection, separately for these same budgets. The reachable names
can be renumbered given the public program.

**Sufficiency.** Use $h$ bits for the first header, two checks
and a tag parity bit, also used for the computed product. The
first header bits can be XORed into initially zero cells. Given
that header all consistency checks are linear, even when later
headers disagree. Their coefficients are functions of the program,
time and saved header. On consistent words checks always pass.

For each selection partition $[m]$ into consecutive slices of
sizes $s_i\le c_i$ in slot order, using zero on skipped slots.
In slot $i$ the first vector contributes its slice to the low
$s_i$ positions of a work register by XOR. At the checkpoint
the register may also contain a surviving prefix of the preceding
selected vector's slice. The second vector in slot $i$ equals
that preceding first vector on consistent words, by alternation.
Use its earlier coordinates to XOR away that surviving prefix.
Then, as its own slice arrives, add the dot product with the low
$s_i$ positions to the parity bit. The removal finishes before the
first multiplication, because the slices are disjoint and ordered.
The register now holds just the new slice and zero padding.
Skipped slots leave it alone. A selected zero-length slice still
removes the old one.

After slot $i$ truncate to the low $c_{i+1}$ bits if necessary.
This drops at most $d_i$ bits. Grow by unused zero cells if
necessary. The amount of the last slice surviving consecutive
truncations is known from the schedule and header. All operations
apart from truncations are injective even on inconsistent words,
where the mask need not cancel. A false positive requires both
fingerprints to vanish. With $d_i=0$ one may pad to peak width
and use permutations everywhere.

Thus the two extremes differ by replacing each budget by the
minimum of all its future budgets. For example with one selection
$\{1,2\}$ and budgets $(m,0)$, unrestricted overwriting suffices
up to the three extra bits. Reversibility requires increasing some
budget, and the final checkpoint alone must have at least
$m/2-O(1)$ bits. Under a uniform peak budget the two models have
the **same leading cost** $m/\min_E|E|$ for fixed $\mathcal H$.
The [earlier promised construction](promise/fractional.md) allocated
numbers of states. These total functions allocate bits.

**If the random index is charged.** For fixed $\mathcal H,r$
one can replace the public checks by evaluating the polynomial
whose coefficients are the disagreement bits at a single uniform
element of a binary field of size greater than three times the
number of coefficients. Store the point and the running sum.
The root bound gives the same error, with $O(\log(m+2))$ bits
of overhead. Updates remain reversible outside scheduled losses.
This preserves the linear peak separation from the easy task in
that model, with a logarithmic upper bound for the easy side.

[Checks](check_total_cuts.py) · [What if no two input blocks are correlated?](three-blocks.md)

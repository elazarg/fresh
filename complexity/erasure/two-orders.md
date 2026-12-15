# When two one-bit computations need linear space together

[Offline reads](offline-returns.md) · [Composition guide](../RESOURCES.md) · [Checks](check_two_orders.py)

## ER166 · The price of one common run

Each program sees the whole read-only input from the start. At
a layer it may probe one bit chosen from the current state or
make an unconditional move. A reversible layer acts by a permutation
for each input. With $b$ garbage bits allow at most $2^b$ terminal
states for each **reported** answer. Charge all layers, including
idle ones. Temporary space is unrestricted. A randomized program
is a distribution of programs with these same bounds.

There is a total Boolean task $f$ on $n=2m+3$ essential bits.
Compare two copies on the same input, up to relabeling the bits.

* Each alone takes **exactly one garbage bit** at $n$ layers for
  exact reversible computation. Two working bits suffice.
* For one relabeling giving a different answer function, the pair
  together still takes exactly one garbage bit at $n$ layers.
* For another relabeling $g$, even computing **just $f\oplus g$**
  with success $2/3$ needs $\Omega(n)$ garbage bits at
  $(1+c)n$ layers for an absolute $c>0$. This holds even for
  uniform inputs. With arbitrary overwrites the same task needs
  $\Omega(n)$ bits **at the middle layer**.
* At $2n$ layers the two exact computations fit side by side with
  two garbage bits. At $n$ layers storing the whole input suffices.

The hard relabeling exists for all large $m$ by a counting argument.
Its description is two permutations, and a finite rank test can
find one by search. [ER189](explicit-orders.md) now gives a
polynomial-time construction by a different argument.

### The task

Take three leading bits $z_1,z_2,z_3$ and two lists of $m$ bits
each. Use the order
$$
        z_1,z_2,z_3,A_1,B_1,\ldots,A_m,B_m .
$$
Mark the three leading bits and every $A$. Start with a linear
term $z_1$, then XOR the products of every marked bit with
**all** later bits. Call this $f$. Maintain the parity of marked
bits so far. On each input bit add its product with the old parity
to the answer and then update the parity, also adding the linear
term when appropriate. Each instruction is a permutation on the
two registers given the input bit. Only the last parity is garbage.

No clean $n$-layer adaptive program works. At zero, any certificate
must fix at least $m+3$ bits. The $m$ disjoint pairs $A_i B_i$
plus the three leading bits (each adjacent to every other bit)
leave an independent set of size at most $m$ in the interaction
graph. A constant face cannot contain a free quadratic edge.
Only $z_1$ is sensitive. Hence the lower bound $2C_0-s_0$ of
[ER163](offline-returns.md#er163--when-does-adaptive-addressing-save-reads)
exceeds $n$. Every bit has some interaction, so every bit matters.

Swap $z_1,z_2$. The quadratic part is unchanged. Run two answer
accumulators with the same parity register. For the pair, the
certificate bound is still $m+3$ and sensitivity at zero is two.
ER163 applies verbatim to vector outputs, since a single effective
probe must change the terminal state and clean states are indexed
by the answer. Thus the joint task also needs one garbage bit.

For the hard relabeling swap the roles of $A,B$ and permute the
two lists independently, using $z_2$ for the linear term. The
quadratic terms involving leading bits cancel in $h=f\oplus g$.
On the other variables $h$ contains both cliques, one on $A$ and
one on $B$. Its cross terms are the XOR of two ordered triangular
matrices. ER167 gives high rank across every balanced partition.
ER168 translates that into the claimed access bounds. A program
reporting both answers can be used for their XOR, at most doubling
the number of terminal states per answer.

### Where simple addition does apply

For independent total tasks on disjoint inputs, a **fixed schedule**
and the tuple of answers, the minimum terminal copies per answer
multiply at one read per bit, in any interleaving of the local
orders. Indeed residuals form a Cartesian product and each
reversible copy update in [ER1](README.md#counting-copies) acts
on only one factor. Taking maxima over the final answers therefore
also multiplies. Optimizing the local orders separately is possible
in this setting. For example, two disjoint ANDs each need two copies
for zero, so the pair needs four. Logarithms add before bit rounding.

There is also an [exact additive example with adaptive reads](#er170--one-bit-per-block-even-under-adaptive-interleaving).

## ER167 · Two triangular matrices that stay hard across all cuts

All ranks are binary. For a quadratic Boolean polynomial, the cut
matrix contains its quadratic coefficients between opposite sides.
For some absolute $\rho>0$, the hard relabeling can be chosen so
that every partition with both sides of size at least $0.4n$
has cut rank at least $\rho n$ for $h$.

**Proof.** For counting, initially choose both alternating orders
independently uniformly, respecting the two lists and the starting
color of each. Relabel afterward to put the first order in standard
form. Fix a cut $S,\bar S$. Consider the two rectangular blocks
$A_S\times B_{\bar S}$ and $A_{\bar S}\times B_S$ with $A$
as rows in both. Each is a cut submatrix up to transposition.
The cliques do not enter.

**Few cuts have low rank in both orders.** Put $r=\lfloor m/100\rfloor$.
In a single order call the cut low if both blocks have rank less
than $r$ for that order's cross terms. Write the order as
$X_1,Y_1,\ldots,X_m,Y_m$ with $X$ marked. Its cross matrix in
these coordinates is $[i\le j]$. Record each position's side
of the cut as a binary word. Changes at adjacent $X_i,Y_i$ with
the same orientation give a triangular submatrix with ones on
the diagonal. Changes at $Y_i,X_{i+1}$ with the same orientation
give a strictly triangular matrix with ones throughout one strict
triangle, of rank one less than the number of changes. In each
case rows and columns belong to one of the two blocks. Thus a
low word has at most $4r+2$ changes.

There are at most
$2\sum_{j\le4r+2}\binom{2m-1}j\le 2^{0.4m}$ such words for
large $m$, by the binary entropy bound. A low word also has
$\big||A_S|-|B_S|\big|\le 4r+2$, by counting split adjacent pairs.
For a balanced cut, the counts $a=|A_S|,b=|B_S|$ must therefore
both lie in $[m/3,2m/3]$ for large $m$ if either order is low.

At fixed counts the two words are independent and uniform among
$D=\binom ma\binom mb$ possibilities each. There are $D$ cuts
of those counts on the core. The expected number low in both
orders is at most $2^{0.8m}/D$ for these counts. Here
$D\ge2^{1.7m}$ for large $m$. Sum over the counts and at most
eight assignments of leading bits. With probability tending to
one no balanced cut is low in both.

**Cancellation is unlikely.** Fix a cut, an order and a block in
which that order has rank at least $r$. Condition on both side
words, the other order and the column labels of the chosen block.
In the chosen order, select $r$ independent row **positions** of
the block before assigning their $A$ labels. Condition also on
which labels go there and the assignment outside these positions.
A uniform permutation of $r$ independent vectors remains to be
added to $r$ fixed rows of the other matrix.

For $d=\lfloor\lambda r\rfloor$ the probability the resulting
rows span dimension at most $d$ is at most
$$
                  \binom rd\,\frac{(d+1)^{r-d}}{(r-d)!}.
$$
Indeed guess $d$ positions spanning all resulting rows, padding
if necessary. Reveal the permutation there. At each remaining
position the vector to be assigned must belong to a known translate
of that span. An affine $d$-flat contains at most $d+1$ linearly
independent vectors. Count allowed assignments against the
remaining factorial.

For a sufficiently small fixed $\lambda>0$ this probability is
less than $2^{-4m}$ for large $m$. The bound
$2^r(e(d+1)/(r-d))^{r-d}$ already suffices since $m/r\to100$.
Union bound over both orders, both blocks and at most $2^n$
cuts. This proves the claim with a fixed positive $\rho$.
The constants here are small. No practical threshold is asserted.

**Finite example.** On the 14 core bits alone use the standard
first order. In the second use the $B$ indices $5,1,4,6,7,3,2$
and the $A$ indices $3,7,4,5,2,6,1$, alternating with $B$ first.
[Enumeration](check_two_orders.py) of all 9,438 choices of a side
of size 6, 7 or 8 gives ranks 4, 5, 6, 7 with counts 148, 2,064,
6,230, 996 respectively. This illustrates the rank condition on
the core. It is separate from the asymptotic proof.

## ER168 · A cut argument when the addresses themselves are adaptive

Here is a sufficient condition for **any** sequence of quadratic
targets $h$ on $n$ bits.

1. Every cut with both sides of size at least $0.4n$ has rank
   at least $\rho n$ for some fixed $\rho>0$.
2. For each fixed $\eta>0$ the bias of $h$ on every subcube of
   dimension greater than $\eta n$ is $2^{-\Omega_\eta(n)}$.
   Bias means the absolute mean of $(-1)^h$ there.

Then for some fixed $c>0$ every adaptive program with at most
$(1+c)n$ layers and either of the following bounds has uniform
success at most $1/2+2^{-\Omega(n)}$.

* In an ordinary deterministic branching program there are at most
  $2^{cn}$ reachable states at layer $\lfloor n/2\rfloor$.
* In a reversible program there are at most $2^{cn}$ reachable
  **terminal** states, with no other space bound.

The conclusion survives arbitrary mixtures under the same bounds.
For ER166 condition 2 follows by fixing all free bits except the
larger free clique among $A,B$. There remain at least
$(\eta n-3)/2$ bits. Pair parity on $l$ bits has polar rank
$2\lfloor l/2\rfloor$, hence bias at most $2^{-\lfloor l/2\rfloor}$
even after adding any affine function, by the paired-basis calculation
in [ER161](offline-returns.md#er161--a-different-rank-controls-random-clean-computation).
Average over the fixed bits.

**Proof.** Fix a deterministic program and pad by idles. Call a
path good if it omits at most $D=\lfloor\eta n\rfloor$ variables,
for a small constant $\eta$ to be chosen. Each full transcript of
queries and answers fixes exactly its queried variables and leaves
a subcube of the others. By condition 2 all other paths together
contribute at most exponentially small absolute correlation.

A good path has at most $\lfloor cn\rfloor+D$ wasted layers,
counting idles and repeated probes. At the middle layer let $s$
be the state and $S$ the set of distinct bits already read.
Then $\lfloor n/2\rfloor-\lfloor cn\rfloor-D\le |S|\le\lfloor n/2\rfloor$.
Take $c+2\eta<0.09$. Reaching a particular $(s,S)$ is a
rectangle $P_{s,S}\times\{0,1\}^{\bar S}$, since membership can
be determined from values on $S$ alone. These rectangles are
disjoint as subsets of the whole cube.

**How many sets can one state hide?** Write $B=\lfloor cn\rfloor+2D$,
$V=\sum_{j=0}^B\binom nj$ and let $p_{s,S}$ be the conditional
probability of a good path given a nonempty middle rectangle.
If $W$ bounds the number of middle states in the ordinary case,
or terminal states in the reversible case, then
$$
                          \sum_{s,S}p_{s,S}\le W V^2.             \tag{1}
$$
The sum is deliberately unweighted.

Fix a reference word $w$ on all $n$ bits. For a middle pair
consider completions taking $w$ on $\bar S$. If any such path
is good, record the suffix layers at which the probed bit differs
from $w$. Only rereads of bits in $S$ can disagree, so there are
at most $B$ exceptions. There are at most $n$ suffix layers.

In the ordinary case, the middle state and exception positions
reconstruct the suffix queries by running forward on $w$ with
those replies flipped. In the reversible case, the **terminal**
state and exceptions suffice. At each layer invert its permutation
for $w$ or for the bitwise complement of $w$, according to the
exception flag. On the actual path this gives the right predecessor
because the layer asks at most one bit from each old state. This
reconstructs the middle state and all suffix addresses.

Let $T$ be the distinct suffix addresses. The symmetric difference
between $S$ and $\bar T$ consists of omissions and $S\cap T$.
Their total is at most $D+(\lfloor cn\rfloor+D)=B$. Thus
$W V^2$ descriptions suffice for all middle pairs admitting such
a completion for this $w$. For uniform $w$ the chance of admitting
one is at least $p_{s,S}$, by first choosing a uniform compatible
prefix. Taking expectations proves (1).

**Correlation on the remaining paths.** Discard rectangles with
$p_{s,S}<2^{-\beta n}$, losing at most $2^{-\beta n}$ good mass.
There are at most $2^{\beta n}W V^2$ remaining middle pairs.
Within one such pair let a player holding the suffix variables
$\bar S$ continue from $s$, requesting replies on $S$ from a
player holding the prefix variables. The latter knows the requested
address once it is sent. A good transcript requests at most $B$
replies, but sending the addresses separately would be too costly.

Instead guess a set $U\subseteq S$ of at most $B$ distinct
addresses and their assigned bits. The prefix side tests membership
in $P_{s,S}$ and these assignments. The other side simulates,
rejecting unless the set of old addresses actually requested is
**exactly** $U$ and the path is good, which it can tell from
$S$ and the suffix queries. Split by the reported answer. These
are disjoint rectangles covering the good paths, at most
$2^{B+1}V$ per middle pair.

Across a cut of rank $r$ a rectangle of uniform mass $a$ has
absolute signed sum divided by $2^n$ at most
$2^{-r/2}\sqrt a$. Indeed terms internal to either side only
change row or column signs. The bilinear sign matrix is a
$2^r$-point Walsh matrix with repeated rows and columns after
linear changes of basis, so its spectral norm is $2^{(n-r)/2}$.
Apply Cauchy–Schwarz to its indicator vectors. Summing over the
disjoint rectangles, even though their cuts differ, bounds the
remaining correlation by
$$
      2^{-\rho n/2}\sqrt{2^{\beta n+B+1}W V^3}.
$$
Choose positive $c,\eta,\beta$ so small that
$\beta+2c+2\eta+3H_2(c+2\eta)<\rho$, using binary entropy $H_2$
and $V\le2^{nH_2(c+2\eta)}$. All contributions are exponentially
small. Averaging over programs proves the claim.

## ER169 · How close to two visits are necessary?

At near-minimal length even the XOR needs linear space, while
two complete passes in different orders suffice with constant
space. [ER189–191](explicit-orders.md) construct explicit
orders with the rank property of ER167 and save half the
second pass on that pair. For typical orders the same saving
with sublinear working space would need a highly variable
access schedule. [ER192–195](visit-counts.md) achieve this
saving for every pair using such a schedule.

## ER170 · One bit per block even under adaptive interleaving

Use a three-bit task with five possible answers. Return a common
symbol on even parity and the whole triple on odd parity. For
$t$ disjoint blocks return the tuple of answers. With $3t$ layers
and exact reversible computation the minimum number of terminal
copies per answer in the worst case is exactly $2^t$. Thus each
block costs one garbage bit even when all addressing, memory and
updates are joint.

**Upper bound.** For one block store the first two bits, then
output the answer, keeping the first bit as a tag. For each
fixed last bit this map on the four old states is injective,
since the missing second bit is determined on even inputs.
Extend each partial injection to a permutation on padded workspace.
Run these computations separately.

**Lower bound.** Flipping any bit always changes the output.
Hence every path must read every bit, exactly once. At a given
layer every prefix reaching a given state must have read the same
set $S$. Otherwise, from two such prefixes feed the same arbitrary
replies on the remaining path. Until the first request for a
previously read bit in either history all these replies are
possible for both. Such a request is forbidden, while covering
both complements without one is impossible.

Two prefixes at this state therefore give the same result on all
common completions. In a partially read block they must agree
bit for bit. If they differ, finish that block to odd parity for
the first prefix. The other prefix gives either the even symbol
or a different odd triple.

Claim that at most $2^j$ assignments to $S$ reach the state,
where $j$ is the number of completed blocks in $S$. Induct from
the initial state. For a fixed destination, all reachable
predecessors must ask the same address. Indeed two different
addresses could be set independently to send two predecessors
to that destination on the same whole input, violating global
injectivity. For each value at this address there is at most
one predecessor, also by injectivity. If this read leaves the
block unfinished, the agreement just proved allows only one bit
value. If it completes a block, the multiplicity can at most
double. This proves the claim.

The all-even answer has $4^t$ inputs. At most $2^t$ of them can
share a terminal state. This proves the lower bound. The example
uses multiple possible answers per block, unlike the Boolean
tasks of ER166.

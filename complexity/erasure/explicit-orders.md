# Two visits, one shared order, and the cost of working memory

[ER166–170](two-orders.md) · [Check](check_explicit_orders.py)

There are two distinct questions in ER169. We can give an explicit
hard pair and also save half of the second pass on that pair with
constant memory. For most pairs a fixed schedule with sublinear
working memory needs essentially two full passes, even with error.
Charging only terminal garbage instead allows the same half-pass
saving **for every pair** in the family.

## The computation

Take $n=2m+3$ bits, three leading bits $z_1,z_2,z_3$ followed by
two lists $A,B$ of $m$ bits each. In the first order alternate $A,B$
starting with $A$. Mark the leading bits and all $A$ bits. In the
second order alternate $B,A$ with arbitrary permutations of the
lists. Mark the leading bits and all $B$ bits. Each task returns
the XOR of products of every marked bit with all later bits in its
order, plus $z_1$ in the first task or $z_2$ in the second. Write
$h$ for the XOR of the tasks. It contains $z_1+z_2$, the two
cliques of quadratic terms on $A,B$, and the cross matrix
$$
 M_{ij}=[A_i\text{ precedes } B_j\text{ in order 1}]
       +[B_j\text{ precedes } A_i\text{ in order 2}]
$$
over $\mathbb F_2$. The leading bits' quadratic terms cancel.

Programs may read one chosen bit per layer and transform their
state by any function of it and the old state. Each layer of a
reversible program must act as a permutation for each whole input.
Working memory is the maximum logarithm of the number of reachable
states at any layer. Garbage counts only the logarithm of the maximum
number of final states reporting the same answer. A fixed schedule
chooses the address at each layer independently of the input.
Randomization may mix programs subject to the given bounds.

## ER189 · An explicit answer to the rank question of ER169

For every sufficiently large $m$, there is a polynomial-time
construction fixing the $A$ order in both lists and permuting only
$B$ such that **every** cut with both sides of size at least $0.4n$
has binary cut rank $\Omega(n)$ in $h$. The cut matrix lists
quadratic coefficients between opposite sides.

Consequently the adaptive lower bounds of
[ER168](two-orders.md#er168--a-cut-argument-when-the-addresses-themselves-are-adaptive)
apply with explicit orders. For some fixed $c>0$, at $(1+c)n$
layers even constant advantage on uniform inputs requires linear
working space, or linear terminal garbage in the reversible model.
Indeed the other hypothesis there holds as before. On any subcube
of linear dimension, one free clique has linear size. Fixing the
other variables leaves pair parity plus affine terms on this clique,
of exponentially small bias by its binary polar rank.

### A graph on the gaps of one order

Use the standard first order. In the second put $B_j$ in position
$\pi(j)$ among the $B$ bits, keeping the $A$ bits in standard order.
Associate $A_i$ with edge $(i-1,i)$ of the path $P$ on vertices
$0,\ldots,m$. Associate $B_j$ with edge $(j,\pi(j)-1)$ of a second
graph $Q$. We will choose $Q$ to be a path visiting all vertices
from $m$ to $0$. Orienting any such path in that direction gives
a permutation, since the tails are $1,\ldots,m$ and the heads
are $0,\ldots,m-1$. Keep any parallel edges distinct.

The path in $P$ between the endpoints of $B_j$ has indicator
column $D_{ij}=[i\le j]+[i<\pi(j)]$. Since $M=D+\mathbf 1$,
the interaction graph on the core bits is the bipartite graph
of $D$ toggled by the complete graph. On any cut the latter
changes rank by at most **one**.

For edges $F$ of $G=P\cup Q$ write $r(F)$ for the binary incidence
rank, the sum of $k-1$ over connected components of $k$ vertices.
This follows by choosing a spanning tree in each component.
For a cut $S,T$ of the core bits the cut rank of the bipartite
graph of $D$ equals
$$
 \lambda=r(S)+r(T)-m .
$$
This is the fundamental graph identity for a binary matroid
([Oum, as stated in Proposition 3.1 of Courcelle and Oum](https://www.labri.fr/perso/courcell/Textes1/BC-Oum%282007%29.pdf#page=8),
with the additive convention adjusted). Directly, the incidence
columns in the basis $P$ are $[I\mid D]$, by summing along paths.
Thus $r(S)=|A_S|+\operatorname{rank}D[A_T,B_S]$ after eliminating
the basis columns in $S$. Add the analogous formula for $T$.
The two rectangular blocks occupy disjoint rows and columns of
the cut.

### Two orders of the same vertices

Split the vertices of $P$ into two consecutive halves. Choose $Q$
alternating between the halves, starting in the second and ending
in the first, for even vertex count. The construction below permits
$o(m)$ exceptional vertices for arbitrary sizes. It ensures that
every partition of the vertices into two sets of size at least
$m/10$ has $\Omega(m)$ crossing edges in $G$.

Here is why these two conditions suffice. Color edges by $S,T$.
Let $u$ count vertices incident with both colors and let $c_S,c_T$
count nontrivial connected components of the two colors, ignoring
isolated vertices. Counting the vertices of these components gives
$$
 \lambda=u+1-c_S-c_T.
$$
The degree is at most four. If both color classes have at least
$0.7m$ edges, each touches at least $0.35m$ vertices. Hence
$u=\Omega(m)$. Otherwise the two sets of pure vertices would
give a balanced partition on assigning mixed vertices to one side,
with all crossing edges incident to mixed vertices.

In any one color a component on $k\ge2$ vertices has at most
$2(k-1)$ edges since each path contributes at most $k-1$. Equality
requires its vertices to form an interval in **both** paths.
An interval of $P$ lying inside one half cannot be an interval of
$Q$ unless it contains an exceptional vertex. At most one component
per color can straddle the division into halves. Thus all but $o(m)$
components have deficit at least one. The sum of all deficits
$2(k-1)-\#\text{edges}$ over the two colors is $2\lambda$.
We obtain $c_S+c_T\le2\lambda+o(m)$, hence $3\lambda\ge u-o(m)$.
A balanced cut of the original $n$ bits still has at least $0.7m$
edges of each color after dropping the three leading bits for
large $m$. This proves the rank bound.

### Explicit construction of the two paths

First use $m+1=16d^2$ vertices. Take the eight-regular graph on
$(\mathbb Z/d\mathbb Z)^2$ given by
$$
 (x,y)\mapsto(x+2y+b,y),\quad (x,y)\mapsto(x,y+2x+b)
 \qquad(b=0,1)
$$
and their inverses, counting all multiplicities. Its nonconstant
eigenvalues have absolute value at most $5\sqrt2$ by
[Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65).
Take a left and a right copy with this adjacency matrix between
them. The resulting bipartite graph has second **largest**
eigenvalue at most $5\sqrt2$, since its eigenvalues are the
original ones and their negatives. Thus every vertex set $U$ of
size a fixed positive fraction away from either endpoint has
$\Omega(d^2)$ crossing edges. Apply the Laplacian to its indicator
minus its mean to get a lower bound
$(8-5\sqrt2)|U|(1-|U|/(2d^2))$.

Replace each vertex of this bipartite graph by eight consecutive
positions on $P$, first all left blocks and then all right blocks.
Give each incidence its own position, making the edges a perfect
matching between the halves. Traverse all matched pairs in any
order, always right then left, joining successive pairs to make
$Q$. Arrange for the first pair to start at $m$ and the last to
end at zero by ordering the incidences in those two blocks so
the required edges are distinct. Lexicographic choices suffice.

A balanced vertex cut with $o(m)$ crossing edges in $G$ would
split only $o(m)$ blocks by the edges of $P$. Round those blocks
to whole blocks. At most $o(m)$ matching edges change their cut
status. This would give a balanced cut of the bipartite graph with
$o(d^2)$ crossing edges, impossible.

For general $m$ take $d=\lfloor\sqrt{(m+1)/16}\rfloor$ and append
the remaining $O(\sqrt m)$ vertices to $P$. Prepend them to $Q$
in descending order. The old crossing edges remain, and any cut
under consideration still divides the old vertices in proportions
bounded away from zero. Treat the added vertices and the endpoints
of any adjacency in $Q$ that no longer alternates as exceptional.
One may use the original division into halves with all extras
in the second half.

## ER190 · Saving half the second pass

For **arbitrary** permutations in the two orders, a reversible
program can return both answers, or their XOR, in $3m+3$ layers
with one garbage bit and $m+O(1)$ working bits.

Read the lists in the order $B,A,z,B$, with $m,m,3,m$ layers
respectively.

1. Load all of $B$ by XOR into a zero register.
2. Traverse $A$ once. At each $A_i$ the terms involving that bit
   and any $B$ in each answer equal $A_i$ times a known parity
   of stored bits. Add them to the respective answers. For the
   first answer also add $A_i$ times the running parity of earlier
   $A$ bits. Then update the running parity by $A_i$. The clique
   of $B$ terms in the second answer can be added in the first
   layer of this phase, directly from the stored bits.
3. Read the three leading bits. At each, add its product with the
   XOR of the running parity and the stored $B$ parity to both
   answers, then toggle the running parity by this leading bit.
   This accounts for all leading interactions. Also add $z_1$ to
   the first answer and $z_2$ to the second on their respective reads.
4. Unload $B$ by XORing every bit back out of its cell.

Only the running parity remains as garbage. Every layer is a
permutation for each input, since answer updates use unchanged
data or the old parity, and the parity change is reversible.
For the XOR alone accumulate the combined updates into one bit.

**One garbage bit saves a linear number of reads.** For exact
computation with zero garbage even adaptive reversible programs
with unlimited working space need at least $2n-8$ layers, for
either the XOR or both answers. At zero, only $z_1,z_2$ are
sensitive. A certificate for the XOR fixes both and all but at
most two core bits, since two free bits of either clique give
a free quadratic edge. Thus $C_0\ge n-3$ for both tasks and
[ER163](offline-returns.md#er163--when-does-adaptive-addressing-save-reads)
gives $2C_0-2\ge2n-8$. Its argument applies to a tuple of answers
because a singly effective probe must change the final state.
Storing all but one bit, answering on the last, and uncomputing
the stored bits gives the clean upper bound $2n-1$.

For the explicit ER189 orders, $3m+3$ layers also suffice
with **constant working memory** and two garbage bits. Run the two
original algorithms in parallel, reading the leading bits together
and then repeating $B$ from order two, the common $A$, and $B$
from order one at each index. Each task idles on its partner's
private reads. A single accumulator also suffices for the XOR.

## ER191 · Most orders need nearly two visits with small working memory

Fix $0<\varepsilon<1$. For a uniform pair of independent permutations
of $A$ and $B$ in the second order, with probability $1-o(1)$ the
following holds for $h$. There are constants $\gamma,\xi>0$ and
an integer $K$, depending only on $\varepsilon$, such that every
fixed schedule with at most $(2-\varepsilon)n$ layers and at most
$\gamma n$ working bits has success at most
$1/2+2^{-\xi n}$ on uniform inputs. This permits arbitrary
overwrites and mixtures of such programs.

Here is a stronger version allowing adaptive addresses. Split
the layers into $K$ consecutive blocks as equally as possible.
Record **only** the set of distinct core addresses read in each
block. Call the resulting tuple $D$. The same bound holds if the
entire adaptive schedule admits at most $2^{\gamma n}$ different
tuples. In fact for any list $\mathcal L$ of at most that size,
$$
 \left|\mathbb E_x\, [D(x)\in\mathcal L]
       (-1)^{h(x)+\mathrm{answer}(x)}\right|\le 2^{-\xi n}. \tag{1}
$$
Thus constant advantage in sublinear working space would require
linear Shannon entropy of the tuple under uniform inputs, even
conditional on public coins. Indeed for each deterministic program
list the tuples of probability at least $2^{-\gamma n}$.
Every unlisted tuple contributes at least $\gamma n$ bits of
surprise, and by (1) the average unlisted probability must be
bounded below. This assertion concerns the information in the
access pattern, without any requirement to store it.

### A property of the two orders

Call the two triangular terms in $M$ individually $M_1,M_2$.
View both orders as random, assigning independent permutations
of the labels within each color in each order. Relabel afterward
to standardize the first order.

Fix $a=\varepsilon/4$ and choose a sufficiently large constant
$K$. For some $\rho>0$, with probability $1-o(1)$ **all** sets
$X$ of one color and $Y$ of the other with
$$
     |X|\ge a m/K,\qquad |\overline Y|\le 5m/K
$$
satisfy $\operatorname{rank} M[X,Y]\ge\rho m$, transposing when
needed. Here the complement is within its color. We prove this
property in two steps.

**Intervals.** Suppose the restrictions of both $M_i$ have rank
at most $r=\lfloor\delta m\rfloor$ for small $\delta>0$.
In each alternating order, split the positions of the color
of $X$ into gaps separated by elements of $Y$. Each occupied
gap gives a distinct suffix or prefix indicator on $Y$ in the
restricted matrix. The nonzero distinct indicators are independent
by nestedness, so at most $r+1$ gaps contain $X$. Within any one
gap, each extra position after the first needs an intervening
element of $\overline Y$. Hence $X$ lies in a union of at most
$r+1$ intervals containing at most $5m/K+r+1\le6m/K$ positions
of its color, in **each** order.

For fixed such position sets in the two orders the probability
that their common labels number at least $l=\lceil a m/K\rceil$
is at most
$$
 \binom{\lfloor6m/K\rfloor}{l}(6/K)^l
 \le \left(\frac{36e}{aK}\right)^l.
$$
Choose $K$ so the base is below $1/2$. The number of candidate
interval unions per order is at most
$\sum_{i\le2r+2}\binom{m+1}{i}$ by their endpoints. For sufficiently
small fixed $\delta$ its square is $2^{o_\delta(1)m+o(m)}$ with
the coefficient smaller than $a/(2K)$, by binary entropy.
A union bound for both colors rules out the simultaneous low ranks.

**Cancellation.** With high probability no submatrix of either
orientation with individual rank at least $r$ has sum rank at
most $d=\lfloor\lambda r\rfloor$ for sufficiently small fixed
$\lambda>0$. Here is the permutation argument of
[ER167](two-orders.md#er167--two-triangular-matrices-that-stay-hard-across-all-cuts)
applied to all submatrices. For fixed $X,Y$, reveal the other
order, the column labels in this order and the row positions
occupied by $X$. Select $r$ independent row positions if possible.
Reveal the assignments outside these positions. The $r$ independent
vectors are still uniformly permuted among the remaining labels
and added to fixed vectors. Guess $d$ labels whose resulting sums
span all sums, padding if necessary. Reveal those assignments.
For every remaining label, the vector assigned must be in a
fixed translate of this span, containing at most $d+1$ members
of the independent list. The probability of rank at most $d$
is therefore bounded by
$$
 \binom rd\frac{(d+1)^{r-d}}{(r-d)!}
 \le 2^r\left(\frac{e(d+1)}{r-d}\right)^{r-d}.
$$
For fixed $\delta$, take $\lambda$ sufficiently small to beat
$2^{-3m}$ for large $m$. There are at most $4\cdot 2^{2m}$
choices of subsets, orientation and order under consideration.
This proves the property with some $\rho>0$.

### What one block must accomplish

Fix a deterministic program. On paths omitting at least
$\varepsilon n/8$ core bits, partition by the full transcript.
Every transcript is a subcube with a free clique of size
$\Omega_\varepsilon(n)$, so the total absolute correlation
after summing within transcripts is $2^{-\Omega_\varepsilon(n)}$.
Membership in any specified list of tuples is fixed per transcript.

Otherwise at least $n-3-\varepsilon n/8$ distinct core bits
are read. At most $(2-\varepsilon)n$ layers are available, so
at least $3\varepsilon n/4-6$ core bits are read exactly once.
Thus for some block and one color, at least $am/K$ distinct
bits of that color are read only in that block. This conclusion
depends only on the tuple, since we now allow repetitions inside
the chosen block. Call these bits $X$ and let $Y$ consist of all
opposite-color bits absent from the block. Its length is at most
$5m/K$ for large $m$. Apply the property just proved.

For a fixed such tuple, fix all bits except $X,Y$. A player
holding $Y$ runs the prefix up to the chosen block. A player
holding $X$ runs that block. The first player then runs the
suffix. They can reject on a query outside any prescribed set
of core addresses and check equality of every block's query set
at its end. On the selected tuple neither player ever needs the
other's variables. Thus the accepted inputs split into rectangles
on $X,Y$ by the two boundary states and the answer, at most
$2^{2\gamma n+1}$ of them. Reachable state names can be indexed
separately at each boundary. Any partial simulation reaching an
unlisted state can reject.

Across this rectangle partition the target has bilinear rank
at least $\rho m$, with additional terms internal to each side.
A rectangle of relative size $p$ has absolute signed sum, divided
by the size of the full cube on $X,Y$, at most
$2^{-\rho m/2}\sqrt p$. Indeed a bilinear sign matrix of rank
parameter $r'$ reduces by invertible binary changes of coordinates
to a $2^{r'}$-point Walsh matrix with repeated rows and columns.
Internal terms change only row and column signs. The bound follows
by the spectral norm and Cauchy–Schwarz. Summing over the disjoint
rectangles gives at most $2^{-\rho m/2+\gamma n+1/2}$. Average
over the fixed bits and sum over the list of at most $2^{\gamma n}$
tuples. Choosing $\gamma<\rho/16$ proves (1) for some $\xi>0$.

### What remains of ER169

Two complete fixed passes suffice with constant memory. For typical
orders, saving a constant fraction with sublinear working memory
would have to exploit input-dependent addressing with linearly
many bits of variation already visible in a constant number of
sets. [ER192–195](visit-counts.md) now give a matching
adaptive saving of half a pass for every pair and show
how much variation remains even in total visit counts.
ER189 also gives a warning
about possible lower bounds. Linear rank across every balanced cut
alone is consistent with saving half the second pass at constant
working memory.

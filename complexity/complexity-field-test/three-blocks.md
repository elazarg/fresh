# What survives a change of machine?

[Previous separation](total-cuts.md) · [Executable algebra](check_three_blocks.py) · [Literature](../LITERATURE.md#streams-and-promises)

Three parties have binary vectors $x,y,z$ of length $n$. The
first also has bit $s$, the last has bit $t$. For any binary
$n\times n$ matrix $M$, the required answer is
$$
       [z=x+y]\ [s+t=x^{\mathsf T}My].
$$
Arithmetic inside brackets is over $\mathbb F_2$. This is a
**total** Boolean function. Any input violating the first equation
must return zero. The second equation becomes harder to evaluate
when the order of its arguments matters. Put
$$
                r=\tfrac12\operatorname{rank}(M+M^{\mathsf T}).
$$

| Model, worst-case error $1/3$, public coins | Optimal cost |
|---|---|
| Either single boundary between the three blocks, by itself | $O(1)$ bits |
| Arbitrary interactive communication, total bits on a shared transcript | $r+O(1)$ |
| Visit the three blocks in order, memory in bits | $r/2+O(1)$ |
| Any fixed itinerary through all three blocks with $q$ changes of block | $r/q+O(1)$ bits of memory |

In the last two rows a visit can apply an arbitrary transition
depending on the whole current block. The bounds hold with or
without requiring permutations. The constants do not grow with
the itinerary. [TM50](#tm50--a-binary-stream-with-identical-cut-tables)
also realizes the one-visit-per-block result reading **one bit at a time**
for an explicit sequence of matrices. The one-cut protocols and the
streaming protocols below charge every transmitted or retained bit.
Local computation, the public clock and the random program are free.

## TM47 · The part of a bilinear form that three parties must communicate

At either single boundary one side knows two vectors. It can
reconstruct the missing one under the first equation. Flipping
the tag on that side by the resulting bilinear bit turns the
whole table into the table for $M=0$. The transformation is a
bijection, preserving rejection on inconsistent words. Two
linear fingerprints check $x+y+z=0$ with error $1/4$ and a parity
bit handles the tags.

A symmetric matrix $S$ also costs constant communication across
**both** boundaries. Use the following function into $\mathbb Z/4$,
taking bits as integers inside it.
$$
 Q_S(x)=\sum_i S_{ii}x_i+2\sum_{i<j} S_{ij}x_ix_j\pmod4 .
$$
Then $Q_S(x)+Q_S(y)-Q_S(x+y)=2x^{\mathsf T}Sy\bmod4$.
The diagonal uses the carry of adding two bits. The off-diagonal
part follows by expansion modulo two. Each party adds its own
contribution to a two-bit register, using $z$ for $x+y$. Check
the first equation separately.

The alternating form $M+M^{\mathsf T}$ has a basis of $r$ paired
directions and a radical. To see this, take any pair with value
one, split off its two-dimensional span by subtracting its pairings
from every other vector, and recurse on the orthogonal complement.
Hence in suitable linear coordinates $(a,b,w)$ of lengths
$(r,r,n-2r)$ we have
$$
       x^{\mathsf T}My=b(x)\cdot a(y)+x^{\mathsf T}Sy
$$
for some symmetric $S$, since the two sides have the same
symmetrization before adding $S$. Sending $b(x)$ to the middle
party and accumulating the checks, tags and local corrections
costs $r+O(1)$ total bits.

## TM48 · A lower bound even with interaction

Use the distribution with $x,y$ independent uniform, $z=x+y$,
$s=0,t=1$. The required answer is the bilinear bit. **Every pair
of vector blocks is independent**, yet the three together carry
an obstruction. The distribution is only for the lower bound.

Write $D=2^r$. For functions $A,B,C$ on binary vectors, with
norms under uniform probability,
$$
 \left|\mathbb E_{x,y} A(x)B(y)C(x+y)(-1)^{x^{\mathsf T}My}\right|
 \ \le\ D^{-1/2}\|A\|_2\|B\|_2\|C\|_2 . \tag{1}
$$
The symmetric part factors into local phases
$i^{Q_S(x)},i^{Q_S(y)},i^{-Q_S(z)}$ and does not affect norms.
First omit the radical $w$. Define signed permutation matrices
on $D$ basis vectors indexed by $u\in\mathbb F_2^r$ by
$$
             P_{a,b} e_u=(-1)^{b\cdot u} e_{u+a}.
$$
Their products satisfy $P_xP_y=(-1)^{b(x)\cdot a(y)}P_{x+y}$.
The matrices are orthogonal in Frobenius inner product with squared
norm $D$, by disjoint shifts or character orthogonality. Thus
$\widehat A=\mathbb E_x A(x)P_x$ has Frobenius norm
$\|A\|_2/\sqrt D$. The expectation in (1) after removing local
phases is
$$
        D\,\operatorname{tr}(\widehat A\widehat B\widehat C^{\mathsf T}).
$$
Indeed exactly one of the $D^2$ choices of the third index contributes
a trace of magnitude $D$. Bounding the trace by the product of
Frobenius norms proves (1). For a radical, condition on its two
independent inputs first. Average the bound on slices using
$\mathbb E_{u,v} f(u)g(v)h(u+v)\le\|f\|_2\|g\|_2\|h\|_2$
for nonnegative functions, by Cauchy–Schwarz and independence.

Fix all coins of an interactive binary protocol. Each leaf restricts
the three inputs to a box $U\times V\times W$. A local output sign
can be absorbed into that player's indicator. By (1) its contribution
to correlation is at most
$$
               2^{-r/2}\sqrt{\mu(U)\mu(V)\mu(W)},
$$
where $\mu$ is uniform on each vector space. These **product**
masses sum to one, since the leaves partition the full cube even
though the hard distribution lives on a slice. Cauchy–Schwarz
over $L$ leaves gives correlation at most $\sqrt{L/2^r}$. Mixing
the programs keeps this bound. Success $1-\epsilon$ therefore needs
$$
                \log_2 L\ge r+2\log_2(1-2\epsilon).
$$
This proves the total communication lower bound. It applies to
any number of rounds with protocol-tree communication accounting.
A computation passing $b_i$ bits at changes of block also satisfies
$\sum_i b_i\ge r+2\log_2(1-2\epsilon)$ by sending its state.

## TM49 · Reversible reuse on any itinerary

Collapse consecutive visits to the same block. Let $p_0,\ldots,p_q$
be the resulting schedule of names $X,Y,Z$, each appearing at least
once. Write $v_X=x,v_Y=y,v_Z=z$. A machine that keeps $B$ bits
induces a protocol with at most $2^{qB}$ leaves, irrespective of
erasure. The matching reversible construction uses $\lceil r/q\rceil$
data bits plus a constant, with one register reused many times.
It never needs to clear that register.

Partition the $r$ paired coordinates into lanes of at most $q$
coordinates each. For a lane of length $l$, use transitions
$j=1,\ldots,l$ between consecutive visits. In this lane keep
one bit $R$ initially zero. For edge $i$ add $b_i(v_{p_{i-1}})$
to $R$ at departure. At arrival $j$, add $R\,L_j(v_{p_j})$ to
the answer parity, where the linear forms $L_j$ will be chosen
below. Process arrivals before departures. These operations
are reversible given the local input. Their total contribution is
$$
        \sum_{i\le j} b_i(v_{p_{i-1}})\,L_j(v_{p_j}).
$$

On $z=x+y$, terms whose two block names agree depend on one
block alone. For distinct names, the product of forms $b$ on one
and $L$ on the other equals $b(x)L(y)$ up to a sum of three
local functions. Substituting $z=x+y$ reduces this to exchanging
$x,y$, which is allowed since
$$
 b(x)L(y)+b(y)L(x)=b(x)L(x)+b(y)L(y)+b(z)L(z).
$$
So the coefficient of $b_i(x)$, modulo local corrections, is
$\sum_{j\ge i} [p_{i-1}\ne p_j]L_j(y)$. The matrix is upper
triangular with ones on the diagonal. Solve backwards to make
these forms exactly $a_i$. The unwanted products of earlier
contents with later queries have now all been accounted for.

Accumulate local correction parities, tags, fingerprints and the
symmetric term of TM47 on the first visit to each respective block.
This costs constant space, even with arbitrarily many visits.
On inconsistent inputs only a fingerprint collision can cause an
error. Thus even unlimited overwriting cannot improve the leading
memory beyond what this reversible program achieves. For example,
$p$ complete forward scans have $q=3p-1$. This conclusion is
about whole-block updates. A gate bound or bit-by-bit access
inside the block would need additional analysis.

## TM50 · A binary stream with identical cut tables

Here is a bit-by-bit implementation for a single scan. Use
$x=(a,b)$, $y=(c,d)$, $z=(e,f)$ with all six strings of length
$r$, and $x^{\mathsf T}My=b\cdot c$. Read in order
$$
                     s,\ a,\ b,\ c,\ d,\ e,\ f,\ t .
$$
Compare with the function using zero in place of $b\cdot c$.
**Every bit cut has isomorphic tables.** Before $c$, the suffix
knows $b=d+f$ on consistent words and can flip $t$. After $c$
the prefix can flip $s$ using $b,c$. Inside $c$, use the prefix
to flip $s$ by the partial dot product and the suffix to flip
$t$ by the rest using $d+f$. Each permutation leaves the first
equation untouched. This argument includes cuts in both outer
blocks.

For even $r$, split each string into halves denoted $L,R$.
Keep $r/2$ bits $U$ and a parity accumulator. Load $U=b_L$
by XOR, then add $b_L\cdot b_R$ to the parity. On $c_L$ add
$U\cdot c_L$. XOR $c_R$ into $U$. On $d_R$ and $f_R$ add
$U\cdot d_R$ and $U\cdot f_R$. On consistent inputs their sum is
$(b_L+c_R)\cdot b_R$. This cancels the extra $b_L\cdot b_R$
and supplies $c_R\cdot b_R$. Include the tags and two fingerprints
of $x+y+z$ as before. All updates are permutations bit by bit.
Pad odd $r$ with a known zero coordinate. Together with TM48
this gives $r/2+O(1)$ bits versus at most three for the other task.

## TM51 · Which local tests have to agree across cuts?

[TM44](total-cuts.md) hides a large difference from every fixed
number of simultaneous cuts. Here even pairwise independence of
the input blocks under a hard distribution fails to prevent it.
A general question remains. [TM52–53](extra-visit.md) show that interaction can save an exponential
factor for general tasks with isomorphic single-cut tables.
For a finite group supplied in three
pieces, ask whether $XY=Z$. When does the optimum interactive
communication cost agree, up to constant factors, with twice the
memory needed for a reversible one-visit computation in that order?

The family above with an extra central tag per vector and law
$(x,s)(y,u)=(x+y,s+u+x^{\mathsf T}My)$ is one positive case.
An extra middle tag is absorbed into the parity, and fixing it
to zero recovers TM48. Compare [Gowers and Viola](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2022.80)
on three-party group products. Their general interactive model
allows the parties to exchange information before choosing how to
encode their vectors. Which groups actually need that freedom?

[TM54–56](group-powers.md) give a square-root lower bound for
three-party multiplication on direct powers of a nonabelian group.

[Checks](check_three_blocks.py) · [One extra visit](extra-visit.md) · [Current questions](../FRONTIERS.md)

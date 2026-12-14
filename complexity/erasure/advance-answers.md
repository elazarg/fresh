# What if only one of the possible questions will be asked?

[Erasure](README.md) · [The two budgets](spending-loss.md) · [Exact cuts](compatible-cuts.md) · [Checks](check_advance_answers.py)

A computation will receive $s$ bits between two memory limits.
There are $2^s$ possible words. Storing an answer for **every**
word before any bits arrive seems wasteful. Could the computation
still need that much memory **after** it has seen the word?

Yes. In a finite causal display model it can have to carry
essentially that entire table past the second checkpoint.
The earlier encoding has merged histories that make the same
question mean different things. The machine knows which word
arrived. It has lost the information needed to specialize its
answer further.

Here are the sharp worst-case exponents. Fix $s$ and use the
audit length and positive tolerances in the theorem below.
Memory in states is width. Memory in bits is its base-two logarithm
rounded up. Each budget in isolation allows the same small loss.
When combined, the budgets are allowed **twice** that loss.

| Separation $s$ | Later width in isolation | Necessary later width in the worst case with earlier optimum | Leading multiplier in bits |
|---:|---:|---:|---:|
| 1 | $q$ | $q^{2-o(1)}$ | 2 |
| 2 | $q$ | $q^{4-o(1)}$ | 4 |
| 3 | $q$ | $q^{8-o(1)}$ | 8 |

The exponents are attained along families as $q$ grows.
The construction has full support and the display works on
every input. The lower bound uses a sufficiently long **fixed**
audit horizon. We do not yet have the same result for no
additional audit letters.

## ER186 · A finite upper bound with any positive slack

Use [ER176](correlated-streams.md). A deterministic machine
displays every incoming bit. Its full persistent state is
charged, time is public and it finishes by clearing the state.
The excess is the total uncertainty about the predecessor given
the new state and the arriving bit plus $h$ extra bits, summed
over all updates including cleanup, minus the entropy of the
source. Only the auditor gets the extra bits. See
[ER180](compatible-cuts.md#equality-in-the-entropy-bound) for
the equivalent prediction formula.

At ticks $t$ and $t+s$ take the **separate** minimum numbers
of states $w$ and $q$ at excess at most $\epsilon$ over the
whole run. In each optimization all other times have unrestricted
memory. Let $k$ be the minimum width at $t+s$ under the budget
$w$ at $t$ and joint excess at most $\epsilon+\delta$.

**Theorem.** For every binary source, $h\ge0$, $s\ge1$ and
$\delta>0$, putting $d=2^s$,

$$
        k\le \min\{dw,\ C_{s,h,\delta}q^d\}.
$$

In particular, taking $\delta=\epsilon>0$ answers the boundedness
question in [ER184](spending-loss.md#why-the-tolerance-matters).
There, with exactly zero slack, even $q=2$ permitted an unbounded
conflict. Here any fixed positive slack bounds it independently
of the source and its length.

### What two checkpoints cost exactly

Write $P$ for the prefix through $t$. Denote the first $s+h$
bits after it by $U$. Split the **same** word in two ways,

$$
      U=YZ=XB,\qquad |Y|=|B|=h,\qquad |X|=|Z|=s.
$$

Pad with constants at the end if necessary. Write $W$ for
the rest of the stream. Choose display-respecting states
$S=S(P)$ and $R=R(S,X)$ at the two checkpoints. For these
maps the minimum excess is exactly

$$
 I(P;Z\mid S,Y)+I(P,X;W\mid R,B).                         \tag{1}
$$

Keep the whole prefix before the first checkpoint, then keep
$S$ with all subsequent bits until the second, and from there
keep $R$ with every following bit. Any machine with these maps
can be simulated from that information. Thus no other one can
lower any term of the prediction formula. Summing the terms for
$Z$ and $W$ separately gives (1) by the chain rule. In particular
with only the second checkpoint constrained, its optimum state
$Q(P,X)$ has $I(P,X;W\mid Q,B)\le\epsilon$.

### Two ways to use the earlier budget

With the first budget alone use the minimizing state, then
retain it and the next $s$ bits. This costs $dw$ at most at
the next checkpoint. The whole excess stays within $\epsilon$.

Alternatively store all $d$ answers $Q(P,x)$, one for each
word $x$, plus the current display and a small table.
For each $y$ quantize the law $p$ of $Z$ given $P,y$ by
recording the integers $\lfloor M p_z\rfloor$ for all $z$.
Use an arbitrary distribution when the conditioning is
impossible. Normalize the integers after adding one to each.
The resulting distribution $r$ satisfies
$r_z\ge M p_z/(M+d)$, so $D_2(p\Vert r)\le\log_2(1+d/M)$
in bits. Take $M=\lceil d/(2^\delta-1)\rceil$.
The first term of (1) is at most $\delta$, because the
conditional law given $S,Y$ minimizes expected log loss.
After seeing $X$ keep just $Q(P,X)$. This respects the
second budget $q$. It costs at most

$$
                    2(M+1)^{d2^h}q^d
$$

at the first checkpoint. If that fits, use it. If it
doesn't, the first construction gives the claimed bound
with $C_{s,h,\delta}=2d(M+1)^{d2^h}$.

## ER187 · The table exponent is necessary

**Theorem.** Fix $s\ge1$, $d=2^s$, $h\ge 2s$ and
$0<\epsilon\le 1/(16d^3)$. For any $0<\delta\le\epsilon$
there are arbitrarily long full-support binary sources with

$$
        k\ \ge\ q^d\,2^{-O_{s,h,\epsilon}(\sqrt{\log_2 q})},
        \qquad q\longrightarrow\infty .
$$

In this bound use the separate optima at $\epsilon$ and
the joint allowance $\epsilon+\delta$. The exponent follows
from ER186 with slack $\epsilon$ for the lower-bound examples.
The upper bound for a smaller fixed slack still applies.
For $s=1,h=2$ this improves the earlier exponent $3/2$
from [ER182](compatible-cuts.md#er182--a-gap-with-full-support-and-a-fixed-error-allowance).

### The obstruction in two dimensions

Take two integer vectors $a_0,a_1$ with their squared lengths
and inner product fixed. Put $b_0=a_0+a_1$ and $b_1=a_0-a_1$.
There are four types of histories. Type $(i,j)$ has to produce
$a_i$ on one request or $b_j$ on the other. The auditor will
know $i$ or $j$, respectively. Every pair $(a_i,b_j)$
determines the original two vectors.

At the earlier minimum almost every state must serve all
four types. Could a state pair up the four histories from
**different** vector pairs, so that only a few combinations
of $a_0,a_1$ have to be remembered after the first request?
No. All four cross inner products are prescribed, as are
all four lengths. They determine the quantity

$$
       \|b_0-a_0-a_1\|^2+\|b_1-a_0+a_1\|^2
$$

even for a proposed recombination. The missing inner product
between the $a$ vectors cancels. This sum has to be zero.
Consequently all four histories came from the same pair.
On the first request the later state has to support **both**
decodings, one for each possible audit bit.

### Preparing many rigid sets of answers

Here is the construction for any $d=2^s$. Let $l$ grow,
put $m=2^l$ and start with arbitrary $d$ vectors
$A=(a_0,\ldots,a_{d-1})$, each in $\{0,\ldots,m-1\}^l$.
Keep a largest class having the same Gram matrix, the
matrix of all pairwise inner products. Each entry takes
at most $1+lm^2$ values. Trim to a power of two $N$ so that

$$
      N\ge \frac{m^{dl}}{2(1+lm^2)^{d(d+1)/2}}
             = 2^{dl^2-O_d(l)} .
$$

This pigeonhole step is related to the fixed-radius device in
[Behrend's construction](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/).
We fix all inner products to control recombinations of several
different projections.

Index rows and columns by the $s$-bit strings in numeric
order. Use the sign matrix $H_{ji}=(-1)^{j\cdot i}$, so that
$H^\top H=dI$. Define $b_j=\sum_i H_{ji}a_i$.
If $d>2$, add $d-2$ common vectors $c_2,\ldots,c_{d-1}$,
each a fixed integer linear combination of the $a_i$, such
that **every** list

$$
                    a_i,\ b_j,\ c_2,\ldots,c_{d-1}          \tag{2}
$$

determines $A$. Indeed the unit row and sign row in each
pair are independent. Extend all pairs at once, choosing
each new coefficient row outside the finitely many current
proper spans. An integer row of the form $(1,z,\ldots,z^{d-1})$
works for some integer $z$, since each excluded span forbids
only finitely many values. All coefficients depend only on $d$.

All these vectors have integer entries bounded in magnitude
by $C_d m$. A common answer alphabet of size
$D=(2C_dm+1)^l=2^{l^2+O_d(l)}$ suffices.

### Why the answers cannot be recombined

Suppose each of the $d^2$ lists (2) made from some proposed
vectors $a'_i,b'_j,c'_x$ is individually realizable by one
of the retained arrays. The realizing array may initially
depend on $(i,j)$. Nevertheless

$$
\begin{aligned}
  \sum_j\left\|b'_j-\sum_i H_{ji}a'_i\right\|^2
   &=\sum_j\|b'_j\|^2+d\sum_i\|a'_i\|^2\\
   &\quad-2\sum_{i,j}H_{ji}\langle b'_j,a'_i\rangle=0.
\end{aligned}
$$

Each term on the right is fixed by individual realizability
and the common Gram matrix. They sum to zero on any original
array. Hence $b'=Ha'$. For $d>2$ consider the difference
between each $c'_x$ and its prescribed combination of the
$a'_i$. Its squared length uses the inner products among the
$a'_i$, which are recovered from the fixed cross products
by $a'=H^\top b'/d$. The inner products with $c'_x$ and its
own length are fixed by (2). Thus this difference also has
squared length zero. By invertibility of every list, all
realizations are the same retained array.

### The stream and the two individual costs

First use a source with some impossible strings. Choose the
retained array $A$ uniformly and independently choose a
uniform type $(i,j)\in[d]^2$, using zero-based indices.
Display their fixed-length binary encodings followed by a
constant zero at tick $t$. Next display an independent uniform
$s$-bit word $X$. The first $h$ bits following $t$ consist
of $X$, an $s$-bit index and zeros as needed. The following
$s$ bits $Z$ are zeros. Finally encode a single answer $W$
of the common alphabet in binary.

| Request $X$ | Index in the audit block | Answer $W$ |
|---|---|---|
| 0 | $i$ | $a_i$ |
| 1 | $j$ | $b_j$ |
| $x\ge2$ | 0 | $c_x$ |

At $t$ the array alone works, using $N+1$ states including
the unused display. The auditor has the request and index.
Separately at $t+s$ store the actual answer plus the current
display, using at most $2D$ states. The machine can compute
it from the original prefix and $X$ when the earlier budget
is removed. Both witnesses have zero excess by (1).

### Small excess still forces almost all identifications

Consider any joint implementation with at most $N+1$ states
at $t$ and excess at most $3\epsilon$ on this source. At most
$N$ states $S$ are used at $t$ since the other display must
also be possible on arbitrary inputs. By the cut inequality
in [ER182](compatible-cuts.md#a-prediction-inequality-at-every-cut),
the conditional entropy of $W$ from $S$ and the first audit
block is at most $3\epsilon$. Indeed $W$ is deterministic
from the prefix and that block. The corresponding conditional
entropy from the later state $R$ and its block $B$ is also at
most $3\epsilon$. Use a most likely decoder at each cut.
Both have average error at most $3\epsilon$, since entropy
in bits dominates one minus the largest probability.

Call an array and type pair good if both decoders succeed
on **all** $d$ requests. The total number of bad pairs is
at most $6\epsilon d^3 N$, by summing over requests and
types. At a fixed type, good arrays go to distinct earlier
states because decoding all requests recovers (2). Therefore
the images of the good arrays for the $d^2$ types have at
least $N-6\epsilon d^3 N\ge N/2$ states in common. This is
a union bound on the missing states inside a common set of
$N$ available names.

At every such common state the first decoder assigns a
single value to each $a_i,b_j,c_x$, since the extra index
it sees is only the specified one. Every list is realizable,
so the rigidity calculation shows all types there represent
the **same array**. Distinct common states represent distinct
arrays, by taking one fixed type. Now feed the particular
word $X=0$. The resulting $R$ depends only on $S$ and that
word. Supplying all possible indices to the later decoder
recovers every $a_i$, hence the entire array. The second
checkpoint therefore requires at least $N/2$ states. This
is a counting argument, with no ability to query the actual
auditor during the computation.

### Full support and exponent

Mix in independent fair words with positive dyadic weight
$\rho$ small enough that $\rho n+(n+1)h_2(\rho)<\epsilon/2$,
where $n$ is the stream length. By [the mixture estimate](compatible-cuts.md#giving-all-words-positive-probability)
this changes every machine's excess by at most $\epsilon/2$.
Thus $w\le N+1$, $q\le2D$, and any joint implementation at
allowance $2\epsilon$ on the mixture obeys the previous lower
bound. Every transition is defined on all strings.

At that allowance ER186 gives $N/2\le C_{s,h,\epsilon}q^d$,
so $\log_2 q=l^2+O_{s,h,\epsilon}(l)$. Comparing $N/2$
with $(2D)^d$ proves the asserted lower bound. The same
lower bound survives any smaller positive slack. The constants
and the construction depend on the fixed separation. Uniform
lower bounds on conditional probabilities are not assumed.

### What can still change the exponent?

At fixed positive slack and a shorter audit, especially $h=0$,
does the optimal exponent decrease? The upper bound has
no need for the auditor to see the request and the index
together. The lower bound uses precisely that resource.
Even with the longer audit it is open here whether a constant
multiple of $q^{2^s}$ can be forced.

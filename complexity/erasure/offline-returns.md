# What can an offline reversible computation buy by reading again?

[One-pass counting](README.md#counting-copies) · [Checks](check_offline_returns.py) · [Communication without an online order](../complexity-field-test/group-powers.md)

Fix a **total** Boolean function on $n$ essential input bits.
The whole input is available read-only from the start. An instruction
chooses a position according to a fixed schedule and applies one of
two permutations to the work register depending on that bit. Positions
can occur in any order and arbitrarily often. The program, schedule
and clock are free. Charge the number of input reads, allow arbitrary
finite workspace and ask for **one final answer**. No intermediate
outputs or online decisions are required. A clean computation ends
in the canonical state for its answer. With $b$ garbage bits up to
$2^b$ final states per answer are allowed.

For example, output the parity of the number of pairs of ones,
$\bigoplus_{i<j}x_i x_j$.
With one leftover bit, one read per input suffices. With none, even
unlimited temporary space requires $2n-1$ reads for $n\ge2$.

## ER158 · When the same return must work for two paths

In the rooted transport theorem
[`existsUnique_section_of_base_fixed_of_injective_returns`](https://github.com/elazarg/multitubes/blob/main/Maths/Multitubes/Exact.lean)
a root value fixed on every loop gives the same value along any two
outward paths to a vertex, provided there is an injective return.
Append the same return and cancel it. In computation, the common
tail of a schedule plays that role when it acts by the **same
injective map** on both histories. Identical answers to all its
reads suffice. A new query to an old bit can invalidate the
cancellation. Two equal public answers also need not be equal
terminal states.

Draw each input's closed interval from first to last read, a point
for one read. Put an edge $ij$ in the interaction graph if
$\Delta_i\Delta_j f$ is nonzero somewhere, using XOR differences.
Equivalently some squarefree monomial in the unique multilinear
polynomial for $f$ over $\mathbb F_2$ contains both variables.

**A schedule reading every bit admits an exact clean computation iff
each interacting pair has intersecting intervals.**

For necessity, separate two disjoint intervals by a cut, with $i$
on the left and $j$ on the right. Fix all other bits. The two values
of $i$ lead to equal or different states at the cut, independently of
$j$. For either choice of $j$ the common suffix acts injectively.
Thus the two final states agree for both choices of $j$ or for
neither. Cleanliness and Boolean output identify this comparison
with $\Delta_i f$. Hence $\Delta_j\Delta_i f=0$.

For example, on inputs $00,10,01,11$ the AND function would need to
merge the states reached by first bits 0 and 1 when the second bit
is 0 and keep them distinct when it is 1. An injective step can
only preserve their original equality relation. Reading the first
bit again permits the three instructions `load x, add xy, clear x`.

For sufficiency, the variables of any monomial have a common tick
since pairwise intersecting intervals on a line intersect jointly.
Assign the term to such a tick. XOR each repeated variable into a
zero cell at its first read and XOR it away at its last read.
At a tick evaluate the assigned terms after loading and before
unloading, using the incoming bit directly for a singleton. XOR
their values into the output accumulator. These are permutations
even on states outside the intended computation. Constants can be
added to the initial accumulator. A cell can be reused after its
interval ends. The number of simultaneously live repeated variables
plus one bit suffices.

This also characterizes the **part** that has to be reversible.
In the necessity proof only the two reachable cut states have to
remain distinguishable under each fixed suffix. Injectivity outside
those comparisons is irrelevant.

## ER159 · The exact read cost is a vertex cover

If $G_f$ is the interaction graph and $\tau$ the minimum vertex
cover size, then the optimum number of reads is
$$
                        n+\tau(G_f).
$$
Two singleton intervals cannot meet, so the repeated variables must
cover the edges. Conversely read a minimum cover, then all remaining
bits once each, then the cover again. ER158 applies. Requiring exact
cleanup makes the optimum computable from pair interactions even
when the truth table involves much higher degrees.

For a quadratic polynomial, the graph is just the graph of its
quadratic terms. Thus even deciding the optimum read budget given
a sparse quadratic polynomial is as hard as vertex cover. One can
add linear terms for isolated vertices. The schedule and the graph
give a polynomial-size certificate in that representation.

## ER160 · Allowing garbage reduces exactly to one-pass problems

Let $R$ be a set of bits to repeat, $S$ its complement and $\pi$
an ordering of $S$. Fix $x_R=u$. Write $m_y(u,\pi)$ for the
minimum required terminal copies of output $y$ for the resulting
one-pass function in order $\pi$. These are the simultaneous
per-output minima of [ER1](README.md#counting-copies). With
at most $n+k$ reads the minimum worst-case number of terminal
states per output is exactly
$$
          \min_{|R|\le k,\,\pi}\ \max_{u,y}\ m_y(u,\pi).                 \tag{1}
$$

Indeed fixing the repeated inputs in any program leaves one pass
over the singletons, interspersed with fixed permutations. Conversely
store $R$ first and run the appropriate one-pass program controlled
by its values. Pad all programs to common working width. While $R$
is still available, a permutation controlled by $u$ renames each
reachable terminal state to its common output and copy index with
all other work cells zero. Such a permutation exists by extending
the partial injection. Reread $R$ to clear it. This proves (1),
including the assertion that **third reads never help** at this
objective. Peak workspace and gate cost can change in the
transformation.

### A linear-algebra shortcut for quadratic functions

For any order of $S$, take the strictly upper triangular array of
quadratic coefficients. Let $g$ be the smallest rank of a completion
with diagonal and lower triangle free, over $\mathbb F_2$. Then the
required number of garbage bits for these $R,\pi$ is between
$\max(0,g-1)$ and $g$, independently of the fixed linear terms.

At row $i$ consider the columns strictly after $i$. Count a gain if
the specified row on these columns lies outside the span of the
preceding rows restricted to those same columns. The number of
gains is $g$. Every gain forces a rank increase in any completion.
Otherwise choose a witnessing linear combination of completed
earlier rows as the entire new row. This is the triangular minimum
rank calculation discussed in the [literature notes](../LITERATURE.md).

At a gain the two possible bit values produce disjoint families of
future residuals. Their linear coefficients are in disjoint cosets
of that earlier span, with a common offset from linear terms. Thus
the total number of reachable states at least doubles by injectivity
on each letter. Elsewhere it never decreases. At the end at least
$2^g$ states are needed. For the other direction factor a completion
as $U V^{\mathsf T}$ with $g$ columns. Maintain
$\sum_{j<i}x_j U_j$ and a parity bit. On bit $x_i$ add its product
with the dot product of that sum and $V_i$, add the linear term,
then translate the sum by $x_i U_i$. This uses $g$ garbage bits.

**Two opposite examples.**

* For $\sum_{j=1}^m x_j y_j$ on $n=2m$ bits the exact read cost
  with $b$ garbage bits is $2m+\max(0,m-b)$. Every matching edge
  with two singleton endpoints forces a gain at its first endpoint
  in any order. Fix all second endpoints and all repeated inputs to
  zero. Vary the first endpoints. The same doubling argument still
  works on these prefixes since the original machine must also
  handle the alternative suffixes. All these inputs finish at zero,
  so one needs a garbage bit per such edge. Repeating one endpoint
  on each of $\max(0,m-b)$ edges suffices, storing the first
  endpoints on the remaining edges.
* For $\sum_{i<j}x_i x_j$ the graph is complete. Clean computation
  costs $2n-1$ reads. With one leftover bit count the ones modulo
  four. The high bit is the answer, since $\binom{w}{2}\bmod 2$
  depends on $w\bmod4$ in precisely this way. This uses $n$ reads.

## ER161 · A different rank controls random clean computation

Require every deterministic program in the mixture to end cleanly
for its **reported** bit, even when wrong. Each schedule must read
all $n$ positions and may take up to $k$ extra reads. The program,
including its schedule, is sampled independently of the input.
For a quadratic $f$ let $A$ be its symmetric zero-diagonal interaction
matrix and put
$$
     r_k=\tfrac12\min_{|R|\le k}\operatorname{rank}_{\mathbb F_2}
                                   A_{\bar R,\bar R}.
$$
Then optimal worst-input success is exactly
$$
                        \tfrac12(1+2^{-r_k}).                          \tag{2}
$$
The coverage requirement is explicit. A randomized program that
omits inputs altogether is outside (2).

Fix a program and its repeated set. On every slice fixing that set
the reported function is affine on the remaining variables by ER158.
For a quadratic $q$ on those variables with polar rank $2r$, the
largest absolute correlation of $(-1)^q$ with an affine sign is
$2^{-r}$ under uniform inputs. In a paired basis, as in
[TM47](../complexity-field-test/three-blocks.md), the polynomial
is a sum of $r$ disjoint products plus affine terms. Each product
has all four normalized Fourier coefficients of magnitude $1/2$.
This proves the upper bound by averaging over inputs and programs.

For attainment choose a minimizing $R$. Write the target as $q$
on the singleton bits plus terms involving a repeated bit. The
latter terms can all be evaluated cleanly using the cover schedule
since the function is quadratic. Choose an affine approximation
to $q$ of maximal positive correlation. Shift its argument by a
uniform vector $z$ and add $q(x+z)+q(x)$, which is affine in $x$.
Now its error on every fixed input is the original error averaged
over all inputs. The same clean schedule realizes every shifted
rule. This proves (2).

For the clique the remaining polar rank is twice the floor of
half the remaining vertex count. A single garbage bit gives
exactness with one read each, while a clean randomized read-once
program has exponentially small bias. The public randomness and
the retained garbage play different roles.

## ER162 · Choosing the address from the state

Allow a different address at each time and state, or an unconditional
move. For each **whole input** the transition must be a permutation.
Use a fixed number $L$ of instruction layers and count even idle
layers. The computation now has genuine adaptive read-only access.

**A local inverse also takes at most one read.** Normalize each
layer by undoing its permutation on the all-zero word. The normalized
layer fixes a state when its chosen bit is zero. Turn on just bit
$i$. The resulting permutation fixes every state outside the class
requesting $i$, so it permutes that class internally. These actions
have disjoint supports and describe the general step. To invert,
undo the normalization's output relabeling first, then use the
recovered class to choose the inverse. Constant rows can be put
in an idle class. This uses the global permutation condition on
every input, including unreachable states.

At a cut after $t$ instructions the number of actually reachable
states is at most
$$
                    \min(2^t,2^{L-t+1}).
$$
The first bound unfolds the forward reads. The second unfolds the
inverse reads starting with the two clean terminal states. Each
essential bit must be queried from a reachable state somewhere.
Summing over $0\le t<L$ yields $n=O(2^{L/2})$ by two geometric
sums. Thus **$L\ge 2\log_2 n-O(1)$** regardless of workspace.
With $b$ terminal garbage bits the same argument gives
$L+b\ge2\log_2 n-O(1)$.

This is sharp up to additive constants. Take $l$ address bits
selecting one of $2^l$ data bits. Load the address, XOR the selected
data bit into the answer, then reread and clear the address.
This uses $2l+1$ layers and $n=2^l+l$ essential variables.

Even a **complete interaction graph** can have adaptive clean cost
$\Theta(\log n)$. Use two independent $l$-bit addresses $i,j$ into
the same table and output $x_i x_j$. Store both addresses, load
$x_i$, add its product with $x_j$ to the answer, and undo the data
load and both addresses. This costs $4l+3$ reads. Two distinct
data bits interact by selecting them. A data bit interacts with
any address bit by fixing the other address to that datum and
setting the alternative datum to zero. Two bits of one address
interact by making the table one only at one selected position
and fixing the other address there. The same table setting gives
interaction across the two addresses. Thus every oblivious clean
program requires $2n-1$ reads. The maximal ratio between oblivious
and adaptive clean costs on $n$ essential bits has order $n/\log n$
along these families.

## ER163 · When does adaptive addressing save reads?

For any clean deterministic adaptive program computing $f$, at
each input $x$ let $C_x$ be the minimum number of bit values of $x$
that force the answer and $s_x$ the number of single flips that
change the answer. Then the number of layers satisfies
$$
                       L\ge \max_x (2C_x-s_x).
$$

**Proof.** Count a query as effective on the path if switching the
queried bit at that state changes the next state. The set of
effectively queried coordinates is a certificate. Fix them and
the entire path stays unchanged by forward induction, even if
all remaining bits change together.

If a bit is queried effectively exactly once, flipping it gives
the same path up to that layer and distinct states immediately
afterward. Suppose the two terminal states coincide. Work backwards
along the original path. At every later layer, the original
transition from the original state has the same target under the
flipped input, since the changed bit is ineffective or unqueried
there. Injectivity for the flipped input therefore forces the same
predecessor. This would undo the divergence, a contradiction.
With clean termination such a bit must change the answer.
Hence at most $s_x$ of at least $C_x$ coordinates can cost just
one effective query. This proves the bound.

**The pair parity problem needs the factor of two.** At the all-zero
input of $\bigoplus_{i<j} x_i x_j$, $s_0=0$ and $C_0=n-1$.
The adaptive clean cost is between $2n-2$ and $2n-1$.
Already the origin, singletons and pairs force the lower bound.
One garbage bit still permits $n$ fixed reads. The argument applies
to arbitrary workspace and adaptive addresses. Merely counting
unread coordinates would give only $n-1$.

## ER164 · A local test with errors

Suppose each sampled program finishes cleanly for its reported bit,
with at most $L$ layers. Require errors at most $\epsilon<1/2$
at the origin and each singleton and pair for the same target.
Set $\eta=\epsilon/(1-\epsilon)$. Then
$$
              L\ge 2n-1-\sqrt{1+4\eta n(n-1)}-n\eta .
$$
In particular vanishing error still requires $(2-o(1))n$ layers.

Condition on a correct origin. Every other tested point now has
conditional error at most $\eta$. For a sampled program, let $U$
count coordinates never effectively queried at zero and $V$ those
queried effectively once. Each of the $\binom U2$ pairs among
the former follows the origin's path and is wrong. By ER163 each
of the latter gives a wrong singleton. Therefore
$\mathbb E[U(U-1)]\le\eta n(n-1)$ and $\mathbb E V\le n\eta$.
Apply convexity and average $L\ge2(n-U)-V$. For fixed positive
error this is only a local bound. It does not use the behavior
on inputs with many ones.

## ER165 · Can constant error save a fraction of the reads?

For the same pair parity on the entire cube, does any fixed success
strictly above $1/2$ require $(2-o(1))n$ adaptive clean layers?
The [rank argument](#er161--a-different-rank-controls-random-clean-computation)
gives $2n-O(1)$ for fixed schedules covering every coordinate.
Even for exact adaptive computation, whether one can save the last
read in $2n-1$ remains open here.

[Research priorities](../FRONTIERS.md)

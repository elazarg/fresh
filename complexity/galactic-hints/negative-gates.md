# How many subtractions does an average need?

[Conditional expectations](expectations.md) · [Checks](tests/check_negative_gates.py) · [Research priorities](../FRONTIERS.md)

The inputs are $N=2^n$ real scores in $[0,1]$. Produce their mean
and all $2(N-1)$ means on affine parity halves of the binary cube.
Use binary real linear gates with unrestricted coefficients,
free fan-out and no constants. A gate counts as a subtraction
if either incoming coefficient is negative. Charge signs at outputs
too, so a negative output scaling requires a gate. A permissible
positive scaling can be absorbed into coefficients, or implemented
with a gate.

A **value** is nonnegative if it is nonnegative for every possible
input table. A **gate** is nonnegative if its coefficients are.
A signed gate can still produce a genuine average.

Here is the minimum number of subtractions needed to achieve
$o(N\log N)$ total gates, conditional on the existence of such
unrestricted circuits as supplied by the
[November Fourier preprint](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex).

| Constraint on every intermediate value | Subtractions needed |
|---|---:|
| Each is an average of the inputs | $(1+o(1))N$ |
| Each is in $[0,1]$ | $(1+o(1))N$ |
| Each is in $[-\eta,1]$, any prescribed $\eta>0$ | One |

The lower bounds and all circuit conversions below are unconditional.
The signed upper bounds inherit the external premise only for their
asymptotic speed. Exact real linear arithmetic matters, especially
when $\eta$ is tiny.

## RU20 · One negative value can serve all outputs

For any real linear circuit of size $s$ with $r$ outputs there
is a circuit of size $O(s+r)$ with at most one subtraction.
Split every signal into a difference of two nonnegative linear
forms. A binary gate needs at most two binary gates on the parts,
exchanging the roles of the parts for each negative coefficient.
A shared zero is free to construct.

Write the output differences as $P_i-Q_i$. Compute $Q=\sum_j Q_j$
and every sum omitting one $Q_i$ with prefix and suffix sums.
The one subtraction forms $-Q$. Each output is now
$$
                P_i+\sum_{j\ne i}Q_j+(-Q).
$$
Group the nonnegative terms first. When the outputs themselves
are nonnegative, only the node $-Q$ can be negative. Independently
rescale each internal signal by a positive constant, compensating
on every outgoing edge. Since all linear forms are bounded on the
input cube, the nonnegative signals can be kept in $[0,1]$ and
the one negative signal in $[-\eta,0]$. Take separate unscaled
output nodes. This costs no new negative coefficients.

Zero subtractions would give a nonnegative circuit, which needs
$\Omega(N\log N)$ gates by [RU18](expectations.md#ru18--where-cancellation-must-occur).
The construction may incur enormous absolute path sums. It does
not settle [RU19](expectations.md#ru19--how-widespread-must-cancellation-be).

## RU21 · An entropy bound when every value is nonnegative

Suppose there are $s$ gates and $k$ subtractions. If all values
are nonnegative, then
$$
           2(N-1)(n-1)+n \ \le\ 2(s-k)+2nk .                 \tag{1}
$$
In particular $s=o(Nn)$ implies $k\ge (1-o(1))N$. This part
holds even if each subtraction can return **any** probability
distribution on the inputs for free, with one such operation
counted toward $s$ and $k$.

**Proof.** Evaluating a node on the unit vectors shows that its
input coefficients are all nonnegative. Remove identically zero
signals and normalize each other coefficient vector to sum to one.
Nodes with nonnegative incoming coefficients are now convex
mixtures of their parents. Cut all remaining gates loose as
arbitrary probability distributions, called sources here.

Starting at an output, walk back by the mixture probabilities,
stopping at an input or a source. The resulting mixture gives
exactly the output distribution. For any node $v$ denote its
distribution by $D_v$, its support size by $t$ and the probability
that the walk from output $o$ reaches it by $p_{ov}$. Then
$D_o\ge p_{ov} D_v$ entrywise. Each conditional mean is uniform
of mass $2/N$ on its half. Thus $p_{ov}\le2t/N$, and that half
must contain the whole support if $p_{ov}>0$. The ordinary mean
gives $p_{ov}\le t/N$.

If the support has affine dimension $d$, exactly $N/2^d-1$
nonzero masks are constant on it, one eligible half per mask.
Indeed the masks annihilate all differences from a base point.
Since $t\le2^d$,
$$
    \sum_o p_{ov}
      \le (2t/N)(N/2^d-1)+t/N \le 2 .
$$
A gate can be shared among many outputs but the total probability
they assign to it is bounded.

A binary mixture has Shannon entropy at most one bit plus the
weighted mean of the two parent entropies. Iterate along the
walk. Each visited mixture gate contributes at most one bit.
A source contributes at most $n$ bits, and an input contributes
zero. Sum over outputs and apply the last bound. The output
entropies sum to the left side of (1).

## RU22 · Approaching one subtraction per input

A direct conversion would take nearly two subtractions per input,
one for each conditional mean. There is a way to share them.
For any $d$ with $1\le d\le n/2$, given an unrestricted Walsh
circuit of size $s$, one can compute the means with
$$
             O(s+Nd)\ \text{gates and at most}\ N+2N/2^d
             \ \text{subtractions}.
$$
Every intermediate value is an average.

**Group the masks.** Take $F=\mathbb F_{2^{n-d}}$ and a
$d$-dimensional binary subspace $U\subseteq F$. Identify mask
space linearly with $U\times F$. For every $c\in F$, take
the space of pairs $(u,cu)$ for $u\in U$. These spaces intersect
only in zero. Every mask with first coordinate nonzero belongs
to exactly one of them by division. Fewer than $N/2^d$ nonzero
masks remain. This is an elementary partial spread construction.

**Produce useful averages.** For each group choose a basis of
$d$ masks. Their tests give a uniform $d$-bit label on the input
points. Produce the $2^d$ means conditional on these labels.
They are the inverse Walsh expansion of the normalized coefficients
on the group. Indeed, for label map $B$ and label $y$ the mean is
$$
          \sum_{u\in\mathbb F_2^d}(-1)^{u\cdot y}
                          \widehat f(B^\top u),
 \qquad \widehat f(a)=N^{-1}\sum_x(-1)^{a\cdot x}f(x).
$$
Use $O(d2^d)$ signed gates per group by the usual binary transform.
Also produce both conditional means for each leftover mask by
adding or subtracting its normalized coefficient from the mean.

So far the signed circuit has $O(s+Nd)$ gates and outputs at most
$N+2N/2^d$ useful averages. Apply the two-part simulation from
RU20 **without** the shared negative signal. Normalize every
nonzero part to a probability distribution. If the final two
parts have masses $a,b$ then $a-b=1$. A single gate with
coefficients $a,-b$ reconstructs that average exactly. A zero
negative part needs no subtraction. All other gates so far are
convex mixtures, with zero parts omitted.

Finally apply the averaging recursion of RU17 within each group
to its table of label means. This costs another $O(Nd)$ convex
gates and yields every requested conditional mean and the ordinary
mean. Taking $d=\lceil\log_2 n\rceil$ for large $n$ proves the
upper bound in the table and preserves a Walsh exponent of $1/2$
in the logarithm if the Fourier preprint holds.

### What a nearly optimal gate must compute

The construction uses uniform distributions on large affine
subspaces. The lower bound forces this shape approximately in
any family with $s=o(Nn)$ and $k=(1+o(1))N$ under the nonnegative
value restriction.

Normalize the signals as in RU21. Choose a uniformly random
subtraction gate and call its input distribution $D$. Its affine
support span $A$ has dimension $d$. With probability tending to
one, $d=n-o(n)$, the codimension $n-d$ tends to infinity and
$D$ approaches uniform on $A$ in total variation.

Indeed the argument giving (1) can use $1/\|D\|_\infty$ in
place of $t$ in the bound on $p_{ov}$. Write $r=1/(2^d\|D\|_\infty)$,
which lies in $(0,1]$. The contribution per subtraction is at most
$$
                         (2-2^{d-n})r\,H(D).
$$
Averaged over the $k$ gates this must be $(2-o(1))n$, since the
ordinary gates contribute only $o(Nn)$. The three factors divided
by $2,1,n$ respectively are in $[0,1]$ and must each approach one
in probability. Use $H(D)\le d$ and
$\|D-\mathrm{Unif}(A)\|_{\rm TV}\le 1-r$ (the overlap is at least
$r$). Dead or zero gates can be assigned contribution zero, so
their fraction also vanishes.

## RU23 · Can the subtractions have bounded strength?

At a normalized signed gate write the coefficients as $1+b,-b$
with $b>0$. The conversion places no bound on $b$. Can a circuit
with all values genuine averages, $O(N)$ subtractions and bounded
$b$ beat $N\log N$? Repeated doubling can build a strong gate from
weaker ones at a price. Which parameter controls that price when
different gates can share the work?

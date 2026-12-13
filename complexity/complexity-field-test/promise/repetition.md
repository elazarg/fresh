# What private repetition cannot compress

**TM6 and TM8.** Take any nonconstant Boolean function of a
fixed-length word on finite alphabets. The machine reads $r$
words, all with the same answer. They may otherwise differ
arbitrarily. As in [TM3](private.md), position is public, coins
are fresh and private, and only the state persists. Require
error at most $1/3$ on every such stream.

At a cut in one word count the distinct functions of the
remaining suffix obtained by fixing the prefix. Let $D$ be
the largest count at any cut. This is the exact deterministic
one-word width. Distinct functions must remain distinguishable,
and reading a symbol just restricts the current function.

For each fixed width $w\ge2$ a successful machine needs

$$
\boxed{\ln(2r)\ \ge\ c_w D^{1/(w-1)^2}.}
\tag{1}
$$

In particular a **third state cannot give polynomial time**
for [agreeing comparisons](comparisons.md). The $N$ possible
first symbols give $N$ distinct rows, so three states require
at least $\exp(\Omega(N^{1/4}))$ pairs. We do not know the
sharp three-state exponent. [TM10](ordered.md) improves the
exponent to $2/7$ using the order of the prefixes.

For varying width, polynomially many words in $D$ require

$$
w=\Omega\left(\sqrt{\frac{\ln D}{\ln\ln D}}\right).
\tag{2}
$$

In bits this is at least $(1/2-o(1))\log_2\log_2 D$.
For comparisons the [upper construction](amplifiers.md) uses
$O(\log N)$ states and polynomially many pairs. Thus the
memory in bits for polynomial time has order $\log\log N$.

The proof uses a distinction between the two sources of
randomness. A private random block is a stochastic matrix.
Even if two such matrices are far apart, a slight relative
change to one can sometimes reproduce the other's effect
on the particular incoming law. A spanning tree reduces the
number of quantities that need to be close to $w-1$.

## External ingredient

We use [Steinberger, The distinguishability of product
distributions by read-once branching programs, Theorem 1](https://doi.org/10.1109/CCC.2013.33)
([full text, section 3](https://www.academia.edu/79419701/The_Distinguishability_of_Product_Distributions_by_Read_Once_Branching_Programs)).
In the form needed here, for large length $n$ and
$2\le w\le\log_2 n/\log_2\log_2 n$, a deterministic width-$w$
read-once branching program has distinguishing advantage at most
$2\epsilon(2\log_2 n)^{w-2}$ on two product laws if the two
probability ratios for each outcome at each position are at least
$1-\epsilon$ (common zeros allowed). The factor two absorbs a
uniform $1+o(1)$. We will use binary inputs only. Auxiliary
independent randomness can be fixed and the bounds averaged.
The rest of the argument constructs those product laws and the
program for the comparison.

## Matching the effect of a transition

Fix an incoming probability row vector $\mu$ on $w$ states.
Consider a collection of stochastic matrices $X$ with all entries
at least $\rho/w$, $0<\rho<1$. For $0<\eta<1/2$ we can assign
them at most

$$
w^{3w}
\left(\frac{C w^3(1+\ln(w/\rho))}{\eta}\right)^{w-1}
\tag{3}
$$

codes such that any two matrices $X,X'$ with the same code
admit a stochastic matrix $Z$ satisfying

$$
\mu Z=\mu X',\qquad |Z_{ij}-X_{ij}|\le\eta X_{ij}.
\tag{4}
$$

The direction of replacement can be chosen either way.

For each row $i$ record an index $h_i$ of its largest entry.
As a reference send all the row's mass to $h_i$. Represent
the difference from this reference by edges $h_i\to j$
of weight $\mu_i X_{ij}$ for $j\ne h_i$. These are transfers
between **destination** states. Ignore edge directions when
taking a maximum-weight spanning tree, keeping the row and
destination of each chosen edge. The graph is connected because
the heaviest row alone supplies a star. Its edges have weights
at least $\rho/w^2$. Hence every tree edge has at least this
weight. Deleting a tree edge $e$ gives a cut across which no
edge is heavier than $e$, by exchanging the two edges.

Root the tree at destination 1. For each tree edge $e$ of
weight $a_e$, take the component $S_e$ away from the root.
Record the dyadic scale $s_e$ with $s_e\le a_e<2s_e$ and
the following signed integer, using the reference law $b$.

$$
\left\lfloor\frac{(\mu X-b)(S_e)}{\eta s_e/w}\right\rfloor .
$$

Only crossing transfers contribute to this difference. There
are fewer than $w^2$ of them and each weighs less than $2s_e$.
Thus there are at most $Cw^3/\eta$ possible integers per scale.
The choices of the row maxima and the list of tree edges
cost at most $w^{3w}$ possibilities. This proves (3).

For a matching code the discrepancy
$(\mu X'-\mu X)(S_e)$ is at most $\eta s_e/w$ in magnitude.
Adjust the transfer on edge $e$ by that signed discrepancy,
reversing the sign when its orientation points out of $S_e$.
The other tree edges do not cross this cut. Matching all the
subtree sums matches the entire output distribution, by
subtracting the sums on the child subtrees.

Each changed transfer moves by at most $\eta/w$ of its own
weight. Charge the opposite change to the reference entry of
its row. There are fewer than $w$ changes per row and the
reference entry is the largest. Division by $\mu_i$ on
affected rows proves (4). Zero-mass rows need no change.

## Two legal streams whose effects almost coincide

Use a cut attaining $D$ and choose one representative prefix
of each type. In a given block, the stochastic transition
through a prefix is a product of all its symbol matrices.
Smooth that product by replacing its output with a fresh
uniform state with probability $\rho=1/(100r)$. This is a
proof device. On any stream the change in final acceptance
probability is at most $r\rho$ by coupling. Pad unused states
if necessary.

Assume $D$ exceeds (3). Build two **fixed** legal inputs,
one with answer zero and one with answer one. At each block
let $\mu$ be the incoming law in the smoothed answer-one run.
Two prefixes have matching codes for that law. Some common
suffix gives them different answers. Assign them to the two
streams accordingly, writing $X$ for the zero prefix matrix
and $X'$ for the one prefix matrix. Use (4) to replace $X'$
in the one run by $Z$. Its outgoing law, including after the
common suffix, is unchanged. Continue using this computed law.
The two streams depend on the algorithm, never on its realized
coins. Independence of word choices subject to the common
label is essential here.

We now have two sequences of matrices with a common initial
law and common suffix operations in each block. They differ
only in the transitions $X$ versus $Z$. Their acceptance
probabilities differ by at least $1/3-2/100$.

## One biased coin per block

Let $H=(X+Z)/2$ and $J=(Z-X)/(2\eta)$. Both $H+J$ and
$H-J$ are stochastic by (4). Use one sign per block to
select between them. Mean sign $-\eta$ gives average matrix
$X$ and mean $+\eta$ gives $Z$. Sample signs independently.
The two sign laws are within $2\eta$ in the ratio convention
above. Fold the common suffix into the same step. Fixing all
additional randomness in advance gives a distribution over
deterministic width-$w$ branching programs on those signs.

For fixed $w$ take a padded length $n=\max(r,n_0(w))$ in
Steinberger's theorem. For varying $w$ we can instead use
$n=\max(r,D,n_0)$ when the width is within its range. Extra
positions do nothing. Set
$\eta=1/(100(2\log_2 n)^{w-2})$.
The theorem bounds the difference by $4/100$, a contradiction.
Thus $D$ is at most (3). At fixed width this is
$O_w((\ln(2r))^{(w-1)^2})$, proving (1).
For $r\le D^C$ and $w$ in the allowed range we get
$\ln D=O(w^2\ln\ln D)$ by taking logarithms. Larger widths
already satisfy (2). $\square$

## Scope

The lower bound concerns a single maintained state and
fresh coins. If a past random choice can be consulted again,
the input prefix alone need not specify a stochastic transition
on that state. [Public guessing](fractional.md) illustrates the
difference. Even with private coins the proof does not exclude
short amplification for a *fixed* word repeated literally.
It uses different words agreeing only on the answer.

[Finite checks](check_repetition.py) verify (4) on rational
examples and test the [amplification construction](amplifiers.md)
numerically.

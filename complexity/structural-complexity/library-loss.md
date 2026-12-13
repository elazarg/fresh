# A short library can lose almost the entire advantage

[DT120](compact-rows.md#dt120--why-pruning-the-plans-cannot-finish-the-job)
requires long addresses for **exact** agreement with a stable
device. Would a small slowdown buy short addresses?

In the same architecture, even if addresses can have polynomial
**length**, some standalone task suffers a factor
$\Omega(q/\log q)$ in the number $q$ of labels. The general
single-substitution bound [DT45](exclusion.md) gives a linear
factor *when standalone costs agree*. Here almost that much
loss has already appeared **before adding a caller**.

The bound covers a library chosen with full knowledge of the
device but before being told the standalone task. Each algorithm
can combine its plans adaptively, including reads of incomplete
plans. The loss is specific to a library of independent plans.
Whether other architectures can have a linear joint gap and
small menus *while matching all standalone tasks* remains
[DT114](../FRONTIERS.md).

## DT126 · A family of tests missed by many selection rules

Take $q=1025k$, $u$ an integer with
$\lceil\log_2 q\rceil\le u\le k/4$, and $\eta=2^{-32}$.
A row is a $k$-subset of $[q]$. Let there be at most
$2^{2^{5u}}$ specified functions $P$ taking each row $S$ to
a subset $P(S)\subseteq S$ of size at most $\eta q$.

There is a family $\mathcal F$ of $2u$-sets with three properties.
Say a set is heavy for an edge $e\in\mathcal F$ if it contains
at least $u$ members of $e$.

1. Every row contains an edge.
2. Each set of size at most $\eta q$ is heavy for fewer than
   $\lfloor q/2\rfloor$ edges.
3. For each given $P$ and **every** blacklist $D$ of at most
   $q/2$ labels, some row $S$ avoids $D$ and $P(S)$ is heavy
   for no edge.

The third property is not a union bound over all possible rows.
A selection rule might return nearly the same set on many rows.
We will need fresh trials even when this happens.

### Sample the family

Draw $M=2q\,2050^{2u}$ uniform $2u$-sets independently, allowing
duplicates. A fixed row contains one trial with probability at
least $(k/(2q))^{2u}$ by sequential sampling. The chance of missing
any row after all trials is at most $2^q e^{-2q}$.

For any fixed $A$ of size at most $\eta q$ the expected number
of trials for which $A$ is heavy is at most

$$
 \mu=M\binom{2u}{u}\eta^u
 \le 2q(4\cdot2050^2\eta)^u\le 2^{-5u}.
$$

Use a union bound on the $u$ positions landing in $A$, with
sampling without replacement. The chance of at least $s$ such
trials is at most $\mu^s$ by a union bound over index sets.
Taking $s=\lfloor q/2\rfloor$ and summing over at most $2^q$
sets proves the second property with high probability.

### Deferred exposure against an arbitrary rule

Fix $P,D$. In the following experiment the $M$ trials start
unrevealed. After $a$ positive trials have been found, choose
a row disjoint from $D$ that is heavy for none of these $a$
edges. This is always possible for $a< L=2^{6u}$. Indeed a
uniform row in the complement of $D$ is heavy for one fixed edge
with probability at most

$$
 \binom{2u}{u}\left(\frac{k}{q-|D|}\right)^u
 \le (8/1025)^u < 2^{-7u}.
$$

Use a deterministic tie rule. Inspect the still hidden trials
in order, asking for each only whether $P(S)$ is heavy for it.
Stop at the first positive, revealing that trial in full. If
none is positive, the third property is witnessed for $P,D$.
Otherwise repeat with the new edge added to the avoidance list.

Conditional on this history, each hidden trial is still uniform
subject to its own previous negative answers. Indeed the history
specifies all rows used, and the conditions on the hidden trials
factor over their indices. At most $L$ previous tests on each
trial have removed measure at most

$$
 L\binom{2u}{u}\eta^u \le 2^{6u}2^{-30u}<1/2 .
$$

Consequently each round finds another positive with conditional
probability at most $2\mu$. The probability of failing to find
a witness in $L$ rounds is at most $(2\mu)^L$. A union bound
over $2^q$ blacklists and $2^{2^{5u}}$ rules leaves failure
probability below $1/4$ for large $q$. Together the three error
bounds are below one. Remove duplicate edges. All three properties
survive. The argument is finite, so exhaustive search also gives
a deterministic choice without an efficiency guarantee.

## DT127 · Preventing combinations of partial plans

Suppose a caller accumulates tested labels $E$, initially empty.
In one round it chooses a rule $P$, an opponent chooses a row
$S$, and $P(S)$ is added to $E$. As long as the total number
of additions, counting repeats, is at most $\eta q$, the opponent
can keep **every** edge from being completed.

Keep one protected, untested label for each edge for which $E$
is heavy. Use these labels as $D$ in property 3. Property 2
ensures that the blacklist is small enough. The new row avoids
the protected labels, so no already heavy edge is completed.
For any other edge the old and new contributions are each
strictly less than $u$. Their union cannot contain the edge
either. Assign protection to all newly heavy edges and continue.
The choices can respond to the actual history, even if the caller
is given the entire row and the accumulated label set.

## DT128 · The cost of limiting request length

Use A of [DT118](compact-rows.md) with the parameters above,
including the ordinary block cost $m$ and delay $H$. Retain
any library of at most $2^{2^{5u}}$ plans on B. Assume a global
fallback plan remains available to ensure finite costs. For
each plan with no fallback and maximum list length at most
$\eta q$, take $P(S)$ to be all listed labels belonging to the
row on its miss path. Apply DT126 to these functions.

The standalone task is to give an edge of $\mathcal F$ that
does not contain the true label $y$. On A read its row and
test the members of an edge there. If any test hits, $y$ is
known and some row avoids it. Thus

$$
            D_A\le q+2um,\qquad D_B\ge\eta qm/2 .
$$

For the second bound, simulate an algorithm of cost less than
$\eta qm/2$. Return zero through $T-H$ distinct reads of any
plan of length $T$, then assign its row and miss string. A plan
with maximum list length $r$ costs at least $rm-H\ge rm/2$
to activate. A plan with any fallback cannot activate since
$km-H>\eta qm/2$. The sum of maximum list lengths activated is
therefore less than $\eta q$. Use the DT127 opponent to assign
the rows in activation order. All assignments are legal at
every label outside the accumulated $E$. Incomplete encodings
before activation still allow any message, and the sparse private
input in DT118 preserves every transcript of this length.

At termination the proposed edge contains some label outside
$E$. Choosing that label as $y$ defeats the output. This proves
the claimed cost bound, even if the retained plans allow only
selected positions to be read.

With at most $2^b$ plans put
$u=\lceil\max(\log_2 q,(\log_2\max(1,b))/5)\rceil$.
Whenever this fits the stated range some standalone loss is at least

$$
             \Omega\!\left(\frac{q}{\log q+\log(2+b)}\right).
$$

In particular a polynomial bound on $b$ gives the opening claim.
Even a constant-factor guarantee on *all* standalone optima
requires $b=2^{\Omega(q)}$ in this architecture. In contrast
[DT121](compact-rows.md#dt121--which-standalone-programs-require-that-library)
matches every optimum witnessed within any prescribed polynomial
clock. There is a quantifier distinction. For every fixed polynomial
bound on $b$, take $u=O(\log q)$. Then $M=2q\,2050^{2u}$ is
itself polynomial in $q$. The edge list can be given as polynomial
advice, and A can scan it for a contained edge in polynomial time.
Its degree depends on the original bound on $b$. A new library
may be tailored to any one clock, but **no single fixed polynomial
degree works for all those tests**, even allowing a constant
factor in cost. This is nonuniform per size. Finding the edge
list efficiently from a succinct library is a separate question.
The logarithmic loss in the polynomial-address bound remains open.

[Finite checks](check_library_loss.py) · [Resource guide](../RESOURCES.md)

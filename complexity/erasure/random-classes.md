# What changes when a reversible computation can err?

[Exact hierarchy and model](regular-classes.md) · [General results](../GENERAL.md) · [Literature](../LITERATURE.md)

Three regular languages each take a handful of states in ordinary memory.
Use a free clock and independent random program, and require a permutation
for each letter at each tick, conditional on that program. Now they
occupy **three different space classes**.

| Question at the chosen stopping time | Exact bits | Error at most 1/3 there | Error at most 1/3 anywhere on a run |
|---|---:|---:|---:|
| Has a 1 occurred? | logarithmic | constant | logarithmic |
| Was the first nonblank a 1? | logarithmic | logarithmic | logarithmic |
| Is the latest bit 1? | linear | linear | linear |

For the first question, add a fresh uniform element of a fixed field
whenever a 1 arrives. A nonempty sum is uniform at any fixed time.
Over many ticks it can return to zero. **No constant-width scheme
avoids this second problem** (ER105).

The table extends to every regular language. Fix $0<\epsilon<1/2$.
The input is independent of the program. We count peak mutable bits
in the worst case. The program, including random choices, is available
for inversion. A finite table for each horizon suffices. Readout is
passive, using the state, tick and program. For **individual** error,
every fixed word of length at most $n$ must give the right answer at
its end with probability at least $1-\epsilon$. For **simultaneous**
error, with that probability all its prefix answers must be correct.
The latter probability is still evaluated separately for each word.

## ER102 · Two tests determine the individual error class

Start with the minimal DFA. Use the [live states](regular-classes.md#er99--a-degree-computed-from-the-task)
$D$, those reachable from a cycle. Test two graphs for **internal
collisions**, a same-letter merge of two different vertices with both
sources and the target in one strongly connected component.

* **Forward.** Test the transitions on $D$.
* **Backward.** Start with the accepting set restricted to $D$.
  Repeatedly take letter preimages in $D$ and test the resulting
  reachable subset automaton. Each vertex is a yes/no question about
  the current forward state, specified by a possible suffix.

| Forward collision | Backward collision | Optimal bits at individual error $\epsilon$ |
|---|---|---|
| yes | either | $\Theta(n)$ |
| no | yes | $\Theta(\log n)$ |
| no | no | $O(1)$ |

Constants may depend on the language and tolerance. A constant bound
includes tasks for which the clock alone suffices. ER103 gives the
lower bounds and ER104 the constant upper bound. The other upper
bounds follow from [ER99](regular-classes.md).

### Which classes are these?

The forward test passes precisely for $\mathbf{ER}$, since no internal
collision can involve a nonlive state. For both tests to pass, the
transition monoid $M$ **restricted to $D$** must be a **block group**
($\mathbf{BG}$). Indeed the backward action realizes the opposite
monoid faithfully. Preimages reverse composition, and the available
suffix questions distinguish every pair in $D$ by minimality. Apply
the [idempotent argument](regular-classes.md#recognizing-an-established-class)
to each action. The idempotent-generated submonoid must be both
$\mathcal R$- and $\mathcal L$-trivial, equivalently $\mathcal J$-trivial.
To see the equivalence, suppose $x=a y b$ and $y=c x d$. Then
$x=(ac)^k x (db)^k$ for every $k$. Take a common idempotent power
to get $(ac)^k x=x=x(db)^k$. Thus $x$ and $cx$ generate the same
left ideal, and $x$ and $xd$ the same right ideal. Triviality forces
$cx=x=xd$ and hence $y=x$. The converse follows by inclusion of
each equivalence in $\mathcal J$.
The characterization by $\mathcal J$-triviality is due to Margolis and
Pin, see [Gaysin and Volkov, Proposition 1](https://nevporyadke.github.io/PDF/Block-groups_and_Hall_relations_AG_MV.pdf#page=3).

The connection between probabilistic reversible automata and block
groups is established in the classical acceptance model, see the
[literature comparison](../LITERATURE.md#reversibility-and-noise).
Here the lower bounds also allow different programs at every horizon
and arbitrary correlations among their random choices across ticks.

If arbitrary pauses are allowed via an identity letter, $D$ is the
entire DFA. The constant class is then exactly the usual languages of
$\mathbf{BG}$, and logarithmic or better is exactly $\mathbf{ER}$.
Without pauses one can store a bounded prefix for free asymptotically.
For example the first bit can be copied at tick one. With blanks it
becomes the middle row of the opening table. In that case, preimages
of the accepting set under 0 and 1 reset the question on the undecided
state to false and true, respectively. The decided states never change.

## ER103 · What information does a reversible machine send?

An internal collision gives two nonempty reset words on a pair of
vertices. Append to the merging letter a path back to either source.
Each resulting word sends both sources to the chosen one. Repeat each
word to give both the same length. Use these as blocks encoding $k$
independent fair bits, where $k$ is proportional to $n$.

**Forward.** Begin with a fixed word reaching the pair. After block
$i$ a fixed distinguishing suffix would reveal bit $i$. Give a decoder
the random program $R$, the final memory state $S$ after the blocks,
and all later bits. It can invert the later blocks and simulate the
distinguishing suffix, reserving a constant number of ticks for it.
Its error is at most $\epsilon$. Binary entropy and the chain rule in
reverse order give
$$
 \log_2 W\ \ge I(X;S\mid R)\ \ge k(1-h_2(\epsilon)).
$$
Indeed each conditional entropy of a bit is bounded by the entropy
of its prediction error. This also explains why the
[latest-bit lower bound](noisy.md) recurs in unrelated tasks.

**Backward.** Let $P_0,P_1$ be the colliding suffix questions. Choose
a fixed suffix $z$ whose question is $P_0$, and reverse each reset word
to get forward blocks $B_0,B_1$. Prepending $B_b$ to a suffix with
either question makes its question $P_b$. Thus
$B_{x_i}\cdots B_{x_k}z$ asks $P_{x_i}$. Fix $q$ where the questions
differ. Since $q$ is live, it is reached by $u v^j w$ for every $j\ge0$
and some nonempty loop $v$. Repeat the reset words if necessary so the
common block length is a multiple of $|v|$.

This time transmit the **entire permutation** $\Pi$ of the $W$ states
induced by the blocks, at their designated times after $uw$. The
decoder knows $R$ and the **earlier** bits. It cancels the known
initial block permutations from $\Pi$. It runs $u v^j w$ from scratch
with $j$ chosen to fill exactly the time through block $i-1$, applies
the remaining permutation, then reads $z$. The result estimates bit
$i$ on a fixed valid input with the original time schedule. Padding
partial updates to permutations is harmless, since the reconstructed
run is reachable. The forward chain rule now gives
$$
 W\log_2 W\ \ge \log_2(W!)\ \ge I(X;\Pi\mid R)
 \ \ge k(1-h_2(\epsilon)).
$$
Thus $\log_2 W\ge\log_2 n-\log_2\log_2 n-O(1)$. The direction in
which a bit can be recovered determines whether one has to send a
state or an action on all states.

## ER104 · A reversible sketch for every block group

We use the Henckell–Rhodes theorem that a finite block group divides
the nonempty power semigroup of some finite group $G$, as stated in
[Gaysin and Volkov, Theorem 2](https://nevporyadke.github.io/PDF/Block-groups_and_Hall_relations_AG_MV.pdf#page=4).
Thus some subsemigroup of nonempty subsets of $G$ maps homomorphically
onto $M$. Fix a lift $A_a$ of each letter transformation. For a nonempty
word it suffices to recover the set product of the lifts. The empty
word is handled by the clock. The theorem is an existence input.
Finite groups, subsemigroups and maps can also be enumerated to find
a witness once the tests pass.

Store the first $m$ letters literally, where $m$ is the number of DFA
states, then keep them unchanged. This determines the live state to
which the sketched transformation applies. Let $g=|G|$ and choose one
default element $b_a\in A_a$ per letter.

**Sparse witnesses.** Every element of a product has a realization
using at most $g-1$ nondefault choices. Start with the singleton
identity. Right multiplication by the default is a permutation, so
set size never decreases. Whenever size stays equal, every new element
is reachable by a default step from the old set. Trace backwards,
spending a deviation only at strict increases.

**Sketch.** Over a prime field of size $p>g^2/\epsilon$, keep a group
algebra element with coefficients in $\mathbb F_p[t]/(t^g)$, initially
the group identity. At position $i$ with letter $a$ multiply on the
right by
$$
 b_a+t\sum_{x\in A_a\setminus\{b_a\}} r_{i,x}\,x
$$
with independent uniform field elements. This update is invertible.
In increasing degree the diagonal action is right multiplication by
$b_a$, a permutation, and all other contributions come from lower
degrees. There are only $g^2$ field registers.

Read off the group elements having at least one nonzero coefficient.
An absent element never appears. Each present element has a witness
of degree $j<g$. Its monomial in the random variables uniquely specifies
the deviations, hence the entire path, and has coefficient one. Its
degree-$j$ polynomial is nonzero formally. By the polynomial identity
bound it vanishes on evaluation with probability at most $j/p$
(induct on variables, bounding the roots in the last variable when
its leading coefficient survives). A union bound gives failure
probability below $\epsilon$ at the requested time. Apply the quotient
map on a valid set and use arbitrary output on invalid sets. The
argument does not require the group to commute.

## ER105 · Requiring all answers on one run

For simultaneous error the three costs are **constant at $d=0$,
logarithmic at $0<d<\infty$, linear at $d=\infty$** for the exact
degree of ER99. Only the case of a live block group with positive
degree still needs a lower bound.

Here is a useful fact about its action. Among the transformations on
$D$ take one of minimum image size and raise it to an idempotent $e$.
There is only one such minimum-rank idempotent. Indeed for any two
$e,f$ of this kind, an idempotent power of $ef$ has the kernel
partition of $e$ and the image of $f$ by minimal rank. It is right
equivalent to $e$ and left equivalent to $f$ **inside the submonoid
generated by idempotents**. Two idempotents with the same kernel satisfy
$xy=y,yx=x$, and with the same image satisfy $xy=x,yx=y$. Triviality
on both sides gives equality. Consequently every minimum-rank map has
the image and kernel of $e$, by taking powers. In particular for every
word transformation $s$,
$$
 es=ese=se
$$
since $es$ has image fixed by $e$ and $se$ is constant on each fiber of $e$.

Pick a state $q$ on a cycle in a component with an exit. Such a
component exists by positive degree and liveness. Put $p=qe$. The
image of $e$ is invariant and every letter permutes it by minimal rank,
so $p\ne q$. Choose a word $z$ distinguishing $q,p$. Take a word
representing $e$ and append it to $z$. A positive power $B$ of this
block acts by $e$, since it has minimum rank. Thus $B$ starts with
$z$, sends $q$ to $p$ and fixes $p$. Repeat it and a nonempty loop
$A$ at $q$ to equal lengths.

After a common prefix reaching $q$, consider $k$ words
$A^i B^{k-i}$ for $0\le i<k$. Fix the program. Two words with
$i<j$ on which **all** answers are correct must finish in distinct
states. Otherwise undo the common tail to just after $z$ in block
$j+1$. The answers there differ, since one block started at $p$ and
the other at $q$. This works also for empty $z$. Averaging gives
$W\ge (1-\epsilon)k$.

### Every exact degree can survive simultaneous error

With an idle symbol and $d$ event symbols, report the parity of the
number of distinct events seen. The subset DFA is minimal. Different
parities already differ and an event from the symmetric difference
separates equal parities. Every insertion has weight one. Individual
error costs constant memory by independent presence tests with error
budget $\epsilon/d$ each for $d>0$.

Use $d$ consecutive phases of $k$ ticks. Phase $j$ consists of blanks
followed by one or more repetitions of event $j$. Among the $k^d$
words choose any two and take the last phase where they differ.
Just before the later first occurrence, the correct parities differ
and the remaining inputs agree. The same argument forces
$W\ge(1-\epsilon)k^d$. Thus each level of the exact hierarchy has a
witness with the full leading constant even under simultaneous error.

## ER106 · Counting visible changes instead of transitions

Here is a class with an exact simultaneous exponent. Suppose the
minimal DFA satisfies these finite tests.

1. Reachability is a partial order, and every letter preserves that
   order. Equivalently under the first condition, inserting symbols
   anywhere in a word can only move the result downstream.
2. Each letter acts idempotently, and an idle letter is available.

Let $d$ count the most strict state changes on any path from the start,
and $h$ the most **changes of the answer** on such a path. Then

| Requirement | Optimal width |
|---|---|
| Exact | $\Theta((n+1)^d)$ |
| Simultaneous bounded error | $\Theta((n+1)^h)$ |
| Individual bounded error | $O(1)$ |

All states are live. Every strict step has weight one because its
letter fixes the target. This proves the exact line by ER99.

**Certificates.** Give each state its rank, the largest number of
answer changes on any path to it. The answer is the initial answer
toggled by rank parity. Ranks never decrease along a path. A word
has rank at least $i$ iff it contains a subsequence of length at most
$d$ reaching rank at least $i$. Delete all loops for one direction
and use insertion monotonicity for the converse.

For each such pattern $a_1\ldots a_\ell$ keep field registers
$y_0=1,y_1=\cdots=y_\ell=0$. On letter $a$ at tick $t$, in descending
order of $j$ add $r_t y_{j-1}$ to $y_j$ when $a=a_j$, with fresh
uniform $r_t$. These shears are reversible. The last register sums
distinct monomials over matching index sets. Nonzero certifies presence
and a fixed existing match implies failure probability at most
$\ell/p$ over a field of prime size $p$. Take the OR of the nonzero
tests for each threshold $1,\dots,h$. At any fixed time a union bound
over at most $h$ needed witnesses suffices for individual correctness.

**Making success persist.** Give each threshold a counter modulo
$n+1$, adding one whenever its certificate fires after a tick. Invert
the addition before undoing the sketch. No threshold is announced
early. Each need only be detected at the **first** time it is true.
Those times are determined by the input, independently of the coins.
A union bound with $p>hd/\epsilon$ gives simultaneous correctness.
The counters cannot wrap and take $(n+1)^h$ joint values.

**Lower bound.** Take a fixed path attaining $h$. Replace every
answer-changing letter by a phase of $k$ ticks, blanks then at least
one copy of the letter. Idempotence gives the same endpoint in each
phase regardless of the switch time. The last differing phase argument
of ER105 gives width at least $(1-\epsilon)k^h$ with $k$ proportional
to $n$ for fixed $h>0$.

For every $1\le h\le d$ use the greedy alternating pattern of length
$d$ with blanks. Report a bit that changes on the last $h$ advances.
The current progress is ordered and both update maps are monotone
and idempotent. Every pair of progress states is distinguishable.
Drive the higher to completion with a shortest suffix.
The lower is then still incomplete and can be advanced to the penultimate
state, whose output differs from the final one. Thus **the same exact
degree permits every simultaneous degree from one to $d$**.

## ER107 · Beyond ordered state spaces

[ER108–109](progress.md) separate the two candidate counts below.
They give an upper bound by answer changes for every block group
with bounded answer changes and equality for idempotent letters.

What computes the simultaneous exponent on arbitrary regular tasks
of finite degree? Even without order preservation the delayed phases
give a lower bound whenever the corresponding letters fix their
targets and a blank is available. The certificate proof also gives an
upper bound for any decomposition into nested finite unions of
subsequence tests, read by parity. Compare the classical
[Boolean hierarchy over level 1/2](https://arxiv.org/abs/cs/9809118).
Test where the shortest such decomposition requires more thresholds
than the maximum number of observable changes on a single path.

[Checks of the two tests and sketch](check_random_classes.py) · [Exact degree](regular-classes.md)

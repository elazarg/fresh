# One permitted repeat changes the feasibility problem

**DT92–94.** Every request has at most two eligible banks. Each
reply can affect which request comes next. Compare three physical
rules on explicit acyclic request graphs.

| Rule | Feasibility |
|---|---|
| Every bank can be read once | Polynomial time by [DT88](bank-games.md#dt88--two-replicas-close-under-composition) |
| One designated bank can be read twice, every other bank once | PSPACE-complete |
| Any one bank can be read twice, every other bank once | PSPACE-complete |

Both hardness results hold for **unrestricted deterministic
decision trees computing one total Boolean output** as well.
No external scheduler dictates the order of reads. Once the
dimensions are fixed, the Boolean function is fixed. Only the
placement of its bits varies. This is the complexity of deciding
whether a strategy exists. More capacity never makes an existing
strategy infeasible.

[Checks](check_one_repeat.py) · [Memory spent avoiding repeats](last-level.md)

## The shared computation

Use the [DT86 routing function](bank-games.md#dt86--repeated-feedback)
with a different terminal block length. Start with a quantified
game $\exists x_1\forall y_1\cdots\exists x_n\forall y_n$ and
a list of tests on triples of distinct variables. There are
$m=2n$ variables and $J$ tests after duplicating tests to round
up to a power of two. The routing replies are
$$
 y_1,a_1,\ldots,y_n,a_n,\quad \log_2 J\text{ selector bits},\quad b.
$$
The selector specifies a test $j$. The output is the parity of
a fresh data block indexed by $(j,b)$. All raw bits are independent
coordinates of a full cube. Each level after the first has two raw
addresses selected by the preceding reply. Each test uses the same
placement in both of its blocks.

Use two banks per variable. Either possible raw bit giving $y_i$
may be read on either bank of pair $x_i$. The position **left free**
is the value of $x_i$. The auxiliary bit $a_i$ addressed by
$y_i$ can only be read on the bank opposite the value of $y_i$
in the universal pair. Thus exactly the true value of each
variable is left free. Each selector level and the final level
have a private unit bank. Let $L=m+\log_2 J+1$.

Both constructions below give a total read allowance exactly
$L$ plus the data block length. So every feasible solver must
read the routing bits in order. After a routing prefix, each
remaining reply word contributes a highest-degree monomial to
the multilinear polynomial of the remaining function. These
monomials are distinct because later raw addresses record the
preceding replies, and the block index includes $b$. Only the
next routing bit is common to all. A binary tree of depth at
most the remaining degree must start there, by expanding it at
its root. Then every bit of the chosen block is necessary.
This argument also prevents spending the repeat on a speculative
probe or on another copy of an earlier answer.

Consequently a solver chooses each $x_i$ before seeing $y_i$.
For necessity restrict auxiliary replies to zero. For sufficiency
ignore them when choosing assignments. The selector can always
demand any test after all assignments. In a compulsory graph
the same routing rule is simply written down. Its acyclic graph
has polynomial size, since remembering the last bit and the
selector prefix suffices. The parity batch can be requested
in a fixed order. A static placement for it works regardless
of replies. Feasibility in both models is in PSPACE by
depth-first search of the policy game. In the unrestricted model
one may enumerate completions in polynomial space to test whether
a partial transcript fixes the output.

## DT92 · One designated bank

The test is that **exactly one** of three signed literals is true.
Add a bank of capacity two and another of capacity one. The block
has $m+3$ bits, matching the remaining capacity.

Each untested variable has one bit readable on either bank of
its pair. For the three tested variables add six bits.

* Each of three bits can use the bank representing its literal
  being true or the common double bank.
* Each of three more bits can use the bank representing its
  literal being false or the common single bank.

Write $t$ for the number of true literals. The first group
fits if $3-t\le2$, the second if $t\le1$. These are necessary
and sufficient since the three variables are distinct. Thus
the block fits exactly at $t=1$.

## DT93 · The controller may choose the repeat

Now require **not all equal** on the three signed literals.
Use no additional banks. There are $L+m$ banks and $L+m+1$
reads available. Give each untested variable its usual one bit.
The other four bits are two paths, each with two edges.

Write $T_i$ for the bank corresponding to the satisfying value
of literal $i$ and $F_i$ for the opposite bank. Use the four
replica lists
$$
 (T_1,T_2),\quad(T_2,T_3),\quad(F_1,F_2),\quad(F_2,F_3).
$$
On the true side the two bits can use distinct free banks when
$t\ge2$, since any two vertices of a three-vertex path can
serve its two edges. With one free bank they need one repeat,
and with none they need two. The same reasoning on the other
side uses $3-t$. The minimum repeat count is
$$
            (2-t)_+ + (t-1)_+ .
$$
It is one for a mixed triple and two for a constant triple.
The upper bounds can use distinct endpoints even when repeating
banks. There is no way to save a repeat elsewhere on a failing
test. Thus even a controller allowed to choose the exceptional
bank must win the quantified game.

## Sources of hardness and a fractional control

Quantified Boolean constraints have an established
[classification](https://eccc.weizmann.ac.il/report/2005/024/download/#page=5).
Here are direct reductions from the
[quantified 3-CNF](https://www.cs.toronto.edu/~vassos/teaching/c63/handouts/3CNF-TQBF.pdf)
normalization in DT86. They ensure a useful extra property.
Every resulting test has at least two existential variables.
The original clauses have two or three literals, at least two
existential and at most one universal. New witness variables
are existential after the original prefix, except for the
initial reference bit specified below. Insert ignored variables
to alternate, preserving the order of the meaningful choices.

**Exactly one.** In each clause of length three introduce
three indicators and require exactly one of them. For indicator
$w_i$ and literal $\ell_i$ require exactly one of
$(w_i,\neg\ell_i,s_i)$ with fresh $s_i$. This is feasible
exactly if $w_i$ implies $\ell_i$. For a length-two clause
duplicate one literal before applying this procedure. Each
individual test still uses three distinct variables.

**Not all equal.** Choose a fresh initial existential reference
bit $f$. Truth is encoded by disagreement with $f$. This is
a bijective recoding of existential and universal moves even
when $f=1$. For a two-literal clause use
$\operatorname{NAE}(\ell_1,\ell_2,f)$. For three literals put
the first two existential and use
$$
 \operatorname{NAE}(\ell_1,\ell_2,s),\qquad
 \operatorname{NAE}(\neg s,\ell_3,f)
$$
with fresh $s$. If the first two agree they force $s$ to the
opposite value. If they disagree the first test allows either
choice. The only impossible case is that all three literals
equal $f$. This proves both reductions.

**Fractional placements.** Even negative instances become
feasible if a probe may split its unit charge equally between
its two replicas. For a movable repeat impose the natural
fractional constraint $\sum_i(L_i-1)_+\le1$ on final loads.
Each added operation has an ordinary replica at least as cheap
under any fixed nonnegative prices, as in [DT80](prices.md).

For DT93 split existential choices equally and leave universal
choices integral. Each side of the terminal test has residual
capacity between one and two. On each path assign to each
outer vertex its residual capacity and send the remainder
of its incident edge to the middle. The total excess is one.
For DT92 give each original existential literal value $1/2$.
Give two indicators of existential literals value $1/2$ each
and the third zero. For the implication tests set
$s_i=\ell_i-w_i$ using the literal's fractional truth value.
These choices occur after all original universal moves.
Every test now sums to one. Assign the indicated residual
fraction to each literal bank, the remainder to the common bank.
In both constructions untested variables simply consume their
residual fractions. No split other than halves is needed.

## DT94 · How the possible futures are represented

Consider compulsory requests with one allowed repeat. With
an **explicit tree** of future requests, feasibility is
NP-complete under either rule. With a **fixed bound on the
number of leaves** it is polynomial.

For hardness start with ordinary 3-SAT and use the corresponding
test reduction above with existential choices only. Give each
variable one compulsory placement on its pair. Replies there
do not branch. One free choice of a test follows, with one
terminal batch per test. Binary free branching suffices. This
is an explicit polynomial-size tree, with one occurrence of
each common initial request. A proposed bank at each request
node is a polynomial certificate. Here a request with a single
successor has no informative reply. The Boolean routing reduction
above instead uses a compact graph with merging histories.

For the upper bound mark, on each root-to-leaf path, the node
spending the extra unit, or mark none. Require the union of
marks to meet each path at most once. For the movable rule the
marked node can take any one of its options, while all unmarked
nodes must fit with ordinary unit capacities. For the designated
rule the marked node must allow that bank and use it. Erase
the marked charges and apply [DT88](bank-games.md#dt88--two-replicas-close-under-composition)
to the rest, keeping the branches. Every feasible strategy is
covered by marking the second use on each path. Conversely
restoring the erased charges adds at most one extra use per
path. For $N$ nodes and $p$ leaves this costs
$(N+1)^p\operatorname{poly}(N)$.
[DT97](continuations.md#dt97--few-possible-paths-with-a-designated-bank)
and [DT99](path-budgets.md) remove the dependence on $p$ from
the polynomial exponent for both rules.

In particular, the threshold at one repeat is sensitive to how
much branching the controller must prepare for. It does not
mean that adding an available slot harms an individual computation.

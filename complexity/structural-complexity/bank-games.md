# Can the reads be assigned before their answers are known?

**DT85–86.** A bit is replicated on up to three memory banks.
Reading any replica gives exactly the same bit. The question is
whether an exact deterministic algorithm can compute one Boolean
function using **at most one read per bank on every input**.
All input bits are independent in the sense of a full Boolean cube.
The solver can inspect any bit at any time. There is no arrival rule.

| Computation | Deciding whether peak one suffices |
|---|---|
| Parity of a fixed set of bits | Bipartite matching |
| One parity chooses one of two further parities | NP-complete |
| A chain of binary choices selects a parity | PSPACE-complete |

For each hard family, once its dimensions are fixed **the Boolean
function is fixed too**. The instance is in the replica lists.
Even the losing instances admit peak two. In both reductions the
same computation fits at peak one if certain reads can be divided
between replicas. Giving this extra option changes no optimum at
any fixed nonnegative linear prices, even for other callers. The
cheapest replica costs at most the weighted average. Compare
[DT80](prices.md).

Here the complexity classes refer to deciding feasibility from
the explicit finite description. We charge probe loads when
running a strategy. Finding the strategy is a different problem.

[Exact games](check_bank_games.py) · [Resources](../RESOURCES.md)

## Enforcing the order with the output

Represent a Boolean function by its unique multilinear polynomial
on the cube over the reals. Uniqueness follows by successively
setting each variable to zero and one. A depth-$D$ binary tree
has degree at most $D$. More precisely, **every monomial of
degree $D$ must contain the root variable**. Expand the first
step as $(1-x)f_0+xf_1$ and induct on the children. This
elementary refinement of the [degree bound](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf)
will rule out speculative reads. Peak one with $D$ banks implies
depth at most $D$.

The parity of $s>0$ variables has a nonzero full monomial by
the formula $(1-\prod_i(1-2x_i))/2$. All its bits are necessary.
A single known batch therefore fits exactly when distinct banks
can be matched to its bits.

## DT85 · One feedback bit

There are $p>0$ control bits and two disjoint data blocks of
$q>0$ bits each. The control parity selects the block whose
parity is the output. There are $D=p+q$ banks.

With any positive number of controls still unread, the two
highest-degree monomials consist of all remaining controls and
one entire block each. Indeed expand the output as
$P_0+P(P_1-P_0)$ for the three parities, complementing $P$
if needed. Thus every peak-one solver must finish the controls
first, even after conditioning on any control prefix. It then
must read exactly the selected block.

Consequently feasibility is equivalent to assigning distinct
banks to the controls while leaving **both** blocks individually
matchable on the unused banks. For necessity, take one history
up to the last control request. Its bank is chosen before its
reply, and either block can still be selected. This also gives
an NP certificate. The two continuations need not coexist.

### Reduction

Use a tripartite three-dimensional matching instance with parts
$X,Y,Z$ of size $p$, each vertex in exactly three triples. We
use the NP-hardness in [Döcker, Dorn, Van Santvliet and Willger,
Corollary 8.3](https://arxiv.org/pdf/2611.31145#page=33).
Make one bank per triple, so $D=3p$ and $q=2p$.

* Each $x$ has a control bit on its three incident banks.
* The first data block has two bits per $y$, each on its three
  incident banks. The second does the same for $z$.

The controls occupy one triple per $x$. Each $y$ must retain
two banks, so at most one chosen triple touches it. Counting
forces exactly one, and likewise for $Z$. This is a perfect
three-dimensional matching. Conversely such a matching works.

Spreading each read in thirds is feasible since each bank pays
one third for its control and two thirds for the selected data.
With whole reads any matching within each batch separately gives
peak at most two. The assignment problem with two scenarios has
close precedent in [Matching Drivers to Riders, Appendix](https://drops.dagstuhl.de/storage/00lipics/lipics-vol207-approx-random2021/LIPIcs.APPROX-RANDOM.2021.12/LIPIcs.APPROX-RANDOM.2021.12.pdf#page=19).
The step here is to make the two stages compulsory in an
unrestricted decision tree for a total bit.

**Small obstruction.** Take four banks and control supports
12 and 34. Data supports are 13 and 24 in the first block,
14 and 23 in the second. Whichever two banks the controls use,
one block has a bit confined to those banks. Half reads fit.

## DT86 · Repeated feedback

We give a polynomial-size family, with no exponentially large
tree in the input. Start from [quantified 3-CNF](https://www.cs.toronto.edu/~vassos/teaching/c63/handouts/3CNF-TQBF.pdf).
Use the form
$$
             \exists x_1\ \forall y_1\ \cdots\
             \exists x_n\ \forall y_n\quad \Phi(x,y).
$$
Each clause has two or three distinct existential variables
and at most one universal literal. Here is a direct normalization.

1. Insert dummy variables to alternate. Copy each universal into
   a fresh existential variable after the original quantifiers.
   Replace its occurrences by the copy and add the two binary
   clauses enforcing equality. Remove tautologies and repetitions.
2. Whenever a clause has fewer than two existential variables,
   replace it by two clauses extending it by a fresh final
   existential literal in opposite signs. Repeat as needed.
   Their conjunction is the original clause for either value
   of the extra variable. This has constant overhead per clause.
   Pad the new prefix with unused universals to alternate again.

Assume at least one clause. Let $J$ be a power of two at least
the clause count, less than twice it. Pad the list by repeating
its first clause. The following function depends only on $n,J$.

### A fixed address calculation

Read a sequence of $L=2n+\log_2 J+1$ routing bits. The first
is a single raw input bit. At each later step $i$ there are
two independent raw bits $u_{i,0},u_{i,1}$. The preceding
routing reply selects which one to use.

* The first $2n$ replies alternate $y_1,a_1,\ldots,y_n,a_n$.
  The $a_h$ are auxiliary bits.
* The next field selects $j\in[J]$.
* The last reply is $b$.

Return the parity of a fresh block of $2n+1$ bits addressed
by $(j,b)$. Blocks at different addresses are disjoint.
There are $2J$ blocks and $D=L+2n+1$ banks. A graph prescribing
these requests has $O(nJ+n)$ nodes. It remembers the preceding
reply, then accumulates $j$, then tracks the parity. It never
needs to retain the string of $y$ replies.

**Why every routing step is forced.** After fixing a legal
prefix with $r>0$ steps left, expand the function as the sum
over remaining reply strings of the path indicator times its
selected parity. Each term contributes a degree-$(r+2n+1)$
monomial containing its $r$ routing variables and the $2n+1$
data variables. These monomials are distinct. The raw variable
at each later level records its predecessor reply, and the
terminal block records the final reply $b$. Hence there is no
cancellation. Their intersection contains exactly the next
routing variable. Every later level uses either of two variables
and either final bit is possible. The root argument forces
that next read. Induction gives the whole order. This is why
the last bit $b$ is included even though it plays no logical
role in the quantified formula.

### Placing replicas

Make two banks $(v,0),(v,1)$ for each variable $v$ of either
kind, a spare bank $*$, and one dedicated bank per routing
level after $2n$. This totals $D$.

* Read the bit giving $y_h$ on either bank of pair $x_h$.
  Interpret the bank **left free** as the assignment to $x_h$.
* The next bit giving $a_h$ has two possible raw addresses.
  Put the bit at address $y_h$ only on bank $(y_h\text{ variable},1-y_h)$.
  This leaves the true value of that universal variable free.
  Later selector and final routing levels use their dedicated banks.
* Each data block has one test bit and one other bit per
  variable. Other bit $v$ has replicas on the two banks of $v$
  and on $*$.
* Put the test bit of block $(j,b)$ on exactly the banks
  $(v,s)$ where $v=s$ satisfies a literal of clause $j$.
  Every test has two or three choices.

After routing, the test can be placed precisely when its clause
is true. If it takes the free bank of pair $v$, send other
bit $v$ to $*$ and all remaining bits to their own free banks.
Conversely the spare cannot serve the test.

A peak-one solver therefore chooses $x_h$ **before** $y_h$,
using only earlier replies. For necessity fix all $a_h=0$.
Every universal string and every clause can still be selected.
A winning quantifier strategy gives the converse algorithm
directly, ignoring the auxiliary replies when choosing assignments.

For membership in PSPACE, search the finite decision game to
depth $D$, storing partial input values and used banks. At any
node constancy can be tested by enumerating completions in
polynomial space. This proves PSPACE-completeness, with the
replica lists written out and only three options per bit.

### The fractional promise is automatic

Split reads giving $y_h$ equally across the two $x_h$ banks.
Read each $a_h$ as prescribed. In each data block split its
test equally between two fixed existential literal banks. Each
existential pair now has either two half-units or one remaining.
For its other bit use both free halves or one free half plus
half of $*$ respectively. The spare pays exactly one. For
the universal pairs simply use the remaining bank known from
the routing replies. Every added option is a fixed average of
two ordinary replicas.

Even on a false formula, peak two suffices. Use any assignment,
put the test on an allowed bank, and place the other bits as
if that test's pair had lost its free bank. A dedicated routing
bank never overflows. Thus distinguishing peak one from two
already contains the whole decision problem.

## DT88 · Two replicas close under composition

[DT92–94](one-repeat.md) study what happens if one bank may
be used twice, with either a fixed or a freely chosen bank.

Consider a finite directed acyclic graph of compulsory requests.
Each request lists one or two possible banks. Choose a free
one, consume it, then the reply chooses a successor. All
outgoing choices are possible. A bank can be used once.
Histories meeting at a node may have consumed different banks.
Free branching without a charge is also allowed.

For **every node**, the set of free-bank configurations from
which it is possible to finish is given by a conjunction of
positive clauses of size at most two. Allow true and false as
well. There are only quadratically many possible clauses on
$d$ banks, and one can compute the formulas in polynomial time
on the graph, even when it represents exponentially many paths.

Start at a successful leaf with true. At a request conjoin the
successor formulas to get $W$. Write $z_i$ for availability
of bank $i$. For an option $i$, let $U_i$ be the conjunction
of $z_i$ and all $z_j$ for clauses $z_i\lor z_j$ in $W$.
If $z_i$ is required alone, set $U_i$ to false. Then
$$
 z_i\land W[z_i:=0]\quad\equiv\quad W\land U_i.
$$
For options $i,k$ the answer is $W\land(U_i\lor U_k)$.
Distribute just the two conjunctions of units. This produces
only clauses of size at most two. Delete duplicates and continue
backwards. A single option or a free branch is even simpler.
Conversely every such nonconstant formula is realized by letting
a free branch choose a clause and asking for one bank from it.

This also decides the two-replica versions of DT85 and DT86.
In those computations a peak-one solver must follow the routing
rule. Within a required parity batch the order is immaterial.
Every bit must be read, and one successful path gives a matching.
For DT85, fix the control assignment of banks from the history
immediately before the last reply, as above. Thus a canonical
order of the controls suffices too. The resulting explicit graphs
are polynomial and all paths consistent with their edges are
possible. The conclusion concerns these forced computations.
It makes no assertion about optimizing an arbitrary Boolean
circuit with unrestricted alternative algorithms.

## DT89 · Remembering where the reads went

In the DT86 family there are **winning** instances where an
optimal controller must retain at least $r$ bits at one cut,
although the Boolean computation without the capacity restriction
uses $O(\log r)$ bits throughout. Count every persistent state
of the controller, including the program location if it depends
on the history. A probe returns just its data bit. There is no
external display of consumed banks.

Start with $2r$ quantifier pairs. Require
$x_{r+i}=y_i$ for $1\le i\le r$. Encode by two clauses per
equality, padding each with a fresh existential variable in
opposite signs as above to obtain the required clause shape.
There are $O(r)$ pairs and slots. The formula is true. For
the unbudgeted computation it suffices to store the preceding
reply, position, block index and running parity.

At the cut after $a_r$ fix the first $r$ auxiliary replies to
zero. Each of the $2^r$ universal histories is possible. If
two share a controller state, feed identical future routing
bits through the original $2r$ pairs. Those later raw addresses
depend only on the common last auxiliary reply and new replies.
The controller must choose the same later banks. At least one
required equality fails on one history, and an unsatisfied
clause can be selected after the padding variables are fixed.
This contradicts feasibility. So all histories need distinct
states. Storing the previous replies and bank choices costs
$O(r)$ bits for an explicit winning strategy.

The extra state remembers obligations created by past actions.
All these histories give the same remaining output function
on the unread bits. They differ in the legal ways of computing it.

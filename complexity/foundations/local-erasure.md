# How fast can a machine forget at minimum loss?

[Foundations](README.md) · [Reversible memory](../erasure/README.md) · [Finite checks](check_local_erasure.py)

A row can stop counting two objects separately when they acquire a
common identity. How much information can this one lost observation
erase? It depends on how many objects that row can see. The cost of
forgetting turns out to be exactly a coding problem. **The time to
forget has a further obstruction**, even with as many rows as we like.

The starting experiment and the two-predecessor argument come from
*One Mistake*, pages 1–2, in the companion collection `alien`.
That manuscript implements every map with unbounded row size and
studies connectivity and rigidity. We impose a row size bound, allow
multiple ticks and make no connectivity or rigidity assumption.
All definitions and arguments needed here follow.

## A tick

There is a finite set of objects. Object $v$ sees a fixed subset
$R_v$ of them. The rows $R_v$ are all distinct and have size at
most $q+1$, with $q\ge2$. At state $[a:b]$ just two distinct
objects $a,b$ are identified. Replace the elements in every row
by their current identities, counting each just once. Tomorrow
two objects are identified if their resulting rows agree. We
require every visited state, including the last, to have exactly
one identified pair. We say nothing about unvisited states.

The cost of a tick at $[a:b]$ is the number of observations lost
in this replacement,

$$
                     C([a:b])=\#\{v:a,b\in R_v\}.
$$

A computation starts at distinct designated states $P_x$. At a
common deadline $T$ the state must be $Q_{f(x)}$, with distinct
states for distinct results. We charge the sum $L_x$ of the tick
costs along that history. Names of the final states are specified
by the implementation. No outside record is retained. These
units count missing entries in rows. The experiment makes no
claim about energy dissipation.

## FC42 · The precise cost is a prefix code

**Theorem.** Nonnegative integer upper budgets $l_x$ are achievable
by one fixed finite system at some common deadline exactly when

$$
                 \sum_{x:f(x)=y}q^{-l_x}\le1
                 \qquad\text{for each output }y .
$$

Thus for any input distribution the least expected loss is the
average optimal $q$-ary prefix length within the output fibers,
weighted by their probabilities. All inputs must be encoded even
if they have probability zero. In particular

$$
          \mathbb E L_X\ge H_2(X\mid f(X))/\log_2 q .
$$

For a full-support law the optimum is less than this bound plus
one, by rounding conditional self-information up. For worst-case
cost it is exactly the ceiling of the base-$q$ logarithm of the
largest fiber. The coding inequalities are classical. The issue
here is which trees this particular local rule can realize.

### Reading a computation backwards

Draw the distinct occupied states at each time, keeping different
times separate. Each state has one successor, so the past of each
output is a rooted tree when read backwards. Its leaves are inputs.

If $[a:b]$ leads to $[u:v]$, the nonempty symmetric difference
$R_u\triangle R_v$ must lie inside $\{a,b\}$. If there are two or
more different predecessors, the difference must be a singleton
$\{z\}$. The two rows are then $S$ and $S\cup\{z\}$. Each predecessor
is $[z:x]$ with $x\in S$, since the smaller row must already contain
the other representative of the merged identity. Thus there are at
most $q$ predecessors, and each loses at least one observation in
the larger row.

Label each choice at a branch by a different $q$-ary symbol. Pass
through vertices with a single child silently. The resulting words
are prefix-free, with lengths bounded by $L_x$. This proves necessity.
Equivalently, at each branch the sum of the fractions of capacity
handed to the children is at most one. The entropy inequality also
follows by adding the conditional entropies of the reverse choices.
Each genuine choice carries at most $\log_2 q$ bits.

### Building one apparatus from the code

By the prefix condition, form a tree per output with code lengths
$l_x$. For example, in increasing order of length reserve a free
node at that depth and exclude its descendants. The displayed
inequality guarantees room. Pad short paths with unary vertices
to a common depth $H=\max l_x$. Unary vertices cost nothing.
The depth-zero case can simply use the designated inputs as outputs.

Give each tree vertex $t$ a state $[a_t:b_t]$ on two fresh objects.
Each internal vertex with children $u$ gets another object $z_t$
and one $x_{tu}$ per child. All these auxiliary objects are fresh.
The desired two ticks for the edge from $u$ to its parent $t$ are

$$
          [a_u:b_u]\longrightarrow [z_t:x_{tu}]
                           \longrightarrow [a_t:b_t].
$$

Here are all the rows needed, with $A_t=\{a_u:u\text{ child of }t\}$
and $S_t=\{x_{tu}:u\text{ child of }t\}$.

| Object | Row |
|---|---|
| $z_t$ | $A_t$ |
| $x_{tu}$ | $A_t\setminus\{a_u\}$ together with $b_u$ |
| $a_t$ | $S_t$ |
| $b_t$ at a branch | $S_t\cup\{z_t\}$ |
| $b_t$ at a unary vertex | $\{z_t\}$ |

At the first tick exactly the first two corresponding rows agree.
No row contains both $a_u,b_u$. At the second tick just the two
parent rows agree. Only the larger parent row loses an observation,
and only at a branch. Rows in different groups have disjoint
nonempty supports, and the identified elements at each tick lie
within one support group. Thus no other equality is introduced.

For any objects still lacking rows, give each a private marker as
its singleton row. Give each marker a row consisting of itself and
the next marker in a cycle of length at least three, adding spare
markers if needed. All rows are distinct, the markers never merge,
and no row exceeds the size bound. This supplies the promised fixed
system with deadline $2H$. Suppressing unary vertices of the code
before padding can only improve the cost.

## FC43 · A sharp time bound at minimum loss

Erase $q^h$ distinct initial pair states to one common pair. With
minimum worst-case loss $h$, the least number of ticks is

$$
                  T_q(h)=
                  \begin{cases}
                    0 & h=0,\\
                    1 & h=1,\\
                    2h-2 & h\ge2.
                  \end{cases}
$$

The same answer holds at minimum mean loss for uniform inputs.
For example, eight inputs with three contacts per row require
three lost observations each and **four** ticks. The naive tree
of reverse choices has enough leaves after three ticks. Its
shared rows prevent that schedule.

**Equality in the coding bound.** With $q^h$ leaves and all costs
at most $h$, every leaf has exactly $h$ branching ancestors, every
branch has exactly $q$ children, every branch transition costs one
and every unary transition costs zero. Indeed a shorter code or
unused child slot would contradict equality of the capacity sum.
For uniform inputs with mean loss $h$ the same conclusion follows
by strict convexity of $q^{-l}$ and the coding inequality.

At a fixed time draw the occupied pair states as edges on the
objects themselves. Read time backwards. Until reaching the inputs,
each edge has one of two types.

* **Branch.** The endpoint rows are $S,S\cup\{z\}$ with $|S|=q$.
  The children are precisely $[z:x]$ for $x\in S$. No row other
  than $S\cup\{z\}$ can contain $z$ and any $x\in S$, since this
  would make that child's cost at least two.
* **Free.** The rows have equal sizes and differ by an exchange
  of two elements. Their only child is that exchanged pair.
  Indeed a singleton difference would already cost one.

Children of distinct edges at one level are disjoint as **sets of
pair states**, by determinism. They may share individual objects.

### A four-cycle can gain at most two branches per tick

Given a simple cycle of four occupied edges, one can choose a
child of each so that the four children again form a simple
four-cycle. At most two of the four parent edges branch.

To see this, count changes of row size around the cycle. A branch
joins sizes $q,q+1$ and free steps keep size fixed. A large row
cannot be the larger endpoint of two branches. If the dropped
elements were $z,w$, the child $[z:w]$ would be common to both.
Thus four branches are impossible.

If there are no branches, the four exchanged pairs are distinct.
Their indicators sum to zero modulo two, since the four row
differences telescope. Four distinct edges with all degrees even
form a four-cycle.

If there are two branches, they cannot be opposite. In that case
the two large rows would be joined by a free exchange. Starting
from the large row $S\cup\{z\}$ of one branch, the neighboring
large row must be $S\cup\{w\}$. Keeping $z$ would also keep at least
one member of $S$ since $q\ge2$, violating the cost-one condition.
The second branch must drop $w$. Dropping a member of $S$ would
charge a pair inside $S$ to both large rows, since $|S|\ge2$.
But dropping $w$ repeats the small row, impossible for distinct
objects.

Consequently the two branches meet at the small row $S$. The two
large rows are $S\cup\{z\}$ and $S\cup\{w\}$. The remaining vertex,
joined to them by free exchanges, has row $S\cup\{v\}$ by the same
cost-one condition. For any $x\in S$ choose the branch children
$[z:x],[w:x]$. The free children are $[z:v],[w:v]$. This gives
the required four-cycle.

### Lower bound on the deadline

Proceed by induction on $h$, starting with the immediate bound
$T\ge h$ for $h\le2$. Take $h\ge3$. Discard any initial run of free
reverse steps at the root.
If some child of the first branch is free, following that branch
and at least one free step leaves a complete subtree with $h-1$
branchings still owed. Induction gives $T\ge2+2(h-1)-2$.

Otherwise the first branch gives a star of $q$ pair states
$[z:x_i]$, all branching at the next reverse tick. Their common
vertex $z$ must have the small row $S$, as a large row cannot
support two branches. The other rows are $S\cup\{w_i\}$ with
distinct $w_i$. The next level contains all $[w_i:y]$ for
$y\in S$. These form a complete bipartite graph with $q$ vertices
on each side, in particular a four-cycle.

Every edge of this cycle still owes $h-2$ branchings. Follow the
cycle backwards by the lemma, keeping one child per edge.
The four resulting paths must accumulate $4(h-2)$ branchings
but can add at most two per tick. Hence the remaining time is
at least $2(h-2)$ as required. This argument tracks the edges
through their parent relationships even if their cyclic order
changes.

### Matching construction

For $h\ge2$, implement the first $h-2$ reverse levels of the full
$q$-ary tree by the two-tick construction. At each exposed pair
$[a:b]$ implement the last two levels in just two ticks altogether.
On fresh objects $z,x_1,\ldots,x_q,w_1,\ldots,w_q,y_1,\ldots,y_q$
put $X=\{x_i\}$ and $Y=\{y_j\}$, where the braces range over all
indices. Use rows

$$
       R_a=X,\quad R_b=X\cup\{z\},\qquad
       R_z=Y,\quad R_{x_i}=Y\cup\{w_i\}.
$$

The $q^2$ inputs $[w_i:y_j]$ go to $[z:x_i]$ and then $[a:b]$,
losing one observation at each tick. Complete missing rows with
the same markers as before. For $h=1$ use only the branch at
$[a:b]$, taking $[z:x_i]$ as inputs. This proves sharpness.

## What changes if loss is cheap?

**[FC50–56 answer this question](erasure-rate.md).** Three contacts
give a strict improvement from $2h-2$ ticks to $3h/\log_2 3+O(1)$
for $2^h$ inputs. Four or more contacts give at most a constant
saving. What must be readable after the deadline can change the
order of growth.

The time proof above uses equality of the coding bound. A second loss
on one incoming pair invalidates the exclusion on the other rows.
How many distinct inputs can reach one state in $T$ ticks with
the same row size bound and **no** loss constraint? Can extra loss
buy an asymptotically faster erasure? The [checks](check_local_erasure.py)
compute full row quotients for examples and independently examine
the four-cycle lemma on small row systems.

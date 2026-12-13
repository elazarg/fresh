# A movable repeat with few future paths

**DT99, resolved.** In an explicit request tree with at most two
banks per request, $p$ leaves and $N$ nodes, deciding feasibility
with **one freely placed repeat per path** takes deterministic time

$$
                   2^{O(p^2\log(p+1))}N^{O(1)}.
$$

The exponent of $N$ is independent of the number of leaves.
The algorithm also recovers a policy. This improves the
[DT94 enumeration](one-repeat.md#dt94--how-the-possible-futures-are-represented)
in its dependence on tree size. For a designated bank the
[DT97 algorithm](continuations.md#dt97--few-possible-paths-with-a-designated-bank)
has a smaller dependence on $p$.

[Implementation and checks](check_path_budgets.py) · [Open questions](../FRONTIERS.md)

[DT101–102](path-witnesses.md#dt101--a-small-set-of-pins)
extract a bounded set of histories witnessing failure by keeping
only the terminal flow certificates of this search.

## One exceptional charge can belong to many futures

A request lists one or two possible banks. Choose one, then the
reply selects a child. Each leaf permits one bank to be read
twice, all others once. A policy on the explicit tree simply gives
a choice at each request node. Free branches are allowed.

Give each allowed node-bank pair a Boolean variable. Hard clauses
forbid choosing both banks at a node or choosing the same bank
at two comparable nodes. Give each request a **soft** clause
requiring at least one of its choices. A violation uses one unit
from **every** descendant leaf's budget, each initially one.

Given a feasible policy, erase the second use of a bank on
each path. Whether a node is such a use depends only on its
ancestors. Conversely an unserved request can be sent to either
of its banks. On each path there is at most one such request
and all the other charges are distinct. The encodings are
therefore equivalent. The reduction does not guess where the
repeat occurs.

## A more general algorithm

Use hard and soft clauses of size one or two. Each soft clause
has a nonempty set of colors. A violation consumes one unit of
every indicated color. Let $k$ be the sum of all integer budgets.
The following algorithm uses $2^{O(k^2\log(k+1))}$ times polynomial
work. Zero budgets simply forbid violations of that color.

The ingredients have close precedents. We use the path coloring
argument of [Kratsch, Li, Marx, Pilipczuk and Wahlström on
multi-budgeted cuts](https://link.springer.com/article/10.1007/s00453-019-00609-1)
and the connection from Almost 2-SAT to directed pair cuts
in [Kim et al., Section 4](https://pure.royalholloway.ac.uk/files/44944261/stoc_cr.pdf#page=9).
We give the combined proof below. The key point for the application
is that a clause can carry several budgets and still costs just
one cut arc. No general algorithm for arbitrary binary-encoded
weights is claimed.

### Compressing one more clause

Process clauses in order, keeping a feasible assignment for the
prefix. When adding a clause, put it and all previously violated
clauses into a list $B$ of size at most $k+1$. The old assignment
satisfies every other clause. Enumerate the new values of all
variables mentioned in $B$, at most $2(k+1)$ bits. Evaluate $B$
under that guess, rejecting hard violations or budget overruns.
Subtract its charges and pin those values for the remaining
problem. A feasible extension must occur in one of the guesses.

Flip coordinates so the old assignment is all false. Each remaining
clause now has a negative literal. Use vertices for the variables
that might become true, a source $s$ and a sink $t$. Source side
means true. Force a vertex true by a hard arc from $s$, false
by a hard arc to $t$. Only arcs going **out** of the source
side are cut.

* An implication is a directed arc. A negative unit is an arc
  to $t$. Use the original charges, or a hard arc as appropriate.
* A hard clause $\neg x\lor\neg y$ forbids the pair $x,y$
  from both being on the source side.
* For a soft clause of that form, introduce a new vertex $z$,
  an arc $x\to z$ carrying the clause colors, and the hard
  forbidden pair $z,y$. When $x,y$ are both true the charge
  is unavoidable. In every other case set $z=x\land\neg y$
  to avoid it.

Thus any solution maps back without increasing a single charge.
The conversion does not use two independent copies of a paid
implication. Such copies might count a violation twice.

### Cut with forbidden pairs

We need a source side containing $s$, omitting $t$, containing
no forbidden pair, with every color within budget on its outgoing
arcs. Give every soft arc capacity one and every hard arc capacity
$k+1$. Compute a maximum integral flow, stopping and rejecting
if its value exceeds $k$. A valid cut can contain at most $k$
soft arcs. Otherwise decompose the flow into $\lambda\le k$
unit source-to-sink paths, dropping cycles. Soft arcs occur on
at most one path.

Take the vertices reachable from $s$ in the residual network.
This is the **smallest source side** of a minimum cut, since
no minimum source side has an outgoing residual arc. It is
contained in every minimum source side.

1. If this set contains a forbidden pair, branch on which
   endpoint to pin false by a hard arc to $t$. At least one
   branch preserves any solution. In each branch the minimum
   cut value strictly increases, because every previous minimum
   source side contained both endpoints.
2. If there is no forbidden pair and this cut is within the
   color budgets, return it.
3. Otherwise, for each color $i$ guess a subset $P_i$ of at
   most $b_i$ of the $\lambda$ paths, where $b_i$ is the
   remaining budget. Harden each soft arc on path $j$ if
   **any** of its colors $i$ has $j\notin P_i$. One guess
   preserves any fixed solution. Choose the paths on which
   its cut pays color $i$. The paths are disjoint on soft
   arcs, so the number of such paths respects $b_i$.

After step 3, either the minimum value increases or **every**
remaining minimum cut is within the color budgets. Indeed the
old flow is still feasible. At value $\lambda$ each path must
cross an outgoing cut arc, and the cut consists of exactly
one such unit arc per path with no extras. A color can appear
only on the paths guessed for it. This works even if a sought
nonminimum solution crosses a path several times. At unchanged
value we can now only accept or encounter step 1.

The minimum value increases at most $k+1$ times. At any fixed
value the color step occurs at most once on a branch. It has
at most $(k+1)^k$ guesses, by assigning each budget slot a
path index or a blank. This proves the claimed time bound,
including the prefix iterations and the guesses for $B$.
Residual reachability is essential. Branching on an arbitrary
minimum cut need not increase its value.

## Scope

The proof applies directly to different quotas on different
root-to-leaf paths if the quota counts **all uses beyond the
first** with no per-bank ceiling. With one repeat the ceiling
of two is automatic. Larger quotas with a separate per-bank
limit require a different argument. An acyclic graph can have
exponentially many paths, so this is consistent with the
[PSPACE result](one-repeat.md).

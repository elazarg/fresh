# How many pasts can one future distinguish?

[A movable repeat](one-repeat.md) · [The original merge question](continuations.md) · [Finite checks](check_path_witnesses.py)

**Update.** [DT103–106](threshold-witnesses.md) tighten the
branching singleton case below to single exponential bounds.

At a cut, all histories face the same explicit tree of requests.
A request offers one or two banks and all replies remain possible.
The controller must use a single policy for the family and cannot
inspect bank loads. Each history has already used some distinct
banks once. On the whole run, including the past, at most one
bank may be used twice, the others at most once. Call a family
**incompatible** if it has no common policy.

How many histories suffice to witness incompatibility? In the
unit model [DT95](continuations.md) gives two. With a movable
repeat the answer depends on the **number of banks already
used in a single history**.

| Past uses per history | One fixed path | Tree with $p$ leaves |
|---|---|---|
| At most one | Two histories suffice and may be needed | At most $2^{O(p^2\log(p+1))}$, sometimes at least $p$ |
| At most two | Unbounded | Unbounded |

The upper bounds are independent of the length of the future,
the number of banks and the number of candidate histories.
They concern an individual merge. Subsequent memory is unrestricted.

## DT100 · One fixed path

With two prior uses, even a fixed sequence can test an arbitrary
2-CNF formula. For each variable request one of two private banks
representing its two values. Every future choice sequence uses
distinct banks. A history that has used the two banks for a
forbidden pair of values on different variables permits precisely
the sequences avoiding that pair. A second overlap would require
a second repeat. The common policy exists exactly when the
conjunction of the clauses is satisfiable.

For a minimal obstruction use $m$ variables on a cycle, $m\ge3$.
Demand equality across each successive edge except the closing
edge, where we demand inequality. Each edge takes two histories,
one per forbidden pair. Removing any history permits an assignment.
Satisfy the other edges along the resulting path, choosing its
initial bit to violate just the removed constraint. Thus all
$2m$ histories are necessary. These histories can arise by a
free branch selecting one of the indicated pairs of compulsory
reads before the merge.

Now suppose each history has used at most one bank. Let $S$ be
the union of the past uses. Any future sequence with distinct
choices works for every history. Otherwise a repeat is unavoidable,
and a common sequence must avoid $S$ altogether. Indeed any
overlap with a history would be another excess use. Conversely,
a sequence avoiding $S$ with one repeat works.

For a subset $U$ of requests let $V(U)$ be the union of its
bank lists. If $|V(U)|\ge |U|$ for all $U$, Hall's theorem gives
a matching covering the path. Otherwise a repeat is unavoidable.

Fix **one** originally deficient set $D$, so
$|V(D)|\le |D|-1$. If it already has deficiency two, the path
itself fails. If any $V(D)$ bank is missing, that one history
suffices. In the remaining case the requests of $D$ must use
all their banks, spending the repeat. Every request outside
$D$ now needs a distinct bank outside $V(D)\cup S$. This is
also sufficient, provided $D$ itself can be served, which can
be tested without histories. For a failed matching outside $D$,
take a violating subset and split into components using the
lists **after** deleting $V(D)$ but **before** deleting $S$.
Some component is deficient after deleting $S$. Its $r$ requests
started with at most $r+1$ options in total, since in connected
order each request after the first adds at most one. Removing at most
two of those banks already gives deficiency. Thus two histories
suffice. A forced double use of a private bank followed by a
request on $A,B$ and the singleton histories $A$ and $B$ attain
the bound.

## DT101 · A small set of pins

Here is a general fact about the [DT99 algorithm](path-budgets.md).
Fix a 2-CNF formula with hard clauses and soft clauses carrying
nonempty sets of colors. Each violated soft clause consumes a
unit of each of its colors. Let $k$ be the total budget. Suppose
some added hard unary constraints, called pins, make the problem
infeasible. Already a subset of at most
$$
             F(k)=2^{2k}\,2(k+1)\,[2(k+1)^k]^{k+1}
$$
pins makes it infeasible. A witness can be found in
$2^{O(k^2\log(k+1))}$ times polynomial work (constant parameter
factor at $k=0$).

**Proof.** If the unpinned instance fails, take the empty set.
Otherwise take a feasible assignment before adding pins. Set
aside its at most $k$ violated clauses. Enumerate the values of
their variables, at most $2^{2k}$ guesses. Reject guesses
exceeding the budget and subtract the charges of each surviving
guess. Flip coordinates by the original assignment and use the
DT99 cut conversion on the other clauses. The guessed variable
values and added pins are hard source or sink arcs. Only the
latter are candidates for removal.

Consider one unsuccessful cut search with total remaining budget
$b\le k$. For a terminal rejection, the flow exceeds $b$.
Keep the added pins used on $b+1$ unit flow paths. Simple paths
use at most two such arcs each, one at each end. Those paths
still certify rejection after deleting every other added pin.

At an internal node take the union of the witnesses returned by
its children. Why does this work when the smaller instance may
have a completely different minimum cut?

* For a forbidden pair the two branches force one endpoint or
  the other to be false. The pair remains forbidden under pin
  removal. The branches still exhaust the possibilities.
* For a color step, DT99 chooses paths and branches on which
  paths may pay each color. After removing pins the original paths
  may be broken. Their **sets of soft arcs are still disjoint**.
  Any feasible cut can therefore pay color $i$ on at most its
  budget's worth of these sets. One original branch preserves
  that cut, even if its old flow has disappeared.

Thus the entire tree still proves rejection. The minimum flow
value in the original search increases after each pair step,
and at any fixed value at most one color step occurs along a
branch. A color step has at most $(k+1)^k$ children. At most
$k+1$ levels of each kind contribute, bounding the leaves by
$[2(k+1)^k]^{k+1}$. Take the union over guesses to obtain $F(k)$.
One can also minimize pins greedily by repeated calls to DT99.
Every inclusion-minimal obstruction satisfies this bound.

## DT102 · How many pasts are needed?

With at most one past use per history, let $S$ again denote
their union. A common policy has exactly two possibilities on
each leaf path.

* If its future choices are distinct, the path works for everyone.
* If there is a duplicate, only one excess use is possible and
  **every choice on this path** must avoid $S$.

Guess a subset $A$ of the $p$ leaves allowed to use a duplicate.
Impose avoidance of $S$ on every path in $A$, whether or not
it ultimately repeats. Give these leaves budget one and all
other leaves budget zero. Every policy appears in at least one
guess by taking exactly the paths that repeat.

Apply DT99. The variable for choosing a bank at a request is
pinned false if the request is on a path in $A$ and the bank
belongs to $S$. Check separately that each such request has a
surviving option, since any unserved request in the cut encoding
must be filled back in. Failure here needs at most two histories.
Otherwise the encoding is exact. Infeasibility for this guess
is then witnessed by at most $F(p)$ pins by DT101, each from
a single history. An infeasible pinned formula alone already rules out any legal
policy.

Take the union over all guesses. At most $2^p F(p)$ histories
suffice, or one arbitrary history if infeasibility was independent
of the past. This proves the upper bound. The same argument
gives a list of forbidden subsets of size at most $F(p)$ for
a tree starting with arbitrary unavailable banks and a fresh
repeat allowance, by taking $A$ to be all leaves. A list may
be long. The bound controls each witness individually.

### Deciding a merge with longer pasts

The same running time, $2^{O(p^2\log(p+1))}$ times polynomial
work in the full input, suffices to **decide** compatibility
even when each history has used arbitrarily many distinct banks.
For paths allowed to repeat, keep the same avoidance test.
On every other path the future choices must be distinct, and
each history may overlap them in at most one bank. Forbid any
two choices along that path whose banks occur together in a
single history. These are hard binary clauses. All requests
on that path must be served in the formula because its budget
is zero. Thus filling omitted requests cannot invalidate these
clauses. DT99 applies as before. DT100 shows why the pin bound
cannot extend to arbitrary collections of these binary clauses.

### A linear lower bound

For $p\ge2$ use $p$ singleton histories consuming banks
$a_1,\ldots,a_p$ respectively. Write $A_i$ for the proposition
that $a_i$ is free in every history under consideration. In a
shared prefix guess Boolean values $z_1,\ldots,z_{p-1}$ by
requests on disjoint fresh pairs, leaving the chosen value free.
A branch then challenges any one of the $p$ clauses
$$
   A_1\lor z_1,\quad
   \neg z_{i-1}\lor A_i\lor z_i\ (1<i<p),\quad
   \neg z_{p-1}\lor A_p .
$$
This chain is feasible exactly when some $A_i$ holds. For an
endpoint clause first force a repeat on a new private bank and
then issue the two-option request on its literals. For a middle
clause with bank literals $u,v,w$ issue requests on $(u,v)$
and $(v,w)$. If one bank is commonly free, choose it and a
distinct other bank, paying at most one repeat. If none is
commonly free, the history consuming $a_i$ has all three banks
already used after the guesses. Both requests would be excess
uses. The test works because there is only one physical past
bank in that clause.

All $p$ histories are necessary here. [DT103–106](threshold-witnesses.md)
give a stronger construction forcing $2^p$ histories and an
upper bound of $2(1+e)^p$.

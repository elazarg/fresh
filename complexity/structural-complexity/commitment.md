# The cost of keeping a choice open

**DT47.** Two deterministic devices solve **every search problem
on their answer alone at exactly the same cost**. Give the caller
an independent lookup table. One device now costs three, the
other $N$. All computations are exact and every pair of inputs
is legal. The same separation works with two copies of a single
device type and no outside input.

The difference is when the caller has to decide what to ask.
A keeps a row available while the caller looks something up.
B will carry out any prescribed list, but a new list may use
a different row. The row assigned to every list is fixed before
the computation starts.

## Two ways to inspect a marked square

Let $N\ge3$. The answer is $y\in\{\bot\}\cup[N]^2$, a board
with at most one marked square. The board is represented by
the mark's address or the symbol for no mark.

Both devices have a fallback revealing $y$ at cost $N$.

* A has a hidden row $r\in[N]$. At cost one, specify a column
  $j(i)$ for each possible row $i$ and get $(r,[y=(r,j(r))])$.
  The row is the same throughout.
* A request to B is a table $J$ of $N$ lists of columns, one
  per row, all of the same length $1\le t\le N$. The cost is
  $t$. B has a hidden row $r_J$ for each distinct request table.
  It returns $r_J$ and the match bits for the list $J(r_J)$.
  Repeats of the same table get the same reply. Every assignment
  of these rows is possible independently of the answer.

Allow repeated columns. As usual a weighted reply can be encoded
as $t$ additive shares, each a unit probe, with every compatible
sharing allowed. For the lower bounds answer zeros until the
last distinct share, then obtain the reply. This realizes a fixed
legal input on every path. The arity of a unit probe can be large
here. A binary version is given below.

### Exact equality on the whole class of standalone tasks

Any B tree can be executed on A at no extra cost by using
$r_J=r$ for every table. For each of the $t$ positions request
the corresponding column vector. Constant-column requests suffice
in the separating caller.

Conversely let an A algorithm cost $t<N$ for some relation on
$y$ alone. For each possible row run the algorithm on the empty
board. Record the columns tested, padding each list to $t$.
Submit these lists in **one** B request. If any match bit is
one, the exact mark is known, so a legal output can be chosen.
Otherwise the algorithm would have taken precisely the simulated
empty-board path on the returned row. Its output works. Cost
zero and the fallback at $N$ cover the two endpoints. This proves
equality, allowing arbitrary finite output sets and relations.

### One small conversation

There is a second independent input $z\in[N]^N$. A lookup of
$z_i$ costs one. Output any row $i$ such that

$$
                            y\ne(i,z_i).
$$

All but at most one row work. On A take a first probe to learn
$r$, read $z_r$, and test $(r,z_r)$. On a miss give $r$.
On a hit give any other row. Two A probes and one lookup suffice.

For B fix a putative algorithm of cost below $N$. Do not allow
the fallback. On each **new** table choose a fresh row whose
lookup value has not been read and which has never been returned
before. Such a row exists since every previous table or lookup
costs at least one. Fix its lookup value outside the list
submitted for this row, possible since $t<N$. Return this row
and all misses. Supply consistent answers to repeated requests,
and arbitrary values on fresh lookups.

At termination **every** mark $(i,z_i)$ remains possible after
completing the lookup table. All previous misses still hold.
In particular the proposed output could be the sole invalid
row. The partial assignments extend to ordinary fixed inputs,
so no algorithm of cost below $N$ works. The fallback alone
suffices at $N$ by avoiding the marked row entirely. On A two probes cannot suffice either. With
a lookup before the first device probe choose a different row.
With a device probe before the lookup choose its lookup value
outside the tested column. With no lookup or no device request
again every diagonal mark can be kept possible. Thus the exact
costs are $3$ and $N$.

### Why the freedom to choose the output matters here

On A a **unique** function of $y,z$ costing less than $N$
cannot depend on $y$. Fix $z$ and any mark. Choose a hidden
row different from the mark's row. The mark produces exactly
the empty-board transcript. Correctness fixes the same output
in both cases. The same reasoning applies separately in every
coordinate of a product. For a fixed number of external inputs
or many independent board copies, an algorithm of cost below
$N$ can therefore be run using fictitious empty boards for free.
The reverse simulation from B to A works with any client.

The finite Boolean transformations in [DT16](short-test.md) can
preserve an additive price by adding common work. Here we ask
for a separation in **polynomial feasibility**. Sufficiently
large common work can destroy that separation.

### Two identical copies

Form two tagged devices, one using the A board and one using
the B board. Each has a second possible type carrying the lookup
table, with the ordinary lookup probes on that type. The tag
is public, the answer includes the tag, and each type uses only
its corresponding probes. Standalone costs still agree for
every relation by solving the two restrictions and taking the
maximum. With two copies require the row task on board-then-table
tags and a fixed output otherwise. This is a total task. It
has costs three and $N$. If the tag is read by a dedicated
unit probe before any other access, the same polynomial
separation holds.

## DT48 · Charging for the requests

The table $J$ above can have length at least $N$. Merely
declaring $N=2^n$ does not give a small caller that writes
arbitrary tables. Here are two distinct ways of charging more.

**Binary probes.** In the weighted model replace each bit of a
price-$t$ reply by its own parity of $t$ unit binary probes.
Reading any first completed bit costs at least $t$. Simulate
all unfinished blocks by zeros, buying the weighted reply
on the first completed bit and caching it. This preserves the
$N$ lower bound. Reading a whole weighted reply now costs at
most $t(\lceil\log_2(N+1)\rceil+t+2)$ for a board request or
the fallback, by a fixed-length encoding. A lookup costs
$O(\log N)$ bit reads. Thus with $n=\log_2 N$, polynomial
standalone probe budgets still agree in both directions,
while the conversation costs $O(n)$ versus at least $2^n$.
This counts probes only.

**Uniform callers with serial requests.** Here is a variant
that charges for computing and writing the request itself.
Take $N=2^n$ and give A the simpler interface where a request
specifies one column independent of the row. A B request is
a program with a unary time allowance $t\in[1,N]$. Given
$n$ and a row, the program generates a list of at most $t$
columns with no access to either device or the lookup table.
Truncate after $t$ steps, ignoring incomplete or invalid
columns. Return the selected row and the corresponding match
bits. The selected row is again fixed by the complete request
string. Cap code length at $N$ and give malformed requests
a fixed empty response. Require a fresh serial message for each
request. Charge its entire length, local machine steps, and
all returned data. The fallback takes at least $N$ ticks
on both services. The parameter $n$ is public in unary.

No infinite oracle is needed. One implementation stores a
dictionary with at most $N$ named request strings, each of
length at most $O(N)$, and a default row for all other strings.
The dictionary can be a private trie with $O(N^2)$ nodes,
$O(n)$-bit addresses and a bounded number of memory accesses
per request bit. Its contents are part of the hidden input,
not advice available to the caller. Both the dictionary
lookup and bounded universal simulation take polynomial work
in $n$, request length and the unary allowance on a random
access machine. The lookup table also has direct addressing.
Initialization of the given input memories is uncharged.
The interface exposes no timing or internal addresses.

* A polynomial B algorithm can run on A by using the constant
  dictionary whose default is A's row. One preliminary A probe
  gives that row. Generate each requested list by bounded
  simulation and test its columns individually.
* For a polynomial A algorithm for a fixed standalone relation,
  compile its **empty-board execution** into a program that
  takes a row and emits the columns it would inspect. The time
  allowance can be chosen polynomial in $n$ from the algorithm's
  clock. After the single B request, rerun the algorithm locally
  on the returned row. A hit gives the entire board for that
  simulation, so no arbitrary search for a valid output is
  needed. Otherwise the empty-board run is faithful. The
  finitely many sizes where a polynomial exceeds the cap can
  use the fallback and simulate an arbitrary fixed row.

The same conversation still costs polynomial time on A.
Any purported B computation with fewer than $N$ ticks can
submit fewer than $N$ programs. The previous fresh-row
adversary applies verbatim, since each submitted list has
length at most its paid allowance. The resulting dictionary
fits the stated finite memory. The tagged construction works
with the same convention.

This separates uniform access to **supplied services**, with
the size parameter measuring address width. It does not
separate ordinary language classes on explicit inputs.
The exponential storage and the boundary around the private
memory are substantive resources here. In particular a caller
given a direct address of the stored mark could simply read it.

[Checks](check_exclusion.py) verify the small boards and
the distinct commitments needed in the lower bound.

## The next comparison

**Update.** [DT50](rectangle-transfer.md) answers the unique-bit
question below. [DT56](private-paths.md) gives sharp binary
examples for both output conventions. [DT111–113](choice-budget.md)
settle the question below for general relations. The largest loss
has linear order in $q$, including for binary probes.

**DT50.** Suppose all standalone search tasks transfer with
polynomial cost, with no bound on the number of possible
answers. Must every interleaved client with a unique Boolean
output transfer too? The present board construction cannot
witness a failure, since any cheap unique output ignores the
board. A weaker first test is a relation with only two possible
output names, allowing both at some inputs. A second question
is quantitative. For tasks on $q$ possible device answers,
[DT45](exclusion.md) gives a linear factor from exclusion.
The board gap has order $\sqrt q$ even after matching all
standalone relations. What is the largest factor under this
stronger hypothesis?

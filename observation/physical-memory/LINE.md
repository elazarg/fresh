# A line from who can hear a pair

[SHARE](SHARE.md#in-motion-share-two-events) asks for laws for flat spacetime
with free motion. **One spatial dimension has a finite answer.** Two people
who have received different news can serve as the two coordinates of all
the other events.

Take some mutually unrelated signals in a history. Draw an edge between
two of them if a listener in that history has heard exactly those two
among the selected signals. All listeners must occur together. Ignore
other marks when deciding what each listener has heard.

| Pair graph requested | Signals | Listeners | On a line |
|---|---:|---:|---|
| A path of two edges $ab,bc$ | 3 | 2 | yes |
| A triangle $ab,bc,ca$ | 3 | 3 | no |
| A three-way branch $ab,ac,ad$ | 4 | 3 | no |

These are ordinary orders with one chain per mark. Require the indicated
edges. Other marks are unnecessary by Forget. Each listener is unrelated
to each missed signal, by transitivity and the unrelatedness of the
signals. Distinct listeners are unrelated since they have heard different
pairs of the same size.

**Theorem.** A family of histories is exactly that of a flat spatial line
with free motion if and only if it satisfies

1. the [six laws](LAWS.md#the-laws),
2. [Share events](SHARE.md#in-motion-share-two-events) and
   [Regroup](FLAT.md#putting-a-traveller-back-together),
3. the three verdicts in the table.

Share events identifies the two selected marks of two experiments whenever
the pairs have the same relation, matching earlier to earlier for a related
pair. Regroup allows any partition of an order into chains. Equivalently one
can start with ordinary orders and apply the six laws to all their chain
partitions. The finite tests use five, six and seven **events**, respectively.
They put a bound on branching and cycles in the pair graph, with no mention
of coordinates or a precomputed list of all orders on a line.

## Why the line passes

In the two coordinates $t-x,t+x$ an event reaches another when both
coordinates increase. Finite strict histories permit perturbing away
ties. Thus a line gives exactly the intersections of two linear orders.
For the converse take ranks $u,v$ in the orders, let $t=(u+v)/2$,
$x=(v-u)/2$, and interpolate each desired chain at speed below one.

On an antichain, sorting by the first order sorts the second backwards.
A listener has heard an interval in this list. It can hear exactly two
only if they are consecutive. This excludes both the triangle and the
branch. The path occurs for three simultaneous signals at positions
$-1,0,1$ and listeners at $-1/2,1/2$ at time $3/4$.

The other laws follow from [LAWS](LAWS.md), interpolation, and merging
the two linear orders of two experiments. For an unrelated shared pair
exchange the two orders of one experiment if needed. Within each order
the selected marks then agree in order and the two lists can be merged.

## Why there are no extra orders

Consider any allowed finite order $P$. In this proof we may return to
singleton chains at any step by Regroup.

**Surround the experiment.** Put a mark $t$ strictly above all of $P$.
Indeed, if there are two maximal marks, Share events with an unrelated
pair having a common successor. The number of maximal marks decreases.
If there is just one maximal mark, double it. The dual argument gives
$o$ strictly below all of $P$. Both little shapes needed here occur in
the positive path test.

In a copy of the path test call the middle signal $b$ and the two ends
$L,R$. Double $b$ and identify its two copies with $o<t$ by Share events.
Call the two listeners $U,V$. Thus

- $L,R$ are unrelated to each other and to all of $P$,
- $U$ is above $L$ and all of $P$, and has missed $R$,
- $V$ is above $R$ and all of $P$, and has missed $L$.

**Separate every unrelated pair twice.** For $x,y$ unrelated in $P$ we
want a listener above $L$, missing $R$, which has heard one of $x,y$.
Here is how to get exactly one.

Double $x$ to $x_0<x_1$. Use the first half of In between on the chains
$x_0<x_1$ and $L<U$, since $x_0<U$. It inserts a listener $g$ that
$x_0$ reaches and $x_1$ misses. Necessarily $L<g<U$, since $x_0$ misses
$L$ and $x_1$ reaches $U$. Thus $R$ misses $g$.

- If $g$ has heard $y$, keep $x_1$ as $x$.
- If $g$ has missed $y$, keep $x_0$ as $x$.

Forget the other copy. All earlier comparisons, including those of any
previous listeners, survive by doubling. Do this also with $R,V$ and
repeat for every unrelated pair. We now have all witnesses in **one**
history.

**Read off two lists.** Let $S_L(x)$ be the set of listeners in this
history above $L$ that miss out on $R$ and have heard $x$. Define $S_R$
symmetrically. Order the original marks by **reverse inclusion** of
$S_L$, and separately of $S_R$, breaking ties by any linear extension
of $P$.

Why are these linear orders?

- For $x<y$, every listener that has heard $y$ has heard $x$, so both
  inclusions hold in the required direction.
- For unrelated $x,y$, the left sets are different by construction.
  If neither contained the other, there would be listeners hearing
  $L,x$ and $L,y$ separately. The mark $t$ hears $x,y$ and misses $L$.
  This is the forbidden triangle on $L,x,y$. Thus the left sets are
  strictly nested. The same holds on the right.
- If both strict inclusions went the same way, say both sets for $x$
  strictly contained those for $y$, the witnesses in the differences
  would hear $L,x$ and $R,x$. Together with $t$ hearing $x,y$ these give
  the forbidden branch centred at $x$ on the four signals $L,R,x,y$.

Thus every unrelated pair is put in opposite orders. The intersection
of the two lists is exactly $P$.

## Why every order of a line occurs

This inclusion needs only the positive test, the extension laws and the
upper bound just proved. We build two chains of reference signals and
prescribe exactly how much of each a new event has heard.

Take two unrelated signals with a common successor $T$ from the path test.
By doubling, make two chains

$$
L_1<\cdots<L_{n+1},\qquad R_1<\cdots<R_{n+1}
$$

unrelated across the chains and both below $T$. For any $1\le i,j\le n$
we can add a mark $p$ above precisely the first $i$ left and first $j$
right marks.

1. On the chains $R_j<R_{j+1}$ and $L_{n+1}<T$, use In between to insert
   $b$ above $R_j$ and missed by $R_{j+1}$. Then $L_{n+1}<b<T$.
2. On the chains $L_i<L_{i+1}$ and $R_j<b$, use In between to insert
   $p$ above $L_i$ and missed by $L_{i+1}$. Then $R_j<p<b$, so
   $R_{j+1}$ also misses $p$.

The unused suffixes are unrelated to $p$, since $p$ is above a mark of
each chain. Repeat for all desired rank pairs, preserving the old marks.

By the upper bound this enlarged order is the intersection of two lists.
In one list the entire left chain comes before the right chain, and in
the other the reverse holds. Indeed, interleaving would put a mark of
one chain between two of the other. Reversing both cross comparisons
would then reverse those two same-chain marks. In the list with the
right chain first, $p$ must fall strictly between $L_i,L_{i+1}$.
In the other list it falls strictly between $R_j,R_{j+1}$.

Given any desired intersection of two linear orders on $n$ marks, take
their pairs of ranks as the requested $(i,j)$. Each coordinate has
distinct ranks. The new marks therefore have exactly the desired two
orders. Forget the reference marks and Regroup. $\square$

## What this settles

The upper bound uses the triangle to make each list consistent and the
branch to make the lists disagree on every unrelated pair. The lower
bound uses In between to fill the two coordinates independently. Only
the first clause of In between was needed.

This answers the motion question for a line with a finite condition on
which pairs can be heard together. Whether the triangle exclusion alone
suffices in this setting remains open. [STILL](STILL.md#roads-that-fork)
shows that it does not suffice without Share events, because of roads
that fork. In higher dimensions [COUNT](COUNT.md) replaces the two lists
by counts in larger finite orders. A similarly small set of pair tests
is still missing. The proof here gives no bound on the size of programs
implementing the three tests.

Run `.venv/bin/python -B observation/physical-memory/line_laws_check.py`
for the three pair tests, recovery of the two lists on 40 orders with
four topologically numbered marks, and the rank construction on 5,913
permutations through size seven. The general arguments are proofs on paper.

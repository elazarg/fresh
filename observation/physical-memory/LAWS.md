# Which memory models are worlds?

**Exactly those whose histories obey six laws.** A history says who had heard of what. The
earlier notes ask what one space allows and another does not. Here the question is what all
of them have in common, and whether that is everything.

- Six laws hold in every space and for every motion. Conversely **any set of histories that
  obeys them is the set of some world**. So the laws are all that space and time have in
  common, as far as finite programs can tell.
- No law follows from the others. Dropping one gives a familiar system that is not a world:
  clocks that tick, fork and join, detours, not knowing which world one is in.
- Sequential consistency is the least world. There is exactly one next to it. The greatest
  allows every partial order.
- **No finite list of forbidden histories describes flat space in any positive finite
  dimension.** Even the ability to shrink experiments and agreement on every order with
  one event per chain can leave [detectable differences](FLAT.md).
- **At rest with finite delays**, agreement with flat $d$-space on histories of at
  most $d+2$ chains plus [one midpoint law](FLAT.md#a-positive-characterization-at-rest)
  suffices for agreement on everything. That many chains are necessary.
- The laws read the same backwards in time. A particular world can already distinguish
  the two directions before we put any memory in it.

## Three separate things

A memory model of the kind in these notes is put together from three parts.

| Part | Says | Example |
|---|---|---|
| **World** | which histories exist: finite sets of events, and who can have heard of whom | flat space, a turntable, an expanding universe |
| **Memory** | a cell is a thing at a place, and a read returns the newest write whose news has arrived | the same in all these notes |
| **Architecture** | where cells and threads may be | with free motion, one shared site gives [TSO](LADDER.md), and cells travelling with their only writers give [release-acquire](FORWARD.md) over arbitrary geodesic spaces |

This note is about the first part.

## Setting

A **history** has a positive finite number of nonempty finite chains, up to renaming. For two events
$e,f$ on different chains it says whether $e$ **reaches** $f$ or **misses** it. We write
$e<f$ if $e$ reaches $f$ or comes earlier on the same chain. This is a pattern in the
sense of [HORIZONS](HORIZONS.md#setting) in which no pair is left open. A world is a set of
lines with arrival maps as defined there, so signals may fail to arrive. A history occurs in
a world if its chains can be put on lines, and its events at times, such that a signal from
$e$ has arrived before $f$ exactly when $e$ reaches $f$, with no ties. Two chains
may share a line.

Write $\mathcal H(W)$ for the histories that occur in $W$. By [HORIZONS, Theorem
2](HORIZONS.md#statements) two worlds allow the same results of all programs exactly when
they have the same histories. An **extension** of a history is a history with one more event
on one of its chains and no other change.

## The laws

A set $\mathcal H$ of histories may obey the following.

1. **Order.** In every history $<$ is a partial order. News of news is news, and nobody
   hears of something before it happened.
2. **Forget.** Every nonempty part obtained by dropping events or chains belongs to $\mathcal H$.
3. **Together.** Any two histories of $\mathcal H$ are parts, on separate chains, of one
   history of $\mathcal H$.
4. **Company.** An event can be doubled: there is room right after $e$, on the same chain,
   for another event with the same relations to all the others. And a chain can have a
   companion: a second chain at the same place that does everything a moment later.
5. **In between.** Let $e<e'$ be events of one chain and let $e$ reach an event $f$ of
   another chain.
   - Some extension has an event on the chain of $f$ that $e$ reaches and $e'$ misses.
   - If $e'$ misses a later event $f'$ of that chain, some extension has an event on the
     chain of $e$ that misses $f$ and reaches $f'$.
6. **No last word.** For an event $f$ and another chain, some extension has an event on
   that chain that misses $f$. Nobody hears the whole story of another.

Law 2 lets you forget marks. Deleting an actual write can change what a read
returns. Law 3 runs two histories side by side, and law 4 says that a moment
and a place have room for more. Law 5 lets you hear the first half of the news
without the second and time a signal to arrive between two given events.

## Statements

**Theorem 1.** A set of histories is $\mathcal H(W)$ for some world $W$ exactly when it is
not empty and obeys laws 1 to 6.

**Corollary 2 (assumptions about the world).** A set obeys all the laws except possibly
Together exactly when it is a union of sets $\mathcal H(W)$. So without law 3 the laws
describe what can be *supposed* about the world, such as "some flat space" or "everything is
at rest". Law 3 says that there is one.

For a set $M$ of program results, take the histories whose test in
[HORIZONS, Theorem 1](HORIZONS.md#statements) has its specified result in $M$.
Then $M$ is the set of possible results of a world exactly when this family is
nonempty, obeys the laws, and gives back $M$ under the memory rule. More explicitly,
a result belongs to $M$ exactly when a pattern for one of its executions can be
completed to a history in the family, using the separating marks of
[HORIZONS, Lemma 6](HORIZONS.md#proofs).

**Proposition 3 (each law is needed).** For each law there is a set that obeys the other
five and not this one.

| Dropped law | Set that obeys the rest |
|---|---|
| Order | three points where the direct signal is slower than a relay |
| Forget | the histories of a world with at least two chains |
| Together | the histories of one world or another, when neither contains the other |
| Company | two parts one tick apart, with clocks that tick |
| In between | **fork and join**: the orders without the shape N |
| No last word | an endless life, seen whole by two who only then begin to talk |

*Fork and join.* Leave out law 5 and the parallel programs built by "one after the other"
and "side by side" pass. There a task is heard of when it has finished and not before. The
law asks for a place that has heard the first half of a task and not the second. So the law
that turns concurrency into space is In between.

*The endless life.* Two observers see all of a third one's infinite life within a finite
time of their own. Relativity has such spacetimes, named after Malament and Hogarth. They
have been proposed for computing beyond Turing machines. The arrival axioms of HORIZONS
leave them out, and law 6 is what they break. One observer alone would not show it: the
history needs two who can tell that the life is over.

The [two halves of In between](#the-two-halves-of-in-between) are independent even
given the five other laws. The first separates two sends at a receiver. The second fills
a gap at the receiver by choosing a send.

**Proposition 4 (least, next, greatest).**

1. One point has the histories in which $<$ is a total order. This is sequential
   consistency. Its histories occur in every world.
2. Every other world contains all histories of two lines that never hear from each other. So
   **every world except a point allows store buffering**, and between sequential consistency
   and this there is nothing.
3. All partial orders, cut into chains in every way, obey the laws. So one world allows
   everything that any world allows.

Everything else about space and motion is in how much lies between 2 and 3.

**Proposition 5 (time reversal).** If $\mathcal H$ obeys the laws, so does the set of its
histories read backwards. Each world has a reverse. They need not have the same histories.

For example, let $P$ talk to both $Q$ and $R$ with delay one, with no other signals
between distinct lines. Put three mutually unrelated marks at time zero and a second
mark on each receiver at time two. In the reverse history the three unrelated marks
still force three distinct lines, but two lines must now send to the third. That is
impossible in this world. The memory rule adds its own choice of direction by keeping
the last write to arrive.

### What flat space forbids

Let $K$ be a finite simplicial complex: points, segments, triangles and so on, glued along
faces. Its **history** has one event on its own chain for every face, and $\rho<\sigma$
exactly when $\rho$ is a proper face of $\sigma$. So the event of a face has heard of its
corners and of no other corner.

**Theorem 6 (shapes).** If the history of $K$ occurs in flat space of $d$ dimensions,
there is a continuous map from $K$ to $\mathbb R^d$ under which faces without a common
corner have no common point.

Three tests of the earlier notes are cases of this theorem.

| Shape | Does not fit in | Test |
|---|---|---|
| a triangle's outline, or any ring | a line | nine writes, [DIMENSION](DIMENSION.md) |
| the network of five points joined in pairs | a plane | five writers, ten readers, [DIMENSION](DIMENSION.md#every-pair-seen-first) |
| the surface of a tetrahedron | a plane | 35 operations, [COMPACT](COMPACT.md#dimension-with-35-operations) |

**Theorem 7 (no finite list).** Let $d\ge 1$ be finite. For every $n$ there is a history
that does not occur in flat space of $d$ dimensions, although all its parts with at most
$n$ events do. So the histories of flat space are not those that avoid some finite list.
This holds at rest and in motion. For $d\ge2$ [the general proof](FLAT.md#sparse-obstructions)
uses only two levels of events. Every small part even fits in a plane. There are also
explicit constructions in low dimensions.

- On a line: a ring of people, each two neighbours with a common listener who hears only
  those two. Any proper part of the ring is possible.
- In a plane: the network of five points joined in pairs, with every connection relayed
  through many stations. Cut each connection once, anywhere, and it fits.
- In space: the same network, with one more event far away, and at every station and
  connection both an event that has not heard of it and one that has.

A law that constructs new histories can do more than a list of forbidden ones.

**Proposition 8 (zoom).** Let an event be alone on its chain. In flat space it can be
replaced by any whole history that occurs there, and all events of that history get the
relations of the event they replace. This is the form that "[no program sees
size](COMPLETE.md#what-follows)" takes as a law: a whole experiment fits into one moment at
one place. In a smooth spacetime with free motion the histories of flat space can be inserted in this way.

[How far does Zoom go?](FLAT.md) For every size bound a smaller world can obey Zoom and
agree with flat space through that size, even at rest. With motion it can also agree on
*all* causal orders once the partition into chains is forgotten.

### What rest adds

Assume that every signal arrives: for an event and another chain, some extension has an
event on that chain that the first one reaches. Consider one more law.

7. **Any time.** For a history of $\mathcal H$, an event $x$ in it and two successive
   events $e_1<e_2$ on the chain of $x$, there is a history of $\mathcal H$ that also
   holds, on the same chains, a copy of the first in which the copy of $x$ is between
   $e_1$ and $e_2$. Whatever happens can happen again, beginning at any moment.

**Proposition 9.** Worlds at rest obey law 7. Conversely, if $\mathcal H$ obeys laws 1 to 7,
each of its histories occurs at rest, for some directed delays that may depend on the
history, exactly when no history shows two round trips whose order matters.

**Every moment alike is not the same as rest.** There are three bodies moving on a line that
obey law 7 although the order of two trips matters. Give body $A$ a clock with readings
$(k,x)$, compared first by the integer $k$ and then by the real number $x$. Fit each
copy of the $x$-axis into one unit of time. Let the echo from $B$ take $(k,x)$ to
$(k+1,x)$, and the echo from $C$ take $(k,x)$ to $(k,x+2^k)$. First $B$ and then $C$
gives $(k+1,x+2^{k+1})$, and the other order gives $(k+1,x+2^k)$. The changes of clock
$(k,x)\mapsto(k,x+y)$ and $(k,x)\mapsto(k+1,2x)$ preserve both echoes, and together they
carry any moment inside a unit to any other. So nothing tells one moment from another, and
still these bodies are not at rest.

Even adding Share, Halve and the crowd tests leaves a
[counterexample in every dimension](ANYTIME.md). A stronger extension
rule, [Spread](SPREAD.md), together with Any time characterizes unions
of stationary families. Each history then has a stationary explanation
that introduces no extra histories.

## Proofs

**The laws hold in a world.** All conditions of an occurrence are strict and the arrival
maps are continuous and increasing, so events can be moved a little and doubled. This gives
4 and removes ties. *Order* is $\alpha_{qr}\alpha_{pq}\ge\alpha_{pr}$. *Together*: let both
occur and remove ties. *In between*: $\alpha_{pq}(e)<\alpha_{pq}(e')$, so choose a moment
between them. If $\alpha_{pq}(e)<f<f'<\alpha_{pq}(e')$, some moment between $e$ and $e'$
has its arrival between $f$ and $f'$, because $\alpha_{pq}$ maps an initial segment onto
a final segment. *No last word*: signals from the line of the other chain arrive later than
any given moment, or never. $\square$

**Lemma 10.** Laws 4 and 5 give the mirror image of law 6: for an event $e$ and another
chain, some extension has an event on that chain that $e$ misses.

*Proof.* Take an event $f$ of that chain. If $e$ misses it, double $f$. If $e$
reaches it, double $e$. The earlier copy also reaches $f$, and law 5 gives an event that
the earlier copy reaches and $e$ misses. $\square$

**Theorem 1.** Let $\mathcal H$ obey the laws. There are countably many histories.

*One countable history.* Build histories $U_0\subset U_1\subset\cdots$ in
$\mathcal H$, each inside the next. At each stage include the next history in an
enumeration of $\mathcal H$ by law 3. For all marks already present at the start of
the stage, meet all applicable demands of laws 5, 6 and Lemma 10. Also give each
such mark doubles on both sides by law 4, interchanging the copies for the earlier
double. The demands are finite at each stage. Repeating them ensures that a double
can preserve comparisons with any prescribed finite set of later additions.

Let $U$ be the union. Its finite parts are in $\mathcal H$ by law 2, and every history of
$\mathcal H$ is one of them. By doubling, every chain is a countable order without gaps or
ends, so give its events the rational numbers as times.

*Arrival maps.* For distinct chains $p,q$ and $e$ on $p$ put
$A_{pq}(e)=\inf\{f\text{ on }q: e\text{ reaches }f\}$, and $\infty$ if there is none. The
events that $e$ reaches are closed upwards by law 1.

- $A_{pq}(e)>-\infty$ by Lemma 10.
- *No ties.* If $e$ reaches $f$, it reaches an earlier double of $f$. If it misses
  $f$, it misses a later one. So $A_{pq}(e)$ is never the time of an event in $U$.
- *Increasing.* Let $e<e'$ with $A_{pq}(e)$ finite. Choose $e''$ between them
  by doubling $e$ while retaining a witness that it reaches some event on $q$. By law 5
  there are $g$ that $e$ reaches and $e''$ misses, and $g'$ that $e''$ reaches and
  $e'$ misses. Then $A(e)\le g<g'\le A(e')$.
- *An open beginning.* If $A_{pq}(e)$ is finite, so is the value at every earlier event and
  at a later double of $e$.
- *Onto a final segment.* Let $f<f'$ on $q$ and let some $e$ reach $f$. By law 6 some
  $e'$ misses $f'$, and it is later than $e$. By law 5 some $g$ misses $f$ and
  reaches $f'$, so $f<A(g)<f'$. Hence the finite values are dense in the final segment that
  begins at their infimum. The infimum is not a value.

So $A_{pq}$ extends to an increasing bijection $\alpha_{pq}$ from an open initial segment of
the real clock of $p$ onto an open final segment of that of $q$, by taking the order
completion of the two dense sets and excluding their endpoints. Use the identity on a
single chain. If $f$ is reached by $e$ and $f$ reaches $g$, then $e$ reaches $g$,
or $e<g$ if they are on one chain.
Letting $f$ decrease to $A_{pq}(e)$ gives $\alpha_{qr}\alpha_{pq}\ge\alpha_{pr}$
at rational sends, also for $r=p$. Infinite left sides are automatic. Continuity
into the clocks with $+\infty$ adjoined gives the inequality everywhere.
These are the axioms of a world $W$.

*Its histories.* Those of $\mathcal H$ occur, since there are no ties. Conversely let a
history occur in $W$. Move its events to rational times. If its chains are on different
lines, it is a part of $U$. If several share a line, take the part of $U$ with all
events of that line, give the chain companions by law 4, and keep each event on one of them.
$\square$

**Corollary 2.** A union obeys 1, 2, 4, 5 and 6, because each of them starts from one
history. Conversely start the construction from one history $P$ and leave out the demands
of law 3. It gives a world that has $P$ and only histories of $\mathcal H$. $\square$

**Proposition 3.** Most cases are immediate. In fork and join take the chains $e<e'$ and
$f_0<f$ where $e$ and $e'$ reach $f$ and nothing else is related. Law 5 asks for $g$
on the second chain with $e<g$ and not $e'<g$. As $e'$ is related to $g$ only if $g<e'$,
which would give $f_0<e'$ or $e<g<f_0$, the event $g$ is later than $f_0$ and unrelated to
$e'$. Then $f_0<g>e<e'$ is the shape N. The other laws hold because doubling, a companion,
and putting side by side or one after the other keep an order free of N ([Gischer
1988](https://doi.org/10.1016/0304-3975(88)90124-7)).

For the endless life let $p$ live on $\mathbb R$. Observers $q$ and $r$ see
$\alpha_{pq}(t)=\alpha_{pr}(t)=-e^{-t}$. They never reach $p$. A signal between them takes
one unit of time if sent at $s\ge0$, and arrives at $e^s$ if sent at $s<0$. Two events of
$q$ that a relay by $r$ connects cannot both be early. So the later one has seen all of
$p$. For this to break law 6 the history has to make sure that the chain of $p$ is on
that line. It does so if $p$ reaches an event of $q$ and one of $r$ that miss each
other, and a later event of $p$ misses both. $\square$

### The two halves of In between

Call the two clauses 5a and 5b in the order stated. Consider three clocks $P,Q$ on
$\mathbb R$ and $R$ on $(-\infty,0)$. Use strict histories with the following signals
and no others between different clocks.

$$
P\to Q:\ t\mapsto\max(0,t),\qquad
P\to R:\ t\mapsto t\text{ for }t<0,\text{ otherwise never}.
$$

This system can deliver two signals together. Order holds because no two cross-clock
legs compose. Forget, Together and Company hold by strictness and perturbation. For
Together, move any marks at zero on $Q$ slightly off zero first, then avoid the
finitely many other ties. No last word holds in both directions by taking late sends
or early receiver marks. Clause 5b holds by continuity between two arrivals. For a
last send that never arrives on $R$, use the upper endpoint zero instead. The open
interval of possible sends allows us to avoid other ties.

Here is a history that fails 5a.

| Chain | First mark | Second mark |
|---|---:|---:|
| $p$ on $P$ | $-3$ | $-1$ |
| $q$ on $Q$ | $-1/2$ | $1$ |
| $r$ on $R$ | $-2$ | $-1/2$ |

Every pair of chains has incomparable marks, so all three clocks are needed. Only
$P$ can send to both others. The second send reaches a mark on each receiver, hence
both sends are negative. Only $R$ can distinguish them, which the first mark of $r$
does. Thus $q$ is on $Q$ in **every** placement, and no mark there can distinguish
the sends.

Reverse this family. Laws 1 to 4 and 6 still hold. The proof of Proposition 5 below
uses just 5b, 6 and doubling to give 5a in reverse. But 5b fails on the reversed
table. The later original $q$ mark now reaches both $p$ marks, the earlier one
reaches neither, and no send on $q$ can reach just the later mark in reversed $p$
order. This proves independence in both directions. $\square$

**Proposition 4.** *1.* By laws 2, 3 and 4 a single event can be doubled and given
companions. *2.* If some history is not a total order, it has two events that miss each
other. Double both as often as needed. All copies of the first miss all copies of the second
and conversely. Then add companions. Store buffering is of this kind, with each cell next to
the thread that writes it. *3.* Law 5 is the only one that needs an argument. For the first
part put the new event right before the first event of the chain of $f$ that is above
$e$, and let it be above $e$, above the chain so far, and nothing else that this does
not force. Had this put it above $e'$, an earlier event of the chain would be above $e$.
For the second part put it right after the last event of the chain of $e$ that is below
$f'$, and let it reach $f'$. If it reached $f$, a later event of its chain would. That
event would be below $f'$, and the chosen one was the last. $\square$

**Proposition 5.** Laws 1 to 4 are symmetric. Lemma 10 is law 6 reversed. For law 5
reversed, first part: let $e'<e$ on $p$ and let $f$ on $q$ reach $e$. We need $g$
on $q$ that reaches $e$ and misses $e'$. If $f$ misses $e'$ double $f$ and take the copy. Otherwise
law 6 gives $h$ on $q$ that misses $e$, and the second part of law 5 for $f<h$ and
$e'<e$ gives $g$. Second part: let $e'<e$ on $p$ and $f'<f$ on $q$, where $f$
reaches $e$ and $f'$ misses $e'$. We need $g$ on $p$ that $f'$ reaches and $f$
misses. As $f'$ reaches $e$, this is the first part of law 5 for $f'<f$. $\square$

**Theorem 6.** Let the event of $\sigma$ be the point $p_\sigma$ of spacetime. Map the
middle of each face $\sigma$ to $p_\sigma$ and extend linearly over the pieces of the
barycentric subdivision. A piece belongs to faces $\rho_0\subset\cdots\subset\rho_k$. Let
$z$ be in its image and $v$ a corner of $\rho_0$. Futures and pasts of an event are
convex. So $z$ is in the future of $p_v$ and in the past of $p_{\rho_k}$. If $w$ is not
a corner of $\rho_k$, then $p_w$ misses $p_{\rho_k}$, so $z$ is not in the future of
$p_w$.

Now forget the time of $z$. Let $T_w(x)$ be the time at which news of $p_w$ gets to the
place $x$. At the place of $z$ we have $T_v<T_w$ for some corner $v$ of $\rho_k$ and
all $w$ that are not. For two faces without common corners both
$\min_\sigma T<\min_\tau T$ and the reverse would hold at a common point. $\square$

The proof uses only that futures are convex cones, so it holds for every norm.

**Theorem 7.** For $d\ge 2$ see [the counting proof](FLAT.md#sparse-obstructions).
Here are the line proof and the explicit low-dimensional examples. All have one event
on each chain, so rest and motion allow the same ones.

*Line.* Let $K$ be a ring of $m\ge3$ edges. Under a map to $\mathbb R$ take the leftmost
and the rightmost corner. They cut the ring into two arcs, and one of them has a further
corner $v$. The other arc covers the image of $v$. So an edge without $v$ meets $v$,
and Theorem 6 applies. Without one event of an edge the ring is a path. Without one event of
a corner it is a path where the two end events have heard of one corner only. Both fit on a
line. Take $2m>n$.

*Plane.* Let $K$ be the network of five points joined in pairs, each connection divided
into $m>n$ edges. A map as in Theorem 6 does not exist, by the theorem of van Kampen and
Flores. A part with at most $n$ events lacks some edge of every connection. So it is part
of the history of five separate stars with four straight arms. Draw them with edges of
length 1 and right angles. Let corners happen at time 0 and edges at their midpoints at time
$\frac12+\varepsilon$. A midpoint is at least $\sqrt{5}/2$ from every other corner.

*Space.* Let $K$ be the cone over the previous network: one new corner $c$, joined to
everything. If it had a map to $\mathbb R^3$, the deleted join of $K$ would have a map to
the sphere $S^3$ that respects the exchange of the two factors. The deleted join of a join
is the join of the deleted joins. For the network of five points it is $S^3$ (Flores) and
for one point it is two points, so together it is $S^4$. The Borsuk–Ulam theorem excludes
the map. A map for a divided network is also one for the undivided network. Again a small
part lies in the cone over five stars. Put the stars in a plane as before. Let news of $c$
come from very far away at right angles to the plane, so that it gets everywhere at time
$\frac12+2\varepsilon$, up to less than $\varepsilon$. The events of corners and edges that
have also heard of $c$ happen at the same places at $\frac12+3\varepsilon$ and at
$1+4\varepsilon$. The distances $\sqrt5/2$ between a midpoint and another corner and
$\sqrt2/2$ between two midpoints keep all others apart. $\square$

**Proposition 8.** Scale the inserted history down, in space and time alike, and put it at
the event. The relations of the event to the others are strict, so they hold for all points
near it. In a smoothly curved space small copies of flat histories exist, by the argument on
[constant speed](PATTERNS.md#statements). $\square$

**Proposition 9.** At rest move the whole occurrence in time. Conversely add the demands of
law 7 and of the full-arrival assumption to the construction of Theorem 1.
For each pair of chains, every mark on the first can reach some mark on the
second. Also every mark $f$ on the second can be reached. Indeed take any
reach from the first to the second and an earlier double of $f$. By law 7
put a copy of the receiving end between that double and $f$. The copied sender
reaches $f$. Thus the constructed arrival maps are bijections of whole clocks.

On any finite set of lines use [the common clock of PATTERNS](PATTERNS.md#statements)
so that arrival maps and their inverses generate a group on one real line.
Suppose two of its elements satisfy $g<h$ at one moment and $g>h$ at another. By continuity $g>h$ holds between two events $e_1<e_2$. By
[PATTERNS, Proposition 5](PATTERNS.md#statements) a history shows $g(x)<h(x)$ at its event
$x$. A copy with $x$ between $e_1$ and $e_2$ is a contradiction. So any two elements are
comparable. If echoes also commute, [CLOSURE, Theorem
2](CLOSURE.md#which-finite-families-look-stationary) gives the delays, and by the same
theorem it is necessary that they commute. $\square$

For the example the two echoes are positive, the others are their products, and $C$ meets
$A$ when $k$ changes. The clock changes preserve both echoes, so they carry any
occurrence to another one on the same lines.

## Is this a capture?

Of what all worlds share, yes: Theorem 1 leaves nothing out that finite programs can see. It
is a description of sets of histories, as Fraïssé described the finite parts of a countable
structure. Laws 2 and 3 are his. What is particular to time and space is 1, 4, 5 and 6.

For flat space the answer depends on what is bounded. There is no bound on the
number of **events** one must consider. At rest with finite delays there is a
sharp bound on **chains** once we require one new extension law.

**Halve.** Pick two chains $A,B$. Add one chain $C$ so that wherever a round trip
via $B$ fitted between marks of $A$, two trips via $C$ fit. Require the same
from $B$ with the same $C$, keeping every old comparison.

The [proof](FLAT.md#a-positive-characterization-at-rest) uses long strings of
round trips to force the added point to be a midpoint in the limit. With Halve,
if every history on at most four chains fits Euclidean three-space, the whole
world has the histories of a Euclidean space of some dimension, possibly infinite.
To specify dimension $d$, agreement through $d+2$ chains is necessary and sufficient.
[SHARE](SHARE.md) does it without comparing to flat space. The added law is that any two
experiments can share two places. With free motion
there is a separate question of [putting a traveller back together](FLAT.md#putting-a-traveller-back-together).

## What is new and what is not

- Classical: ages of countable structures (Fraïssé 1954), series-parallel orders, the
  theorems of van Kampen, Flores and Borsuk–Ulam, and Menger's theorem. For a line Theorem 7
  is known from the lists of minimal orders of dimension three (Trotter and Moore 1976,
  Kelly 1977), and rings are the simplest of them. For the plane it follows from
  Scheinerman's theorem on networks and circles (1991).
- [Droste](https://arxiv.org/abs/gr-qc/0510118) (2005) constructs a universal homogeneous
  causal set in which every event has finitely many predecessors. The laws here describe the
  finite parts of a world whose lines have no gaps.
- The two lists of minimal orders are due to [Trotter and
  Moore](https://www.math.gatech.edu/~trotter/papers/14.pdf) and to
  [Kelly](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/3irreducible-partially-ordered-sets/78D50B049DFA11AF30505EAE764B6365),
  independently.
- Not found in a brief search: Theorem 1 with its corollary, the six systems of Proposition
  3 as one table, Theorem 6 for complexes, and Theorem 7 in space. Any of these may exist
  under another name.
- No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/laws_check.py   # about 15 seconds
```

- **Laws.** All histories with up to four events, up to renaming, and one with six, in seven
  worlds and the six systems of Proposition 3. Whether a history occurs is decided exactly,
  and extensions are searched exhaustively. Every world obeys all laws and every system
  breaks its own law and no other. Law 4 for companions and law 3 are checked for small
  sizes only.
- **Lists.** Rings of 3, 4 and 5 are impossible on a line and possible without any one
  event. For stars with arms of 1, 2, 5 and 12 edges all relations of the placements in the
  plane and in space are compared with the required ones.
- **Moments.** 21,844 routes in the example compare the same way at each of a set of sampled
  moments, and the order of the two trips matters at all of them. Both clock changes commute
  with the echoes.

[flat_check.py](flat_check.py) also checks the asymmetric world in Proposition 5
and the six-mark example separating the two clauses of law 5. The checks do not
test Theorem 1 in the hard direction. The general impossibility in Theorem 7 rests
on the proof.

## Not settled

1. Which further laws single out flat space among general worlds? At rest with
   finite delays [Halve and Share](SHARE.md) do, with a bound on the number of places that
   can be nearly equally far apart. With free motion [Regroup](FLAT.md#putting-a-traveller-back-together)
   reduces it to recognizing the ordinary causal orders. [LINE](LINE.md)
   solves that problem in one spatial dimension. [SPREAD](SPREAD.md)
   recognizes stationary flat histories without assuming physical rest. With both,
   [free motion in any dimension](STILL.md) has a description that lets some people be
   called still. [COUNT](COUNT.md) dispenses with this choice by counting events
   in larger finite orders. Whether [Share events](SHARE.md#in-motion-share-two-events)
   and a few fixed order tests suffice with Regroup remains open above the line.
   [AXIOMS](AXIOMS.md) has one sentence about all events of the world that does.
2. Whether every complex that fits in $\mathbb R^d$ has a subdivision whose history occurs
   there. In the plane it does.

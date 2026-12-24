# What can register programs see when a signal may never arrive?

**The same as before: which finite patterns of events occur.** The theorem of
[PATTERNS.md](PATTERNS.md) holds in every world, with or without horizons, once "the
signal arrives after the event" is replaced by "the signal has not arrived by the event".
That condition has its own test, with three operations and a third thread.

- **Two parts show one number.** If two parts are never at the same place, programs see
  how many legs a signal can make when it is bounced between them, and nothing else. With
  no limit they have the outcomes of two points at rest. A smaller number gives strictly
  fewer outcomes.
- **If two lines meet and ever separate**, they give exactly the
  outcomes of an unrestricted stationary pair. If they coincide
  throughout, they give those of a single point. See the
  [meeting case](#a-pair-that-meets).
- **A pair cannot show a horizon.** Every outcome of two such parts is an outcome of two
  points at rest. A horizon only takes outcomes away.
- An inertial part and a part that accelerates uniformly for all time allow a message and
  its reply, and never a third message. [Seven operations on two bits](SHORT.md#seven-operations-for-the-horizon-comparison)
  suffice to tell them from two unrestricted points at rest, and six never do.
- A part that hovers outside a black hole and a part that falls in have the outcomes of
  two parts at rest, if signals could make round trips between them at all early times.
- Parts that move with the expansion of the universe are parts at rest that are watched
  for a finite time. With the usual parameters, light covers 62.8 billion light years of
  present distance in all of time. Two such parts at present distance $d$ allow
  $\lceil 62.8/d\rceil-1$ legs. Beyond 31.4 billion light years no message is ever
  answered.
- For stationary parts watched during a finite time $T$,
  programs see which sums of delays are below $T$.

This settles item 1 of the open list in PATTERNS.md and item 4 of
[NETWORKS.md](NETWORKS.md), and answers item 3 of [OPTICAL.md](OPTICAL.md).

## Setting

A **world** is a set of lines with clocks. The clock of a line is an open interval of
numbers. For lines $p\ne q$ the arrival map $\alpha_{pq}$ is an increasing bijection from
an initial segment of the clock of $p$ onto a final segment of the clock of $q$. Both
segments are open, and both may be empty. A signal sent outside the initial segment never
arrives, and we write $\alpha_{pq}(s)=\infty$. As before $\alpha_{pp}$ is the identity and
$\alpha_{qr}\alpha_{pq}\ge\alpha_{pr}$, where $\infty$ is later than every time and
$\alpha(\infty)=\infty$.

In words:

- if a signal arrives, so does every earlier one;
- signals sent closer and closer to the last moment arrive later and later, beyond every
  time of the other clock;
- no signal arrives before the other line begins, and no event sees the whole of another
  line.

These hold for world lines without beginning or end in a globally hyperbolic spacetime
(sketch below). The stretch of such a spacetime between two of its Cauchy surfaces is
again one, so a world may be **watched** from one time to another.

Threads and bits are put on lines. A write at $s$ on $p$ to a bit on $x$ lands at
$\alpha_{px}(s)$, or never. A read at $s$ on $p$ sees the bit as it was at the last moment
of $x$ whose signal has arrived by $s$, after the thread's own writes that have not landed
by then. If no signal of $x$ has arrived, it sees the initial 0 and the thread's own
writes.

A **pattern** has chains of events and two sets of pairs from different chains, as in
PATTERNS.md. For $e$ on $p$ at $s_e$ and $f$ on $q$ at $s_f$

$$
e \text{ reaches } f:\ \ \alpha_{pq}(s_e)<s_f ,\qquad\qquad
e \text{ does not reach } f:\ \ \alpha_{pq}(s_e)>s_f .
$$

The second includes a signal that never arrives. Where every signal arrives, this is the
pattern of PATTERNS.md.

## Statements

**Theorem 1 (the program of a pattern).** Give every chain a thread. Give every pair "$e$
does not reach $f$" a bit $n_{ef}$ and a helper thread, whose only operation writes 1 to
it. At each event $e$, in this order, the thread of its chain

1. reads $m_{de}$ for every $d$ that reaches $e$, and $n_{ef}$ for every $f$ that $e$ does
   not reach;
2. writes 1 to $m_{ef}$ for every $f$ that $e$ reaches, and reads $n_{de}$ for every $d$
   that does not reach $e$.

The reads of step 1 can all return 1 and those of step 2 all return 0 in a world exactly
when the pattern occurs in it. The program has two operations for every pair that reaches
and three for every pair that does not.

The three operations say: something happened that $e$ has seen and $f$ has not. Then
the news of $e$ cannot have reached $f$. The test of PATTERNS.md needs no third thread,
but its last read waits for the signal, so it tests "arrives, and after $f$".

**Theorem 2 (completeness).** For worlds $M$ and $M'$, every outcome possible in $M$ is
possible in $M'$ exactly when every pattern that occurs in $M$ occurs in $M'$.

A world watched for less time has no new patterns, so it has no new outcomes.

**Theorem 3 (two lines).** Let $A$ and $B$ be two lines that are never at the same place:
no signal that is sent back at once returns at the moment it left.

1. The clocks can be set so that every signal that arrives takes one unit of time. So the
   world is two points at rest, one delay apart, each watched during an interval of time.
2. Let $L_A$ be the greatest number of legs of a signal bounced between the lines that
   starts on $A$, and $L_B$ likewise. They differ by at most one. The outcomes of the
   world depend only on $b=L_A+L_B$.
3. For $b=\infty$ they are the outcomes of two points at rest. For $b<b'$ the world with
   $b$ has strictly fewer outcomes than the one with $b'$.

For finite $b$ an example is two points at rest watched from a common moment, one for
$\lceil (b+2)/2\rceil$ delays and the other for $\lfloor (b+2)/2\rfloor$.

Two families of programs tell the numbers apart. Take two threads whose first events do
not reach each other, and let them pass $n$ messages in turn, starting with the first
thread. This needs $2n+6$ operations and is possible exactly when $b\ge 2n-1$. With a
second sequence of $n$ messages that starts with the second thread it needs $4n+6$
operations and is possible exactly when $b\ge 2n$.

For the first family a [shorter construction](SHORT.md#seven-operations-for-the-horizon-comparison)
uses $n+3$ operations for even $n\ge2$ and $n+4$ for odd $n\ge3$
with tagged writes. For three and four legs two bits suffice.

**Proposition 4 (parts at rest, watched for a finite time).** Take points with delays
$d$ as in [COMPLETE.md](COMPLETE.md), each watched for a time $T$ from a common moment.
Put the chains of a pattern on points. Write its conditions as lower bounds on differences
of times: $x_f-x_e>0$ along a chain, $x_f-x_e>d(p,q)$ when $e$ reaches $f$, and
$x_e-x_f>-d(p,q)$ when $e$ does not reach $f$. The pattern occurs there exactly when

- the bounds around every cycle add up to less than 0, and
- the bounds along every path add up to less than $T$.

Without a limit of time only the cycles remain, and they compare delays with each other.
With a limit, the paths compare them with $T$. For two points at delay $d$ the number of
legs from either is $\lceil T/d\rceil-1$.

## Examples

| Two parts | Legs from the first, from the second | Outcomes |
|---|---|---|
| uniformly accelerated for all time, in opposite directions | 0, 0 | no message passes |
| inertial; uniformly accelerated for all time | 2, 1 | a message from the first and its reply |
| at rest, in a world with a beginning and no end | no limit | two points at rest |
| hovering outside a black hole; falling in | no limit | two points at rest |
| moving with the expansion, at delay $d$, in a universe where light covers $T$ in all of time | $\lceil T/d\rceil-1$ each | two points at rest watched for $T$ |

- **Uniform acceleration.** For the inertial part and the accelerated one the 12
  operations below are impossible, wherever the four threads and five bits are put on the
  two lines. Two parts at rest allow them.

  ```
  thread 0:  a -> 1;  b := 1;  c -> 0;  d -> 1;  e := 1
  thread 1:  c -> 1;  a -> 0;  b -> 1;  d := 1;  e -> 1
  helper 1:  a := 1
  helper 2:  c := 1
  ```

  The reads of `a` and `c` say that the first events of the two threads do not reach each
  other. The bits `b`, `d`, `e` carry three messages in turn. If the accelerated part
  began to accelerate at some time and was at rest before, there is no limit and the
  outcomes are those of two points at rest.
- **Black hole.** The number of legs is unlimited when round trips can be made from every
  early enough time. What happens later takes nothing away. The check uses two lines with
  that causal structure in two dimensions, not the Schwarzschild metric.
- **Expanding universe.** Parts that move with the expansion keep fixed delays in conformal
  time (OPTICAL.md). So they are parts at rest watched for the conformal lifetime $T$, the
  present distance that light covers in all of time. In a universe of matter alone that
  expands for ever, $T$ has no limit and nothing changes. With Hubble constant 67.4
  km/s/Mpc, matter 0.315, radiation 0.000091 and the rest a cosmological constant, light
  covers 46.1 billion light years until now and 16.7 more in all time to come.
- **The curvature tests in a universe with finite lifetime.** Their schedules shrink with
  the apparatus, so they fit if it is small enough. For the test around a loop the size
  is fixed. The 96-operation loop test of [POSITIVE.md](POSITIVE.md), with its bits at
  their first writers and its landings in the order of that note, needs more than 5¼ times
  the time light takes around the loop. The 164-operation test on a rectangle close to
  3 by 4 needs about 26 times the time light takes along its diagonal.

## Proofs

**Where the assumptions come from (sketch).** Let $p$ and $q$ be world lines without
beginning or end in a globally hyperbolic spacetime. The moments of $q$ that a signal
from $p(s)$ can reach form a closed final segment. It is not all of $q$, because a line
without beginning cannot stay in the future of one event and the past of another. So there
is a first arrival. If a signal from $p(s)$ arrives at $t$, then a slightly later point of
$q$ is in the open future of $p(s)$, hence of nearby later points of $p$, so the set of
$s$ is open. If the arrivals of signals sent before a moment $c$ of $p$ stayed below a
time $t$, the event $p(c)$ would be in the closed past of $q(t)$, and its signal would
arrive. If all of $p$ were seen from one event of $q$, a line without end would stay in a
compact set.

**Theorem 1.** Suppose the reads return these values. Give every event $e$ a time $s_e$
between its two steps. If $e$ reaches $f$, the write is after $s_e$, the read before
$s_f$, and it sees the landing, so
$\alpha(s_e)<\alpha(t_{\text{write}})\le t_{\text{read}}<s_f$ by the inequality for
relays. Let $e$ on $p$ not reach $f$ on $q$. The helper's write lands on the bit's line
$x$ at a moment $\ell$, since $e$ reads 1. The read of $e$ at $t_1<s_e$ sees it, so
$\alpha_{xp}(\ell)\le t_1$. The read of $f$ at $t_0>s_f$ does not, so
$\alpha_{xq}(\ell)>t_0$. If $\alpha_{pq}(s_e)\le s_f$, a relay through $p$ gives
$\alpha_{xq}(\ell)\le\alpha_{pq}(t_1)<\alpha_{pq}(s_e)\le s_f<t_0$, a contradiction.

Suppose the pattern occurs with times $s_e$. Put step 1 just before $s_e$ and step 2
just after. Put the bits $m_{ef}$ and $n_{ef}$ on the line of $e$, and the helper of
$n_{ef}$ on that line too, writing just before step 1 of $e$. The conditions are strict
and the arrival maps are continuous, also at the last moment whose signal arrives, where
the arrival time grows beyond every time. So a read of $m_{de}$ sees the 1, the read of
$n_{ef}$ by $e$ sees the 1, and the read by $f$ does not. $\square$

**Lemma 5.** If a schedule produces an execution, another schedule on the same lines
produces it with every comparison strict.

*Proof.* As for Lemma 6 of PATTERNS.md: delay every read by the same small amount. A
read that saw nothing of a line may now see its first moments, which are before every
landing on it. $\square$

**Lemma 6.** Every execution with a strict schedule in $M$ has a pattern that occurs in
$M$, such that the execution is produced in every world where that pattern occurs, up to
the order of the writes that never land in $M$.

*Proof.* On the line of a bit mark every landing and every view. Put a new event
between each two consecutive marks, one below all marks and one above all. The chains and
pairs are those of Lemma 7 of PATTERNS.md, with "does not reach" for "misses". A write
that never lands does not reach the last new event. A read that sees nothing of the line
is not reached by the first new event. The two outer events exist because the clock is
open. In a world where the pattern occurs, the marks that exist in $M$ are separated in
the same order. A write that never landed in $M$ lands, if at all, after the last new
event, and no read sees that far. A read that saw nothing still sees nothing of what has
landed. $\square$

**Theorem 2.** As in PATTERNS.md, from Theorem 1 and Lemmas 5 and 6. An outcome records
what the reads return, so the order of writes that no read sees does not matter. $\square$

**Theorem 3.** *Part 1.* Write $\alpha=\alpha_{AB}$, $\beta=\alpha_{BA}$ and
$h=\beta\alpha$ where it is defined. We look for increasing maps $\tau_A,\tau_B$ from the
clocks onto intervals with $\tau_B(\alpha(x))=\tau_A(x)+1$ and
$\tau_A(\beta(y))=\tau_B(y)+1$ wherever the signals arrive. Then a signal that arrives
takes one unit in the new clocks. A signal from $x$ that never arrives is sent at or
after $\sup\tau_B-1$, because the arrivals of $A$'s signals form a final segment of $B$.

Suppose $h$ is defined somewhere. It maps an initial segment of $A$ onto a final segment,
and $h(x)>x$. The points of $A$ that are not values of $h$ form an initial segment $A_0$,
which may be empty. A decreasing sequence $x,h^{-1}(x),h^{-2}(x),\dots$ cannot converge
inside the clock, because its limit would be a fixed point. So either $A_0$ is not empty
and every point is $h^k(x_0)$ for one $x_0$ in $A_0$ and one $k\ge0$, or $A_0$ is empty and
the sequences run back for ever. In the first case let $\tau_A$ map $A_0$ onto $(0,2]$; in
the second let it map some $[x_0,h(x_0)]$ onto $[0,2]$. Extend it by
$\tau_A(h(x))=\tau_A(x)+2$. Put $\tau_B(y)=\tau_A(\alpha^{-1}(y))+1$ where $B$ receives
and $\tau_B(y)=\tau_A(\beta(y))-1$ where $B$ can send. The two agree where both apply, and
together they cover $B$.

If $h$ is defined nowhere, do the same from $B$. If no round trip exists from either
line, each clock is a stretch that can send, followed by a stretch that receives; either
may be empty, and a stretch that does neither may lie between them. Map the sending
stretch onto $(0,\frac12)$, or onto $(0,1)$ on a line where the two stretches touch. The
conditions then fix the maps on the receiving stretches, which begin at 1.

*Part 2.* Let $A$ be watched from $a_0$ to $a_1$ and $B$ from $b_0$ to $b_1$. The
assumptions of the setting say $|a_0-b_0|\le1$ and $|a_1-b_1|\le1$. Put the chains of a
pattern on the two lines and write its conditions as in Proposition 4. A bound is 0 on
one line, $+1$ or $-1$ between the lines. So the sum along a path is an integer, even
between events of one line and odd between events of different lines. By Proposition 4,
in its form with separate intervals, the pattern occurs exactly when every cycle is
negative and every path from an event of line $X$ to an event of line $Y$ has a sum less
than the end of $Y$ minus the beginning of $X$. So the patterns of the world depend only
on four integers: the largest even integers below $a_1-a_0$ and $b_1-b_0$, and the largest
odd integers below $b_1-a_0$ and $a_1-b_0$.

A signal that starts at the beginning of $A$ has made $k$ legs at time $a_0+k$, on $A$ for
even $k$ and on $B$ for odd $k$. So $L_A$ is one more than the smaller of the largest even
integer below $a_1-a_0$ and the largest odd integer below $b_1-a_0$. These two differ by
exactly one, because $a_1-a_0$ and $b_1-a_0$ differ by at most one. So $L_A$ determines
both, and likewise $L_B$ the other two. Dropping the first leg shows that $L_A$ and $L_B$
differ by at most one, and the two orders of a pair with a given sum are exchanged by
exchanging the lines.

*Part 3.* The examples for $b$ and $b+1$ can be taken with the first inside the second.
The two families of programs are possible exactly as stated: with both chains on one
line, the first events would reach each other one way; on two lines the messages are
legs. With unlimited legs each interval is unlimited on one side at least, and every
pattern of two points at rest can be shifted into it. $\square$

**Proposition 4.** The conditions are strict bounds on differences of the times, and the
times lie in an open interval of length $T$. Add one unknown for the beginning of the
interval. A system of strict lower bounds on differences has a solution exactly when the
bounds around every cycle add up to less than 0, which is Theorem 1 of COMPLETE.md. A
cycle through the new unknown is a path of the pattern together with $-T$. $\square$

## A pair that meets

This completes the case excluded from Theorem 3. A meeting is a
fixed point of $h=\alpha_{BA}\alpha_{AB}$ on $A$'s clock. If every
point is fixed, the two maps are mutual inverses. Indeed the image of
$\alpha_{AB}$ is a final segment inside the initial domain of
$\alpha_{BA}$. Thus $\alpha_{BA}$ is defined everywhere. Its restriction
to that image is already onto the whole clock of $A$, so the image
is the whole clock of $B$. The lines give just one point.

Otherwise the pair gives **all and only** the outcomes of two
stationary points at a positive distance, even with horizons.
For the upper bound extend the two lines by [TRIPLES, Theorem 1](TRIPLES.md#statements)
and use [PATTERNS, Theorem 3](PATTERNS.md#statements). The extension
proof uses the arrival axioms alone.

For the reverse inclusion, $h\ge\mathrm{id}$, and $h$ is continuous
into the clock with an infinite upper endpoint adjoined. The fixed
set is relatively closed. Choose a component of its complement with
an interior fixed endpoint $c$. Arbitrarily near $c$ on that side,
$h$ is finite and strictly advances time. For any $m$ there exists
an $x$ on that side with

$$
x<h(x)<\cdots<h^m(x)
$$

all finite and on the same side. This follows by continuity of the
finitely many iterates at $c$ and strict increase wherever finite.
Relabel $[x,h(x)]$ by $[0,1]$ and copy this labelling along the
iterates, adding 1 each time. Label the corresponding events of $B$
by their sending times on $A$ via $\alpha_{AB}$. On the first $m-1$
cells the two maps are now the identity out and a shift of 1 back.
These are the normalized stationary clocks. Any finite stationary
pattern fits inside a sufficiently long such interval by translation.
This suffices by Theorem 2. No lower bound on the gaps is assumed.

## What is new and what is not

- The horizon of an accelerated part, the two parts that accelerate apart, and the finite
  conformal lifetime of a universe whose expansion accelerates are classical.
- New here, as far as a brief search shows: Theorems 1 and 2 with horizons and the test
  with a helper; the number of legs as the only thing a pair shows, and that a pair cannot
  show a horizon; Proposition 4 and the lifetime needed by the loop test.
- No person has read the proofs. The paragraph on the assumptions is a sketch.

## Checks

```
.venv/bin/python -B observation/physical-memory/horizon_check.py --show   # about two minutes
```

The worlds of the script are world lines in one space dimension, each watched between two
readings of its clock, with exact linear arithmetic.

- **Assumptions.** All 19 worlds used obey them, and two that should not are refused.
- **Theorem 1.** For 63 patterns in 5 worlds of three lines the program is possible in
  the 270 cases where the pattern occurs and in none of the 45 others. The 270 schedules
  built from the occurrences replay. 9 patterns tell two of the worlds apart.
- **Lemmas 5 and 6.** 55 executions that a world produces are produced strictly. In 4 of
  them some write never lands. Their patterns occur in another world 201 times, each time
  with the execution, and fail to occur 19 times, 13 of them where the execution is not
  produced.
- **Theorem 3.** 14 worlds of two lines have the stated numbers of legs, among them the
  lines of the table, one with uneven acceleration and one with staggered intervals.
  Points watched for 1 to 5 delays have the numbers of the proof. The two families of
  patterns occur exactly as stated for $n$ up to 4, and 84 of their programs agree.
  904 patterns copied from one world occur in every world with at least as many legs.
- **Small programs do not tell the numbers apart.** Of 51 choices of what every read
  returns, on two to three threads with up to six operations, 40 are allowed for every
  number of legs and one more from three legs on.
- **Proposition 4.** 1980 placements of patterns on three points agree with the rule of
  cycles and paths.
- **Universe and loop test.** The two integrals, and the least time for the schedules of
  POSITIVE.md by linear optimization.

## Not settled

1. [Settled above](#a-pair-that-meets) for two lines that meet.
2. Three or more lines. Settled in [TRIPLES.md](TRIPLES.md): every world is a world
   without horizons watched during an interval of each clock, so no outcome of lines
   with horizons is impossible for as many lines without. Three lines need not be as
   good as at rest, and no normal form is known for them.
3. Whether "has not arrived" can be tested by the two threads alone.
4. Lines that begin inside the future of another line's events, such as parts made
   during the experiment.
5. Whether another placement of the loop test needs less time than 5¼ times around.

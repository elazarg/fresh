# What do passes show?

**Which part is between the other two, and in what order the parts take that place.**
Five events say "at this event I am between the other two". The middle place changes
hands only where two parts pass. So three parts on a line show their passes, in order,
and that is enough to recover free flight through the passes.

- **It takes three to see a pass.** Two parts cannot tell by any program whether they
  ever met ([PATTERNS, Theorem 3](PATTERNS.md#statements)). A third part that stays on
  one side of them makes their passes countable.
- **Free flight is recovered, for all time.** Two triples of parts in free flight on a
  line have the same outcomes exactly when a shift, a boost, a change of scale and a
  reflection of space carry one to the other. The one exception is a triple that passes
  through a single event. It looks like three parts at rest
  ([ECHOES, Theorem 3](ECHOES.md#statements)). The same holds for any number of parts
  with different velocities, no three of them through one event.
- **The speed test survives the pass.** ECHOES has a program of 24 operations that is
  possible exactly when a part recedes from a pair at rest faster than a third of the
  signal speed, if the three are watched after the pass. Watched for all time it is
  possible at every speed. A program of 58 operations is possible exactly above that
  speed, for all time.

This settles the first open item of [ECHOES](ECHOES.md#not-settled) and the second of
[PATTERNS](PATTERNS.md#not-settled) for three parts.

## Setting

The lines are parts on a line of space, as in ECHOES: each moves slower than signals,
every signal arrives, and the parts are watched for all time. They may pass one another,
so two lines may have events in common. Patterns and programs are those of PATTERNS.

- **Sides.** A signal on a line of space goes left or right. From an event that is not
  on a given line, the signal to that line goes one way. That way is the **side** of
  the line.
- **Between.** At one of its events a line is **between** two others if they are on
  different sides.
- **The middle place.** Of three lines, the one between the others holds the middle
  place. The place changes hands only at an event where its holder meets another part,
  and that part takes it. Two handovers in a row both lie on the line of the part that
  held the place in between, so they are ordered in time.
- **The sequence of middles** lists the parts that hold the middle place, in order.

For a part in free flight that passes another at the moment $p$ of its clock, the echo
of a flash at $s>p$ returns at $p+K(s-p)$. The number $K>1$ is the **echo factor**.

## Statements

**Lemma 1 (between).** Let $f$ be an event of a chain $X$ and let $Y$, $Z$ be two other
chains. The pattern $\mathrm B(f)$ has events $b,b'$ of $Y$ and $c,c'$ of $Z$ with

| | | |
|---|---|---|
| $f$ reaches $c$ | $f$ misses $b$ | $b$ misses $c$ |
| $f$ reaches $b'$ | $f$ misses $c'$ | $c'$ misses $b'$ |

1. In every world, if $\mathrm B(f)$ occurs, the three chains are on three different
   lines.
2. For any number of lines on a line of space, $\mathrm B(f)$ occurs with $f$ at a
   given event exactly when the line of $X$ is between the lines of $Y$ and $Z$ there.

The first row says that the relay from $f$ through $Y$ arrives on $Z$ later than the
direct signal. The pattern has five events, and its program has 16 operations.

**Proposition 2 (the order of the middles).** Take three lines on a line of space and a
word $X_1X_2\cdots X_k$ in the three chains. Its pattern has an event $f_i$ of $X_i$
for every $i$, with $\mathrm B(f_i)$, and $f_i$ reaches $f_{i+1}$ (or comes before it,
on the same chain). With the chains on three given lines, the pattern occurs for some
order of its events on each chain exactly when the word can be read, in order, from the
sequence of middles. One entry of the sequence may serve for equal letters in a row.

So the outcomes determine which words can be read from the sequence of middles, up to
the names of the parts. A finite sequence is determined completely. Every pass of two
of the three parts hands the middle place over, unless all three are at one event. So
a finite history of passes is determined: which part passed which, in order.

**Theorem 3 (free flight for all time).** Let three parts be in free flight on a line of
space, on three different lines.

1. The sequence of middles is one of three.
   - One part only: the three are at rest relative to one another, or all pass through
     one event.
   - $B,C,A$: the parts $A$ and $B$ are at rest relative to one another, and $C$ passes
     $B$ and then $A$.
   - $A,B,C,A$: the velocities are different and the three passes are different events.
     Here $A$ has the middle velocity and $B$ is the first to pass it.
2. In the case $A,B,C,A$ the outcomes determine the echo factors $K_B$ and $K_C$ of
   $B$ and $C$ for $A$.
3. In the case $B,C,A$ the outcomes determine the echo factor $K$ of $C$ for $A$. One
   pattern of 20 events, with a program of 58 operations, occurs exactly when $K>2$,
   that is when $C$ moves faster than a third of the signal speed.
4. Two such triples have the same outcomes exactly when a shift, a boost, a change of
   scale and a reflection of space carry one to the other, or both have one part in
   the middle for all time and the same ratio. The ratio is that of the two distances
   for parts at rest, and that of the two rapidities for parts through one event.

In all of this the parts are not named.

**Theorem 4 (more parts).** Let $n\ge3$ parts be in free flight on a line of space,
with $n$ different velocities and no three of them at one event. Two such families
have the same outcomes exactly when a shift, a boost, a change of scale and a
reflection of space carry one to the other.

For three parts the two echo factors are all there is. For more parts the outcomes
also determine when the passes happen: on the clock of one part, the times between
its passes up to a common factor.

**Backwards.** Running a triple of the kind $A,B,C,A$ backwards exchanges $K_B$ and
$K_C$. So it has the outcomes of its reverse only if the two outer parts leave the
middle one equally fast. Every triple of the other kinds has the outcomes of its
reverse.

## Examples

| Three parts in free flight | Middle place | The outcomes determine |
|---|---|---|
| at rest | one part | the ratio of the two distances |
| through one event | one part | the ratio of the two rapidities, as if at rest |
| a pair at rest, a third that passes both | $B,C,A$ | the echo factor of the third |
| three passes at three events | $A,B,C,A$ | both echo factors, and which part passed first |

- **Between, as a program.** This is the program of $\mathrm B(f)$. Every read
  returns 1. That is possible exactly when thread 0 can be put on a part at a moment
  when the parts of threads 1 and 2 are on different sides of it. For parts at rest,
  thread 0 must be on the middle one.

  ```
  thread 0: x0 := 1; x1 := 1; x2 := 1; x3 := 1
  thread 1: x4 := 1; x0 := 0; read x3; x5 := 0; read x0; read x5
  thread 2: x5 := 1; x1 := 0; read x2; x4 := 0; read x1; read x4
  ```
- **Counting passes.** Let $A$ and $B$ pass each other $n$ times while $C$ stays to the
  right of both. The part to the right of the other holds the middle place, so the
  sequence of middles has $n+1$ entries. The outcomes determine $n$. Without $C$ the
  outcomes are the same for every $n$.
- **Faster than a third of the signal speed, for all time.** Thread 0 is on $A$, thread
  1 on $B$, thread 2 on $C$. Every read returns 1.

  ```
  thread 0: x0 := 1; x1 := 0; read x2; x3 := 0; x4 := 1; x5 := 1; read x6; x7 := 1; x8 := 1; x9 := 1; x10 := 1; x11 := 1; x12 := 0; read x13; x14 := 1; read x15; x16 := 1; read x17; x18 := 0; read x1; read x3; read x12; read x18
  thread 1: x1 := 1; x19 := 1; x20 := 1; x2 := 1; x6 := 1; x21 := 1; x4 := 0; read x8; x22 := 0; x12 := 1; x9 := 0; read x14; x15 := 1; read x16; x17 := 1; read x4; read x22; read x9
  thread 2: x3 := 1; x19 := 0; read x20; x0 := 0; x22 := 1; x5 := 0; read x7; x21 := 0; read x10; x13 := 1; x18 := 1; x11 := 0; read x19; read x0; read x5; read x21; read x11
  ```

  First $B$ shows that it is between the others, then $A$ shows the same, then $A$
  flashes once and compares two relays as in ECHOES.
- **Why 24 operations are not enough.** With the pass watched, $A$ can flash before $C$
  arrives, and $B$ and $C$ can exchange roles. A part that approaches answers sooner
  each time. For a flash at $-(K+1)<s<-1$ the condition of the short program then
  reads $s/K+1>(s+1)/K^2$, which holds at every speed.

## Proofs

**Lemma 1.** *Part 1.* Each case contradicts one relation of the pattern. Let $Y$ and
$Z$ be on one line. The event $c$ is after the arrival of the signal of $f$ there and
$b$ is before it. So $b$ is before $c$ on their line and has reached it. Let $X$ and
$Y$ be on one line. Then $b$ is before $f$, the signal of $b$ arrives on the line of
$Z$ before that of $f$, and $c$ is earlier still. So $f$ has not reached $c$. For $X$
and $Z$ on one line use the second row in the same way.

*Part 2.* A relay from $f$ through $Y$ arrives on $Z$ together with the direct signal
if the direct signal meets $Y$ on its way, or if $f$ is on $Y$. Otherwise it arrives
later: it first goes the wrong way, or it passes $Z$ and has to come back, and the
direct signal keeps its lead because both have the same speed.

The first row holds exactly when the relay through $Y$ is later. If it is, take $c$
between the two arrivals on $Z$, and $b$ so shortly before the arrival on $Y$ that its
own signal still arrives after $c$. If the row holds, the relay arrives after the
signal of $b$, which arrives after $c$, which is after the direct signal.

If $Y$ and $Z$ are on different sides of $f$, neither is on the way to the other, and
both rows hold. If they are on the same side, the signal from $f$ meets one of them
first, or both at once, and the relay through that one is the direct signal. If $f$ is
on one of them, the relay through that one is the direct signal. $\square$

**Proposition 2.** A line changes sides, as seen from the events of another, only by
meeting it. So the part between the others stays there until it meets one of them, and
then that one is between if they cross. Two parts that are not in the middle are on
different sides of the third, and they can meet only where the third is.

*An event of an earlier stretch reaches every event of a later one.* Let $e$ be an
event of the part in the middle, and $e'$ a later such event, of the same or another
part. Let $h_1,\dots,h_m$ be the handovers between them. Then $e$ is before $h_1$ on
its line, each $h_i$ is before $h_{i+1}$ on the line of the part that held the place
between them, and $h_m$ is before $e'$. The two lines through a handover have that
event in common. So a signal sent on one of them before the handover has arrived on
the other before every event that comes after the handover there. Step by step, the
signal of $e$ has arrived before $e'$.

If the word can be read, take the events $f_i$ in the stretches that serve for its
letters, in order. Lemma 1 gives $\mathrm B(f_i)$ and the last paragraph gives the
rest. Conversely let the pattern occur. By Lemma 1 every $f_i$ is in a stretch of the
part of its line. If the stretch of $f_{i+1}$ were earlier than that of $f_i$, then
$f_{i+1}$ would reach $f_i$, and a signal from $f_i$ would be back before it was sent.
$\square$

**Theorem 3.** *Part 1.* For parts at rest the order never changes. Through one event
the order is reversed at that event and the part of middle velocity stays between. In
the second case $C$ comes from the side of $B$, and the orders are $CBA$, $BCA$, $BAC$.
In the third the part of middle velocity is between long before and long after. After
it has passed $B$, the part $B$ is between, and $C$ must pass $B$ before it can pass
$A$. The orders are $CAB$, $CBA$, $BCA$, $BAC$.

*Part 2.* Let $q$ be a polynomial with whole coefficients. Take the pattern of the
word $XYX$ with events $f_1$, $g$, $f_3$. For flashes of $X$ after $f_3$ add the
conditions of the proof of [ECHOES, Theorem 3](ECHOES.md#proofs), part 5: that for one
flash the relay "to $Z$, then to $Y$" returns before "to $Y$, then to $Z$", and the
system of flashes for $q$ with the echo from $Y$ as $P$ and that from $Z$ as $Q$.

Let it occur in a world of the kind $A,B,C,A$. The word $XYX$ can be read from
$A,B,C,A$ only with $X$ on $A$. Then $f_1$ is before the first pass of $A$ and $f_3$
after its last. With the clock of $A$ at 0 and 1 at its passes, the echoes of a flash
at $s>1$ are $P(s)=K_Bs$ and $Q(s)=1+K_C(s-1)$. So $PQ(s)-QP(s)=(K_B-1)(1-K_C)<0$,
and the condition on the two relays puts $Y$ on $B$. The proof in ECHOES uses the
echoes only at the flashes, which are all after $f_3$. It shows that the system has no
solution if $q(K_B,K_C)\le0$.

If $q(K_B,K_C)>0$ the system has a solution with late flashes, and the events of the
word $XYX$ can be placed before them. A solution orders the events on the chains. So
$q(K_B,K_C)>0$ exactly when the pattern occurs for one of the finitely many orders.
The polynomials $a-bx$, $bx-a$, $a-by$ and $by-a$ fix $K_B$ and $K_C$.

*Part 3.* Give $A$ the clock with the pass of $C$ at 0 and a round trip to $B$ taking
one unit. For a flash at $s>0$ the echoes are $s+1$ from $B$ and $Ks$ from $C$. Take
the pattern of the word $YZX$, and after its last event a flash of $X$ with the
condition of [ECHOES, Theorem 3](ECHOES.md#statements), part 4, for whole numbers
$a,b$. The word can be read from $B,C,A$ in one way only. So the pattern occurs, for
some order of its events, exactly when $bK>a$, and likewise for $bK<a$.

For $a=2$, $b=1$ the word $YX$ is enough. Let $g$ of $Y$ and $f$ of $X$ be its events,
let $s$ be a flash of $X$ after $f$, and write $U$ and $V$ for the echoes of $X$ from
$Y$ and $Z$. The condition is $VU(s)>UUV(s)$. The word $YX$ can be read in three ways.

- $Y$ on $B$, $X$ on $A$. Then $U(s)=s+1$ and $V(s)=Ks$ with $s>0$. The condition is
  $K(s+1)>Ks+2$, that is $K>2$.
- $Y$ on $C$, $X$ on $A$. Then $U(s)=Ks$ and $V(s)=s+1$. The condition is
  $Ks+1>K^2(s+1)$. It never holds.
- $Y$ on $B$, $X$ on $C$. Give $C$ the clock with the pass of $B$ at 0 and that of
  $A$ at 1. Then $s>0$, $U(s)=Ks$, and $V(s)$ is $1-(1-s)/K$ for $s\le1$ and
  $1+K(s-1)$ for $s\ge1$. The difference $VU(s)-UUV(s)$ is

  $$
  (K-1)\Bigl(\tfrac1K-K-s\Bigr),\qquad (K-1)(Ks-K-1),\qquad -(K-1)(K^2s-K^2+1)
  $$

  for $Ks\le1$, for $s\le1\le Ks$, and for $s\ge1$. All three are negative.

For $K>2$ the pattern occurs with one order of its events: put the events around $g$
early, those around $f$ later and the flash later still. Each of the three groups has
one order on every chain, and the groups follow one another.

*Part 4.* The three kinds are told apart by Proposition 2: a word $XYX$ can be read
only from $A,B,C,A$, and a word of two letters not from a single part. A triple of the
kind $A,B,C,A$ is fixed by $K_B$ and $K_C$ up to the four maps: a boost puts $A$ at
rest, a shift and a scale put its passes at 0 and 1, and a reflection puts $B$ on the
left. A triple of the kind $B,C,A$ is fixed by $K$ in the same way. For one part in the
middle, see Theorem 3 of ECHOES and [COMPLETE](COMPLETE.md#statements). The four maps
keep the relation "has arrived", so they keep the outcomes.

*Backwards.* In the reverse of a triple $A,B,C,A$ the part $C$ passes $A$ first. In
the other kinds a reflection of space carries the reverse to the triple itself, or
keeps the ratio. $\square$

**Theorem 4.** The four maps keep the outcomes. For the converse take a part $X$
whose velocity is neither the least nor the greatest. For another part $Y$ let $c_Y$
be the moment of the clock of $X$ at which they pass, and $K_Y$ its echo factor. The
echo of a flash at $s>c_Y$ is $E_Y(s)=c_Y+K_Y(s-c_Y)$. The moments $c_Y$ are
different, because no three parts are at one event.

- *What fixes the family.* Put $X$ at rest. Then $Y$ moves at the speed given by $K_Y$
  through the place of $X$ at the moment $c_Y$, to the left or to the right. So the
  family is fixed, up to the four maps, by the numbers $K_Y$, by the moments $c_Y$ up
  to a common shift and factor, and by which pairs of the others leave $X$ on
  different sides.
- *Two echoes.* For a flash after both passes,
  $E_YE_Z(s)-E_ZE_Y(s)=\tau_{YZ}=(K_Y-1)(1-K_Z)(c_Z-c_Y)$. It is negative exactly when
  $Y$ passed first.
- *Flashes.* The map $E_YE_ZE_Y^{-1}E_Z^{-1}$ is the shift by $\tau_{YZ}$. As in
  ECHOES, for a polynomial $q$ there is a word in $E_Y$, $E_Z$ and their inverses that
  shifts by $\tau_{YZ}\,q(K_Y,K_Z)$, and for whole $a,b$ and a third part $W$ there is
  a word that shifts by $a\tau_{YZ}-b\tau_{YW}$. The system of flashes of a word has a
  solution exactly when its shift is negative, if all flashes are after the passes.

Take one chain for every part. A pattern $\Pi_N$ says the following.

1. For every other part $Y$ choose $Z$ whose velocity is on the other side of that of
   $X$. The pattern of the word $XYX$ occurs on the chains of $X$, $Y$, $Z$. An event
   $e$ of $X$ comes after all of these.
2. After $e$ there are flashes of $X$ with these properties. For every two others, the
   two echoes compare as they do in the family. For two others that leave on different
   sides, $X$ is between them at a flash. Every system of flashes for $a-bx$, $bx-a$,
   $a-by$, $by-a$ and for $a\tau_{YZ}-b\tau_{YW}$, with whole $a,b\le N$, whose shift
   is negative in the family, has a solution.

$\Pi_N$ occurs in the family for some order of its events. Let a second family have
the same outcomes. Then $\Pi_N$ occurs there, with the chains on some lines. Chains
of different parts are on different lines, by Lemma 1 and because the two echoes of a
flash differ. Exchanging the families shows that both have $n$ parts. By Proposition 2
and Theorem 3, part 1, the line of the chain of $X$ has the middle velocity in each of
the triples of item 1, and $e$ is after all its passes. So after $e$ its echoes are of
the form above, and item 2 says that the second family passes the same tests up to
$N$.

Infinitely many $N$ give the same lines to the chains. With these lines all tests
agree. The tests for $a-bx$ and $bx-a$ fix every $K$. The signs of the $\tau$ fix the
order of the passes, and the tests for $a\tau_{YZ}-b\tau_{YW}$ then fix the ratios of
the times between them. Two parts that leave $X$ on one side both leave on the other
side than some third part, since the velocity of $X$ is not extreme. So the sides
agree as well, and the second family is the first up to the four maps. $\square$

## What is new and what is not

- The orders that points in steady motion on a line take one after another are the
  [allowable sequences](https://arxiv.org/abs/2102.06134) of Goodman and Pollack
  (1980). Knuth and Bahreyni, and
  [later work on observer chains](https://arxiv.org/abs/2409.10843), get direction and
  betweenness from chains of events in a partially ordered set. The echo factor is the
  square of Bondi's $k$. Proposition 2 of ECHOES had a pattern of 13 events for the
  middle one of three parts that never meet.
- New here, as far as a brief search shows: that five events and reads and writes show
  who is between; that three parts show their passes and two do not; that free flight
  on a line is recovered for all time, for three parts with the triples through one
  event as the only exception and for more parts in general position; and the program
  of 58 operations.
- By [CLOSURE, Theorem 1](CLOSURE.md#comparing-worlds), having the same outcomes means
  that each world approximates the arrival maps of the other after changes of clocks.
  For free flight, Theorem 3 says when that happens.
- No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/pass_check.py --show   # under a minute
```

- **Lemma 1.** At 13,056 events of 23 worlds, both relays are slower than the direct
  signals exactly when the line is between the other two. The worlds are free flight
  of all kinds and 16 worlds of parts that wander across one another.
- **Proposition 2.** In these worlds, with the middle place taken up to 9 times, the
  pattern of a word occurs on named lines exactly when the word can be read from the
  sequence of middles: 519 words, 250 occur.
- **Theorem 3, part 2.** The pattern of $XYX$ has 15 events. In 9 worlds it occurs only
  with $X$ on the part of middle velocity, and not if that part is watched only before
  its last pass or only after its first. It occurs in none of the other kinds. Behind
  it, patterns for $2-x$, $2-y$ and $x-y$ occur in no world where the polynomial is not
  positive: 17 cases. Without it, 4 of the 17 occur.
- **Part 3.** The pattern of 20 events occurs exactly for $K>2$ among 8 speeds, with
  the parts not named. Its three groups of events follow one another on every chain.
  With the word $YZX$ the thresholds $2$, $3/2$, $5/2$ and $3$ are as stated from both
  sides: 64 cases. The two other placements fail at 944 flashes.
- **Backwards.** One pattern occurs for echo factors 2 and $3/2$ and not for $3/2$
  and 2.
- **Theorem 4.** In 7 families of four parts the echoes of every part after its last
  pass are as stated: 252 flashes. The flashes for $a\tau_{12}-b\tau_{13}$ have a
  solution exactly when it is negative: 21 cases with the lines named, watched after
  the last pass. With no line named and for all time, a pattern of 76 events occurs
  only where some placement of its chains satisfies its conditions: 14 cases, and in
  3 of them no placement does.

The checks of Theorem 3, parts 2 and 3, and of Theorem 4 use one order of events for
each pattern.

## Not settled

1. More than three parts in free flight when some are at rest relative to one another
   or three pass through one event. Theorem 3 covers three parts in every case, and
   Theorem 4 any number in general position.
2. A program shorter than 58 operations for the speed test.
3. Parts that are not in free flight. The sequence of middles is one thing that the
   outcomes determine. CLOSURE says in general when two worlds have the same outcomes,
   and gives no list of what they determine.
4. Free flight in space, where the parts never meet and no part is between. Bodies
   that leave one event are settled in [FRAGMENTS](FRAGMENTS.md): in space they are no
   exception, and $d+2$ of them in $d$ dimensions generally show their speeds up to
   finitely many choices.
5. Horizons: a part that is watched for a while, or that a signal never reaches.

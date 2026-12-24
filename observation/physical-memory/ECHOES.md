# What can three parts show, in a few words?

**Compare echoes of several flashes on one clock.** Let part $A$ send a flash. It has
four echoes: back from $B$, back from $C$, and round the loop $A\to B\to C\to A$ or the
other way. The four return times, as functions of the moment of the flash, are the whole
world, and resetting $A$'s clock is the only freedom left. Every outcome of a program on
the three parts says in which order finitely many flashes of $A$ and their echoes come.

- **Two parts** have one echo when every signal arrives. Finite programs
  see only whether it is the identity. With horizons, see the leg counts
  and [the meeting case](HORIZONS.md#a-pair-that-meets).
- **Three parts** have four echoes on one clock, and resetting the clock can simplify
  only one of them in general. One part can spell any sequence of zeros and ones by
  its motion, and programs detect which finite words occur.
- **For simple motions the list is short, and it is exact.**
  - At rest: the four times, up to a common factor.
  - Flying apart from one event: one number, the ratio of the two rapidities.
  - Flying apart after passing one another at different events, watched after the last
    pass: both relative speeds.
  - A pair at rest is a clock, and a third part flying away is timed by it: one program
    of 24 operations is possible exactly when it recedes faster than a third of the
    signal speed. A [14-operation version](SHORT.md#one-program-for-a-route-comparison)
    adds one echo to the 11-operation test for the order of the passes.
    Both use a three-valued cell and a bit. Each extra three operations give the
    next threshold in $1/3,1/2,3/5,2/3,\ldots$.
- **Watching through a pass spoils these programs, not the results.** If the parts are
  also watched before the third part has passed, the same 24 operations are possible at
  every speed we tried. [PASSES](PASSES.md) puts a pattern in front that says who is
  between whom. With it the speeds are recovered for all time, and 58 operations test
  the third of the signal speed.

Proposition 5 of [PATTERNS.md](PATTERNS.md) already put all arrival maps on one clock.
This note names them as echoes, says exactly which maps can occur, and works out what
they show for these motions.

**Distinguish exact reconstruction from observational equivalence.**
The maps up to clock changes describe the arrival rules. For finite
outcomes the invariant is [mutual approximation](CLOSURE.md#comparing-worlds).
Even the full order of the returns to each individual flash can miss
a [comparison between two flashes](#two-flashes-see-more-than-one).
For the separate question of ruling out constant delays, see
[How many flashes show motion?](CLOSURE.md#how-many-flashes-show-motion).

## Setting

A world is as in PATTERNS.md: lines with clocks, and for every two lines the increasing
bijection $\alpha_{pq}$ that gives the arrival time of a signal. A relay is never faster
than a direct signal: $\alpha_{qr}\alpha_{pq}\ge\alpha_{pr}$. Patterns and their programs
are those of PATTERNS.md, so the echo representation assumes full
arrival maps. Examples watched after a pass use a restricted interval
as in [HORIZONS](HORIZONS.md). In those examples expressions involving
inverses use the affine formulas on a sufficiently late tail.

Take three lines $A$, $B$, $C$. For a flash of $A$ at the moment $s$ of its clock let

- $P(s)$ be the moment at which the answer of $B$ returns,
- $Q(s)$ the same for $C$,
- $G(s)$ the moment at which the flash returns after being passed on by $B$ to $C$ and by
  $C$ to $A$,
- $H(s)$ the same round the other way.

These are the **echoes** on $A$. Each is an increasing bijection of the clock of $A$.

For parts on a line in flat spacetime, with signal speed 1, a part that passes $A$ at the
moment $p$ and recedes at speed $\beta$ has the echo $s\mapsto p+K(s-p)$ with the **echo
factor** $K=(1+\beta)/(1-\beta)$. The **rapidity** is $\tfrac12\log K$.

## Statements

**Theorem 1 (four echoes).**

1. In every world of three lines

$$
\max(P,Q)\ \le\ G\ \le\ Q\circ P,\qquad\qquad \max(P,Q)\ \le\ H\ \le\ P\circ Q .
$$

   A loop returns after both answers, and no later than one answer sent on at once to
   the other part and answered again.
2. Conversely, any four increasing bijections of a line with these two properties are
   the echoes of a world of three lines. The world is determined up to the clocks of $B$
   and $C$. A change $\varphi$ of the clock of $A$ replaces every echo $E$ by
   $\varphi E\varphi^{-1}$.
3. Give an event of $B$ the moment $b$ at which the flash of $A$ that meets it was sent,
   and an event of $C$ the moment $c$ likewise. Then

| the signal of | has arrived at | exactly when |
|---|---|---|
| the event of $A$ at $a$ | the event $b$ of $B$ | $a<b$ |
| the event $b$ of $B$ | the event of $A$ at $a$ | $P(b)<a$ |
| the event of $A$ at $a$ | the event $c$ of $C$ | $a<c$ |
| the event $c$ of $C$ | the event of $A$ at $a$ | $Q(c)<a$ |
| the event $b$ of $B$ | the event $c$ of $C$ | $G(b)<Q(c)$ |
| the event $c$ of $C$ | the event $b$ of $B$ | $H(c)<P(b)$ |

   and it arrives later exactly when the inequality is reversed.

So an event of $B$ is a flash of $A$ with its answer and its loop, and a pattern is a
finite set of flashes of $A$ with an order between some of the flashes and echoes. A
program on the three parts shows nothing that $A$ could not see alone, with a lamp and
two parts that answer and pass on.

For $n$ lines there are $(n-1)^2$ echoes: the answer $E_X$ of every other line, and the
loop $E_{XY}$ through every two others in order. They are the echoes of a world exactly
when $E_X\ge\mathrm{id}$ for all $X$,
$\max(E_X,E_Y)\le E_{XY}\le E_Y\circ E_X$ for all $X\ne Y$ and
$E_{XZ}\le E_{YZ}\circ E_Y^{-1}\circ E_{XY}$ for all different $X,Y,Z$.

**Proposition 2 (on a line).** Let three lines be on a line of space, in a fixed order,
never two at the same place.

1. For the middle part $G=Q\circ P$ and $H=P\circ Q$. For an outer part both loops are
   the answer of the far part.
2. One pattern of 13 events on three chains occurs only when the first chain is on the
   middle line and the other two on the outer lines. It says that the first events of
   the chains have not reached one another, that for one flash of the first chain the
   loop returns after the answer of the third, and that for another flash it returns
   after the answer of the second.

So for parts on a line the parts need not be named: a pattern can say which is in the
middle.

**Theorem 3 (what the echoes show).**

1. *Two parts.* One echo $P$ on an interval, with $P(s)>s$. All such are the same up to
   the clock, except for the number of times $P$ can be applied (Theorem 3 of
   HORIZONS.md).
2. *Three parts at rest.* The echoes add the four times round the closed routes. The
   outcomes determine them up to a common factor ([COMPLETE.md](COMPLETE.md)).
3. *Three parts in free flight on a line from one event.* The outcomes are those of three
   points at rest on a line whose distances are in the ratio of the two rapidities. So
   they show that ratio and nothing else.
4. *A pair at rest and a third part.* Let $A$ and $B$ be at rest and let $C$ move freely
   on their line: it passes $B$, then $A$, and recedes with echo factor $K$. Watch them
   after $C$ has passed $A$. For a flash of $A$ and whole numbers $a,b\ge1$, the relay
   "$b$ times to $B$ and back, then to $C$ and back" returns after the relay "to $C$ and
   back, then $a$ times to $B$ and back" exactly when $bK>a$. So the outcomes determine
   $K$. For $a=2$, $b=1$ this is a pattern of 10 events and a program of 24 operations,
   possible exactly when $K>2$, that is when $C$ recedes faster than a third of the
   signal speed.
5. *Three parts in free flight on a line*, with three different velocities, not all
   passing at one event. Let $A$ have the middle velocity, let it pass $B$ first and $C$
   last, and watch the three after that last pass. The outcomes determine both echo
   factors $K_B$ and $K_C$.

In parts 3 to 5 the parts need not be named.

**Theorem 4 (a sequence).** Let $A$ and $B$ be at rest on a line, a round trip between
them taking one unit. For every sequence $\sigma$ of zeros and ones, indexed by the whole
numbers, there is a motion of $C$ on the other side of $A$, never faster than half the
signal speed, and for every finite word $w$ there is a pattern $\Pi_w$, such that
$\Pi_w$ occurs exactly when $w$ occurs in $\sigma$ as consecutive entries. The parts
need not be named, and they are watched for all time.

So the outcomes determine the set of finite words of $\sigma$. No
finite list of integer counts suffices in general. For example, put
successive ones at gaps with distinct positive numbers of intervening
zeros. The words $10^n1$ can record any infinite subset of the
positive integers. This cardinality argument says nothing about the
number of arbitrary real parameters.

## Examples

| Parts | The echoes on one clock | What programs show |
|---|---|---|
| two | one, $P$ | how often it can be applied |
| three at rest | four shifts | the four times up to a factor |
| flying apart from one event | $P=K_Bs$, $Q=K_Cs$ | $\log K_C/\log K_B$ |
| a pair at rest, a third flying away | $P=s+1$, $Q=Ks$ | $K$ |
| flying apart after different passes | $P=K_Bs$, $Q=1+K_C(s-1)$ | $K_B$ and $K_C$ |
| a pair at rest, a third moving on the opposite side | $P=s+1$, $Q$ an increasing bijection above $s$ | finite patterns of the pair of maps, up to [mutual approximation](CLOSURE.md) |

- **Faster than a third of the signal speed.** Thread 0 is on $A$, thread 1 on $B$,
  thread 2 on $C$. Every read returns 1.

  ```
  thread 0: x0 := 1; x1 := 1; x2 := 1; x3 := 0; read x4; x5 := 1; read x6; x7 := 1; read x8; x9 := 0; read x3; read x9
  thread 1: x3 := 1; x0 := 0; read x5; x6 := 1; read x7; x8 := 1; read x0
  thread 2: read x1; x4 := 1; x9 := 1; x2 := 0; read x2
  ```

  It is the program of the pattern of Theorem 3, part 4. $A$ flashes once. One relay
  goes to $C$, back, and twice to $B$ and back. The other goes to $B$, back, and then to
  $C$ and back. The outcome says that the first returned before the second.
- **A pair at rest is a clock.** Two flashes of $A$ that are $b$ round trips apart are
  answered by $C$ at moments $bK$ round trips apart. Counting round trips is all that is
  needed to compare $bK$ with $a$. This is the $k$-calculus of Bondi with a light clock,
  written with reads and writes.
- **Both speeds.** For three parts in free flight after their last pass, the relay "to
  $C$, three times to $B$, to $C$" returns after the relay "to $B$, twice to $C$, twice
  to $B$" exactly when $K_B+1>K_CK_B^2$, for every flash. The conditions that fix $K_B$
  alone use flashes at several moments (see the proof).

## Proofs

**Theorem 1.** Set the clocks of $B$ and $C$ by the flashes of $A$, so that
$\alpha_{AB}$ and $\alpha_{AC}$ are the identity. Then $\alpha_{BA}=P$,
$\alpha_{CA}=Q$, $G=Q\,\alpha_{BC}$ and $H=P\,\alpha_{CB}$.

*Part 1.* The inequality for relays, for the lines in the order $A,B,C$, says
$\alpha_{BC}\ge\mathrm{id}$, that is $G\ge Q$. For $B,C,A$ it says $Q\alpha_{BC}\ge P$,
that is $G\ge P$. For $B,A,C$ it says $P\ge\alpha_{BC}$, that is $Q P\ge G$. The same with
$B$ and $C$ exchanged gives the conditions on $H$.

*Part 2.* Given four maps, put $\alpha_{AB}=\alpha_{AC}=\mathrm{id}$, $\alpha_{BA}=P$,
$\alpha_{CA}=Q$, $\alpha_{BC}=Q^{-1}G$ and $\alpha_{CB}=P^{-1}H$. The six inequalities
above hold. The others follow: $Q\le G\le QP$ gives $P\ge\mathrm{id}$, likewise
$Q\ge\mathrm{id}$, and $\alpha_{CB}\alpha_{BC}\ge\mathrm{id}$ because both factors are
at least the identity. A world with these echoes has these arrival maps once the clocks
of $B$ and $C$ are set by $A$.

*Part 3.* With these clocks, $a$ reaches $b$ when $a<b$, and $b$ reaches $a$ when
$\alpha_{BA}(b)<a$. The event $b$ reaches $c$ when $\alpha_{BC}(b)<c$, that is
$Q^{-1}G(b)<c$, that is $G(b)<Q(c)$. Likewise for $c$ and $b$.

For $n$ lines the same argument applies to every triple of lines. $\square$

**Proposition 2.** *Part 1.* A signal from $B$ to $C$ passes the middle part $A$, so
$\alpha_{BC}=\alpha_{AC}\alpha_{BA}$ and $G=QP$. For an outer part the far part is
reached through the near one, both on the way out and on the way back.

*Part 2.* Of two events on one line, one has reached the other, so the chains are on
three lines. If the first chain is on an outer line, the loop is the answer of the far
part, which is the second or the third chain, and one of the two conditions fails. On
the middle line both hold because $QP>Q$ and $QP>P$. The pattern has the three first
events, and for each condition a flash, a later event of the first chain, two events
that show the loop has not returned by then, and one that shows the answer has.
$\square$

**Theorem 3.** *Part 2.* A signal at rest adds its delay.

*Part 3.* After the event the echoes of the middle part are $P=K_Bs$ and $Q=K_Cs$ for
$s>0$. With the clock $\log s$ they are shifts by $\log K_B$ and $\log K_C$, and the
loops are shifts by the sum. These are the echoes of the middle one of three points at
rest on a line. Before the event the same holds with the clock $-\log(-s)$, and every
event before has reached every event after. A pattern of points at rest can be placed
in two parts, one long before the other, so nothing is added.

*Part 4.* Here $P(s)=s+1$ and $Q(s)=Ks$ for $s>0$. So $QP^b(s)=K(s+b)$ and
$P^aQ(s)=Ks+a$. A pattern states either strict order (Proposition 5 of PATTERNS.md), so
for named parts the outcomes determine for all $a,b$ whether $bK>a$ and whether $bK<a$.

For parts not named add the pattern of Proposition 2 and the condition that for one
flash the relay "to $C$, then to $B$" returns before "to $B$, then to $C$". It holds
because $PQ(s)=Ks+1<Ks+K=QP(s)$, and it fails with $B$ and $C$ exchanged.

The pattern for $a=2$, $b=1$ needs no addition. Write $\tilde P$ and $\tilde Q$ for the
answers of the second and third chain to the first. It says
$\tilde Q\tilde P(s)>\tilde P\tilde P\tilde Q(s)$. If two chains are on one line, then
$\tilde P$ or $\tilde Q$ is the identity or they are equal, and the condition fails.
With the first chain on $A$ and the second on $B$ it says $K>2$. With the first on $B$
and the second on $A$, the answers are $s+1$ and $K(s+1)$ in the clock set by $A$, and
it says $K>2$ again. In the four other placements the left side is the smaller for all
$K>1$. For $K>2$ the pattern occurs: its events can be placed in the stated order for
every flash late enough.

*Part 5.* Take the clock of $A$ with the pass of $B$ at 0 and the pass of $C$ at 1. Then
$P(s)=K_Bs$ and $Q(s)=1+K_C(s-1)$ for $s>1$. The map $T=PQP^{-1}Q^{-1}$ is the shift by
$\tau=(K_B-1)(1-K_C)<0$, and $P^iQ^jTQ^{-j}P^{-i}$ is the shift by $K_B^iK_C^j\tau$. So
for every polynomial $q$ with whole coefficients there is a word $g$ in $P$, $Q$ and
their inverses that is the shift by $\tau\,q(K_B,K_C)$.

Let $g=l_1\cdots l_r$. Consider flashes $z_0,\dots,z_r$ with $z_{i-1}>l_i(z_i)$ for all
$i$ and $z_0<z_r$. Each condition is a pair of relations with one event of $B$ or $C$:
for $l_i=P$ the flash $z_i$ reaches the event and the event reaches $z_{i-1}$, and for
$l_i=P^{-1}$ the flash $z_{i-1}$ has not reached the event and the event has not reached
$z_i$. The conditions give $g(z_r)<z_r$. So they have no solution if $q(K_B,K_C)\le0$.
If $q(K_B,K_C)>0$ they have one for every late $z_r$, with $z_{i-1}$ a little above
$l_i(z_i)$. Taking $q=a-bx$ and $q=a-by$ for whole $a,b$ fixes $K_B$ and $K_C$.

A solution orders the flashes and is a pattern. For parts not named add the pattern of
Proposition 2 and the condition $PQ(s)<QP(s)$ for one flash, which holds because
$K_B>1$ and fails with $B$ and $C$ exchanged. $\square$

**Theorem 4.** Let $\rho(s)=Q(s)-s$ be the time the answer of $C$ takes. Let $\rho=5/2$,
except that in the stretch $[3j,3j+3)$ it goes at slope $\mp2/3$ from $5/2$ at
$3j+\tfrac9{20}$ to $9/5$ (if $\sigma_j=0$) or $16/5$ (if $\sigma_j=1$) at
$3j+\tfrac32$, and back by $3j+\tfrac{51}{20}$. Then $Q$ has slopes between $1/3$ and
$5/3$, so $C$ approaches at no more than $1/2$ and recedes at no more than $1/4$ of the
signal speed, at distance at least $9/10$ from $A$. Here $P(s)=s+1$.

A flash at $s$ has $Q(s)<P^2(s)$ exactly when $\rho(s)<2$, which holds on the interval
$(3j+\tfrac65,3j+\tfrac95)$ of the stretches with $\sigma_j=0$ and nowhere else. It has
$Q(s)>P^3(s)$ exactly on the same interval of the stretches with $\sigma_j=1$.

Let $\Pi_w$ say: the pattern of Proposition 2; for one flash the answer of the second
chain returns before the answer of the third; and there are flashes $x_1<\dots<x_m$ of
the first chain with $Q(x_i)<P^2(x_i)$ if $w_i=0$, $Q(x_i)>P^3(x_i)$ if $w_i=1$, and
$P^2(x_i)<x_{i+1}<P^4(x_i)$. Each condition is shown by events along the two relays. The
order of all events is taken from the flashes $x_i=3i+\tfrac32$ in the world of the
sequence $w$ itself.

If $\Pi_w$ occurs, the first chain is on $A$ by Proposition 2 and the second on $B$,
because the answer of $C$ never returns before the answer of $B$. Every $x_i$ lies in
the interval of a stretch with $\sigma_j=w_i$. Two flashes in one interval are less
than 2 apart, in neighbouring stretches between $12/5$ and $18/5$, and otherwise more
than 4. So the stretches are consecutive and $w$ occurs in $\sigma$. Conversely the
events can be moved to where $w$ occurs. The events that show the conditions on the
flashes $x_i$ use the motion of $C$ only near these flashes, where it is the same. The
other conditions hold for every flash, and each has only one possible order of its
events. $\square$

## What is new and what is not

- Arrival maps between observers and the free choice of their clocks are the signal
  functions and the regraduation of clocks of Milne and Whitrow (1930s). Walker (1959)
  takes echoes as what one observer can observe, and shows that commuting echoes in a
  dense system on a line become constant delays on one clock ([PRIOR](PRIOR.md)). That observers flying apart from one event can set their
  clocks as if at rest is Milne's kinematic equivalence. The echo factor is the square
  of the factor $k$ of Bondi's calculus. Proposition 5 of PATTERNS.md has one clock and
  the count $(N-1)^2$.
- New here, as far as a brief search shows: the two conditions that say exactly which
  maps are echoes; that programs without clocks determine the echo factors, and both of
  them for three parts in free flight; the program of 24 operations; Theorem 4; and that
  watching through a pass makes the program possible at every speed.
- No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/echo_check.py --show   # about three minutes
```

- **Theorem 1.** In 40 worlds of three and four lines, at rest and moving, the echoes
  obey the conditions and give the world back, and 2400 relations between events are the
  stated orders. Of 240 sets of echoes with one echo changed, 105 obey the conditions,
  and exactly those are worlds. 40 sets of four maps made to obey the two conditions are
  worlds. At rest the echoes are the times round the closed routes.
- **Proposition 2.** Four worlds, 80 flashes. The pattern of 13 events occurs in none of
  the 25 placements that it should exclude.
- **Theorem 3, part 3.** Parts with echo factors 4 and 2, parts with 9 and 3, and points
  at rest at distances 2 and 1 give the same answers on 64 patterns. Parts with factors
  4 and 3 differ on 3 of them.
- **Part 4.** The pattern of 10 events occurs exactly for $K>2$ among 8 speeds, parts
  not named. The thresholds $2$, $3/2$, $5/2$ and $3$ from both sides: 64 cases, parts
  not named.
- **Part 5.** The echoes and the shifts are as stated in 8 worlds, and the two relays of
  the example compare as stated in 11 worlds. For 6 polynomials the
  conditions have a solution exactly when the polynomial is positive: 48 cases, 17
  positive, among them cases where it is zero. With parts not named, a pattern from one
  world occurs in none of 10 worlds where the polynomial is not positive.
- **Theorem 4.** 8 words and 16 sequences: $\Pi_w$ occurs exactly when $w$ occurs, 128
  cases, parts not named. The patterns have 23 to 59 events.
- **Through a pass.** With $C$ watched for all time, the pattern of 10 events occurs at
  all 8 speeds.

The checks with parts not named let the solver put the three chains on any lines. They
use one order of events for each pattern.

## Two flashes see more than one

**The order of returns from a single flash can miss motion.**
There are two triples moving on a
line such that at **every** sending moment, all finite relay routes
back to the sender have the same order of return, including ties,
in the two worlds. Even allowing the choice of sender gives agreement
up to its clock. A finite read/write program distinguishes the triples
when it compares returns from two different flashes.

Use the same null coordinates as in [the periodic example](CLOSURE.md#one-moving-line-that-needs-an-infinitesimal).
Take $A$ at $v=u$, $B$ at $v=u+1$, and $C$ on the other side of
$A$ at $u=Q(v)$. Use $P(s)=s+1$ and $Q=P^2 F$. Let $f$ interpolate
linearly between $(0,0),(1/2,3/4),(1,1)$. In world $k$, for $k=2,3$, set

$$
F(s)=
\begin{cases}
f^k(s) & 0\le s\le1,\\
1+f(s-1) & 1\le s\le2,\\
s & \text{elsewhere}.
\end{cases}
$$

Powers denote iteration. These are increasing homeomorphisms and
the trajectories are timelike. The round trips of $A$ are $P,Q$.

**One flash.** Set the other clocks by flashes of $A$. The arrival
from $A$ is the identity, from $B$ to either other line it is $P$,
and from $C$ it is $Q$. Thus any path uses a word in $P,Q$ with
no inverses. $P$ advances one integer cell, $Q$ two. At most one
$Q$ in the word can change the fractional part, because that change
is confined to input cells 0 and 1. For starting fraction $r$ the
final fraction is $r,f(r)$ or $f^k(r)$. The choice of case depends
only on the starting cell and the word. The order of these three
values, including ties, is identical for $k=2,3$. This proves the
agreement for all routes and all sender clocks just specified.

**Two flashes.** Compose right to left. Ask for $x<y$ with

$$
P^3x<QPx<P^3y,\qquad QPy<PQx,\qquad y<Px.
$$

The first and last comparisons give $P^3x<QPx<P^4x$. They force
$Px$ into a cell where $F$ moves it forward. To have $QPy<PQx$,
also $F(x)>x$ is necessary since $QPy\ge y+3$. Hence $0<x<1$.
Since $QPy<PQx<4$, we have $y<1$. The inequalities reduce to
$f(x)<y$ and $f(y)<f^k(x)$. They fail for $k=2$.
For $k=3$ take $x=1/4$ and $y$ halfway between $f(x)$ and $f^2(x)$.

**Free placement.** The three roles are forced even though the
program names no line. If $P$ is the identity then $QPy<PQx$
contradicts $x<y$. If $Q$ is the identity or equals $P$, the first
inequality fails. With distinct roles we require the second echo
at $Px$ to lie strictly between one and two applications of the
first echo there. At $B$ the short echo takes 1, the long at least
3. At $C$ the short takes at least 2 and the long less than 4.
Both cases fail, as do all reversed assignments. Only $A$ with
$P$ via $B$ remains.

For each comparison between two returns insert a separating event
on $A$ and witness each path by strict reaches or strict misses as
in Proposition 5 of [PATTERNS](PATTERNS.md#statements). The last
comparison needs just two misses. Use the chain orders from the
displayed witness. This gives 28 events, 14 reaches and 16 misses,
hence **76 operations** by the one-thread-per-chain construction
in PATTERNS. [closure_check.py](closure_check.py) builds and replays
the program, checks every assignment of its roles in both worlds,
and prints it with `--show`. The argument for all words is independent
of the finite checks.

Knowing the numerical return maps on one clock, up to simultaneous
conjugacy, still suffices by Theorem 1. Comparing times from different
flashes supplies information that the order within each flash forgets.

## Not settled

1. Settled in [PASSES](PASSES.md): three parts in free flight on a line, watched for
   all time, show both speeds, unless they pass through one event.
2. Free flight in space, where the parts never meet. The echoes are not of the form
   $p+K(s-p)$.
3. Which sets of four echoes occur for three parts in flat spacetime of a given
   dimension. On a line with $A$ in the middle they are the sets with $G=QP$ and
   $H=PQ$.
4. The minimum size of the speed test, now at most [14 operations](SHORT.md),
   and programs for other thresholds whose events have one order at all speeds.
5. With horizons, Theorem 1 of [TRIPLES.md](TRIPLES.md) gives the echoes on the whole
   line and an interval for each part. What the intervals add was worked out only for
   two parts and for parts at rest.

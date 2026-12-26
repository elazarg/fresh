# What do three or more parts see when a signal may never arrive?

**What they would see without horizons, for as long as they are watched.** Every world of
[HORIZONS.md](HORIZONS.md) with finitely many lines is a world in which every signal
arrives, watched during one interval of each clock. A signal that never arrives is one
that arrives after the watching has ended. So no outcome shows a horizon. Unlike two
parts, three parts with horizons need not be as good as at rest.

- **No outcome shows a horizon.** If lines with horizons allow an outcome, so do as many
  lines without. For parts on a line, and for parts on one radius of a black hole, bodies
  that move on a line in flat spacetime and never lose contact already allow it. This is
  the known fact that an event horizon cannot be found in finite time, in the terms of
  programs.
- **Parts at rest, each watched during its own interval.** A pattern occurs exactly when
  every cycle of its bounds is negative and every path of bounds from a point $X$ to a
  point $Y$ is shorter than the end of $Y$'s interval minus the beginning of $X$'s. If
  the intervals have no beginning, the paths ask nothing. So parts that move with an
  exponential expansion without beginning have exactly the outcomes of parts at rest in
  flat space, although every pair of them has a horizon.
- **Three parts show what no pair shows.** Take an inertial part between two parts that
  accelerate away from it for all time. Every pair of the three is as good as at rest. If
  the two accelerating parts are mirror images, so are the three: they are three points
  at rest on a line. If the inertial part hears one of the two first and also loses it
  first, eight operations are possible that no parts at rest allow.
- **Routes take the place of the number of legs.** The sequences of lines along which a
  signal can be passed are described by finitely many shortest impossible ones. For the
  mirror images these are BC, CB, BAB and CAC: nothing passes between the accelerating
  parts, also not through the middle one, and no answer is answered. Routes do not
  determine the outcomes.

This settles item 2 of the open list in HORIZONS.md. What remains open is about flat
spacetime and not about horizons: whether three bodies there allow every outcome that
three lines allow anywhere.

## Setting

Worlds, patterns and programs are those of HORIZONS.md. A world is a set of lines with
clocks, and the arrival map $\alpha_{pq}$ is an increasing bijection from an open initial
segment of the clock of $p$ onto an open final segment of the clock of $q$.

Let $N$ be a world in which every signal arrives. Choose an open interval $J_p$ of every
clock so that for all $p\ne q$

$$
\alpha_{pq}(\inf J_p)\ \ge\ \inf J_q ,\qquad\qquad \alpha_{pq}(\sup J_p)\ \ge\ \sup J_q .
$$

The first says that no signal sent during $J_p$ arrives before $J_q$ begins. The second
says that no moment of $J_q$ has received the signals of all of $J_p$. Then **$N$ watched
during the intervals** is the world with the clocks $J_p$ in which a signal sent at $s$
arrives at $\alpha_{pq}(s)$ if that moment is in $J_q$, and never otherwise. It is a world
in the sense of HORIZONS.md. Here and below we take a finite family
of lines. In particular the route alphabet in Proposition 5 is finite.

## Statements

**Theorem 1 (a horizon is an end of watching).** Every world with finitely
many lines can be obtained by taking a world in which every signal
arrives and restricting each clock to one open interval.

In detail, for every world $M$ there are clocks for its lines with values in bounded
intervals $J_p$ of numbers, and increasing bijections $\hat\alpha_{pq}$ of the real line
with $\hat\alpha_{pp}$ the identity and
$\hat\alpha_{qr}\hat\alpha_{pq}\ge\hat\alpha_{pr}$, such that for every $s$ in $J_p$:

- if the signal sent at $s$ arrives in $M$, it arrives at $\hat\alpha_{pq}(s)$;
- if it does not, $\hat\alpha_{pq}(s)$ is at or beyond the end of $J_q$.

Also $\hat\alpha_{pq}(s)\ge s$ for all $s$: the new clocks show a common time in which no
signal arrives before it is sent.

The world without horizons is not unique. For two lines that are never at the same place
it can be taken at rest (Theorem 3 of HORIZONS.md). For three it cannot in general
(Theorem 4). The extension below assumes **finitely many lines**.
It uses a finite sum of clocks and a minimum over simple routes.
Every individual finite experiment uses only finitely many lines,
even in a larger world.

**Corollary 2 (no outcome shows a horizon).** Let an outcome be possible in a world $M$
with $n$ lines.

1. It is possible in a world of $n$ lines in which every signal arrives, and whose
   arrival maps agree with those of $M$ wherever a signal of $M$ arrives.
2. Suppose the lines of $M$ lie in a region of flat spacetime with one space dimension
   that contains, with two events, all events after the one and before the other. Or
   suppose they lie in a spacetime that is such a region after a change of the two light
   coordinates, like the plane of time and radius of a spherical black hole. Then the
   outcome is possible for $n$ bodies that move on a line in flat spacetime and are at
   rest outside a bounded stretch of time. Such bodies exchange signals for ever.
3. In general it is possible for $n$ bodies in a static spacetime whose space is closed,
   where again every signal arrives (sketch).

An outcome is a finite positive fact: these signals arrived and those had not yet. A
horizon is about what never happens.

**Proposition 3 (parts at rest, each watched during its own interval).** Take points with
delays $d$ as in [COMPLETE.md](COMPLETE.md), with clocks that show a common time. Watch
the point $p$ during $(a_p,b_p)$, where $a_q\le a_p+d(p,q)$ and $b_q\le b_p+d(p,q)$ for
all $p,q$. Put the chains of a pattern on points and write its conditions as bounds, as in
Proposition 4 of HORIZONS.md. The pattern occurs there exactly when

- the bounds around every cycle add up to less than 0, and
- the bounds along every path from an event on a point $X$ to an event on a point $Y$ add
  up to less than $b_Y-a_X$.

If no interval has a beginning, or none has an end, the second condition asks nothing,
and the outcomes are those of the points at rest.

**Theorem 4 (an inertial part between two accelerating ones).** Take flat spacetime with
one space dimension and signal speed 1. Let $A$ be at rest. Let $B$, on one side of $A$,
have constant acceleration $1/\rho_B$ for all time: it comes in, turns at $A$'s time
$T_B$ at the distance $D_B\ge\rho_B$ from $A$, and leaves. Signals of $A$ reach $B$ when
they are sent before $l_B=T_B-(D_B-\rho_B)$. $A$ receives signals of $B$ after
$f_B=T_B+(D_B-\rho_B)$. The answer to a signal sent at $t<l_B$ returns at

$$
R_B(t)=f_B+\frac{\rho_B^2}{l_B-t}.
$$

Let $C$ be such a part on the other side, and $\delta(t)=R_B(t)-R_C(t)$ for
$t<\min(l_B,l_C)$.

1. *Mirror images.* If $C$ is the mirror image of $B$, the three have the outcomes of
   three points at rest on a line, one delay apart, the middle one watched for four
   delays and the outer two during the middle two of them.
2. *Answers that change their order.* If $\delta$ takes both signs, the eight operations
   of [FORWARD.md](FORWARD.md) are possible, with both threads on $A$ and one bit on each
   of $B$ and $C$. No parts at rest allow them, for any delays and any intervals. This
   happens whenever $A$ hears one of the two first and also loses it first: $f_B<f_C$ and
   $l_B<l_C$, or the same with $B$ and $C$ exchanged.
3. *Answers in a fixed order.* If $\delta>0$ throughout, $f_C<f_B$ and $l_B<l_C$, the
   three have the outcomes of three points at rest on a line, with $C$ nearer to $A$ than
   $B$, each watched during an interval. One number $N\ge1$ is left. Let $\kappa(t)$ be
   the moment at which $A$ must ask $C$ so that the answer returns together with $B$'s
   answer to a question asked at $t$. Then $N-1$ is the number of times $\kappa$ can be
   applied to the earliest moments before the result is too late to reach $B$. Apart
   from borderline cases, two such triples with the same $N$ are the same world in
   other clocks.

For parameters in general position part 2 or part 3 applies, after exchanging $B$ and $C$
if needed. Every pair of the three is as good as at rest by Theorem 3 of HORIZONS.md.
$A$ with $B$, and $A$ with $C$, allow a message from $A$ and its answer. If $A$ has lost
both parts before it hears either, that is $l_B,l_C\le f_B,f_C$, then $B$ and $C$
exchange nothing, also not through $A$. This holds in parts 1 and 3. It can hold in
part 2: let $B$ turn at distance 2 with acceleration 1 and $C$ at distance $5/2$ with
acceleration $1/2$, at the same time.

**Proposition 5 (routes).** A **route** of a world is a sequence of lines
$p_0p_1\dots p_k$, neighbours different, along which a signal can be passed: sent from
$p_0$ at some moment, and sent on from every line at the moment it arrives, it arrives
at every line of the sequence.

1. A route stays a route when a line is deleted from it and equal neighbours are merged.
2. So there are finitely many sequences that are not routes but become routes when any
   line is deleted, and they determine all routes (Higman's lemma).
3. Where every signal arrives, every sequence is a route. For two lines the routes are
   the alternating sequences with at most $L_A$ legs from $A$ and $L_B$ from $B$. For
   parts at rest watched from a common moment for a time $T$, a sequence is a route
   exactly when its length is less than $T$.
4. Give every line of a sequence a thread. Let the first events of these threads not
   reach one another, and after them pass a message along the sequence. This program of
   HORIZONS.md is possible exactly when the threads can be put on different lines, with a
   moment on each of which none reaches another, so that a signal sent from the first
   line after its moment can be passed along the sequence of their lines.
5. Routes do not determine the outcomes. The mirror images of Theorem 4 and the pair with
   accelerations 1 and $1/2$ named there have the same routes. The first have the
   outcomes of points at rest and the second allow the eight operations.

**Proposition 6 (loops).** For three lines $p,q,r$ of any world, a signal passed once
round $p\to q\to r\to p$ arrives no later than one passed twice round the other way.

So of the two loops neither takes more than twice the other. The factor two is attained
by three bodies that circulate in a closed universe with one space dimension at a third
of the signal speed or more: every signal then goes round against the motion. In flat
spacetime three bodies on a rotating circle stay below 1.805 in our computation.

## Examples

| Parts | To programs they are |
|---|---|
| inertial, between two accelerating parts that are mirror images | three points at rest on a line, the middle one watched for 4 delays, the others during the middle 2 |
| the same, one of the two turning later | not as good as at rest: 8 operations |
| the same, the nearer one heard first and lost last, the answers in a fixed order | three points at rest at unequal distances, each watched during an interval |
| hovering and falling on one radius of a black hole; any accelerated parts on a line | nothing that bodies moving on a line in flat spacetime do not allow |
| moving with an exponential expansion that never began | points at rest in flat space, without limit |
| at rest on the closed slices of de Sitter space | points of a three-sphere of circumference $2\pi$, watched for a time $\pi$ |
| moving with the expansion of our universe | points at rest watched for 62.8 billion light years |

- **One of the two turning later.** Let $B$ and $C$ have acceleration 1 and turn at
  distance 1 from $A$, $B$ at $A$'s time 0 and $C$ at time 1. A question sent at $-2$ is
  answered by $B$ at $1/2$ and by $C$ at $4/3$. A question sent at $-1/4$ is answered by
  $C$ at $9/5$ and by $B$ at 4. With `x` on $C$, `y` on $B$ and both threads on $A$,
  these eight operations are possible:

  ```
  thread 0:  x := 1;  y := 1;  y := 2;  x := 2
  thread 1:  y -> 1;  x -> 0;  x -> 2;  y -> 1
  ```

  The first two reads lie between the two answers to the first question, the last two
  between the two answers to the second. Here early signals of $B$ pass $A$ and reach
  $C$. In the example after Theorem 4 they do not, and a question sent at $-3$ is
  answered by $B$ first, one sent at $-11/10$ by $C$ first.
- **Unequal distances.** Let $B$ turn at distance 2 and $C$ at distance $3/2$, both at
  time 0 with acceleration 1. Then $\delta>0$ and $N=3$. With acceleration 2 or 4 for
  $C$, and the same difference $D_C-\rho_C$, $N=1$.
- **Exponential expansion.** In flat slices the time in which light covers equal
  distances between parts moving with the expansion runs from $-\infty$ to 0. The
  intervals have no beginning, so Proposition 3 asks nothing. With a beginning, as in
  our universe, the time is finite (HORIZONS.md), and a route is possible exactly when
  its present length is below 62.8 billion light years. On the closed slices of de
  Sitter space the time is $\pi$ for a sphere of circumference $2\pi$: two parts at
  angle $\theta$ allow $\lceil\pi/\theta\rceil-1$ legs, and opposite parts none.

## Proofs

**Theorem 1.** *A common time.* Take clocks with values in $(0,1)$. For a moment $t$ of
$q$ let $V_{pq}(t)$ be the last moment of $p$ whose signal has arrived by $t$, or 0 if
none has, and $V_{qq}(t)=t$. Put $\tau_q(t)=\sum_p V_{pq}(t)$. It is continuous and
increasing. Let a signal sent at $s$ on $p$ arrive at $t$ on $q$. A signal of a line $x$
that has arrived at $p$ by $s$ can be sent on, so by the inequality for relays the direct
signal from $x$ has arrived at $q$ by $t$. Hence $V_{xq}(t)\ge V_{xp}(s)$ for every $x$
and $\tau_q(t)\ge\tau_p(s)$. Use the $\tau$ as clocks. The clock of $p$ is now an interval
$(a_p,b_p)$ and no signal arrives before it is sent.

*Extension.* The map $\alpha_{pq}$ takes some $(a_p,\sigma_{pq})$ onto some
$(c_{pq},b_q)$, with $a_p\le c_{pq}$ and $\sigma_{pq}\le b_q$. Let $\beta_{pq}$ equal
$\alpha_{pq}$ there, the translation that takes $a_p$ to $c_{pq}$ below $a_p$, and the
translation that takes $\sigma_{pq}$ to $b_q$ above $\sigma_{pq}$. If no signal from $p$
arrives at $q$, let $\beta_{pq}$ be the translation that takes $a_p$ to the larger of
$a_p$ and $b_q$. Every $\beta_{pq}$ is an increasing bijection of the line with
$\beta_{pq}(s)\ge s$, and it takes moments at or beyond $b_p$ to moments at or beyond
$b_q$.

*Relays.* Let $\hat\alpha_{pq}$ be the least of the composites of the $\beta$ along the
sequences of lines from $p$ to $q$ that visit no line twice. A sequence that visits a
line twice gives no less, because the $\beta$ are increasing and move forward. So
$\hat\alpha_{pp}$ is the identity, and $\hat\alpha_{qr}\hat\alpha_{pq}$ is the least over
the sequences through $q$, which is at least $\hat\alpha_{pr}$.

*Agreement.* Take $s$ in $(a_p,b_p)$ and a sequence from $p$ to $q$, and follow the
signal of $M$ along it. If it arrives at every line, the composite of the $\beta$ is its
arrival time, which is at least $\alpha_{pq}(s)$ by the inequality for relays in $M$. If
at some line it does not arrive, the composite is at or beyond $b$ there and at all later
lines. So $\hat\alpha_{pq}(s)=\alpha_{pq}(s)$ when the direct signal arrives. When it does
not, no relay arrives either, and $\hat\alpha_{pq}(s)\ge b_q$. $\square$

**Corollary 2.** *Part 1.* By Theorem 1, and because a world watched for less time has no
new patterns (HORIZONS.md).

*Part 2.* Take the pattern of an execution with the outcome (Lemma 6 of HORIZONS.md), as
events of $M$. Whether a signal from one event has arrived at another depends only on
their two light coordinates. Through the events on each line of $M$ draw a body that is at
rest before the first and after the last. At every event the same signals have arrived,
so the pattern occurs for the bodies, and the outcome is possible by Theorem 2 of
HORIZONS.md. For a black hole both light coordinates of Kruskal increase to the future,
and the two singularities bound the region from above and from below, so it contains all
events between two of its events.

*Part 3.* [UNIVERSAL](UNIVERSAL.md#from-distances-to-every-order) gives a proof
using a closed hyperbolic surface. Here is the original sketch. The events carry
a partial order covered by $n$ chains. It is the
intersection of at most $n$ linear orders, one for every chain, in which that chain is
as late as possible (Dilworth). Let $r_j(e)$ be the rank of $e$ in the $j$-th, $h(e)$ the
sum of the ranks and $m$ a number above the number of events. Give $e$ the time
$t_e=m\,h(e)$ and the place with coordinates $r_j(e)-t_e$, and measure distance by the
largest difference of coordinates. Then $t_f-t_e$ exceeds the distance by at least 1
when $f$ is above $e$, and falls short of it by at least 1 otherwise. A closed surface of
thin tubes along a graph has points whose distances are within $1/2$ of these (Cassorla
1992 approximates compact length spaces by surfaces). In the
static spacetime over that surface a body can pass through the events of each chain, and
every signal arrives because the surface is bounded.

**Proposition 3.** As for Proposition 4 of HORIZONS.md. The conditions are strict lower
bounds on differences of the times, and the time of an event on $p$ lies in $(a_p,b_p)$.
Add one unknown $z$ with the bounds $x_e-z>a_p$ and $z-x_e>-b_p$. Such a system has a
solution exactly when the bounds around every cycle add up to less than 0. A cycle
through $z$ is a path from an event on some $X$ to an event on some $Y$ together with
$a_X-b_Y$. $\square$

**Theorem 4.** *The return times.* With $u=t-x$ and $v=t+x$, and $B$ on the side of
positive $x$, the line of $B$ is $(l_B-u)(v-f_B)=\rho_B^2$ with $u<l_B$. A signal of $A$
sent at $t$ has $u=t$, and the answer reaches $A$ at the time $v$. As in NETWORKS.md, an
operation of $A$ at $s$ on a bit that sits on $B$ takes effect on the bit as of the
signal sent at $s$, and a read at $r$ sees the bit as of the signal that returns at $r$.

*Part 1.* Here $R_B=R_C=R$, $l_B=l_C=l$ and $f_B=f_C=f\ge l$. Choose a number
$0<\ell\le2$, equal to 2 if $l=f$ and smaller otherwise, and an increasing map $\tau$ of
the times before $l$ onto $(0,\ell)$. Put $\tau(R(t))=\tau(t)+2$, which takes the times
after $f$ onto $(2,2+\ell)$, and let $\tau$ increase from $\ell$ to 2 in between. On $B$
and on $C$ use $\tau$ of the sending time of the signal of $A$ that arrives, plus 1. Every
signal between $A$ and the others now takes one unit. So the three are points at rest at
$-1,0,1$, with $A$ watched during $(0,2+\ell)$ and the others during $(1,1+\ell)$. All
$\ell$ give the same patterns by Proposition 3. The sums of bounds are integers, even
between two events of $A$ and between events of the outer points, odd between $A$ and an
outer point. The limits are $2+\ell$, $\ell$ and $1+\ell$, and for $0<\ell\le2$ they
admit the even integers up to 2, those up to 0, and the odd integers up to 1.

*Part 2.* Let $\delta(s)$ and $\delta(s')$ have opposite signs, $s<s'$, and call $X$ the
part whose answer to $s$ comes last, and $Y$ the other. By the statement on these eight
operations under "Three programs" in [PATTERNS.md](PATTERNS.md), with `x` on $X$ and `y`
on $Y$, the outcome is possible when $R_Y(s)<R_X(s)$ and $R_X(s')<R_Y(s')$. A read of `x`
before $A$ hears $X$ returns 0, as the outcome asks. No parts at rest allow the outcome
(FORWARD.md), and watching them for less time adds none. If $f_B<f_C$ and $l_B<l_C$, then
$\delta$ tends to $f_B-f_C<0$ for early $t$ and to $+\infty$ as $t$ approaches $l_B$.

*Part 3.* The map $\kappa$ is defined for all $t<l_B$, because $R_B(t)>f_B>f_C$. It is
increasing, and $\kappa(t)>t$ because $\delta>0$. For early $t$ it tends to a moment
$\kappa_0$, and as $t$ approaches $l_B$ it tends to $l_C$. Choose a number $c>0$ and an
increasing map $\tau$ of the times up to $\kappa_0$ onto $(0,c]$, and extend it by
$\tau(\kappa(t))=\tau(t)+c$. The difference $\kappa(t)-t$ stays above a positive number,
so finitely many steps reach $l_C$, and $\tau$ takes the times before $l_C$ onto some
$(0,L)$. Choose $y\ge L/2$, with equality if $l_C=f_C$, and $x=y+c/2$. Put
$\tau(R_C(t))=\tau(t)+2y$. Then $\tau(R_B(t))=\tau(\kappa(t))+2y=\tau(t)+2x$. Between
$l_C$ and $f_C$ let $\tau$ increase from $L$ to $2y$. On $B$ and $C$ use $\tau$ of the
sending time plus $x$ and plus $y$. Every signal now takes $x$ between $A$ and $B$ and
$y$ between $A$ and $C$, and $A$ can reach $C$ during a time $L$ and $B$ during $L-c$.

The steps from the earliest moments end at $c,2c,\dots$ and are too late for $B$ from
$L-c$ on, so $N$ is the number of multiples of $c$ below $L$. All that the form keeps of
$\tau$ on the first stretch is the place of $L$ between two multiples of $c$, and $y$
when $l_C<f_C$. So for $l_C<f_C$ and $L$ not a multiple of $c$, forms with the same $N$
differ by a change of clocks. $\square$

**Proposition 5.** (1) Let $q$ be deleted between $p$ and $r$. If $p\ne r$ the direct
signal arrives no later than the relay, and a signal sent on earlier still arrives,
because the moments whose signals arrive form an initial segment. If $p=r$ the signal is
sent on from $p$ at the moment it first left. The first or the last line can be dropped.
(2) Let $W$ be the set of words on the lines that become routes when equal neighbours are
merged. By (1) it is closed under deleting letters. Higman's lemma says that such a set
is given by finitely many forbidden words. (3) By definition, and by Proposition 3 for
the last statement. (4) Two events on one line reach each other one way, so the threads
are on different lines. The messages make the sequence a route for a signal sent after
the first event, since a signal that is sent on later arrives only if the one sent on at
once does. Conversely put the first events at the given moments and the others at the
relay, each a little after the arrival. The moment of a line does not reach the moment
of the next, so the relay arrives there after that moment. (5) In both worlds $A$ hears
neither part before it has lost both. So the routes are $ABA$, $ACA$ and what is left
of them when lines are deleted. In the second world $\delta$ is positive for early
questions, negative for a question at $-3$, and positive for one at $-11/10$.
$\square$

**Proposition 6.** The direct signals satisfy $\alpha_{pq}\le\alpha_{rq}\alpha_{pr}$,
$\alpha_{qr}\le\alpha_{pr}\alpha_{qp}$ and $\alpha_{rp}\le\alpha_{qp}\alpha_{rq}$.
Compose them: each leg of the loop is replaced by two legs of the other loop. In a closed
line of length 1 with bodies a third apart at speed $v$, a signal to the body ahead takes
$\tfrac13/(1-v)$ with the motion and $\tfrac23/(1+v)$ against it. The second is smaller
for $v>1/3$, and it is twice the time to the body behind. On a circle of radius 1 with
rim speed $v$ a signal to a body at angle $\theta$ ahead takes the first positive root of
$2\sin((\theta+vt)/2)=t$. $\square$

## What is new and what is not

- That an event horizon cannot be located by observations over a finite time is
  classical (see Visser, *Physical observability of horizons*, 2014). Corollary 2 is
  that fact for programs. The pictures of accelerated parts and of de Sitter space in
  which light moves as in flat spacetime are classical, and so are the Sagnac effect,
  Higman's lemma and Dilworth's bound on dimension.
- New here, as far as a brief search shows: Theorem 1 as a statement about arrival maps,
  Proposition 3, Theorem 4, the routes and their finite description, and the factor two
  of Proposition 6 with the question it raises.
- No person has read the proofs. Part 3 of Corollary 2 is a sketch.

## Checks

```
.venv/bin/python -B observation/physical-memory/triple_check.py --show   # about two minutes
```

- **Theorem 1.** 60 worlds of two to four lines, at rest and moving, are watched during
  intervals and then given in clocks without a common time. The construction of the proof
  is carried out in exact arithmetic. The result is a world, agrees with the given maps
  wherever a signal arrives, and delivers every other signal after the interval. 37
  pairs exchange no signal in one direction, 245 lose contact during the interval, and 73
  of the new maps use a relay somewhere.
- **Corollary 2.** 179 sets of events of worlds with horizons lie on bodies that move on
  a line and never lose contact. The same 179 are copied to the static world of the
  sketch, every condition with room 1 to spare.
- **Proposition 3.** 2376 placements of patterns on three points at rest, each watched
  during its own interval, agree with the rule.
- **Theorem 4.** The signs of $\delta$ are as stated in 7 exact cases, among them the
  one with three signs. The eight operations replay on light rays of flat spacetime for
  both examples. Of 12 piecewise straight worlds, only the one whose answers change
  their order allows them. In all 12 every pair allows a message and its answer, or
  nothing. The mirror triple and three forms at rest agree on 145 patterns. A pattern
  that counts the steps of part 3 gives 1, 2 or 3 as the forms at rest say, also for a
  world that is not given at rest, and worlds with the same number agree on all 145
  patterns. Where the answers change their order the pattern occurs for every number
  tried.
- **Proposition 5.** In 29 worlds routes are closed under deleting lines. The 12 worlds
  of Theorem 4 have the same four shortest impossible routes. For three points at rest
  3048 sequences are routes exactly when they are shorter than the time. In 20 worlds
  the program of a sequence of up to four legs is possible exactly when the sequence is a
  route on some lines (300 cases).
- **Proposition 6.** The ratios 1.519, 1.767, 1.801 and 1.804 at rim speeds 0.5, 0.9,
  0.99 and 0.999999, the largest at equal spacing among spacings in steps of 10 degrees,
  and the ratio 2 on a closed line from speed $1/3$ on.

Only the step-counting patterns tell the worlds of Theorem 4 apart in this sample. The
impossibility statements rest on the proofs.

## Not settled

1. Whether every outcome of three lines, in any world, is possible for three bodies in
   flat spacetime of some dimension. By Theorem 4 of PATTERNS.md this asks whether
   every finite order covered by three chains is a sphere order. For two chains it is,
   and for lines in one space dimension Corollary 2 says yes. Some orders of dimension
   three are not sphere orders (Felsner, Fishburn and Trotter 1999). Orders covered by
   three chains have dimension at most three. [Trotter, section 4](https://trotter.math.gatech.edu/papers/143-Trees_and_circle_orders.pdf#page=9)
   asks the stronger question of whether the plane suffices and reports Lin's
   positive answer for ranked orders of width three. A
   test case is the world in which one loop takes exactly twice the other: can three
   bodies in flat spacetime keep the ratio above 1.804?
2. Three lines on which an answer can be answered. Theorem 1 and the patterns are all we
   have. On a line, Proposition 5 of PATTERNS.md reduces the question to two return maps.
   [ECHOES.md](ECHOES.md) describes three lines by four echoes on one clock and shows
   that their possible outcomes can encode arbitrary finite-word
   languages of individual binary sequences. [CLOSURE](CLOSURE.md)
   gives the exact approximation criterion, also with horizons.
3. The borderline cases of Theorem 4: $f_B=f_C$ or $l_B=l_C$ without mirror symmetry,
   where the steps of part 3 never end.
4. Whether the program of a route is possible for every route, that is, whether the
   moments of part 4 of Proposition 5 always exist.
5. The test of "has not arrived" by two threads alone, and lines
   that begin inside the future of another. The [meeting case](HORIZONS.md#a-pair-that-meets)
   for two lines is settled.

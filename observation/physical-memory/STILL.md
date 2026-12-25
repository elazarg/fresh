# Who is standing still?

[SPREAD](SPREAD.md) recognizes flat space from the histories of people at rest.
[LINE](LINE.md) recognizes free motion on a line. This note is about free motion in any
dimension.

- **Flat space with free motion is a flat space at rest in which one may forget who was at
  rest.** This gives a description by laws in every dimension. It assumes that *some* people
  can be called still, as Newton's first law does.
- **The choice of still people decides what space looks like.** In the same flat spacetime,
  people who float in parallel find flat space. People who fly apart from one event find
  hyperbolic space. People on a turntable find loops that are faster one way.
- **Only floating in parallel gives flat space**, if there are two or more dimensions and the
  people fill a region and have unlimited time. So a rule about signals among still people
  picks out the ones Newton would call unaccelerated and at rest with each other.
- **With free motion no experiment tells a static hyperbolic space from flat space.** Tests
  for negative curvature and for rotation need an agreement about who is still.
- On a line, one of the three tests of LINE excludes roads that fork. The other two tests,
  the six laws and Regroup do not.

Histories, chains and worlds are those of [LAWS](LAWS.md#setting). The **orders** of a
family are its histories with one mark on each chain.

## Free motion in every dimension

**Theorem 1.** Let $d\ge1$. A family $\mathcal H$ is the set of histories of flat
$d$-space with free motion exactly when it obeys
[Regroup](FLAT.md#putting-a-traveller-back-together) and has a subfamily $\mathcal R$, the
**still** histories, such that

1. $\mathcal R$ obeys the rules of [SPREAD, Corollary 2](SPREAD.md#statements): the six
   laws, Any time, Spread, Share, Halve and the two crowd tests for $d$,
2. every order of $\mathcal H$ is in $\mathcal R$.

In words: some people can be called still. Experiments among them follow the rules of flat
space at rest. Whatever happens, each event could have happened beside a still person. And
one traveller can visit any events of which each can signal the next.

*Proof.* By Corollary 2 the family $\mathcal R$ is that of flat $d$-space at rest. Split a
history of $\mathcal H$ into single marks by Regroup. By 2 it is an order of flat space.
Conversely every order of flat space is in $\mathcal R$, so in $\mathcal H$, and Regroup
gives all its partitions into chains. These are the histories of free motion. For flat space
itself take for $\mathcal R$ the histories of people at rest in one frame. With one mark on
each chain rest and motion allow the same. $\square$

The proof is short because the work is in SPREAD. The theorem is weaker than
[LINE](LINE.md#a-line-from-who-can-hear-a-pair) in one respect. LINE has conditions on
$\mathcal H$ alone. Here one has to find $\mathcal R$. For two or more dimensions it is open
whether this can be avoided.

## Different people can be called still

**Theorem 2.** Let $\mathcal H$ be the histories of flat $d$-space with free motion. Each
of the following gives a subfamily that obeys Any time and Spread and contains every order
of $\mathcal H$.

| Still people | What they find |
|---|---|
| float in parallel | flat space |
| float apart from one event | hyperbolic space of dimension $d$ |
| accelerate steadily, side by side | hyperbolic space of dimension $d$ |
| turn together on a disc, $d\ge2$ | loops that are faster one way |

*Proof.* Constant delays give Any time and Spread in all cases. It remains to see that the
delays are constant and that every order occurs.

*Apart.* Bodies that leave one event with constant velocities are [at rest in hyperbolic
space](FRAGMENTS.md#statements), on clocks that show the logarithm of the time since then.
Here is a direct check. Let $X,Y$ be events after the common one, write $X\cdot Y$ for the
Minkowski product and $|X|^2=-X\cdot X$. The two bodies through them have distance $\rho$
with $\cosh\rho=-X\cdot Y/(|X||Y|)$. The clocks differ by $\tau=\log(|Y|/|X|)$. Now

$$
-(Y-X)^2=|X|^2+|Y|^2+2X\cdot Y=2|X||Y|\,(\cosh\tau-\cosh\rho),
$$

so $X$ can signal $Y$ exactly when $\tau>\rho$. Any finite set of events can be moved
into the future of one event, and there each event lies on a body of this kind.

*Accelerated.* Let a person with label $(r,y)$, $r>0$, be at $(r\sinh\tau,\,r\cosh\tau,\,y)$
when their clock shows $\tau$. The same computation gives
$-(Y-X)^2=2rr'(\cosh\tau-\cosh D)$, where $\tau$ is now the difference of the clocks and

$$
\cosh D=\frac{r^2+r'^2+|y-y'|^2}{2rr'}
$$

is the distance in the half-space model of hyperbolic space. These people fill a wedge of
spacetime, and any finite set of events can be moved into it.

*Turning.* Points of a disc that turns steadily, with its rim slower than signals, have
constant directed delays. The space they fill contains a smaller copy of any finite set of
events. $\square$

**Corollary 3.** Flat space and static hyperbolic space of the same dimension have the same
histories with free motion. No program with freely moving parts separates them.

*Proof.* They have the same orders by the first formula above. Both obey Regroup, since a
traveller can follow shortest paths between events. $\square$

So a result that needs negative curvature when all parts are at rest happens in flat space
when they may move. They need not accelerate. The [45 operations of
ACCELERATION](ACCELERATION.md#how-the-bits-measure-a-triangle) are run by four bodies that
float apart from one event, each cell riding with a thread. The check replays them with
speeds up to 0.9993 of the signal speed.

*Positive curvature is different.* In two dimensions a result with [34
operations](COMPACT.md#dimension-with-35-operations) occurs on the round sphere and not in
the plane, even with motion. So no choice of still people in the plane finds the sphere.

## Who finds flat space

**Theorem 4.** Let $d\ge2$. Let people fill an open region of flat spacetime. Let them move
smoothly, slower than signals, with clocks that run from $-\infty$ to $\infty$, and let
every delay between two of them be constant on these clocks.

1. If no loop is faster one way, their delays are the distances of a space of constant
   curvature, which is zero or negative.
2. If their delays are the distances of flat space, they float in parallel.
3. They obey the rules in part 1 of Theorem 1 exactly when they float in parallel.

*Proof.* *1.* Without loops that are faster one way the clocks can be reset so that all
delays are symmetric. Between nearby people they are then the lengths of a metric $h$ on the
space of labels. Send clock time $t$ and label $x$ to the event of that person at that time.
This map $\varphi$ takes light signals of $-dt^2+h$ to light signals of flat spacetime, so it
preserves angles. The product of time with a space is conformally flat exactly when the
space has constant curvature, which is classical. Suppose it is positive. Then the people
are, up to a map that preserves angles, some of those at rest in the static sphere. In the
static sphere flat spacetime is the set of events unrelated to one point, and nobody stays
there for an unlimited time.

*2.* Now $\varphi$ preserves angles from a tube of flat spacetime, with unlimited time, into
flat spacetime. By Liouville's theorem such a map is a similarity, or a similarity after an
inversion at some event $p$. The inversion is not defined on the light cone of $p$, and
everyone at rest in the tube crosses that cone. So $\varphi$ is a similarity and takes
parallel lines to parallel lines.

*3.* If they float in parallel, their histories are those of flat space at rest, since any
experiment can be made small enough to fit. Conversely the rules give exactly these
histories. They contain no [loop that is faster one way](SHARE.md#statements) and no result
that needs negative curvature. By 1 the delays are those of flat space, and 2 applies.
$\square$

On a line this fails, as a [change of clocks](ECHOES.md) can turn accelerated people into
people at rest.

**The rule that decides is [Share](SHARE.md#the-law).** People who fly apart obey Halve but
not Share. A test in which $d+2$ places are nearly equally far apart needs two people with a
large enough rapidity between them. A test in which many places nearly fill a flat ball needs
a small one between the two at the ends of a diameter. No two people can do both.

## Roads that fork

LINE has three tests. A path must be possible. A triangle and a branch must not. It asks
whether excluding the triangle is enough. Here is what passes everything else that does not
use Share events.

Take a finite tree of lines. Between neighbours $i,j$ let arrival maps $\alpha_{ij}$ and
$\alpha_{ji}$ be any increasing bijections of the clocks such that every echo takes time,
$\alpha_{ji}\alpha_{ij}(t)>t$. All other news goes along the tree. Think of roads that meet
in forks, where the forks may move. Let $\mathcal F$ be all orders in all such worlds, with
every partition into chains.

**Theorem 5.** $\mathcal F$ obeys the six laws and Regroup. In it a path and a branch are
possible and a triangle is impossible.

*Proof.* *Triangle.* Let $a,b,c$ be three signals. The paths between their lines have one
line $m$ in common, the fork. Let the news of $a$ be the first of the three to arrive at
$m$. Consider a listener who hears $b$ and $c$. If we remove $m$, the part of the
tree with the listener does not contain the lines of both $b$ and $c$. So news of one of
them came through $m$. The news of $a$ was there before and went the same way. So the
listener hears $a$ too, and nobody hears just $b$ and $c$.

*Path and branch.* Put $b$ at a fork with three roads of length one, and $a,c,d$ at their
ends, all at time zero. Half way along each road, at time $3/4$, a listener has heard $b$
and the end of that road.

*Laws.* Order, Forget and Regroup are clear. For Company use a slightly later mark on the
same line. For Together join two trees by a road that is long enough. For No last word use a
late mark on the line of the last one.

*In between.* Choose clocks for each road separately such that signals take one unit both
ways. This is possible because an increasing map that moves every point forward is a shift
on a suitable clock. So a road is a strip of length one, and we can add lines inside it. Now
let $e<e'$ be on one chain and let $e$ reach $f$ on another. We may take for $f$ the
first event of its chain that $e$ reaches, and let $f_0$ be the one before. If $e'$
misses $f$, double $f$. Otherwise walk along the roads from the line of $f_0$ to that of
$f$. At a place $X$ on the way compare

- when the news of $f_0$, $e$ and $e'$ arrives, and
- the last moment at which a signal still reaches $f$.

News of $e$ is always before news of $e'$, and news of $f_0$ is always in time for $f$.
At the line of $f$, news of $e$ is in time for $f$. At the line of $f_0$, news of
$f_0$ is before that of $e'$. At every place at least one of these last two holds, since
otherwise the news of $e'$ comes before that of $f_0$, which is in time for $f$, which is
before that of $e$. Both hold on open sets of places. The way is connected, so both hold
somewhere. There a mark fits after $f_0$ and $e$ and before $e'$ and $f$. If there is
no $f_0$ take the line of $f$. The second half of the law is the first half read
backwards, and $\mathcal F$ read backwards is $\mathcal F$. $\square$

So the branch test cannot be dropped unless Share events does its work. Whether these roads
obey Share events is open here. For two related events one wants to put them on one line,
and a traveller between them can pass a fork while it moves.

## What is new and what is not

- Known: the velocities form a hyperbolic space, bodies from one event are at rest on
  logarithmic clocks (Milne), steadily accelerated people see
  [hyperbolic space](OPTICAL.md), hyperbolic space with time is conformally flat, and the
  turntable. Liouville's theorem is used as it stands. That a law of inertia needs someone to
  be called still is an old theme.
- From other notes: the recognition of flat space at rest ([SPREAD](SPREAD.md),
  [SHARE](SHARE.md)), Regroup ([FLAT](FLAT.md)), and the three tests ([LINE](LINE.md)).
- Added here: Theorem 1, the statement of Corollary 3 for all finite programs with free
  motion, part 3 of Theorem 4, and Theorem 5. Parts 1 and 2 of Theorem 4 are short
  consequences of classical facts and may well be in print. Two short searches found neither
  them nor part 3. The nearest was a paper on the
  [radial conformal Killing fields of flat spacetime](https://arxiv.org/abs/1707.00479),
  which are the ways to be still around one centre. We saw a summary of it only.
- No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/still_check.py   # a few seconds
```

- 24,000 random pairs of events in one, two and three dimensions have the same order in both
  descriptions, half of them for people who fly apart and half for accelerated people.
- The 45 operations are replayed in a flat plane with four floating bodies. All 15 reads
  return 1.
- 1,500 random road networks with moving forks never allow all three pairs of three signals.
  Two of three are common.
- In 400 random cases a place for the first half of In between is found where the proof
  says.

These are floating-point checks of examples, and the proofs do not depend on them.

## Not settled

1. Laws for free motion in two or more dimensions that do not ask for still people.
2. Whether Share events holds for roads that fork, perhaps if forks may pass through each
   other.
3. Theorem 4 for people who do not fill a region, or do not move smoothly.

# Which echoes can a hidden interior not produce?

String theory led to the idea of *holography*: some materials may behave exactly like gravity in
a space with one more dimension, with the material as its **edge**. Our programs notice only which
signal arrived before what. Can such an order rule the idea out for a given material?

**Yes, in two cases, and in general no.**

* A round sample in equilibrium: a sharp echo that arrives sooner than a signal takes to go
  halfway round the edge rules out every round, steady interior with ordinary gravity.
* A ring: if two hidden flashes swap the lead more than twice as one walks round the ring, no
  interior with just one extra dimension fits, whatever its laws.
* For a sheet, a sphere or anything larger, order alone excludes no interior. One must assume
  something about its shape or its laws.

This would test holography in a material, an idea that grew out of string theory. It would not
test whether our world is made of strings.

| Statement | Status |
|---|---|
| [Threads at the edge learn nothing by using cells inside](#cells-inside-can-be-replaced-by-logs) | proved, given that the interior has no shortcuts |
| [Two flashes swap the lead at most twice round a ring](#a-ring-two-flashes-swap-the-lead-at-most-twice) | proved, no law of gravity assumed |
| [Three or more dimensions inside: order alone excludes nothing](#more-dimensions-order-alone-excludes-nothing) | sketch |
| [Round samples: no echo before half a turn](#a-round-sample-no-echo-before-half-a-turn) | proved from the null energy condition and the theorem of Gao and Wald |
| [A ring: no echo beats the edge signal that goes the long way](#uneven-interiors) | first order, and numerically for round interiors |

Units: the edge is a circle or sphere of radius one and signals along it have speed one. Going
halfway round takes time $\pi$. The interior has $d$ dimensions of space and its edge has $d-1$,
so a ring has $d=2$ and a sphere $d=3$.

## Known: the interior has no shortcuts

[Gao and Wald](https://arxiv.org/abs/gr-qc/0007021) showed that, under the null energy condition
and some regularity, a fastest signal between two points of the edge stays in the edge. So a
program with all its parts at the edge that notices first arrivals has the same outcomes with
the interior as without it. What the interior can add is a **later** arrival, an echo.

In the empty interior (anti-de Sitter space) every echo of a flash lands exactly opposite, at time
exactly $\pi$, together with the signals along the edge. The space of delays is then half a
sphere and the material is its equator.

## Cells inside can be replaced by logs

**Theorem 1.** Let the interior have no shortcuts. Threads move along the edge and use cells
anywhere inside. The threads know the geometry, the paths of the cells and a common edge time. Then every read can
be answered correctly with signals along the edge alone, even if the writes are chosen on the way.

*Proof.* Each thread announces its writes along the edge, with time, place and value, and keeps a
log. Suppose a write influences a read. Its signal went to the cell and from there to the reader,
so it could also have gone along the edge in that time. The write is in the reader's log. From
the log the reader computes which landings are in view, and which is the last. Its own
pending writes it knows. $\blacksquare$

So no program that handles plain values from the edge can certify an interior. The proof copies the
values to everybody, and that is the step which fails for a quantum state. Take a ring with two
writers at opposite points and two readers halfway between them. A cell in the centre serves all
four within time $\pi$. The best cell on the ring is late by half a turn. With values, logs
do the same job. With quantum inputs, doing the job without a meeting place needs entanglement
prepared in advance. That is the subject of [May](https://arxiv.org/abs/1902.06845) and of
[May, Penington and Sorce](https://arxiv.org/abs/1912.05649). It is also the attack that
position-based cryptography must worry about.

## A ring: two flashes swap the lead at most twice

Let two flashes $p$ and $q$ happen inside. Each station on the ring notes which of them it sees
first. Walk once round the ring and count how often the leader changes.

**Theorem 2.** Let the interior have two dimensions of space and lie in the plane, possibly with
holes, with the ring as its outer edge. Then the leader changes at most twice. The interior may
change with time and need not obey any law of gravity.

*Proof.* Otherwise there are stations 1, 2, 3, 4 in this order round the ring such that $p$ is
strictly first at 1 and 3 and $q$ at 2 and 4. Follow the fastest signals and draw their paths on
the map. The paths from $p$ join 1 to 3 and those from $q$ join 2 to 4, so they cross. Say the
signals pass the crossing at times $a\le b$, the first on its way from $p$. It can wait there
until $b$ and follow the other one to its station. So $p$ is seen there no later than
$q$, a contradiction. If $q$ passes first, exchange the names. $\blacksquare$

"Drawing on the map" uses a family of world lines that fills the interior and contains the
stations. The argument is that of [five countries](DIMENSION.md#every-pair-seen-first), but with
the sources at the edge four are enough, and motion is allowed.

The time-reversed form is a program. Cells $a,b,c,d$ sit in this order on the ring.

| four writers | reader $P$ inside | reader $Q$ inside |
|---|---|---|
| `a := 1`, `b := 1`, `c := 1`, `d := 1` | `a → 1; c → 1; b → 0; d → 0` | `b → 1; d → 1; a → 0; c → 0` |

These 12 operations are impossible in every such interior. In words: news from $a$ and $c$ may meet
somewhere before $b$ or $d$ is heard there. Then news from $b$ and $d$ cannot also meet somewhere
before $a$ or $c$ is heard.

* **It excludes only.** Flashes on the ring itself obey the same bound, and so does any flat piece
  of ordinary matter with a ring as its rim.
* **Further dimensions can stay invisible.** In known examples the interior is a product of such a
  space and a small closed space. A signal in a product casts a shadow in the first factor that is
  also a signal. So the ring sees nothing of the second factor, and the bound holds.
* **Four changes** would need at least two extra dimensions that are truly mixed, or
  links that jump over one another.

## More dimensions: order alone excludes nothing

**Claim.** Let the interior have at least three dimensions of space. Take any finite order between
events at the edge and hidden events that agrees with the edge's own order. Then some spacetime
inside has exactly this order, with no shortcuts.

*Sketch.* Give each hidden event a time after everything it must have heard from and before
everything that must hear from it. This is possible because the order adds no relation between
edge events. Make signals inside very slow, except in a thin tube for each required
relation, open only when it is used. In three dimensions the tubes can avoid one another. In two
they cannot, and that is Theorem 2.

I did not write out the smoothing near the edge. These spacetimes will usually break the
energy condition. **Which finite orders remain if that condition is required is open.**

## A round sample: no echo before half a turn

A round sample in equilibrium should have a round and steady interior. Assume the
**null energy condition**, the usual statement that light is focused and never spread by the matter
it crosses.

**Theorem 3.** Let the interior be round and steady, approach empty space at the edge, and have a regular centre or
a horizon. Every echo of a flash

1. travels at least halfway round, $\Delta\varphi\ge\pi$, and
2. arrives no sooner than $\pi$, wherever it lands.

If one echo that misses the centre lands exactly opposite, then everything outside its
deepest point is empty.

*Proof.* Write the metric as $-hG\,dt^2+dr^2/G+r^2d\Omega^2$ with $h\to1$ at the edge. Put $z=1/r^2$,
$W=hG/r^2$ and $S=W'(z)/\sqrt h$, so $W=1$ at the edge. The condition for radial light says that
$h$ never falls going outwards. For light moving sideways it says

$$\frac{d}{dr}\left(r^{d-2}S\right)\le(d-2)\,r^{d-3}\sqrt h .$$

At a regular centre $r^{d-2}S$ starts from 0, or from $\sqrt h$ if $d=2$. At a horizon $S\le0$.
Integrate and use that $h$ grows outwards. In all cases $S\le\sqrt h$.

An echo that turns back at depth $z_0$ covers the angle

$$\Delta\varphi=2\int_0^{\sqrt{z_0}}\frac{\sqrt{h}\,dy}{\sqrt{W(z_0)-W(z)}},\qquad z=y^2 .$$

Here $W(z_0)-W(z)=\int_z^{z_0}\sqrt h\,S\le\int_z^{z_0}h\le h(z)\,(z_0-z)$. So
$\Delta\varphi\ge2\int_0^{\sqrt{z_0}}dy/\sqrt{z_0-y^2}=\pi$. Equality needs $h=S=1$ all the way down to $z_0$. An echo
through the centre has $\Delta\varphi=\pi$.

For the time, the echo passes below the point opposite the flash, because it goes at least
halfway round. Straight outwards is the quickest way from any depth to the edge. So by turning
outwards there it would reach the opposite point no later than it now reaches the edge. By Gao
and Wald nothing gets there before $\pi$. $\blacksquare$

**As an order of arrivals.** Station A flashes. Station O is opposite, B is somewhere between them on a great
circle, and M is midway between B and O. O reports the flash to M when it sees it, and B reports
the echo. **M never gets B's report first.** No clock is needed.

* **The test has content.** The material's own signals allow anything after the direct signal,
  which reaches B sooner than $\pi$. An interior with negative mass gives echoes in that gap.
* **Black holes.** For $d\ge3$ an echo can come back late and far round. It can still beat the edge
  signal that goes the long way, by a known result for the simplest black hole. In a ring a
  horizon means silence: there $S\le0$, so $W\le1$ and nothing turns back. For the empty case
  this too is known.
* **Only sharp pulses count.** Sound in the material, or any slower carrier, also arrives in
  the gap, and it does so with or without an interior. The theorem is about light rays inside,
  so the pulse must be much shorter than the sample and than the thermal time.

## Uneven interiors

Theorem 3 needs roundness. For a weak lump I computed the shift of the echo to first order.
Label the rays of one flash by points of the hyperbolic space of dimension $d-1$. The delay $\delta$ solves
$(\nabla^2-(d-1))\,\delta=-\text{(energy crossed)}$, and the echo is displaced from "opposite, at
time $\pi$" by $\delta X-\nabla\delta$, where $X$ is the unit time vector belonging to the ray.

* **Ring.** The hyperbolic space is a line and always $|\nabla\delta|\le\delta$. The displacement
  is a possible signal, so the echo never beats the edge signal that goes the long
  way round. For strong round interiors the checker finds no exception. I have no proof.
* **Sphere and beyond.** Far from the lump $|\nabla\delta|$ exceeds $\delta$. If the ray passes between
  the centre and the lump, the echo can arrive before $\pi$. So an early echo from a sample that is uneven
  or not in equilibrium proves nothing.

## What strings would add

* **Dimensions.** The best-known example has five large dimensions, one of them time, and a
  five-sphere of the same radius. Up to a changing scale it is flat space of nine dimensions, with
  the three dimensions of the edge as a flat slice:
  $$\frac{-dt^2+dx^2+dz^2}{z^2}+d\Omega_5^2=\frac{-dt^2+dx^2+dy^2}{z^2},\qquad y\in\mathbb R^6,\ |y|=z.$$
  Signals do not notice scale. So parts placed *inside* would have exactly the outcomes of flat
  nine-dimensional space, where 11 writes can be seen
  [in every combination](GEOMETRY.md#one-direction-gives-exactly-d2-in-euclidean-dimension-dge2).
  The edge allows 5. Every place on the five-sphere is equally far from the edge, so parts at
  the edge do not notice it.
* **Blur.** Strings and quantum gravity turn a perfectly sharp echo into a
  [bump](https://arxiv.org/abs/2310.15236). Its width is where a string length would show. That is
  a size, so it takes a clock and not an order.

## What an experiment would look like

[Hashimoto, Takeda, Tanaka and Yonezawa](https://arxiv.org/abs/2211.13863) propose a ring of a
quantum critical material such as TlCuCl₃. At low temperature its response, turned into an image,
should be bright only opposite the source. Above the transition the dual black hole absorbs every ray.
[Hashimoto, Kinoshita and Murata](https://arxiv.org/abs/1906.09113) propose a sphere. I found no report of either
experiment being done.

Theorem 3 fits the sphere best. It says where *not* to find a sharp echo, for all round
interiors at once and with no model of the material. Theorem 2 fits the ring, but needs two hidden
flashes. In principle these are collisions of pulses sent in from the edge, which is how
[Engelhardt and Horowitz](https://arxiv.org/abs/1605.01070) find interior points. This is much
harder than an echo.

Passing either test is weak evidence. Many ordinary systems pass.

## Earlier work

| Source | What it has | Not found there |
|---|---|---|
| [Hubeny, Liu, Rangamani](https://arxiv.org/abs/hep-th/0610041) | echoes as singularities at the edge; empty space gives $(\pi,\pi)$; a star's echoes overshoot, numerically; black holes give $\Delta t<\Delta\varphi$ | $\Delta\varphi\ge\pi$ and $\Delta t\ge\pi$ from the energy condition |
| [Kinoshita, Murata, Takeda](https://arxiv.org/abs/2304.01936) | how to shoot a single ray; constant $(\Delta t,\Delta\varphi)$ as evidence for empty space, growth for a black hole | an inequality, or a condition that excludes an interior |
| [Engelhardt, Horowitz](https://arxiv.org/abs/1612.00391) | the interior, up to scale at each point, from the arrival profiles of hidden events; how two profiles can touch or cross | a bound on the number of crossings, or a test for having an interior |
| [Yoshikawa](https://arxiv.org/abs/2605.25481) | null rays in the empty interior of a ring | a bound for other interiors |

The papers of Engelhardt and Horowitz were read in full. Of the other three, and of the ring
proposal, some sections were seen only in summary, so a remark there may have been missed.
Web searches found neither Theorem 2 nor Theorem 3. That is weak evidence that they are
new, and the steps are short.

## Open

1. Which finite orders between edge events and hidden events survive the energy condition for $d\ge3$?
2. Is the ring bound "never before the long way round" true for strong and uneven interiors?
3. Is "at most two changes for every pair" also sufficient for a family of flashes to fit inside a ring?
4. Quantum effects can break the null energy condition slightly. How much does Theorem 3 give way?

## Checks

```
.venv/bin/python -B observation/physical-memory/holography_check.py    # about 20 s
```

The checker derives both energy conditions symbolically for $d=2,3,4$. It follows thousands of
echoes through random layered interiors for $d=2$ to 5, with and without a horizon, and shows the
early echo that negative mass produces. It compares the first-order formula with exact
rays. It counts lead changes on random planar networks whose delays vary with time, and finds four
or more once links may cross. It answers reads of cells inside from logs kept at the edge.
The proofs are research drafts and have not been refereed.

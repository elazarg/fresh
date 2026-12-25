# What observing the landing orders saves

A program shows the values its reads return. Suppose we also see in which order the writes
landed at each register. **Many tests get shorter, by up to a quarter in the cases below, and
never by more than half.** The saving comes from reads that exist only to reveal an order. Tests
that never compare two landings gain nothing.

**The middle landing can matter.** The two examples have different placement rules.

| Question | Reads | Last values too | Complete orders too |
|---|---:|---:|---:|
| [Is any loop faster in one direction?](LOOP.md) All parts free | 9 | 9 | 8 |
| [Can B and C both reach some point faster than via A?](MIDDLE.md) Three given positions | 8 | 7 | 6 |

All six numbers are exact. In the first row the same gap separates the directed unit triangle
from the ordinary line. In the second row two comparisons share a write that has to land first.
Six is the first possible saving over last values at rest.

For the questions in the following table, [last values suffice](#the-last-values-are-enough)
to match the sizes with complete orders. So the second column holds for both kinds of observation.
[TABLE](TABLE.md) collects these sizes with all others.

Everything is at rest unless stated otherwise. The rules are those of [the ladder](LADDER.md).

| What the program shows | Values only | With last values or landing orders | Status |
|---|---:|---:|---|
| Not an interval (geodesic spaces) | 11 | 9 | [both minimal at rest](SPACES.md#nine-operations-for-a-triangle) |
| Cannot embed in a line (arbitrary metrics) | 11 | 10 | [both minimal](SPACES.md#ten-operations-for-leaving-the-line-even-with-isolated-sites) |
| Not a tree | 12 | 9 | [both minimal](SPACES.md#twelve-operations-for-the-four-point-condition) |
| Not a circle | 12 | 11 | [both minimal](RING.md#why-eleven-is-minimal) |
| Neither a tree nor a circle | 12 | 12 | [both minimal](RING.md#twelve-operations-with-reads-alone) |
| Third body no faster, after two passes | 11 | 9 | [both minimal](SHORT.md#eleven-operations-at-any-two-speeds) |
| The round sphere, not the plane | 17 | 16 | [upper bounds](MINIMAL.md), at least 14 |
| A closed loop | 19 | 16 | [upper bounds](MINIMAL.md), at least 14 |
| The hyperbolic plane, not Euclidean space | **29**, was 40 | **23** | new, at least 14 |
| Some negative curvature | 55 | **45** | [least for the method of BEND](#negative-curvature-with-45-operations) |
| Speed above one third of the signal speed | 14 | **12** | upper bounds |
| One sense of a given triangle faster than the other | 12–15 | **12** | [12 minimal with last values](COMPLETE.md#the-price-of-a-comparison) |
| Three points, none between the others | 11, was 24 | 9 | [both minimal](SPACES.md#nine-operations-for-a-triangle) |

In the circle row the 11 and the [12 with one writer](RING.md#twelve-operations-with-one-writer)
ask the same question. Both succeed on every branching tree.

**No saving is known** in these cases.

* *Positive curvature in a small patch*: 17 either way. The 16 for the sphere uses a great circle.
  No operation of the 17 [can be removed](MINIMAL.md#seventeen-operations-for-positive-curvature)
  even if the orders are seen.
* *Third body faster, after two passes*: 8 either way, and 8 is minimal.
* *Three or four different places*: [7 and 10](PLACES.md) either way, and both are minimal. For more places the saving
  is at most two.
* *A third or fourth dimension*: the programs with [35 and 90 operations](COMPACT.md#dimension-with-35-operations)
  write every register once, so there is no order to see. Their lower bounds hold for that method
  only. A different program might gain.

## Why, and how much

Every test here adds up steps around a closed walk through the threads
([COMPLETE](COMPLETE.md#the-construction)). There are two kinds of steps.

| Step from $a$ to $b$ | Values only | With landing orders |
|---|---|---|
| **message**, $b$ is late enough to see $a$ | write, read: 2 | write, read: 2 |
| **link**, $a$ is too early to see $b$ | write, write, read: 3 | write, write: 2 |

The third operation of a link reads the second write, and so shows that it landed after the first.
If the order is given, this read is idle. A walk with $M$ messages and $L$ links costs $2M+3L$ with
values and $2M+2L$ with orders. This gives the 12 for a loop: three messages and three
links. The program is that of COMPLETE without its final reads. Overlapping walks can do much better than
this count. For three points it gives 24 and 18, and [SPACES](SPACES.md#nine-operations-for-a-triangle)
needs 11 and 9.

**The most one can save.** Let an execution with $N$ operations be specified with its landing
orders, and let $W$ of them write to registers that are written at least twice. Then there are
$N+W\le2N$ operations whose values alone are possible in exactly the same spaces.

*Proof.* Give the writes different values. For each such register add one thread that
reads its writes in the given order. A thread that never writes sees landings in their order, so
these reads force it. Conversely put the new thread at its register and let it read after each
landing. $\square$

**Speed.** The [family in SHORT](SHORT.md#one-program-for-a-route-comparison) costs $3m+8$. Its
last two reads show that U's last 0 lands before V's last 2, and that V's 0 on $y$ lands before U's 1.
With the orders given it costs $3m+6$, and the proof does not change.

## The last values are enough

Give each link a register of its own, at the same place. Then the last value there says which of
its two writes landed first. This costs nothing as long as no write belongs to two links. It settles the
given triangle test with 12 operations and the 45 for negative curvature. For a comparison as in
[COMPLETE](COMPLETE.md#statements) the cost falls from $4p+6q$ to $4p+4q$.
The [matching lower bound](COMPLETE.md#the-price-of-a-comparison) for two round trips
sharing a thread allows any additional threads, registers and values.

The shorter programs share their operations, so they need a look one by one.

| Program | Last values | Why the order is known |
|---|---|---|
| [16 for the sphere or a closed loop](MINIMAL.md#nineteen-operations-for-a-closed-loop) | $x=5$, $y=3$, $z=4$ | Every link ends at the last write, except from 1 to 2 on $x$ and on $z$. There C and A read the 2 after writing the 1 |
| [23 for the hyperbolic plane](#hyperbolic-space-with-29-or-23-operations) | below | Two registers are doubled |
| [9 after two passes](SHORT.md#eleven-operations-at-any-two-speeds) and the speed tests with $3m+6$ | $x=2$, $y=1$ | U reads a 2 before each of its $m$ zeros, and a 2 is last. So V's $m+1$ twos and the zeros alternate |

For the 23 let $p$ stand where $o$ does and $w$ where $x$ does. Keep the old numbers.

```
A  Ro2 Wo3 Ro4 Wp6 Wx1 Wz2 Ww3 Wo8
B  Wo2 Wo4 Wx2 Wy1 Rp6 Wo7 Ro8 Wo9
C  Wy2 Wo1 Ro2 Ww4 Wp5 Wo10 Wz1

Final o = 10, p = 6, w = 4, x = y = z = 2
```

The [checker](orders_check.py) goes through every landing order that agrees with the returned and
last values. All comparisons in the proofs hold in each of them. So the
[six spaces](SPACES.md#six-spaces-with-three-yes-or-no-questions) can be told apart with 51 operations
and last values.

In the [six-write test](MIDDLE.md#why-a-last-value-loses-one-operation) the first write
belongs to two links. Giving each link its own register would require another write.
The proof rules out every six-operation substitute using last values. With free placement the
[directed triangle](LOOP.md) gives another example. A separation between two symmetric
spaces remains open.

## Hyperbolic space with 29 or 23 operations

Three threads $A,B,C$ and four registers. Leave out the reads in brackets if the landing orders are
observed. The values number the landings on each register.

```
A  Ro2 Wo3 Ro4 Wo6 Wx1 [Rx2] Wz2 Wx3 Wo8 [Rx4]
B  Wo2 Wo4 Wx2 Wy1 Ro6 Wo7 Ro8 Wo9 [Ry2] [Ro10]
C  Wy2 Wo1 Ro2 Wx4 Wo5 [Ro6] Wo10 Wz1 [Rz2]
```

**Theorem.** The 29 values are impossible in Euclidean space of every dimension, and in
every complete manifold of nonnegative sectional curvature. They are possible in the hyperbolic
plane, and in every network with a point where three directions meet, if parts may sit
along the edges. The same holds for the 23 operations with their landing orders.

*What is forced.* Let $a,b,c$ be the distances of $A,B,C$ from $o$. Three loops give

| Loop, in the numbering of all 29 | It requires |
|---|---|
| `A2 B2 A3 A5 B3 B4 C1 C2 B1 A1` | $AB+BC>3a+c$ |
| `C2 B1 C3 C5 A4 A5 B3 B4 C1` | $AB+BC>3c-a$ |
| `B6 A9 B7 B8 C7 C8 A7 A8 C4 C5 A4 B5` | $CA>2b$ |

wherever $x,y,z$ are, by the triangle inequality.

*Euclidean space fails.* Now let $a,b,c$ be the position vectors with $o$ at the origin. Then

$$
120|a|^2+80|c|^2=45|a-b|^2+30|b-c|^2+5|3a+3b+2c|^2+30\,(|a-c|^2-4|b|^2).
$$

The third inequality makes the last term nonnegative. Also $45X^2+30Y^2\ge18(X+Y)^2$, since the
difference is $3(3X-2Y)^2$. So

$$
9\,(AB+BC)^2\le60|a|^2+40|c|^2 .
$$

But the first two inequalities say more. Writing $a,c$ for lengths again,

$$
9(3a+c)^2-60a^2-40c^2=(2a-c)(8a+31c)+5a^2,
$$
$$
9(3c-a)^2-60a^2-40c^2=(c-2a)(28a+41c)+5a^2 .
$$

One of them is nonnegative: the first if $c\le2a$, the second if $c\ge2a$. In that case the
corresponding inequality contradicts the bound. $\square$

*Nonnegative curvature fails.* Choose shortest geodesics from $o$ to the threads and take their
initial vectors. By Toponogov's hinge comparison the three distances between threads are at most
those between the tips of these vectors. All three inequalities bound such distances from below, so
they would hold in the tangent space.

*A branch works.* Put $o$ at the branch point and $A,B,C$ on three branches at distances 3, 4, 6,
with $x$ at $A$, $y$ at $B$ and $z$ at $C$. Then $AB+BC=17>15$ twice and $CA=9>8$. The checker finds
the schedule. In a small network scale the figure down.

*The hyperbolic plane works.* Put $o$ at a point and $A,B,C$ in three directions $120°$ apart at
distances 12, 16, 24. The distances between them are less than $\frac12$ short of 28, 40, 36, and the
checker has a schedule for all such distances. $\square$

**This does not replace the 55.** The two sides of the proof differ by a fixed proportion, so the
outcome is impossible in a small enough patch of any smooth space. [The 55](BEND.md) show negative
curvature in an arbitrarily small region.

**How it was found.** We listed systems of three inequalities whose walks have at most 14 steps in
total. We kept those that a tree can satisfy and for which a certificate rules out Euclidean space.
For these a solver looked for the schedule in which the loops share the most operations.
In the [earlier 40](COMPACT.md#the-hyperbolic-plane-with-40-operations) the three loops shared
very little.

## Negative curvature with 45 operations

Take the [55 operations of BEND](BEND.md) and drop the ten reads of the six side bits.

```
A  WBA1 WO0 WCA1 WAC0 RO1 WO0 RO1 WO0 RO1 WAB0 WCA1 WAC0
B  WCB1 WO0 WAB1 WBA0 RO1 WO0 WCB1 WBC0 RO1 WO0 RO1 WBC0
C  WAC1 WO0 WBC1 WCB0 RO1 WO0 WAC1 WCA0 RO1 WO0 RO1 WCA0 WBC1 WCB0
H  WO1 WO1 WO1 WO1 WO1 WO1 WO1

Landing order on each side bit: 0 1 or 0 1 0 1
```

A thread's writes to one bit land in program order, so the alternation tells which 1 follows which
0. That is all the dropped reads were for. Hence the same three comparisons are forced, and BEND's
theorem holds. In a connected complete manifold the outcome is possible exactly when some
sectional curvature is negative.

**45 is the least for this method.** In BEND three comparisons with ratios $p_i/q_i$ cost
$\sum(2p_i+6q_i)$ and the replies. Now they cost $\sum(2p_i+4q_i)$ and the replies. The
condition $\sum q_i^2/p_i^2=1$ and the need for seven replies do not involve the side bits. Within the budget of
45 only the ratios $3,\frac32,\frac32$ remain, and they need $18+20+7$ operations.
Without the helper thread 47 are needed and enough.

## Checks

    .venv/bin/python -B observation/physical-memory/orders_check.py

It takes about a second. The arithmetic is exact, except for the lengths of the hyperbolic
example. It derives the three loops from the values for the 29 and from the orders for the 23, and
multiplies out the identities. It replays both programs on the branch and for the hyperbolic
distances. It replays the 45, the 12 for a loop and the speed family with their landing orders, and
lists the ratios for the lower bound. It also adds the reader threads to the 23 and to the 16 of
MINIMAL and compares what is forced. For the last values it lists every landing order that agrees with
them. No person has read the proofs.

## Not settled

* **Shorter tests for hyperbolic space.** The lower bound is 14 in both columns. Short numerical
  searches that change and delete operations found nothing with 22 when the orders are seen. With
  values alone they found one with 28 that no Euclidean placement seems to run. We have no proof
  for it.
* **Positive curvature in a small patch** with 16 operations and landing orders.
* **Other programs for a third dimension.** We have not searched for programs that write a register
  more than once.

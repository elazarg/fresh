# What is settled, and what is open

Every known size of a test in one place, with the proved lower bounds, what the computer searches
covered, and the open ranges.

**How to read the numbers.** The size of a test is its number of reads and writes. A test separates X from Y if its
outcome is possible on X, for some placement and timing, and impossible on Y for all of them.

* `12 / 9` means twelve operations if one sees the values that reads return, and nine if one also sees the last
  value on each register. A single number holds for both.
* A single size such as 12 is **exact**: nothing shorter works. A range `14–17` means that 17 are enough and 13 are not.
* A third number gives the size with complete landing orders when that differs.
  [Unequal loops](LOOP.md) take **9 / 9 / 8** with free placement.
  [Two comparisons sharing a write](MIDDLE.md) take **8 / 7 / 6** at three given thread positions.
* Programs may have any number of threads, registers and values.

## Two spaces, with everything at rest

Rows say where the outcome is possible and columns where it is impossible. A dash means that there is no such
test of any size.

| Possible on ↓, impossible on → | Point | Line | Tree | Circle | Plane | 3-space | Sphere | Hyperbolic plane |
|---|---|---|---|---|---|---|---|---|
| **Point** | — | — | — | — | — | — | — | — |
| **Line** | 4 | — | — | — | — | — | — | — |
| **Tree** | 4 | 11 / 9 | — | 12 / 11 | 14–29 / 14–23 | 14–29 / 14–23 | 14–29 / 14–23 | — |
| **Circle** | 4 | 11 / 9 | 12 / 9 | — | 14–19 / 14–16 | 14–19 / 14–16 | — | 14–19 / 14–16 |
| **Plane** | 4 | 11 / 9 | 12 / 9 | 12 / 11 | — | — | — | — |
| **3-space** | 4 | 11 / 9 | 12 / 9 | 12 / 11 | 14–35 | — | 14–40 | 14–35 |
| **Sphere** | 4 | 11 / 9 | 12 / 9 | 12 / 11 | 14–17 / 14–16 | 14–17 / 14–16 | — | 14–17 / 14–16 |
| **Hyperbolic plane** | 4 | 11 / 9 | 12 / 9 | 12 / 11 | 14–29 / 14–23 | 14–29 / 14–23 | 14–29 / 14–23 | — |
| *Anywhere* | 4 | 11 / 9 | 12 / 9 | 12 / 11 | 14–17 / 14–16 | 14–17 / 14–16 | 14–29 / 14–23 | 14–17 / 14–16 |

Of the 56 ordered pairs, 18 are inclusions, 23 are settled and 15 are ranges. The last row gives the least size of
**any** outcome that some metric space allows and this one does not.

A tree is any tree with a branch, and a line may also be a segment. Plane and 3-space are Euclidean, and the sphere is round and two-dimensional.
The size of a sphere or circle does not matter, since programs have no unit of length.

**Every dash is an inclusion.** A small piece of a curved surface is nearly flat. A great circle is a circle.
Seen from far away the hyperbolic plane contains trees.

**All 15 ranges share one lower bound and five programs.** Everything possible with 13 operations is
[possible in the plane](MINIMAL.md#the-lower-bound).

| Program | Possible on | Impossible on | Reads / last values |
|---|---|---|---|
| [Positive curvature](MINIMAL.md#seventeen-operations-for-positive-curvature) | sphere | all other columns | 17 / 16 |
| [Closed loop](MINIMAL.md#nineteen-operations-for-a-closed-loop) | circle, sphere | all other columns | 19 / 16 |
| [Branch or negative curvature](ORDERS.md#hyperbolic-space-with-29-or-23-operations) | tree, hyperbolic plane | all other columns | 29 / 23 |
| [Third dimension](COMPACT.md#dimension-with-35-operations) | 3-space, sphere | all other columns | 35 |
| [Third dimension, not a sphere](COMPACT.md#three-dimensions-and-not-a-sphere) | 3-space | all other columns | 40 |

**More dimensions.** Flat and hyperbolic 4-space are separated from 3-space of either kind by [90 operations](COMPACT.md#dimension-with-35-operations), and from the round
3-sphere by 96. In every dimension a test exists, because $d$-dimensional flat space
shows [all views of $d+2$ writes](GEOMETRY.md#one-direction-gives-exactly-d2-in-euclidean-dimension-dge2) and no more. No sizes have been
worked out from five dimensions on. The lower bound is 14 throughout.

**Counting chains instead of operations.** Among worlds with constant finite delays,
[Halve and agreement on $d+2$ chains](FLAT.md#a-positive-characterization-at-rest)
characterize stationary flat $d$-space. The count is sharp and histories may be
arbitrarily long. This leaves all the operation ranges above unchanged.

## One question about a space

These tests have a clear meaning on a whole class of spaces. All parts are at rest.

| The outcome is possible exactly if | Among | Reads / last values / orders if different | Status |
|---|---|---:|---|
| there are two different places | metric spaces | [4](SPACES.md) | exact |
| there are three different places | metric spaces | [7](PLACES.md) | exact, also with landing orders |
| there are four different places | metric spaces | [10](PLACES.md) | exact, also with landing orders |
| there are $n\ge5$ different places | metric spaces | [$n(n+1)/2-2$ to $n(n+1)/2$](PLACES.md) | the same bounds with landing orders |
| C is farther from A than B is | metric spaces, given A, B, C | [10 / 8](PLACES.md#is-c-farther-from-a-than-b-is) | exact |
| B and C can both reach some point faster than via A | metric spaces, given A, B, C | [8 / 7 / 6](MIDDLE.md) | exact, including complete orders |
| some three points have none between the others | metric spaces | [11 / 9](SPACES.md#nine-operations-for-a-triangle) | exact |
| the space does not embed in a line | metric spaces | [11 / 10](SPACES.md#ten-operations-for-leaving-the-line-even-with-isolated-sites) | exact |
| some four points fit no tree | metric spaces | [12 / 9](SPACES.md#twelve-operations-for-the-four-point-condition) | exact |
| it is no interval and no circle | geodesic spaces | [12](RING.md#twelve-operations-with-one-writer) [/ 11](RING.md#eleven-operations) | exact |
| it is no tree and no circle | geodesic spaces | [12](RING.md#twelve-operations-with-reads-alone) | exact |
| some sectional curvature is positive, or some loop cannot be shrunk | complete manifolds of dimension two or more | [14–17](SPACES.md#every-complete-space) | the 17 cannot lose an operation |
| some sectional curvature is negative | complete manifolds | [14–55](BEND.md) [/ 14–45](ORDERS.md#negative-curvature-with-45-operations) | least for a method with three comparisons |
| one round trip exceeds $p/q$ times another with the same start, at given places | all delays, coprime $p,q>0$ | [$4(p+q)$–$4p+6q$](COMPLETE.md#the-price-of-a-comparison) / [$4(p+q)$](ORDERS.md#the-last-values-are-enough) | exact with last values |

Through 11 operations read values show [only three classes](SPACES.md#why-eleven-operations-cannot-separate-a-circle-from-all-trees)
of geodesic spaces: a point, an interval, and everything else. For whole lists of questions
[SPACES](SPACES.md#four-questions-about-geodesic-spaces) has the least totals.

## Motion and directed delays

| What the test shows | Reads / last values / orders if different | Status |
|---|---:|---|
| No fixed table of delays works, so something moves | [8](FORWARD.md#eight-operations-with-two-fixed-locations) | exact |
| A space with opposite route preferences against the line | [8](MOTION.md#the-loop-test) | exact |
| A space with unequal loops but no opposite preferences against the line | [9 / 9 / 8](LOOP.md#which-spaces-need-the-ninth-operation) | exact |
| Direction-dependent delays, with each register at its only writer | [9](FORWARD.md#nine-and-twelve-are-minimal) | exact |
| Something moves, with each register at its only writer | [12](FORWARD.md#nine-and-twelve-are-minimal) | exact |
| A specified triangle is faster in the given direction than in reverse | [12–15 / 12](COMPLETE.md#the-price-of-a-comparison) | exact with last values |
| Some loop is faster one way round (all parts free, one test for every space) | [9 / 9 / 8](LOOP.md) | exact, also for the directed triangle against the line |
| After two passes: the later passer is faster | [8](SHORT.md#when-the-later-passer-is-faster) | exact |
| After two passes: the later passer is equally fast or slower | [11](SHORT.md#eleven-operations-at-any-two-speeds) / 9 | exact |
| Three, or four, messages back and forth are possible before a horizon | [7](SHORT.md#seven-operations-for-the-horizon-comparison) | exact for read values |
| A body recedes faster than 1/3 of signal speed | [14](SHORT.md#fourteen-operations-for-the-speed-threshold) / 12 | no lower bound |
| The same for $(m-1)/(m+1)$ | $3m+8$ / $3m+6$ | no lower bound |
| The same for 1/3, watched for all time | [58](PASSES.md#examples) / 46 | no lower bound |
| One body is between two others | [16](PASSES.md#examples) / 12 | no lower bound |
| Three fragments at a right angle, faster than 0.725 | [24](FRAGMENTS.md) / 20 | no lower bound |

**Why finding a triangle can cost less than measuring one.** With free placement, a
thread and two registers can be the [three vertices](LOOP.md#the-two-programs). With
three given threads, the measurement must remain valid wherever the registers sit.
[Moving the registers to nearby copies](COMPLETE.md#the-price-of-a-comparison) gives
the matching lower bound of twelve with last values.

The curvature tests need parts at rest. If threads and registers may move, these remain.

| Possible in, with motion | Impossible in, even with motion | Reads / last values |
|---|---|---:|
| the plane | a line | [11 / 9](GEOMETRY.md#eleven-operations-with-read-values-alone), exact |
| 3-space, the round sphere | the plane | 11–34 / 9–34 |
| 3-space | the round sphere | 11–39 / 9–39 |
| 4-space | 3-space | 11–85 / 9–85 |
| some network | Euclidean space of any dimension | 11–206 / 9–206 |

## How far the searches go

Each search lists all smallest counterexamples up to renaming. "Orders" means that even the complete landing orders are
reproduced, so the result also holds for last values.

| Question | Seen | Complete through | Outcome |
|---|---|---:|---|
| [Does it fit the plane at rest?](MINIMAL.md#the-lower-bound) | orders | **13** | all do |
| [Does it fit a circle at rest?](RING.md#why-eleven-is-minimal) | orders | 11 | first 8 exceptions at 11 |
| [Does it fit a line at rest?](MINIMAL.md#the-search) | orders | 9 | first 17 exceptions at 9 |
| [Does it fit a line at rest?](SPACES.md#why-eleven-operations-cannot-separate-a-circle-from-all-trees) | reads | 11 | first 16 exceptions at 11 |
| [Does it fit a line with motion?](GEOMETRY.md#why-the-line-first-fails-at-nine-operations) | orders | 9 | first 32 exceptions at 9 |
| [Does it fit a line with motion?](GEOMETRY.md#eleven-operations-with-read-values-alone) | reads | 10 | all do |
| [Does a moving world fit a fixed symmetric table?](FORWARD.md#why-seven-is-the-last-size-with-no-advantage-from-motion) | orders | 7 | all do, not at 8 |
| [The same with registers at their writers](FORWARD.md#nine-and-twelve-are-minimal) | orders | 9 | first 2 exceptions at 9 |
| [The same with directed delays](FORWARD.md#nine-and-twelve-are-minimal) | orders | 11 | all do, not at 12 |
| [Does an outcome after two passes fit a fixed table?](SHORT.md#why-ten-cannot-work-when-the-later-passer-is-no-faster) | reads | 10 | all do, if the later passer is no faster |
| [Does it fit before a horizon?](SHORT.md#seven-operations-for-the-horizon-comparison) | reads | 6 | all do |
| [Does A differ from both B and C on a four-vertex square?](MIDDLE.md#why-seven-reads-and-writes-cannot-suffice-with-reads-alone) | reads | 7 | eight needed to test this |
| [Do three equidistant points fit in two?](PLACES.md#nothing-shorter-can-work-in-every-space) | orders | 6 | first 28 exceptions at 7 |
| [Do four equidistant points fit in three?](PLACES.md#nothing-shorter-can-work-in-every-space) | orders | 9 | first 107 exceptions at 10 |
| [Is C farther from A than B is?](PLACES.md#is-c-farther-from-a-than-b-is) | reads | 9 | ten needed to test this |
| [Does the directed unit triangle fit the line?](LOOP.md#why-the-sizes-are-minimal) | orders, last values | 8 | first failure at eight with orders, none yet with last values |

Two lower bounds hold for a method and not for all programs. The 35, 90 and 217 are least for
[ordering subsets with one write per register](COMPACT.md#how-many-operations-does-the-subset-argument-need),
and so are 34, 85 and 206 with motion. The 55 and 45 are least for
[three comparisons of ratios](BEND.md#lower-bound-for-three-comparisons).

## What is open

1. **Fourteen operations at rest.** One search decides whether all 15 ranges start at 15.
   It would take about 270 hours of processor time.
2. **Fifteen operations with last values.** There is a [candidate](MINIMAL.md#fifteen-operations-with-landing-orders) that runs on
   a circle. If the plane cannot run it, the 16s become 15 for the plane and 3-space. This is a question about three inequalities.
3. **A third dimension, 14–35.** We have not looked for programs that write a register
   more than once. For curvature such programs were much shorter.
4. **The hyperbolic plane, 14–29.** There is an unproved candidate with 28.
5. **Speed and given positions.** The speed thresholds have no lower bound. With reads
   alone the [round-trip comparison](COMPLETE.md#the-price-of-a-comparison) has a gap of
   $2q$, closed only [for $p=q=1$](PLACES.md#is-c-farther-from-a-than-b-is), and the comparison of the two directions on a specified triangle has a gap of three.
6. **Last values against complete orders for symmetric spaces.** The [directed triangle
   against the line](LOOP.md) settles the general question. Can orders also save more
   between two symmetric spaces with free placement? They save nothing for counting up to
   [four places](PLACES.md), and at most two operations for any number.

**Not examined.** Two spaces of the same kind: a tree with three branches against one with four, two different networks, a flat torus against
a sphere, two tori. A sphere against 3-space if the parts may move. Flat spaces with other
norms, apart from what [DIMENSION](DIMENSION.md) says. Any size from five dimensions on.

## Check

    .venv/bin/python -B observation/physical-memory/table_check.py

The first table is computed from the inclusions, the searches and the programs with the spaces on which each is
possible. It fails if a pair of spaces is not covered, if two facts contradict each other, or if the text
differs. The sizes are counted from the programs in the other checkers. The proofs are in the notes linked above, and no person
has checked them.

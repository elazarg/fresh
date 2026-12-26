# What does weak memory measure?

Two observers each write a bit and then read the other's bit. Both
read zero. A single sequential register history cannot explain that
outcome. An ordinary spacetime history can, since each write may still
be in flight. Now turn the question around. **Given all the outcomes
that could occur, what can one reconstruct about the world?**

The basic observation is a comparison between **an arrival and an
event**. With enough fresh bits every strict finite pattern of those
comparisons can be tested, even if the experimenter cannot prescribe
where the bits are stored. This gives the same language to the forward
question about allowed executions and the inverse question about
reconstructing physics.

**[The theory in one place](THEORY.md)** states the main results on one page, with what is known,
what is new and what is left.

Start with the [illustrated introduction](explainer/index.html) or the
[summary for physicists](FOR-PHYSICISTS.md). For the main mathematical
argument read [patterns](PATTERNS.md#statements), the
[helper for a missing signal](HORIZONS.md#statements), then
[what changes of clocks and limits preserve](CLOSURE.md).

## The experiment

| Specified | Chosen to realize the outcome | Observed |
|---|---|---|
| A finite sequence of operations per thread, with no cross-thread timing | A permitted trajectory for each thread and register, and strictly ordered issue times on each thread | Usually just the returned values |

A write lands at the first event it can reach on the register.
A read takes the last landing that can reach it, with one extra rule.
If the thread's latest earlier write to that register is ahead of the
read's view, the thread reads its own write. A horizon can leave a write
permanently in flight. The [original force experiment](NOTES.md) instead
gives each detector its own threshold and each switch a single writer.

Three changes of question matter throughout the notes.

* **Outcome or execution.** A full execution records which write each
  read got and the landing order. The nine-write obstruction uses final
  values. With read values alone a write-only program reports nothing.
* **Fixed apparatus or free placement.** Reusing the same named
  thread-to-register table across tests can recover ratios. If the
  parts can be placed anew, the observable is a collection of finite
  configurations. Sharing a line is allowed unless stated otherwise.
* **Stationary, moving, or watched for a while.** A stationary table
  uses translations of time. A moving observer uses increasing arrival
  functions. A finite interval can cut off a signal. Curvature tests
  fix the observers relative to one another, while several dimension
  obstructions allow the observers and storage to move independently.

## One comparison, in three forms

Write $X\preceq Y$ if every finite read outcome possible in $X$
is possible in $Y$. Equality means both directions. This is about
possibility, so counts of occurrences on hardware answer another question.

| Description of a world | Exact test for $X\preceq Y$ |
|---|---|
| Stationary, any directed delays satisfying the triangle inequality | Every finite delay table of $X$ can be approximated in $Y$ up to scale and clock offsets. [COMPLETE](COMPLETE.md#statements) |
| Moving, including horizons | Every finite strict pattern on lines of $X$ occurs on lines of $Y$. [PATTERNS](PATTERNS.md#statements) and [HORIZONS](HORIZONS.md#statements) |
| Same moving worlds, in coordinates | Every finite array of arrival maps of $X$ is a limit of arrays from $Y$ after changing the clocks. [CLOSURE](CLOSURE.md#comparing-worlds) |

Two operations can require a signal to arrive before an event. Three
can require that it has yet to arrive. **Bits written once and read
at most twice suffice to distinguish any two worlds that finite
register programs distinguish.** This does not bound the number of
bits needed, or the cost of deciding a particular program.

Why does approximation enter? A successful finite test has a schedule
with strictly positive gaps in all its comparisons. A small change
in the arrivals preserves those gaps. Conversely, a test can bracket
the arrivals on a finite mesh as closely as desired. The mesh can
change from test to test. That is why matching every outcome can
fall short of recovering the actual maps by any one change of clocks.

When all arrivals are bijective, synchronize the other clocks using
flashes from one observer. The remaining measurements are orders of
echoes on that observer's clock. Four consequences are worth keeping
separate.

1. [How many flashes show motion?](CLOSURE.md#how-many-flashes-show-motion)
   For finitely many observers, if any finite outcome rules out constant
   directed delays, one or two flashes suffice. One suffices precisely
   when swapping two echoes changes the return time. Otherwise two
   routes must reverse order between launches. Each launch uses
   finitely many routes. [Try both cases](explainer/index.html#echoes).
2. [Telling two motions apart](ECHOES.md#two-flashes-see-more-than-one)
   can require more information. In each of two triples, one flash
   proves motion. Every single-flash order agrees between the triples.
   A 76-operation program compares two launches to distinguish them.
3. [One table for all sizes](CLOSURE.md#one-moving-line-that-needs-an-infinitesimal)
   requires one more condition. An oscillating observer can behave like
   a stationary one farther away by a positive amount smaller than every
   tested fraction of a reference distance. Each finite test budget
   has an exact stationary explanation. No stationary space of any
   size gives the same answers at all program sizes.
4. [How many delay scales?](CLOSURE.md#how-many-delay-scales)
   One table works if delays can have successive coordinates that
   break ties. The minimum number is the number of Archimedean classes
   of the echo group. This can be arbitrarily large even for motion
   on a spatial line, where two null coordinates describe all causality.

## Guide to the results

**[TABLE](TABLE.md) lists every known size**, which of them are minimal, what the exhaustive searches
covered, and what is still open.

| Question | Read | Main restriction or evidence |
|---|---|---|
| Could an instantaneous force look delayed? | [NOTES](NOTES.md) | Specific detector laws. One threshold loses a scale, another can distinguish the models |
| Which assumptions give SC, TSO or release-acquire? | [LADDER](LADDER.md) then [FORWARD](FORWARD.md) | Read/write fragment. The equivalences with TSO and single-writer RA allow motion |
| What do all worlds have in common? | [LAWS](LAWS.md) | Six laws characterize the finite histories of a world. The two clauses of In between are independent. The laws admit time reversal even when a particular world has a detectable direction |
| What singles out flat space? | [FLAT](FLAT.md) | No finite list of forbidden histories in any positive finite dimension. At rest with finite delays, the midpoint law and agreement on $d+2$ chains suffice, sharply. With motion, even all ordinary causal orders and Zoom leave a choice |
| Can flat space be described without mentioning it? | [SHARE](SHARE.md) | With constant finite delays, Share, Halve and two tests of nearly equidistant sites recognize flat $d$-space. In three dimensions take a factor of $5/4$ |
| Can the laws themselves capture rest? | [ANYTIME](ANYTIME.md), [SPREAD](SPREAD.md) | Any time can hide a difference between the two orders of two round trips. Adding Spread lets the recognition theorem work without assuming rest |
| What singles out free motion on a line? | [LINE](LINE.md) | The six laws, Share events, Regroup and three tests. Listeners can hear the pairs of a path, while a triangle and a three-way branch are impossible |
| Can we recognize free motion without naming anyone as still? | [COUNT](COUNT.md) | In every dimension, count events in larger finite orders. One earlier chain checks the geometry. Repeated subdivision makes room for every flat experiment |
| What may a law say? | [AXIOMS](AXIOMS.md) | One sentence about "before" fixes the experiments of flat space, if it may speak about all events at once. With unlimited counting or new words almost every world has a law, so these need a meaning of their own. Whether finitely many short rules suffice is open |
| What changes when we name the still observers? | [STILL](STILL.md) | People who fly apart, or accelerate, find hyperbolic space in flat spacetime. No program with free motion separates the two |
| Which observers can find flat space? | [DENSE](DENSE.md), [FLOW](FLOW.md) | Continuous paths dense in an open region suffice. With unlimited clock time and constant symmetric delays, the distances are Euclidean or hyperbolic. Euclidean delays force parallel straight motion |
| And if loops may be faster one way? | [WIND](WIND.md) | Four kinds of still people: flat space that turns, hyperbolic space with a wind, and two special motions |
| What do local experiments see? | [TIDES](TIDES.md), [CYLINDER](CYLINDER.md) | Failure of local conformal flatness admits a 43-event order in three spatial dimensions, or a 54-event order in two. A flat cylinder admits the 43 globally |
| Do all global outcomes determine local geometry? | [UNIVERSAL](UNIVERSAL.md) | No. Locally isometric spacetimes can have the least and greatest sets of orders. Conversely the greatest set occurs with and without local conformal curvature |
| And if space is closed? | [CLOSED](CLOSED.md) | Then global outcomes do determine which orders fit in arbitrarily small regions, and so whether light cones are bent. No closed space allows every order |
| Do finite outcomes determine a closed space? | [RECONSTRUCTION](RECONSTRUCTION.md), [COLLAPSE](COLLAPSE.md) | With ordinary time and free motion, yes, up to scale. One countable dense experiment would suffice, and its finite parts determine it since no region of variable curvature can be shrunk to a point or a light ray |
| Does free motion recover closed spaces of constant curvature? | [WINDINGS](WINDINGS.md), [SPACEFORMS](SPACEFORMS.md) | Yes, up to scale. For flat and hyperbolic spaces the finite outcomes identify loops and their lengths together. On spherical quotients they recover the rotation angles with multiplicity |
| Can a closed space admit strictly more outcomes than another of the same dimension? | [EQUATOR](EQUATOR.md) | Every finite experiment on the round sphere fits around a single great circle. In every dimension at least two, every closed connected smooth manifold admits a metric with strictly more outcomes |
| Which complete spaces give the Minkowski outcomes with free motion? | [STATIC](STATIC.md) | For ordinary time over a connected complete Riemannian manifold in two or more spatial dimensions, exactly Euclidean space and simply connected hyperbolic space |
| How hard is it to decide what is possible? | [HARDNESS](HARDNESS.md) | Program outcomes are NP-complete on a line and complete for the existential theory of the reals in the plane and beyond, both at rest and with free motion |
| What does a fixed table reveal? | [INVERSE](INVERSE.md) | Positive round trips and at least $2\times3$ or $3\times2$. Read tags alone suffice with three threads |
| How many operations count places? | [PLACES](PLACES.md) | Three different places take 7 operations and four take 10. One test for $n$ places in every space takes between $n(n+1)/2-2$ and $n(n+1)/2$, since each pair of equidistant places needs an operation of its own. For $n$ points in a row $3n-2$ are enough |
| How many operations compare two distances? | [COMPLETE](COMPLETE.md#the-price-of-a-comparison) | With three given positions and freely placed registers, testing $q AC>p AB$ for coprime positive $p,q$ takes exactly $4(p+q)$ operations with last values. For $p=q=1$ it takes exactly [ten with reads alone](PLACES.md#is-c-farther-from-a-than-b-is) |
| How much timing slack is there? | [NETWORKS](NETWORKS.md) | Cycle ratios for a specified execution. Ambiguous sources can give mean-payoff games. With free placement the [cutoff for a single wait](SPACES.md#one-local-wait-measures-four-point-hyperbolicity) measures twice the four-point hyperbolicity |
| What separates a line, a plane and a network? | [DIMENSION](DIMENSION.md), [GEOMETRY](GEOMETRY.md) and [COMPACT](COMPACT.md) | Leaving a line takes nine operations with final values and eleven with reads alone. The subset tests at rest take 35 for a plane, 90 for 3-space and 217 for all Euclidean dimensions. With [40](COMPACT.md#three-dimensions-and-not-a-sphere) the round sphere fails too |
| Can the apparatus detect rotation? | [MOTION](MOTION.md#the-loop-test) and [LOOP](LOOP.md) | Eight operations can witness directed delays. Detecting every failure of symmetry up to offsets takes nine with reads, eight with complete orders. A minimum local wait measures a quarter of the largest triangle loop difference |
| Can it detect curvature? | [BEND](BEND.md), [ACCELERATION](ACCELERATION.md), [POSITIVE](POSITIVE.md), [OPTICAL](OPTICAL.md), [COMPACT](COMPACT.md) | Stationary optical distances. A test of 55 operations for negative curvature and one of [17 for positive curvature](MINIMAL.md) both fail in Euclidean space and on a circle, and in [no other complete space](SPACES.md#every-complete-space) |
| Does an infinite history see more? | [DIAMOND](DIAMOND.md) | One countable history needs unbounded extent. A common causal past event permits compression |
| What do passes, relative speeds and horizons reveal? | [TRIPLES](TRIPLES.md), [ECHOES](ECHOES.md) and [PASSES](PASSES.md) | Watch intervals matter. Five events show who is between whom, so three bodies show their passes in order. Free flight on a line is recovered for all time, except through one event |
| What do bodies show that fly apart from one event? | [FRAGMENTS](FRAGMENTS.md) | They are at rest in the hyperbolic space of velocities. Three show no speed. With $d+2$ in $d$ dimensions finitely many speeds fit. If a right angle is known, 24 operations test a speed threshold |
| How many operations rule out a circle? | [RING](RING.md) | Exactly 11 with final values, 12 with read values alone. Among geodesic spaces the 11-operation test excludes exactly intervals and circles. One 12-operation test, [with a single writer](RING.md#twelve-operations-with-one-writer), does the same. Another excludes exactly real trees and circles |
| What does the longest wait show? | [SPACES](SPACES.md#the-longest-wait-and-curvature) | Zero on trees, at most $1.39$ curvature radii in hyperbolic space, $0.586$ of the size in flat space. At known sizes it tests every upper bound $k\le0$ on the curvature |
| Can a tree imitate a circle? | [SPACES](SPACES.md#why-eleven-operations-cannot-separate-a-circle-from-all-trees) | Through eleven operations, every geodesic space other than an interval reproduces every possible read outcome. At twelve, six writes and six reads test the tree four-point condition |
| Which of these spaces can short programs tell apart? | [SPACES](SPACES.md) | Three binary questions suffice and are necessary to separate a line, a branching tree, a circle, Euclidean space, a sphere and hyperbolic space at rest. Four minimal tests of 9, 9, 11 and 12 operations fail exactly on lines, on trees, on lines and circles, and on trees and circles. The first asks for three points with none between the others. If the nine-write outcome is impossible, every finite execution fits a tree |
| What are the shortest tests of curvature and of loops? | [MINIMAL](MINIMAL.md) | With everything at rest, 17 operations show positive curvature and 19 a closed loop. Up to 13 operations show nothing beyond the plane |
| How short can the programs be? | [SHORT](SHORT.md), [COMPACT](COMPACT.md) and [BEND](BEND.md) | The larger dimension and curvature bounds have specified scopes. After distinct passes, 8 or 11 operations are necessary and sufficient to rule out stationary directed distances. Seven distinguish the accelerated pair from an unrestricted pair. Fourteen test a speed threshold |
| Does it help to see the order in which writes land? | [ORDERS](ORDERS.md) and [MIDDLE](MIDDLE.md) | Last values bring the hyperbolic plane down from 29 operations to 23. With three given thread positions, one question needs eight operations with reads alone, seven with last values and six with complete orders |
| How much must a thread remember? | [RECALL](RECALL.md) | With one read per thread and read values alone, a line allows every outcome that any world allows. Writes alone, seen by their last values, show nothing beyond the plane. One read together with last values shows everything, and so do two reads |
| Could a material with a hidden interior be recognized? | [HOLOGRAPHY](HOLOGRAPHY.md) | Orders of echoes and flashes that no interior allows. Needs a ring, or a round sample and the null energy condition |
| What was known before? | [PRIOR](PRIOR.md) | A search, claim by claim. Not finding a statement does not make it new |
| Which conclusions depend on physics outside the model? | [LIMITS](LIMITS.md) | No-signalling with specified input slots and deadlines. Relay frequencies need conditioning |

## Evidence and open ends

Proofs in the notes are research drafts. Named separations give upper
bounds unless a lower bound is supplied. The minima of eight for
directed versus symmetric delays, nine and twelve with registers at their writers, nine or eleven for leaving the line,
and eleven or twelve for leaving the circle use
a reduction and finite exhaustive search. A numerical replay gives a
witness, while impossibility in all geometries needs an argument.
The [Lean example](NETWORKS.md#the-correspondence) covers a graph
lemma. The whole development has no formal verification.

The outstanding questions include whether [Share events](SHARE.md#in-motion-share-two-events)
and a few fixed orders suffice with the six laws and Regroup in two or more spatial dimensions, the positive $2\times2$ fixed
table in [INVERSE](INVERSE.md#where-the-converse-breaks), which orders
on three chains fit in flat spacetime in [TRIPLES](TRIPLES.md#not-settled),
and free flight in space, where no body is between two others, in
[PASSES](PASSES.md#not-settled). Bodies in free flight on a line are
recovered through their passes in [PASSES](PASSES.md#statements), and
bodies that leave one event in space in [FRAGMENTS](FRAGMENTS.md). The older notes keep the experiments
that led to later theorems. Follow the linked results for current scope.

Each note names its checker. From the repository root the central
example and the two-flash program can be reproduced with

    .venv/bin/python -B observation/physical-memory/closure_check.py --show

The `physical-memory` group in [check.sh](../../check.sh) runs the
standard finite checks. Its slow mode expands the line and forward
enumerations and runs the ladder search and the C++20 post-pass search. The optional rotation search
and the hardware benchmark are separate.

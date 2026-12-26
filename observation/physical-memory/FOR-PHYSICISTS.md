# Summary for a physicist

[Research guide](README.md) · [Comparing whole worlds](CLOSURE.md) · [Illustrated introduction](explainer/index.html)

Computer scientists describe what concurrent programs may observe on shared memory by
memory models. A model specifies the possible outcomes of read/write
programs. Here we isolate one source of weak behaviour, the time needed
for a signal to propagate. Given a spacetime and a family of observers,
which outcomes can occur? Conversely, what do those outcomes determine?

**The common observable is the order of arrivals relative to events.**
When the parts can be placed freely on the allowed world lines, two
worlds agree on all finite register tests precisely when each can
approximate every finite array of the other's arrival functions after
changes of clock. Bits written once and read at most twice suffice.
The [comparison theorem](CLOSURE.md#comparing-worlds) includes
horizons. It distinguishes exact choices of clocks from what finite
tests can recover.

The notes were written quickly with AI assistants. Finite claims are checked by a script
beside each note. The proofs are written out but nobody has refereed them, and priority
has only been checked by web search. Sizes of programs are upper bounds unless stated.

## The setup

| Term in the notes | Meaning |
|---|---|
| thread | an observer on a timelike world line, performing operations in a fixed order |
| location, register | a world line that carries a value |
| write | a signal sent at maximal speed to the location; it **lands** at the first event of the location it reaches |
| read | returns the latest visible landing, except that an earlier own write still ahead of the view takes priority over visible versions |
| outcome | the values returned by the reads, without timestamps |
| execution | also specifies which write each read returns and the order of landings at each register |
| memory model of a world | the set of outcomes that some placement and schedule produce |
| rigid apparatus | parts whose mutual signal delays do not change with time |

The only physics used is the relation "can signal" and first arrival. Operations are
instantaneous and exact.

## The same without programs

**What a world allows can be said with finitely many events on world lines and the
relation "can signal" between them.** The programs are the tests. The notes ask the
question of a memory model, with a spacetime and its observers in the place of the
processor: which outcomes are possible?

- **A pattern.** Take finitely many events on the world lines. For events $e$ and $f$ on
  different lines, $e$ *reaches* $f$ if a signal from $e$ arrives on the line of $f$
  before $f$, and $e$ *misses* $f$ if it arrives after $f$ or never arrives.
  Equality is left unspecified. A pattern is a finite list of
  events, in a given order along each line, with some pairs required to reach and some
  to miss.
- **Programs and patterns say the same.** An outcome of a program is possible exactly
  when one of finitely many patterns occurs. Every pattern has a program with an outcome
  that is possible exactly when the pattern occurs (Theorems 1 and 2 of
  [PATTERNS](PATTERNS.md), extended in [HORIZONS](HORIZONS.md)).
- **So the memory model of a world is a set of finite orders:** the finite arrangements
  of events along its world lines, with "has arrived" and "has not arrived" between
  them. For bodies free to move in flat spacetime it is the set of finite causal sets
  that embed there (Theorem 4 of PATTERNS.md). The notes ask what this set says about
  the world lines and the spacetime.
- **In these words** a write is the emission of a signal, a read asks whether a signal
  has arrived, and an outcome is the table of answers.
- **What the programs add is the restriction on the observer.** There is no clock and no
  measured frequency. The observers see only which signals have arrived, at finitely
  many events, and a statement says only that some arrangement of events exists. With a
  clock or a Doppler shift most questions in the notes are easy. The number of
  operations is the size of the experiment: its emissions and its looks.

Three kinds of result below need the programs even to be stated.

- **That tests and patterns match.** A read returns only the newest value, and nobody
  says where the registers are. Every pattern can be tested all the same.
- **Sizes.** The least number of operations that shows an effect (item 4), and how hard
  it is to decide whether an outcome is possible (item 8).
- **Memory models of processors.** Which worlds they are, and that some outcomes are
  possible in no world (item 1 and [LADDER.md](LADDER.md)).

## Results

1. **Named memory models are worlds.** Zero distances give sequential consistency. One
   shared place with moving threads gives TSO in the ordinary read/write fragment. One space dimension is exactly
   "two clocks" (the null coordinates). Arbitrary spaces give a model with two closure
   rules, and every outcome of that model already occurs in $\mathbb R^k$ with the sup norm.
   Round light cones in all dimensions together give strictly less.
   [LADDER.md](LADDER.md), [FORWARD.md](FORWARD.md), [DIMENSION.md](DIMENSION.md).

2. **Dimension and topology show in finite outcomes.** A specified final state after nine writes is
   impossible in 1+1 dimensions. With read values alone the [minimum is eleven](GEOMETRY.md#eleven-operations-with-read-values-alone).
   One of 35 operations is impossible in 2+1 and possible in
   3+1, and also possible on a round sphere. The
   number of events whose sets of observers-in-the-future can be arbitrary is $d+2$ in flat
   space of dimension $d\ge2$, and $d+1$ if past and future are both required.
   [DIMENSION.md](DIMENSION.md), [GEOMETRY.md](GEOMETRY.md), [COMPACT.md](COMPACT.md).

3. **Steady motion is invisible, and so is the one-way speed.** Outcomes are unchanged by
   clock offsets and by boosts with a change of scale, for any signal with a maximal speed.
   [MOTION.md](MOTION.md).

4. **Rotation can be visible in eight operations.** The two threads must
   prefer opposite routes via the two registers. On a symmetric rotating
   square the supremum of the minimum local gap is one sixth of the
   Sagnac difference, about 1.92 µs for an ideal 11.5 µs difference.
   Eight operations are minimal to witness directional delays, by a
   reduction and enumeration through seven. [Nine operations](LOOP.md) detect every
   failure of symmetry up to clock offsets. The supremum of the minimum local gap
   measures a quarter of the largest difference between triangle loop times.
   [MOTION.md](MOTION.md#the-loop-test).

5. **The sign of curvature of the optical geometry is visible.** One [program of 55](BEND.md)
   operations has an outcome that is possible, for parts at rest in a complete Riemannian optical geometry, exactly when the space of
   signal delays has a plane of negative curvature. A second program of [17 operations](MINIMAL.md#seventeen-operations-for-positive-curvature) does
   the same for positive curvature when that space is simply connected, and is always possible in two
   or more dimensions when it is not. So both are impossible only
   for Euclidean geometry and for a circle ([SPACES.md](SPACES.md#every-complete-space)). The first is possible for rigidly accelerated observers, in
   the static patch of de Sitter space and in an open universe; the second in anti-de
   Sitter space and in a closed universe; both for observers hovering outside a static
   mass; neither for inertial observers or in a flat universe.
   [ACCELERATION.md](ACCELERATION.md), [POSITIVE.md](POSITIVE.md), [OPTICAL.md](OPTICAL.md).

6. **What finite experiments cannot show.** Any open piece of flat spacetime produces every
   outcome of the whole, so finite experiments see no scale and no extent, and do not fix
   the conformal class (two or more space dimensions). Every smooth, strongly causal
   spacetime produces at least the outcomes of flat spacetime of its dimension. One countable experiment does detect unbounded extent.
   [MOTION.md](MOTION.md), [DIAMOND.md](DIAMOND.md).

7. **The inverse problem.** With fixed positive delays and at least two threads and three
   locations, or three and two, the full executions of all programs determine the delays up to
   scale and clock offsets. With at least three threads, read values that
   identify the source writes suffice. [INVERSE.md](INVERSE.md).

8. **For parts at rest the outcomes are a complete record of shape, and of nothing else.**
   Two spaces of signal delays allow the same outcomes exactly when they contain the same
   finite configurations of points up to scale and limits. Every strict inequality with
   integer coefficients between delays around closed loops is the possibility of an
   outcome; a comparison $q\,d(A,C)>p\,d(A,B)$ is one fixed program of $4p+6q$ operations.
   [Fifteen operations](COMPLETE.md#what-follows) compare a given triangle. With last
   values [twelve are necessary and sufficient](COMPLETE.md#the-price-of-a-comparison).
   At rest with metric delays, every execution through ten
   operations fits a [circle](RING.md), through eleven a circle or a tree, and through thirteen
   the [plane](MINIMAL.md#the-lower-bound). [Nine](SPACES.md#nine-operations-for-a-triangle) have an
   outcome possible exactly when three places form a proper triangle. With only read values,
   [every geodesic space other than an interval](SPACES.md#why-eleven-operations-cannot-separate-a-circle-from-all-trees)
   suffices through eleven operations.
   At twelve, [one test](SPACES.md#twelve-operations-for-the-four-point-condition)
   rules out every tree and works on the circle.
   [Another](RING.md#twelve-operations-with-one-writer) rules out the circle and works on every branching tree.
   [TABLE.md](TABLE.md) lists the least known size for every pair of the usual spaces, with what is proved minimal.
   [A third](RING.md#twelve-operations-with-reads-alone) rules out both.
   In the first test the [cutoff for one measured wait](SPACES.md#one-local-wait-measures-four-point-hyperbolicity)
   is twice the four-point hyperbolicity in travel-time units. In hyperbolic space of curvature radius $R$ it is
   $2R\ln2$, however large the apparatus. For an apparatus of known size the cutoff
   [tests every upper bound $k\le0$ on the curvature](SPACES.md#the-longest-wait-and-curvature) of a complete space.
   Deciding whether an outcome is possible in the plane is
   complete for the existential theory of the reals. [COMPLETE.md](COMPLETE.md).

9. **Relative motion of the parts is visible with three parts and not with two.** For
   moving parts the delays become increasing maps between the parts' clocks, and the
   clocks themselves are a free choice. Two parts that never meet give exactly the outcomes
   of two parts at rest, whatever their motion. With three, the round trips from one part
   to the two others need not commute. One program of 20 operations has an outcome that
   no parts at rest with directed distances allow. Three bodies in free motion on a line
   allow it when they did not all pass at one event. After the passes it also tells which
   pass came first. For detecting motion alone the [minimum
   after the passes](SHORT.md) is 8 operations if the later passer
   recedes faster relative to the middle observer and 11 otherwise.
   The timing accuracy that any of these experiments needs is a least
   ratio over the cycles of its constraints. [NETWORKS.md](NETWORKS.md).

10. **For moving parts the outcomes are a complete record of the finite causal patterns
    of their world lines.** Take finitely many events on the world lines, their order
    along each line, and for some pairs whether a signal from one arrives before the other
    or after it. Two families of world lines allow the same outcomes exactly when the same
    such patterns occur on them. With horizons the same holds, with "has not arrived" in
    place of "arrives after" (item 11). Each pattern
    has one program. With bijective arrival maps any two world lines
    that ever separate give the outcomes of two stationary points.
    A pass or a meeting of two parts is then invisible. For parts free to move, the
    patterns are the finite partial orders that embed in the spacetime, the finite causal
    sets it contains. One program of 15 operations is possible for bodies moving in a
    plane and for no motion on a line; at rest it tests the same condition as the
    15-operation program of item 8 with free placement. [PATTERNS.md](PATTERNS.md).

11. **A pair of parts shows how often a signal can bounce between them, and cannot show a
    horizon.** Let two parts never be at the same place, in any spacetime. Find the maximum number of legs from each starting
    side and add the two maxima. The outcomes depend on that sum alone. Without limit they are those of two parts at rest; a smaller number
    gives strictly fewer. So an inertial part and one that accelerates uniformly for all
    time allow a message and its reply and never a third message.
    [Seven operations](SHORT.md#seven-operations-for-the-horizon-comparison)
    detect this limit against an unrestricted pair. A part that hovers outside a black hole and one
    that falls in have the outcomes of parts at rest. Parts that move with the expansion
    are parts at rest watched for the conformal lifetime $T$; with the usual parameters
    light covers 62.8 billion light years of present distance in all of time, and two
    parts at present distance $d$ allow $\lceil 62.8/d\rceil-1$ legs. Parts at rest
    watched for a finite time show which paths of bounds fit in that time.
    The resulting bounds need not fix a numerical distance. A
    [pair that meets and separates](HORIZONS.md#a-pair-that-meets)
    allows every finite outcome of an unrestricted stationary pair.
    [HORIZONS.md](HORIZONS.md).

12. **Three or more parts see what they would see without horizons, for as long as they
    are watched.** Any finite family of world lines with horizons has the arrival times of a
    family without, restricted to one interval of each proper time. So no outcome shows
    a horizon, which is the known fact that an event horizon cannot be found in finite
    time. Parts at rest, each watched during its own interval, are characterized as in
    item 11. Comoving parts in an exponential expansion without beginning have exactly
    the outcomes of parts at rest in flat space. Three parts show more than their pairs:
    an inertial part between two that accelerate away for all time gives three points at
    rest on a line when the two are mirror images, and allows an outcome of eight
    operations that no parts at rest allow when it hears one of them first and also
    loses it first.
    In any spacetime a signal passed once round three parts arrives no later than one
    passed twice round the other way. Three bodies circulating in a closed
    one-dimensional universe attain the factor two; on a rotating circle in flat
    spacetime we find at most 1.804. [TRIPLES.md](TRIPLES.md).

13. **Three observers show the order of radar echoes at one of them, and with it their
    relative speeds.** A flash of one observer has four echoes: from each of the two
    others, and round the loop both ways. With bijective arrival maps the four return
    functions on a single clock specify the signal rules up to clock changes.
    They are arbitrary increasing bijections subject to two inequalities.
    With two observers and bijective arrivals the only distinction
    is whether the echo is the identity. For horizons see item 11.
    Three observers in free flight on a line
    from one event show the ratio of their rapidities (Milne's kinematic equivalence
    makes them as good as at rest). After passes at different events, and watched after
    the last one, they show both Bondi factors exactly. Two observers at rest are a
    light clock. A [14-operation program](SHORT.md#fourteen-operations-for-the-speed-threshold)
    is possible exactly when a third recedes
    faster than a third of the speed of light. In general no finite list of integer counts is
    complete: the motion of one observer can encode any binary sequence, and programs
    detect which finite words occur. [Two flashes](ECHOES.md#two-flashes-see-more-than-one)
    can distinguish motions that agree on every order of returns from
    individual flashes. [ECHOES.md](ECHOES.md).

    Five events show that an observer on a line is between two others, so three
    observers show their passes in order, while two alone cannot tell whether they
    ever met. With this in front, three inertial world lines in 1+1 dimensions are
    recovered for all time, up to Poincaré maps, scale and reflection. The exception
    is three lines through one event. The same holds for any number of lines with
    different velocities, no three through one event. A program of 58 operations is possible exactly
    when a third observer moves faster than a third of the speed of light relative to
    two at rest, whenever they are watched. [PASSES.md](PASSES.md).

    In space, observers from one event are static in $\log\tau$ with their rapidities
    as delays (Milne), so the programs fix the rapidities up to a common factor.
    Velocity space is curved, so $d+2$ observers in $d$ dimensions leave finitely many
    factors, and four in a plane at most two (Wald's embedding curvature of a
    quadruple). Three leave every factor. If two observers leave a third at right
    angles with equal speeds, one program of 24 operations is possible exactly above
    0.72486 of the speed of light. [FRAGMENTS.md](FRAGMENTS.md).

14. **Quantum.** When calls are independently optional and mutually
    unable to signal, no-signalling forces a unique solo answer wherever
    one exists. Relational outputs can behave differently, as in the
    Mermin–Peres square. [LADDER](LADDER.md#entanglement) and [LIMITS](LIMITS.md).

15. **When can motion be detected?** For finitely many observers with
    bijective arrival maps, [one flash](CLOSURE.md#how-many-flashes-show-motion)
    rules out constant directed delays exactly when two echoes fail
    to commute. If the echoes commute but two routes reverse order
    between launches, two flashes are necessary and sufficient.
    Each flash uses finitely many routes. In every other case each
    finite test budget has a stationary explanation. One finite
    apparatus for all sizes requires the additional Archimedean
    condition. A [periodic motion](CLOSURE.md#one-moving-line-that-needs-an-infinitesimal)
    shows the difference. If successive delay scales are allowed to
    break ties, [the minimum number of scales](CLOSURE.md#how-many-delay-scales)
    can be arbitrarily large even for observers on a single line.

## What is classical and what may be new

Classical, and used as such:

- that the causal order carries the geometry: Robb, Alexandrov, Zeeman, and for curved
  spacetimes Hawking, King, McCarthy and Malament;
- finite orders that embed in Minkowski space: Meyer's Minkowski dimension of causal sets,
  sphere orders (Brightwell and Winkler; Felsner, Fishburn and Trotter);
- the Sagnac effect, the Shapiro delay, optical geometry (Gibbons and Werner; Gibbons and
  Warnick);
- comparison geometry: Toponogov's theorem, the inequality of Lang, Schroeder and Sturm for
  nonnegative curvature, and the quadrilateral inequality of Berg and Nikolaev for
  nonpositive curvature;
- distance geometry: Gromov's curvature sets (all $n$-point configurations of a space),
  Menger's theorem on subsets of a line, and the hardness of realizing rankings by
  Euclidean distance (Peters);
- in computing: Lamport's clocks, vector clocks (Mattern, who already compares
  two-component vector time with light cones in one space dimension; Charron-Bost's lower
  bound), the relativistic form of linearizability by Gilbert and Golab, and Jayanti's
  theorem (2025) that classically correct algorithms stay correct for every relativistic
  observer, which is close to item 3.

Possibly new: treating the set of possible outcomes of a fixed finite program as an
invariant of a spacetime with a family of observers; the exact matches with named memory
models; the specific programs in items 2, 4 and 5 with their proofs; the sup-norm
statement; item 6; the statements of item 8; the program of item 9; item 10 apart from
its last sentence on finite orders, which uses classical order theory; in item 11 the
number of legs as the only thing a pair shows; in item 12 the statement about arrival
times, the three-part examples and the factor two; in item 13 the two inequalities, the
exact speeds from programs without clocks, and the binary sequence. The horizons
themselves are classical, and so is the fact that they cannot be found in finite time.
Signal functions between observers and the regraduation of clocks are Milne's and
Whitrow's, and the echo factor is the square of Bondi's $k$. Milne also has that any two
observers can set their clocks so that signals take the same time both ways, which is half
of the statement that two bodies show no motion. Walker (1959) has echoes as the
observables of one observer, and commuting echoes as constant delays in a dense system on
a line. Nenashev and Baranovskii (2023) have a finite light-contact test
for local conformal curvature. [TIDES](TIDES.md) uses strict signal comparisons.
Locality is essential. A [flat cylinder](CYLINDER.md) admits the 43-event
order globally. [STATIC](STATIC.md) compares complete static products with
Minkowski space. [UNIVERSAL](UNIVERSAL.md) shows why even knowing every
global outcome need not settle local conformal flatness.
[PRIOR.md](PRIOR.md) compares these and other works with each claim.

## What we would ask

1. Is the set of finite outcome patterns a known invariant, for instance in causal set
   theory, under another name? For parts at rest item 8 identifies it: Gromov's curvature
   sets, made free of scale and closed. For moving parts item 10 identifies it when every
   signal arrives: for free parts it is the set of finite causal sets that embed in the
   spacetime. With horizons it is the same set of patterns (item 11), and it is
   contained in the set of a family without horizons (item 12). Is every finite causal
   set that lies on three world lines of some spacetime contained in Minkowski space of
   some dimension, on three world lines? In order theory: is every finite order covered
   by three chains a sphere order?
2. Items 4 and 5 pair the Sagnac effect with the twist of the delays and the Shapiro delay
   with their curvature. Is there a single statement for stationary spacetimes, where both
   are present?
3. Is the reading of item 5 for an expanding universe sound, given horizons and finite
   conformal time? Item 11 gives our answer: the parts are at rest but watched for a
   finite time, and a test fits if every chain of its bounds is shorter than that time.
   Is counting the legs of a bounced signal a known invariant of a pair of observers?
4. Are the satellite figures in item 4 realistic for existing two-way time transfer?
5. Does item 14 say anything beyond no-signalling?
6. Is the 20-operation test of item 9, or the non-commuting of radar round trips behind
   it, known as a test of relative motion? Walker (1959) has the commuting case.
7. Item 13: are the two inequalities on radar echoes of three observers in the
   literature of Milne, Whitrow or Walker? Is it known that three inertial world lines
   on a line are fixed up to similarity by the causal order among their events, unless
   they meet at one event? In space no observer is between two others. What takes the
   place of the passes there? For observers from one event the curvature of velocity
   space does. Is that reading of Wald's theorem known?

Likely readers: causal set theory, mathematical relativity, time and frequency metrology,
quantum foundations (causal inequalities), and relativistic distributed computing.

## Checking

Each note names its script. From the repository root, with the Python environment of
`requirements.txt`:

```
.venv/bin/python -B observation/physical-memory/optical_check.py
.venv/bin/python -B observation/physical-memory/acceleration_check.py --show
.venv/bin/python -B observation/physical-memory/positive_check.py --show
.venv/bin/python -B observation/physical-memory/rotation_check.py
.venv/bin/python -B observation/physical-memory/complete_check.py --show
.venv/bin/python -B observation/physical-memory/network_check.py --show
.venv/bin/python -B observation/physical-memory/pattern_check.py --show
.venv/bin/python -B observation/physical-memory/horizon_check.py --show
.venv/bin/python -B observation/physical-memory/triple_check.py --show
.venv/bin/python -B observation/physical-memory/echo_check.py --show
.venv/bin/python -B observation/physical-memory/pass_check.py --show
.venv/bin/python -B observation/physical-memory/fragment_check.py --show
.venv/bin/python -B observation/physical-memory/closure_check.py --show
```

`./check.sh` runs all of them.

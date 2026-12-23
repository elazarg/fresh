# Summary for a physicist

Computer scientists describe what concurrent programs may observe on shared memory by
"memory models": lists of allowed outcomes of small read/write programs. The models are weak
because signals between processors take time. These notes turn the question around: given a
spacetime and a family of observers, which outcomes are possible, and what does a possible or
impossible outcome say about the spacetime?

The notes were written quickly with AI assistants. Finite claims are checked by a script
beside each note. The proofs are written out but nobody has refereed them, and priority
has only been checked by web search. Sizes of programs are upper bounds unless stated.

## The setup

| Term in the notes | Meaning |
|---|---|
| thread | an observer on a timelike world line, performing operations in a fixed order |
| location, register | a world line that carries a value |
| write | a signal sent at maximal speed to the location; it **lands** at the first event of the location it reaches |
| read | returns the value of the latest landing that can signal the reading event |
| outcome, execution | the values returned by the reads; no times are recorded and no clock is read |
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
  before $f$, and $e$ *misses* $f$ if it arrives after $f$. A pattern is a finite list of
  events, in a given order along each line, with some pairs required to reach and some
  to miss.
- **Programs and patterns say the same.** An outcome of a program is possible exactly
  when one of finitely many patterns occurs. Every pattern has a program with an outcome
  that is possible exactly when the pattern occurs (Theorems 1 and 2 of
  [PATTERNS.md](PATTERNS.md)).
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
   shared place gives exactly the model of x86 processors (TSO). One space dimension is exactly
   "two clocks" (the null coordinates). Arbitrary spaces give a model with two closure
   rules, and every outcome of that model already occurs in $\mathbb R^k$ with the sup norm.
   Round light cones in all dimensions together give strictly less.
   [LADDER.md](LADDER.md), [FORWARD.md](FORWARD.md), [DIMENSION.md](DIMENSION.md).

2. **Dimension and topology show in finite outcomes.** An outcome of nine writes is
   impossible in 1+1 dimensions. One of 55 operations is impossible in 2+1 and possible in
   3+1. One of 98 operations is possible on a round sphere and impossible in the plane. The
   number of events whose sets of observers-in-the-future can be arbitrary is $d+2$ in flat
   space of dimension $d\ge2$, and $d+1$ if past and future are both required.
   [DIMENSION.md](DIMENSION.md), [GEOMETRY.md](GEOMETRY.md).

3. **Steady motion is invisible, and so is the one-way speed.** Outcomes are unchanged by
   clock offsets and by boosts with a change of scale, for any signal with a maximal speed.
   [MOTION.md](MOTION.md).

4. **Rotation is visible in eight operations.** With two threads and two locations at rest
   relative to each other, one outcome occurs exactly when a closed round is faster in one
   sense than in the other. Its margin is the Sagnac difference: 11.5 µs for four
   geostationary satellites. Eight operations are the least, by a reduction and an
   enumeration through seven. [MOTION.md](MOTION.md).

5. **The sign of curvature of the optical geometry is visible.** One program of 171
   operations has an outcome that is possible, for parts at rest, exactly when the space of
   signal delays has a plane of negative curvature. A second program of 164 operations does
   the same for positive curvature when that space is simply connected. Together they
   single out Euclidean space. The first is possible for rigidly accelerated observers, in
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
   locations, or three and two, the outcomes of all programs determine the delays up to
   scale and clock offsets. [INVERSE.md](INVERSE.md).

8. **For parts at rest the outcomes are a complete record of shape, and of nothing else.**
   Two spaces of signal delays allow the same outcomes exactly when they contain the same
   finite configurations of points up to scale and limits. Every strict inequality with
   integer coefficients between delays around closed loops is the possibility of an
   outcome; a comparison $q\,d(A,C)>p\,d(A,B)$ is one fixed program of $4p+6q$ operations.
   One program of 15 operations on three observers is possible exactly when no setting of
   the clocks makes the delays symmetric. One of 180 operations is possible in Euclidean
   space and not in a plane. Deciding whether an outcome is possible in the plane is
   complete for the existential theory of the reals. [COMPLETE.md](COMPLETE.md).

9. **Relative motion of the parts is visible with three parts and not with two.** For
   moving parts the delays become increasing maps between the parts' clocks, and the
   clocks themselves are a free choice. Two parts that never meet give exactly the outcomes
   of two parts at rest, whatever their motion. With three, the round trips from one part
   to the two others need not commute. One program of 20 operations has an outcome that
   no parts at rest allow, for any delays, and that three bodies in free motion on a line
   allow when they did not all pass at one event; after the passes it also tells which
   pass came first. The timing accuracy that any of these experiments needs is a least
   ratio over the cycles of its constraints. [NETWORKS.md](NETWORKS.md).

10. **For moving parts the outcomes are a complete record of the finite causal patterns
    of their world lines.** Take finitely many events on the world lines, their order
    along each line, and for some pairs whether a signal from one arrives before the other
    or after it. Two families of world lines allow the same outcomes exactly when the same
    such patterns occur on them. With horizons the same holds, with "has not arrived" in
    place of "arrives after" (item 11). Each pattern
    has one program. Two world lines that ever separate give the outcomes of two parts at
    rest, so a pass or a meeting of two parts is invisible. For parts free to move, the
    patterns are the finite partial orders that embed in the spacetime, the finite causal
    sets it contains. One program of 15 operations is possible for bodies moving in a
    plane and for no motion on a line; at rest it tests the same condition as the
    15-operation program of item 8. [PATTERNS.md](PATTERNS.md).

11. **A pair of parts shows how often a signal can bounce between them, and cannot show a
    horizon.** Let two parts never be at the same place, in any spacetime. Count the legs
    of a signal bounced between them, starting from either. The outcomes depend on that
    number alone. Without limit they are those of two parts at rest; a smaller number
    gives strictly fewer. So an inertial part and one that accelerates uniformly for all
    time allow a message and its reply and never a third message, and one program of 12
    operations is impossible for them. A part that hovers outside a black hole and one
    that falls in have the outcomes of parts at rest. Parts that move with the expansion
    are parts at rest watched for the conformal lifetime $T$; with the usual parameters
    light covers 62.8 billion light years of present distance in all of time, and two
    parts at present distance $d$ allow $\lceil 62.8/d\rceil-1$ legs. Parts at rest
    watched for a finite time show their delays in units of that time, not only their
    ratios. [HORIZONS.md](HORIZONS.md).

12. **Three or more parts see what they would see without horizons, for as long as they
    are watched.** Any family of world lines with horizons has the arrival times of a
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
    others, and round the loop both ways. The four return times as functions of the
    proper time of the flash, up to a reparametrization of that time, are a complete
    description of three world lines for our purpose, and they are arbitrary apart from
    two inequalities. For two observers there is one echo and only the number of
    possible repetitions survives (item 11). Three observers in free flight on a line
    from one event show the ratio of their rapidities (Milne's kinematic equivalence
    makes them as good as at rest). After passes at different events, and watched after
    the last one, they show both Bondi factors exactly. Two observers at rest are a
    light clock: one program of 24 operations is possible exactly when a third recedes
    faster than a third of the speed of light. In general no finite list of numbers is
    complete: the motion of one observer can encode any binary sequence, and programs
    read every finite piece of it. [ECHOES.md](ECHOES.md).

14. **Quantum.** Entanglement cannot change an object whose single-user behaviour is
   deterministic. It does allow a shared object (the Mermin–Peres square) that classical
   parts cannot implement without waiting for signals. This part is the least developed.
   [LADDER.md](LADDER.md), [LIMITS.md](LIMITS.md).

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
Whitrow's, and the echo factor is the square of Bondi's $k$.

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
   it, known as a test of relative motion?
7. Item 13: are the two inequalities on radar echoes of three observers in the
   literature of Milne, Whitrow or Walker? The speed test holds only if the observers
   are watched after the third has passed. Is there a version that survives a pass?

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
```

`./check.sh` runs all of them.

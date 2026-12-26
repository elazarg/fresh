# Earlier work, claim by claim

A literature search in December 2026 looked for earlier statements of the results in
these notes. This page says what each find proves, and what is left. "Not found" means
that the search did not find it. It does not mean new.

No source we read says that the possible outcomes of finite programs without clocks
determine a space or a spacetime. Several of the ingredients are older than some of the
notes said.

## Motion and echoes

**Milne, as reported by Walker (1959, p. 310).** Take two observers with any clocks. The
clock of one can be reset so that the arrival map is the same function in both
directions. This is the first half of [NETWORKS, Proposition 4](NETWORKS.md), that two
parts which never meet look as if at rest. The other half turns that one function into a
translation. It is the classical solution of Abel's equation for an increasing map
without fixed points.

**A. G. Walker, [Axioms for cosmology](https://doi.org/10.1016/S0049-237X(09)70036-9)
(1959) and [Geometry and cosmology](https://www.numdam.org/item/ASCFM_1962__8_2_183_0.pdf)
(1962).**

- One observer has only the order of its own events and signals to and from other
  particles. What it can observe are the chains of signal maps and their inverses. The
  first example is the radar echo. Resetting the clock conjugates these maps.
- For three particles on a line, an axiom weaker than Milne's equivalence says that the
  two echoes at one of them commute. Walker notes that this does not depend on clocks.
- If a system on a line has particles arbitrarily near the observer, one clock turns all
  its commuting echoes into $\tau\mapsto\tau+2d_X$. The clock is unique up to an affine
  change. So the distances are fixed up to one factor. With more axioms they make a
  geodesic metric space.

So echoes, their commuting as a condition free of clocks, and constant delays as its
consequence in a dense system are Walker's. The proof rests on his *Commutative
functions, I* (Quarterly Journal of Mathematics 17, 1946, 65–82).

Not found: a finite number of parts, where commuting is not enough
([CLOSURE, Theorems 2 and 3](CLOSURE.md#which-finite-families-look-stationary)); the
Archimedean condition; failure to commute read as evidence of motion; one flash against
two; and programs.

**Milne and Whitrow, [a letter to Nature](https://www.nature.com/articles/141905a0)
(1938).** Exactly one graduation of clocks brings a linear equivalence of moving
observers to relative rest. We read only the abstract.

**Schutz, [Foundations of Special Relativity](https://link.springer.com/book/10.1007/BFb0066796)
(1973).** Minkowski spacetime from particles and one signal relation, with relative
velocity as a hyperbolic distance. It uses all inertial particles and is not a finite
experiment. We read only an abstract and a review.

**Not read, and the main risk for these claims:** Walker's *Commutative functions* I and
II (1946), Whitrow's *On equivalent observers* (Quarterly Journal of Mathematics 6, 1935,
249–260), and the full paper of Milne and Whitrow (Zeitschrift für Astrophysik 15, 1938).

## Deciding what is possible

**[Opatrný, Total Ordering Problem](https://doi.org/10.1137/0208008) (1979).** Betweenness is
NP-complete. [HARDNESS](HARDNESS.md#two-readers-per-triple) implements each restriction with
two readers on a spatial line. For width three [Trotter, section
4](https://trotter.math.gatech.edu/papers/143-Trees_and_circle_orders.pdf#page=9) asks whether
every such order is a circle order. This would imply a positive answer to the
arbitrary-dimensional question in TRIPLES.

**Cardinal, [The complexity of intersection graphs of lines in space and circle
orders](https://arxiv.org/abs/2406.17504) (2024).** Recognizing the finite orders of flat
spacetime with two space dimensions is complete for the existential theory of the reals, even
for two layers. The paper defines the orders for more dimensions and says nothing about their
difficulty. The [compendium](https://arxiv.org/abs/2407.18006) of such problems by Schaefer,
Cardinal and Miltzow (2024) lists only the plane case, and the problem on points and
half-spaces that [HARDNESS](HARDNESS.md) starts from.

Not found: the same for three or more space dimensions.

## Curvature

**Nenashev and Baranovskii, [How to detect the spacetime curvature without rulers and
clocks](https://arxiv.org/abs/2302.12209) (2023), and
[three dimensions](https://arxiv.org/abs/2312.03487).** In flat spacetime 15 light-signal
relations among 8 events force a 16th. With two space dimensions 23 relations among 12
events force a 24th. In every spacetime that is not conformally flat this fails for some
events. So finitely many light signals without clocks can show that spacetime is curved,
and that statement is theirs. They also suggest counting such failures in a causal set.

Their relations are exact coincidences of light signals. A program sees only whether a
signal has arrived. [TIDES](TIDES.md) replaces the coincidences by strict before and after,
with one finite order for all curved spacetimes, and covers more than three space dimensions.

It asks a different question from [ACCELERATION](ACCELERATION.md) and
[POSITIVE](POSITIVE.md). Those find the *sign* of the curvature of space, for observers
at rest. Static spherical and hyperbolic spaces are conformally flat as spacetimes, so
the 16 relations see nothing locally.

**Local and global orders.** [CYLINDER](CYLINDER.md) realizes the 43-event test globally in a
locally flat spacetime. [UNIVERSAL](UNIVERSAL.md) uses ordinary hyperbolic pairs of pants to
realize every finite order on one conformally flat spacetime. [STATIC](STATIC.md) compares
complete static products with Minkowski space using the classical space-form theorem. Priority
for these arguments has not been assessed. [CLOSED](CLOSED.md) uses Obata's theorem (1962) on
functions with $\operatorname{Hess}u=-\omega^2uh$, and the fact that maps with small fibres
keep the topology. A short search found nothing on finite orders over closed spaces.

**Shrinking and plane waves.** [COLLAPSE](COLLAPSE.md) shows that a region whose experiments can all be copied
at arbitrarily small size contains pieces of plane waves everywhere. For *symmetries* a related fact is known.
A locally conformally homogeneous Lorentzian manifold whose conformal symmetries cannot all be made
isometries of one metric is conformally flat or locally conformal to a homogeneous plane wave
([Conformally homogeneous Lorentzian spaces](https://arxiv.org/abs/2407.03095) and
[Locally conformally homogeneous Lorentzian spaces](https://arxiv.org/abs/2602.02723)). The second relates the
wave to a Penrose limit. In Riemannian geometry a noncompact group of conformal maps of a closed manifold
forces the round sphere (Obata, Ferrand). COLLAPSE has no symmetry, only placements of finite sets of
events. We read only summaries of the two papers.

Not found: the sign of the curvature of space, or rotation, from one finite program.

**[Jonckheere, Lohsoonthorn and
Ariaei](https://ee.usc.edu/~jonckhee/pdf/IM-228_jonckheere_revised.pdf) (2011) and
[Quraishi](https://arxiv.org/abs/2607.24096) (2026).** For four points the largest of the
three sums of opposite distances minus the second, divided by the size, tells flat, hyperbolic
and spherical space apart. They use it to judge networks from known distances. The
[longest wait](SPACES.md#the-longest-wait-and-curvature) in a program of twelve operations is
this difference.

**Wald (1936), as reported by [Kirk](https://msp.org/pjm/1964/14-1/p17.xhtml) (1964) and
in [Surface triangulation: the metric approach](https://arxiv.org/abs/cs/0401023),
Corollary 3.15.** Four points
of a metric space that are not on a line fit in planes of at most two different
constant curvatures. [FRAGMENTS](FRAGMENTS.md) reads this for bodies that fly apart from
one event: the programs fix their rapidities up to a factor, and the curvature of
velocity space leaves at most two factors for four bodies in a plane. That velocities
form a hyperbolic space, and that such bodies are static in the logarithm of their
clocks, is Varićak's and Milne's. We did not read Wald's paper.

Not found: speeds of bodies from one event read off from which outcomes are possible.

## Dimension

**[Lewis and van der Schaaf](https://arxiv.org/abs/2601.14029) (2026).** A short modal
formula about "can signal" holds in every spacetime with one dimension of space, and
fails in flat spacetime with more. The authors credit Shapirovsky and Shehtman with a
similar formula. The formula speaks about all events, so it is not an experiment. It
rests on the same fact as our [clocks](DIMENSION.md#clocks): on a line light leaves in
only two directions.

**[Stanley, Ordering events in Minkowski space](https://arxiv.org/abs/math/0501256)
(2005), after Good and Tideman (1977).** For $k$ simultaneous flashes in general position,
the number of orders of arrival at different places depends on the dimension of space. No
single observer sees that number.

## Distances

**[Le Gouic](https://arxiv.org/abs/1506.03762) (2015).** All comparisons of pairs of
distances fix a complete geodesic metric up to scale.
**[Kleindessner and von Luxburg](https://proceedings.mlr.press/v35/kleindessner14.html)
(2014).** The same for dense sets in Euclidean space, and in the limit for growing finite
samples.

A finite set of points is not fixed by such comparisons: the square root of a metric
gives the same ones. Programs compare *sums* of delays along closed routes. That is why
they show finite sets of points up to scale and limits
([COMPLETE, Theorem 4](COMPLETE.md#statements)).

**[Freris, Graham and Kumar](https://doi.org/10.1109/TAC.2010.2089210) (2011).** With
unlimited time-stamped packets, one-way delays are known up to clock offsets, and the
total around every closed route is known exactly. This is the content of
[MOTION, What a table of delays can show](MOTION.md#what-a-table-of-delays-can-show),
with timestamps in place of programs. It includes the difference between the two senses
of a loop.

## Finite patterns

**[Braun](https://arxiv.org/abs/2507.01907) (2025).** Sprinkle points into a spacetime at
random. The *probabilities* of the finite orders determine the spacetime up to isometry,
including its size.
**[Lewington](https://www.alphaxiv.org/abs/2612.spacetime-recognition-finite-orders) (21
December 2026, not reviewed)** says when a sequence of finite orders converges to a spacetime
of four dimensions.

Our data say only which patterns are *possible* ([PATTERNS](PATTERNS.md)). That is less,
and scale is lost: a smaller copy of an apparatus has the same outcomes ([MOTION](MOTION.md)).

**[Bachmat, Discrete spacetime and its applications](https://arxiv.org/abs/gr-qc/0702140)
(2007).** Sample many events of a spacetime at random and keep only their causal order. The
longest chain measures proper time. Comparing longest chains in two parts of the sample gives
the dimension. In simulations with one dimension of space the fluctuations shift with the sign
of the curvature of spacetime, which is stated as a hypothesis. The same orders describe
requests on a rotating disk and airplane passengers who block each other. For
[passengers of no thickness](https://arxiv.org/abs/2306.08307) the blocking relation is exactly
the causal order with one dimension of space.

So by [PATTERNS, Theorem 4](PATTERNS.md) the orders that free parts on a line can show are the
blocking orders of such queues. The questions differ. Bachmat asks what a large random sample
shows almost surely, and uses the number of events as volume. We ask which small patterns are
possible at all, and the parts choose their events. The curvature in our tests at rest is that
of space.

Not found there: finite programs, observers with registers, or minimal sizes.

## Memory models

**[Almeida](https://arxiv.org/abs/2411.16355) (2024)** and **[Landers and
Kramer](https://arxiv.org/abs/2605.09114) (2026)** use light cones to limit or motivate
consistency models. Neither derives a named model from where threads and memory are
placed. **[Nataf and Moses](https://arxiv.org/abs/2508.11415) (2025)** show that under TSO
two events at different sites are guaranteed to be in order only if a chain of
communication joins them. They ask what is guaranteed, and [LADDER](LADDER.md) asks what
is possible.

Not found: sequential consistency, TSO and release-acquire as placements.

## Searched only briefly

- Comparing worlds by limits of clock changes ([CLOSURE](CLOSURE.md#comparing-worlds)).
  The nearest subject is actions of groups on the line up to semiconjugacy.
- The number of legs as all that a pair shows ([HORIZONS](HORIZONS.md)). The nearest
  subject is observational indistinguishability (Malament, Manchak).
- Which sets of finite histories come from a world, and that flat space has no finite list of
  forbidden ones ([LAWS](LAWS.md#what-is-new-and-what-is-not)). The nearest subjects are ages
  of countable structures (Fraïssé), circle orders and minimal orders of a given dimension.
  For a line and a plane the second statement follows from known theorems.
  [FLAT](FLAT.md#sparse-obstructions) extends it to every positive finite dimension using
  Warren's sign bound. Its [midpoint argument](FLAT.md#a-positive-characterization-at-rest)
  concerns the number of chains, with no bound on events. For the geometric step see
  [Blumenthal on the four-point
  property](https://scispace.com/pdf/a-note-on-the-four-point-property-hokksd4lsv.pdf#page=1)
  and the earlier work of Wilson discussed there. Priority for the formulation in terms of
  histories is unassessed.
- Flat space from the law that any two experiments can share two places ([SHARE](SHARE.md)).
  The geometry is known: the classification of spaces where all pairs of points look alike
  (Wang 1952, Tits 1955), with dilations by [Niemiec (2025)](https://arxiv.org/abs/2501.03382).
  The idea goes back to Helmholtz. For events the nearest subject is Robb's
  axioms for "after" (1914). [LINE](LINE.md) uses the classical representation
  by two linear orders. [ANYTIME](ANYTIME.md) and [SPREAD](SPREAD.md) use
  ordered groups to separate repetition in time from rest. No priority search
  has been made for these follow-ups.
- Counts in intervals as estimates of elapsed proper time and reconstruction by
  inner products are known in causal set theory. See the [references in COUNT](COUNT.md#scope).
  The extension law there uses exact counts in deliberately enlarged experiments.
- That people who find flat space at rest must float in parallel if they fill a region
  ([STILL](STILL.md)). Two short searches did not find the statement.
  [DENSE](DENSE.md) and [FLOW](FLOW.md) weaken the hypothesis to density and
  continuity. FLOW uses the classical projective model of conformal geometry.
  Priority for these strengthenings is unassessed.
- One sentence about "before" that fixes the finite experiments of flat space
  ([AXIOMS](AXIOMS.md)). Robb (1914) and later first-order axioms have the geometry, for
  instance [Cocco and Babic](https://arxiv.org/abs/2007.12983). That counting or new words
  give a law to almost every world is in the spirit of Kleene, Craig and Vaught.
- All constant delays that people in flat spacetime can find ([WIND](WIND.md)). For motions
  that keep distances the list is Letaw's, with all dimensions by
  [Bunney](https://arxiv.org/abs/2310.04359).
- Mean-payoff games in consistency testing ([NETWORKS](NETWORKS.md)).

Nothing earlier was found for these. The search was too short for that to mean much.

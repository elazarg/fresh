# The theory in one place

**The question.** Threads and registers are parts in a world where news takes time to arrive.
Programs read and write, and at the end we know only which values came back. What can programs
then find out about the world, and which behaviours are possible in it?

**The answer in short.** A program sees finite patterns of *who had heard of what*, and
nothing else. For parts at rest the patterns amount to the shape of space without its size.
For parts that move freely they amount to the light cones, and a fixed program tells bent
cones from straight ones. Which patterns can occur at all is given by six simple laws. Which
can occur in a plane or in space is as hard to decide as real algebra.

This page states the main results, says which are known, and lists what is left. Proofs are in
the notes linked. They were written and checked by programs and by AI models. No person has
read them all.

## What belongs to the theory

A weak memory model of the kind studied here has three parts.

| Part | Says | Settled by |
|---|---|---|
| World | which finite patterns of "has heard of" occur | the six [laws](LAWS.md#the-laws) |
| Memory | a register is a thing at a place, and a read returns the newest write whose news has come | the [rules](README.md#the-experiment), the same everywhere |
| Architecture | where threads and registers may be | with free motion, one shared place gives [TSO](LADDER.md), and registers that travel with their only writers give [release-acquire](FORWARD.md) |

The theory is about the first part: patterns, the worlds they come from, and how programs
reach them. Sizes of the shortest tests, holography and hardware are applications.

## Eight statements

**1. Patterns are all there is.** For every finite pattern one program can return all ones
exactly in the worlds where the pattern occurs. Every possible outcome comes from finitely
many patterns. So two worlds allow the same outcomes exactly when they have the same patterns,
whether or not signals can fail to arrive. [PATTERNS](PATTERNS.md#statements),
[HORIZONS](HORIZONS.md#statements). Bits that are written once and read at most twice
[suffice](CLOSURE.md#comparing-worlds).

**2. Six laws describe all worlds.** A set of patterns belongs to some world exactly when it
obeys Order, Forget, Together, Company, In between and No last word. None of the six can be
left out. Sequential consistency is the least world, and the greatest allows every partial
order. [LAWS](LAWS.md#statements).

**3. At rest, programs see shape without size.** Every outcome of a space $X$ is possible in
$Y$ exactly when every finite set of points of $X$ can be copied into $Y$ as closely as we
like, up to scale. Two closed manifolds with the same outcomes are
[rescalings of each other](COMPLETE.md#closed-spaces). [COMPLETE](COMPLETE.md#statements).

**4. In motion, programs see arrivals without clocks.** The same holds with arrays of arrival
maps in place of distances, and changes of clocks in place of scale.
[CLOSURE](CLOSURE.md#comparing-worlds). When a spacetime is given and the parts move freely in
it, only its finite orders of events are left. [PATTERNS](PATTERNS.md#statements).

**5. Free motion sees whether light cones are bent.** Among smooth spacetimes of $d\ge2$ space
dimensions flat spacetime allows the least. Any other that allows no more is conformally flat,
and one or two fixed finite orders show the difference. So tides and gravitational waves are
visible. Steady acceleration, expansion and the density of matter are not, in small regions.
[MOTION](MOTION.md#size-and-extent), [TIDES](TIDES.md).

**6. Space comes from saying who stands still.** With free motion, flat spacetime and
hyperbolic space with time have the same outcomes. If a family of bodies in flat spacetime is
called still, and signals take equal times both ways, it finds Euclidean or hyperbolic space
and nothing else. If the two directions may differ, there are four kinds. [STILL](STILL.md),
[FLOW](FLOW.md), [WIND](WIND.md).

**7. Flat space has laws, but no short list of prohibitions.** No finite list of forbidden
patterns gives flat space, at rest or in motion. [FLAT](FLAT.md). Laws that ask for more parts
or more events do: at rest by [sharing places](SHARE.md) and
[listening at any time](SPREAD.md), in motion by [counting events](COUNT.md). One sentence
about "before" [suffices](AXIOMS.md) if it may speak about all events at once.

**8. Deciding is as hard as real algebra from two dimensions on.** Whether a finite pattern
occurs in some world is quick to decide. For a given finite order the same is true of free
motion on a line. In a plane, in space and beyond, at rest or in motion, the question is
complete for the existential theory of the reals. [HARDNESS](HARDNESS.md).

## What no program sees

| Hidden | It shows only if |
|---|---|
| how the clocks are set and how fast they run | we know that the parts are at rest. Then their pace is steady, and only the setting is hidden |
| the size of the whole arrangement | something of known size takes part |
| that two bodies move relative to each other | a [third one](CLOSURE.md#how-many-flashes-show-motion) takes part |
| that flat spacetime goes on for ever | an [infinite experiment](DIAMOND.md) is allowed |
| that a missing signal will never arrive | never, in a [finite outcome](TRIPLES.md#statements) |
| the density of matter, in a small region | we know that the parts are at rest |

## What is known and what is new

Known: causal order fixes a spacetime up to a local factor (Zeeman, Malament, Hawking, King
and McCarthy), light signals as the basis of geometry (Robb, Walker, Schutz), finite
configurations as invariants of a space (Gromov), sphere orders (Brightwell and Winkler),
spacetimes tested by finitely many light signals (Nenashev and Baranovskii), and hardness of
the underlying problems of geometry (Peters, Cardinal, and others). See [PRIOR](PRIOR.md).

New as far as searches show: that memory operations reach exactly these invariants, the six
laws and that they suffice, the laws of flat space, strict finite tests in place of exact
coincidences, and the four kinds of still people. Not finding a statement does not make it
new.

## What is left

**Questions that belong to the core.**

1. *Do short rules describe free motion in flat space for $d\ge2$?* A short rule forbids a
   pattern or asks for a bounded number of further events. On a line they [suffice](LINE.md).
   Once rest is assumed they suffice [in every dimension](SHARE.md#statements). For free
   motion with $d\ge2$ all known laws count without bound, use a new word, or speak of all
   events at once. One forbidden pattern from TIDES already excludes every smooth
   spacetime of the same dimension, for $d\ge3$, that is not conformally flat.
2. *When do two curved spacetimes have the same outcomes?* Statement 5 answers this when one
   is flat. In general the answer must allow for limits, since every spacetime contains the
   outcomes of [the plane waves along its light rays](TIDES.md#what-follows).
3. *Do three moving bodies in flat spacetime do everything that three bodies do in any world?*
   Two do. For bodies on a line three do as well. This asks whether every finite order covered
   by three chains is [a sphere order](TRIPLES.md#not-settled).
4. *Is possibility on a line hard for NP?*

**Details.** The [exact sizes](TABLE.md) of the shortest programs, some borderline cases for
three accelerating bodies, and which shapes a hidden interior rules out. They can be settled
one at a time and would not change the statements above.

So the framework is complete in this sense: we know what programs see, which worlds there are,
when two of them look alike in terms of patterns, and how hard it is to decide. What is left
are four precise questions about particular worlds.

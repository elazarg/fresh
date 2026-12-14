# What must physics supply for computation?

There is no established necessary-and-sufficient list of
properties of the actual universe. One can separate three
questions about effective computation.

1. Can a uniform family of physical experiments implement
   arbitrary finite programs with enough reliable storage?
2. Can a program reproduce every discrete answer those
   experiments reliably report?
3. How much time, space and precision would that reproduction
   need?

The first two address computability. The third can remain hard
even after both have been answered in a model. Talk of arbitrarily
large inputs already involves a scaling assumption. Observing
one finite machine cannot establish it.

A separate question comes first when deciding what counts as
the same computation. Which relationships with untouched systems
must a replacement preserve? [A sealed notebook](what-is-returned.md)
gives a finite experiment where the answer changes the time needed.

## A sufficient condition involving only readable outcomes

Consider a uniform effective preparation procedure on inputs
$x$. A run may produce one irreversible report, YES or NO.
For each finite observation time $t$ and either report, suppose
we can generate increasing rational lower bounds converging to
the probability of that report **by** $t$, uniformly in $x,t$.
Assume the probability of eventually reporting the correct bit
is strictly greater than half on every input.

Then a Turing program can decide that bit. At stage $m$, advance
the bounds for both reports and all integer times through $m$.
Return the first whose lower bound exceeds one half. The reports
are mutually exclusive, so this is safe. Probabilities of the
correct report by time $t$ increase to the eventual probability,
so some finite stage succeeds. No known uniform margin above
half, bound on waiting time or complete microscopic simulation
is needed.

This elementary implication is conditional. It isolates what
one needs to justify from a physical theory. It does not deduce
the effective bounds from locality.

## What locality contributes

Bounded propagation can restrict the influences on a finite
observation to a finite region. To turn that fact into a
simulation one needs control over the information in that region,
the initial conditions and the update laws. Locality alone also
allows a lattice on which nothing ever changes.

[Arrighi and Dowek](https://arxiv.org/pdf/1102.1612)
give precise sufficient conditions in discrete models. Their
presentation of Gandy's theorem uses spatial and temporal
homogeneity, bounded information density, bounded propagation
and a quiescent exterior. Their quantum model uses a finite
local dimension, unitary evolution and restrictions on the
scalars, including a finite extension of the rationals. These
are assumptions of the theorem. They do not by themselves
describe continuous spacetime.

The converse engineering problem is to compose reliable operations
at growing scale. For a concrete positive example,
[Aharonov and Ben-Or](https://arxiv.org/abs/quant-ph/9906129)
prove a fault-tolerance threshold under their noise assumptions
even for one-dimensional nearest-neighbor quantum computers.
That is an example of why local interactions can support
universal computation. It gives no unconditional guarantee
about the resources physically available in our universe.

## What MIP* = RE changes

[Ji, Natarajan, Vidick, Wright and Yuen](https://arxiv.org/pdf/2001.04383#page=11)
give a reduction from halting to a two-player nonlocal game.
The players may share entanglement but cannot communicate
during play. In the halting case the supremum winning probability
over finite-dimensional strategies is one. Otherwise it is at
most one half.

A halting instance therefore has a **finite** strategy winning
with probability above $3/4$. There is no computable bound
depending on the game description length that suffices for the
local dimensions of such witnesses on all halting instances.
For fixed finite dimension the threshold question is effective.
Write the state and local measurement operators in real and
imaginary coordinates. Positivity can be expressed by matrix
factorization, normalization and measurement completeness by
polynomial equalities, and the success criterion by a polynomial
inequality for the rational games in the reduction. This is
an instance of the [decidable existential theory of the reals](https://arxiv.org/abs/2407.18006).
A computable dimension bound would therefore decide halting.

The distinction is between the output of a specified procedure
and a supremum over all procedures that could be supplied.
A nonhalting instance offers no general finite stopping criterion
for that search. Nothing in this statement licenses treating the
optimal players as a device one can prepare uniformly. The
noncommunication rule also differs from the finite propagation
hypothesis used in local dynamics.

## A useful contrast within this project

Both statements involve a worst case over experiments. For
[finite deterministic device replacement](structural-complexity/online.md)
we can construct a finite client attaining the worst extra
cost, with an explicit bound on the number of external bits.
The bound is part of what makes the comparison decidable.
Having finite witnesses whenever a property holds is weaker
than having an effective bound on the search for them.

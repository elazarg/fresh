# Many questions at one cut, or one question at many cuts?

[Reuse theorem](reuse.md) · [Path formula](reuse-paths.md) · [General results](../GENERAL.md)

## ER143 · A single stream can realize both prices

Run the machine **once**. On a fixed word request up to $A$
ordinary prefix reports. At up to $B$ additional times ask for the
entire residual state of the minimal DFA. Take $1\le B\le A\le n$.
Readers know the program, time and machine state. Reads have no
side effects and the machine receives no warning of a request.
All requested answers must hold together with error at most
$\epsilon\le1/2$.

Why ask for a state? At a cut we might want to know which of
a set of possible continuations would lead to acceptance. The
residual answers **every such question at once**. Conversely,
a fixed finite set of suffixes determines the residual. Pick one
distinguishing suffix per pair of states in the minimal DFA.
The cost of computing the readout is free, as elsewhere in this
model. The suffixes are tests made by the reader. They are never
fed to the running machine.

The lower bound of [ER136](reuse.md#er136--a-lower-bound-for-arbitrary-regular-languages)
and the matching formula of [ER137](reuse-paths.md) on its ordered
class both hold with prices
$$
                T=\min(n,A/\epsilon),\qquad
                U=\min(n,B/\epsilon)
$$
in place of $T,B$ there. In particular the ordered width is
$\Theta_L(\max_P T^{v(P)}U^{s(P)})$.

**Lower bound.** Use the same main words as ER136. At delay cuts
make ordinary observations. At silent crossing cuts observe the
residual directly, distinguishing $q$ from $s$. For small error
the same union argument allows $\lfloor1/(2\epsilon)\rfloor$
times the observations at success at least half. Choose the small
constant for phase lengths so that the two observation budgets
both fit. All the observations are now on the same trajectory.
The last differing phase and inversion give the identical count.

**Upper bound.** Use the ER137 construction with the new prices.
At an extra observation report the estimated label. If $U=n$ the
exact construction suffices. Otherwise the probability of a wrong
label with preceding checkpoints correct is bounded by $2D/(CU)$
at **each** of the $B$ specified times, by the point-mass estimate
in that proof. These terms sum to at most $2D\epsilon/C$. The
checkpoint errors still cost at most $2D^2/(CU)$. Ordinary errors
cost at most $AD/(CT)$ if $T<n$ and $2D/(C^2 n)$ otherwise.
Increasing the constant $C$ if needed gives the bound.

**Where does replay add power?** A program meeting the replay
requirement at $(a,b)$ can answer $A=ab$ ordinary questions on one
word by grouping the times. With a constant factor more runs it can
also report the residual at $B=b$ cuts. At each cut simulate the
fixed distinguishing suffixes from the current state in the readout,
using the program for a horizon longer by their maximum length.
All these simulations are prefixes of at most $O_L(b)$ additional
runs. In this direction the single-stream problem is always at most
as hard up to the indicated budget changes. The ordered theorem
gives matching width orders. [Two reused fork runs](shared-seed.md)
show why the converse is delicate outside that class.

### A separation with the same stream and the same number of tests

Fix constant error and monitor whether all five event types have
appeared, with blanks. Require the ordinary bit at every tick.
At one chosen cut ask $n$ suffix questions, or ask one suffix
question at each of $n$ cuts.

* The first contract costs $\Theta(n)$ states. Even the entire
  residual at that one cut fits.
* The second contract costs $\Theta(n^5)$ states. For necessity
  take the five phases of the lower bound. Just before each possible
  introduction of event $i$ ask whether appending all other types
  would suffice. This tests membership of $i$ in the current set
  with a single answer. The cuts are distinct because each phase
  has a separate range of slots. The exact monitor suffices.

Both widths concern one pass. Even the list of possible suffixes
in the second contract has only five members.

## ER144 · When is a different history essential?

For the class of ER137, $a$ observations on each of $b$ runs have
the same order of cost as $ab$ ordinary observations and $b$
residual observations on one run, capping both counts at $n$.
This is a statement for the same error budget. Does another history
ever cost strictly more?

**Yes, already for three fork copies.** At success $19/25$ the
one-run coefficient is 3. Two residual observations add only
constant bits. Run the simultaneous program at a slightly higher
success below $7/8$, and in parallel use the individual bounded-space
sketch with small fixed error at each observation. The sketch can
recover the whole residual by simulating the finite distinguishing
suffixes and union bounding. Two replays with the same program have
coefficient 4 by ER141. Even two independent starts cost coefficient
3 here.

## ER145 · Two reuses test stability under amplification

Assume one requested answer costs bounded space at every fixed
positive error, the class of ER102. Write $V(\alpha)$ for width to
report throughout a single run at success $\alpha$, $R_b(\alpha)$
for $b$ replays, and $U_b(\alpha)$ for one run plus $b$ residual
observations. All are functions of $n$. Compare up to constant
factors depending on the task and fixed parameters.

The following properties are equivalent.

1. $R_2(\alpha)=O(U_2(\alpha))$ at every fixed $1/2<\alpha<1$.
2. The order of $V(\alpha)$ is the same at all such $\alpha$.
3. At all such $\alpha$ and every fixed positive integer $b$,
   $R_b(\alpha)$, $U_b(\alpha)$ and $V(\alpha)$ have the same order.

For any $\alpha<\beta<1$, the sketch argument above gives
$V(\alpha)\le U_b(\alpha)=O(V(\beta))$. By ER135,
property 1 thus implies $V(\sqrt\alpha)=O(V(\beta))$ whenever
$\alpha<\beta<\sqrt\alpha$. These open intervals cover $(1/2,1)$.
By monotonicity all points of each interval have the same width
order. On a connected interval a locally constant equivalence class
is constant, proving 2. Equivalently cover the compact segment between
two targets by finitely many overlapping intervals. Property 2 gives
3 by the same sketch argument and the union bound. Property 3
immediately implies 1.

## ER146 · What decides stability?

[ER151–153](prediction-trees.md) give a finite decision procedure
for a recognizable subclass, and ER154 shows that stability can
fail under intersection even on binary inputs.

Is there a finite test on the minimal DFA for the equivalent
properties of ER145? The ordered class passes and the fork products
with at least two copies fail. Can stability be decided without
computing every threshold of the success curve?

[Research priorities](../FRONTIERS.md)

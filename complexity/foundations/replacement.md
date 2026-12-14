# What would it take to notice a replacement?

[Theory and scope](README.md) · [The borrowed strip](../what-is-returned.md) · [Finite checks](check_replacement.py)

[An experiment outside this model](class-readers.md) has no
access to arbitrary control operations. Unlimited solo calls can
miss a difference detected by one call to a reference component.

I can turn the knobs of a machine and read a lamp. I can reverse my
knob settings. I have no way to initialize a specified internal state.
You replace a component. If there is *any* way to tell, how complicated
an experiment do I need?

Here is one answer with a surprising restriction. Under the assumptions
below, the minimum number of lamp readings is **always even**. A single
use of the suspect component with half the readings on either side is
optimal. This holds even if the competing experiment can reuse it and
respond to everything it sees.

The central claim is about which transformations the knobs can implement.
Dropping that assumption makes even deterministic, reversible components
require arbitrarily many readings.

## The apparatus

* A finite set $X$ of possible physical configurations. There are no
  designated registers. A run starts in a hidden configuration drawn
  from a fixed, full-support distribution $p$.
* A finite group $G$ of available reversible controls on $X$. The
  preparation is invariant under every control, as for uniform $p$.
  Products and inverses can take arbitrarily long. Only readings are
  counted.
* A binary, repeatable reader $b$ that does not disturb the configuration.
  In particular, apply $g$, read, undo $g$ measures $b_g(x)=b(gx)$
  without net disturbance.
* The component under test implements a fixed probability mixture of
  controls in $G$. Each call samples independently of the apparatus,
  its past and the experimenter. Its action on the configuration persists.
  It has no other state.
* A context is any finite experiment built from controls, readings,
  calls and classical decisions, possibly randomized. There is no other
  access to the preparation or the random choices of the component.
  Two components are interchangeable if every such context has the same
  transcript law with either component.

A distinction means different probabilities. It can be arbitrarily
small. The count is the maximum readings per run, **not** a bound on
the trials needed to detect the difference statistically. All the finite
tests below can use rational probabilities and exact arithmetic.

## States and transformations from experiments

Define $Y$ to be the set of distinct response strings
$y(x)=(b_g(x))_{g\in G}$. A control permutes these strings, since
$b_h(gx)=b_{hg}(x)$. Configurations with the same string stay together
under any given control. The preparation induces a positive invariant
law $\pi$ on $Y$. We can learn the current string in principle by
measuring all the $b_g$ on the same configuration.

Represent a component by its transition matrix $K$ on $Y$, with
$Kf(y)=\mathbb E[f(Y')\mid Y=y]$. Two such matrices compose by
multiplication in execution order. At a read with specified answer,
insert a diagonal matrix selecting the corresponding states. Summing
over branches gives the law of any feedback experiment.

Thus equal matrices guarantee interchangeability. Conversely, reading
the full response string before and after one call gives joint law
$\pi(y)K(y,z)$, which determines $K$. Equality of these matrices is
**exactly** interchangeability. This also makes $Y$ a minimal
deterministic state description for all control and read experiments
started at individual configurations. Distinct strings already differ
on one controlled reading.

The complete matrix is usually excessive for predicting short
experiments. Let $V_j$ be the span over the reals of products of at
most $j$ of the bits $b_g$, viewed as functions on $Y$. Include the
empty product $1$. Using complements gives the same space. These are
the linear combinations of events determined by at most $j$ controlled
readings. Their union is all functions on $Y$, since products of bits
and complements can single out each string.

Every control permutes the list of bits. Consequently every $V_j$ is
invariant under each candidate matrix and also under its adjoint in
the inner product weighted by $\pi$. Indeed, the adjoint of a control
is its inverse. A reading with its answer specified multiplies by a
bit or its complement, taking $V_j$ into $V_{j+1}$.

## The even law

**Theorem.** For two distinguishable components let $k$ be the first
$j$ such that $D=K-L$ acts nontrivially on $V_j$. The exact minimum
number of readings is $2k$. One call with $k$ fixed readings before
and $k$ fixed readings after suffices.

**Attainment.** Choose a product $v$ of at most $k$ bits with $Dv\ne0$.
As $Dv\in V_k$, some product $u$ of at most $k$ bits has
$\langle u,Dv\rangle_\pi\ne0$. This is precisely the difference in
probability of seeing all ones when measuring the factors of $u$
before and the factors of $v$ after one call. Each controlled reading
restores the apparatus.

**Lower bound.** $D$ kills $V_{k-1}$ by definition. $D^*$ kills it too,
because $D^*V_{k-1}\subseteq V_{k-1}$ and for $u,v$ in this space
$\langle D^*u,v\rangle_\pi=\langle u,Dv\rangle_\pi=0$.

Fix the experimenter's random choices and one transcript. Its
probability is $\langle 1,T_1\cdots T_m1\rangle_\pi$, with one
matrix per operation on that branch. Replace the calls one at a time.
Each change is

$$
  \langle 1,P D S1\rangle_\pi
  =\langle P^*1,D S1\rangle_\pi .
$$

If the prefix $P$ contains $r$ readings and the suffix $S$ contains
$s$, then $P^*1\in V_r$ and $S1\in V_s$. With fewer than $2k$ readings
one of these degrees is below $k$. The change vanishes. This argument
applies separately on every branch and survives averaging over decisions.

**What composes.** Keeping only the action on $V_j$ suffices under
arbitrary sequences of controls and calls with no intervening reads.
It also predicts all experiments with fewer than $2j+2$ readings in
total, by the theorem. Reading the machine is a physical intervention
on the joint system of machine and observer, even when the machine
itself stays put. Conditioning on what the observer learned can bring
a previously invisible difference into play.

**A finite test for the hardware.** Let $\mathcal A$ be the real
linear span of the control matrices on $Y$. For each $j$ compute the
rank of $A\mapsto A|_{V_j}$ on $\mathcal A$. The first $j$ where the
rank is $\dim\mathcal A$ gives the maximum $k$ over distinguishable
pairs, taking the maximum as zero if all pairs agree. For a deficient
rank, a nonzero linear combination in the kernel kills constants, so
its coefficients sum to zero. Separating positive and negative terms
and normalizing gives two mixtures agreeing through degree $j$ and
differing on $Y$. Everything here is a finite span calculation. The
size of that calculation may be prohibitive.

## How many readings can be needed?

Suppose each candidate can produce at most $s$ distinct output strings
for any fixed input string. This is a conditional support bound for a
**single** call. Given a history and the actual current string, the
same kernel still applies. A posterior mixture over unknown current
strings, or a product of many calls, can have much larger support.

**Corollary.** Every distinguishable pair satisfies

$$
       k\le \left\lfloor\log_2\min(|Y|,2s)\right\rfloor .
$$

Take a nonzero row of $D$. Its support has at most $\min(|Y|,2s)$
strings. As long as there is more than one, choose a bit splitting
these strings and keep the smaller nonempty side. After at most the
displayed number of steps one string remains. The product of the chosen
bits or complements isolates that string on the support, hence $D$
acts nontrivially on it.

In particular, for deterministic components **one reading before and
one after suffice**, irrespective of the number of configurations.

**Sharp family.** Use $n$ uniformly random bits. The controls permute
positions and flip arbitrary subsets. The lamp reads position one.
Components add a uniformly random even or odd parity mask, respectively,
by XOR. Their row supports each have $2^{n-1}$ points. Here $V_j$ is
the space of multilinear polynomials of degree at most $j$ in the bits.
Every proper subset of mask positions is uniform under either law, so
the matrices agree through degree $n-1$. Reading all bits before and
after detects the mask parity perfectly. Even unlimited adaptive calls
need $2n$ readings. Taking $n=1+\lfloor\log_2 s\rfloor$ attains the
worst case for every support cap $s$ with sufficiently many states.

## New readings without new states

Allow a bank of binary lamps, charging one reading of one lamp
at a time. All proofs above work with the union of their translated
bits. Apply this to the [switches and lamps](parts.md) with a
different preparation. The initial $n$ hidden bits are uniformly
random, controls toggle any subset, and the lamp rows $h_i$ of a
binary matrix $H$ report $h_i\cdot x$. Then $Y$ can be identified
with $\operatorname{im} H$. For a random toggle mask $z$, the
matrix on $Y$ adds $Hz$.

**Exact formula.** For each vector $u$ in the row span of $H$ let
$w(u)$ be the smallest number of rows summing to $u$. The worst
case minimum reading count over distinguishable pairs is

$$
                      2\max_u w(u).
$$

The maximum is also the covering radius of $\ker H^\top$ since
$w(u)$ is the least Hamming weight in the fiber $H^\top a=u$.

To prove the formula use the signs $\chi_u(x)=(-1)^{u\cdot x}$.
They are well defined on $Y$ for $u$ in the row span and mutually
orthogonal under the uniform law. The lamp signs and constants
span the same functions as the lamp bits and constants. Products
of signs add indices. Thus $V_j$ spans exactly the signs with
$w(u)\le j$. Each is an eigenfunction of a random toggle, with
eigenvalue $\mathbb E[\chi_u(z)]$. For any nonzero $u$ we can
make the two matrices differ on that sign alone by choosing $z$
uniformly subject to $u\cdot z=0$ or $1$, respectively. This proves
attainment by the even law. With no nonzero row all components agree.

Adding a row independent of the old ones increases the worst case by
exactly two readings, since every sum outside the old span needs the
new row. Adding a dependent row leaves all predictive states, control
actions and the finest split unchanged. It can still lower the reading
threshold. Starting with individual bit lamps, adding all parities
reduces it from $2n$ to two.

There is a concrete version with **only local pairs**. Keep all single
bit lamps and add the XOR of endpoint bits for each edge of a graph
$E$. If $\nu(E)$ is its maximum matching size, the worst case is now
$2(n-\nu(E))$. For the upper bound, pair the vertices of a maximum
matching. On each pair any subset is covered by at most one available
row, as is each unpaired vertex. For the lower bound, any sum realizing
the all-ones vector must cover all vertices. In the graph of selected
edge rows a component of $q\ge2$ vertices uses at least $q-1$ rows,
and an isolated vertex needs a singleton row. There are at most
$\nu(E)$ nonsingleton components since we can take an edge from each.

Thus even the full catalogue of states and control actions, with its
partition into independent registers, leaves out something physical.
Wiring an existing calculation directly to a lamp can change which
replacements are easy to detect.

## When the controls are incomplete

Retain the same uniform bits, controls and reader. For even $n\ge4$
allow a component outside the control family. Compare the two
deterministic reversible maps, with $a=0,1$,

$$
  F_a(x)=x\oplus(\operatorname{parity}(x)\oplus a)\,1^n.
$$

Each is its own inverse because complementing all $n$ bits leaves
parity unchanged. Yet the exact number of readings is **$n$**.

Indeed, fix a transcript. At any point each coordinate has the form

$$
 x_{\sigma(i)}\oplus c_i
   \oplus t(\operatorname{parity}(x)\oplus a),
$$

where $\sigma,c$ depend only on preceding operations and $t$ is the
parity of the call count. This follows inductively since the current
parity is the original parity XOR the parity of $c$. If fewer than
$n$ positions were read, some original index never occurred as the
explicit $\sigma(i)$ term in a reading. Flip that input bit and change
$a$. This pairs the two sets of inputs giving the transcript,
bijectively and with equal probability. Conversely, read positions
$2$ through $n$ before one call and position one after it. Their XOR
is $a$.

All the hidden states here were already individually distinguishable
with the trusted controls. What failed was closure of the **observable
functions**. A one-bit reading after $F_a$ can depend on the parity of
$n-1$ input bits. To see how badly a short comparison can mislead, both
maps have exactly the same one-before, one-after statistics for a single call as adding
a fresh uniform mask. Passing these short tests cannot certify the
assumptions that make them conclusive.

## Ways to reject the model

* A biased starting bit and the controls identity and flip give a
  one-reading distinction. A verified odd threshold rejects the joint
  assumptions of the even law.
* Reusing one fair flip decision forever has the same single-call
  channel as drawing afresh. Two calls cancel exactly under reuse.
  Under renewal they restore the original bit only half the time.
  Before and after readings suffice to expose the hidden memory.
* For the support bound, a failure to distinguish by the stated
  threshold followed by a successful longer experiment contradicts
  at least one assumption. A finite batch of noisy observations
  cannot by itself certify equality of all the short-test laws.

This theory takes a means of control and a repeatable reader as
physical inputs. It derives which configurations may be identified,
and which actions can replace one another. It assumes a temporal
boundary at each call and rules out shared hidden memory across it.
A device that challenges those assumptions needs a larger description.

## Background and review status

The use of action-dependent tests to define state has a substantial
history. See [Littman, Sutton and Singh on predictive representations](https://papers.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf).
The bit-isolation step is the elementary short identification argument
from the [population recovery literature, especially Section 4 of Wigderson and Yehudayoff](https://www.math.ias.edu/~avi/PUBLICATIONS/WigdersonYe_ML2016.pdf#page=21).
The precise claims to review here are the two-sided reading threshold,
its survival under adaptive reuse, and the failure with external
reversible components. These are proof drafts with no priority claim.
[The script](check_replacement.py) checks small instances.

# Can adding a sensor destroy the independence of two controls?

[Theory and scope](README.md) · [The notebook](../what-is-returned.md) · [Finite checks](check_parts.py)

Four switches toggle four hidden bits $a,b,c,d$ from zero.
Start with two lamps displaying $a+b$ and $c+d$ modulo two.
The entire observable history can be simulated with two separate
bits. One handles $a,b$ and the other $c,d$.

Add a lamp displaying $a+c$. Now **no** partition of the switches
into two nonempty groups can run the smallest exact simulation
on separate registers. Add a fourth lamp displaying $a$.
Now all four switches can have separate registers.

No switch, wire or original lamp changed. Can this reversal happen
arbitrarily often, even with local sensors? Below we give a sharp
threshold in the number of bits each sensor can inspect.

## What counts as separation?

Start with a repeatable preparation, a finite set of named controls
and deterministic readings after any word of controls. Suppose a
finite deterministic machine with total transitions implements the
experiment. We do not assume a decomposition of its state space.

Two histories are equivalent if appending **any same future word**,
including the empty word, gives the same readings. The equivalence
classes are the predictive states. Appending a control acts on the
classes. Any exact deterministic simulator must distinguish inequivalent
histories, and the classes themselves suffice. This is ordinary finite
automaton minimization.

A partition of the control labels works if the predictive state space
is a full Cartesian product, one factor per block, with each control
changing only its own factor by a function of that factor alone.
The lamps may compute joint functions of the factors. Two controls
are *separate* if some working partition puts them in different blocks.
A control is active if its transition differs from the identity.

The minimum-state condition matters. In the four-switch example
the original physical four bits always suffice to simulate the device.
With three lamps, a simulation on exactly eight reachable states
cannot keep the controls separate. This is a prediction about what
a designer **loses by compression**. It says nothing about the
switches mechanically influencing one another.

## Recovering the factors from experiments

Write $[w]$ for the state after word $w$ and $w|_B$ for the word
with all controls outside block $B$ deleted. A partition works
exactly when both tests pass.

1. Controls in distinct blocks commute on all predictive states.
2. For every block $B$, if $[u]=[v]$ then $[u|_B]=[v|_B]$.

**Proof.** Both follow by running separate registers. Conversely,
send $[w]$ to the tuple of $[w|_B]$, well defined by test 2.
Every combination of block histories is reachable by concatenation.
To see injectivity, use commutation to collect each word into
blocks. For any one block, commute it to the front and replace its
word by another with the same state from preparation. The full
state is unchanged since the remaining suffix is identical.
Repeat for the other blocks. Finally, each control updates just
its own entry, as required. The tuple also recovers the factors
up to the names chosen for individual states.

Intersecting two working partitions gives another working partition.
A pair separated in the finer partition was separated in at least
one old partition. Deletion to a block intersection is successive
deletion to the old blocks. Thus there is a unique finest partition.
This is a special case of classical [disjoint factorization of
labelled transition systems, Devillers, §3](https://fi.episciences.org/8859/pdf#page=7).
The deletion test gives a short proof in this setting.

**How to falsify a split.** Exhibit a prefix, two controls and
a suffix witnessing order dependence. Or exhibit two equivalent
histories whose projections become distinguishable by some suffix.
In the three-lamp example pressing all four switches once has the
same effect as doing nothing. No nonempty proper subset does.
Deleting the controls outside any proposed block exposes the failure.

**How much access is needed?** With a known upper bound $N$ on
reachable physical states and reset, exhaustive trials of length
at most $2N-1$ suffice. Predictive equality is decided by suffixes
of length at most $N-1$. Refining the partition by immediate readings
one step at a time strictly increases the number of classes until
stable. Histories of length at most $N-1$ reach every class, and
one extra control recovers the transition table. For test 2 choose
one access word per state including the empty word for the initial
state. Check each access word extended by one control against the
access word for its destination, after deletion. Induction on word
length gives the full test. This is a finite protocol and can be
expensive. Without a bound, a hidden counter can wait beyond every
tested word before revealing a new distinction.

### What if the simulator can keep extra state?

Fix a partition. If test 1 fails, no amount of state will make
that partition work. Independent transitions commute in every
simulator and hence on its predictive quotient. Otherwise let
$Q_B$ consist of the predictive states reachable from preparation
using only buttons in block $B$. The minimum number of reachable
states in any exact simulator using those independent registers is

$$
                         \prod_B |Q_B|.
$$

Each block needs at least $|Q_B|$ local choices,
because restricting histories to that block holds
all other factors fixed. All combinations must be reachable.
Conversely keep one state from $Q_B$ per block and update it
independently. To decode the tuple choose any representative
word for each entry, concatenate the words and read the result.
The commutation argument above shows the answer is independent
of representatives and matches the original readings. This works
even when test 2 fails. The extra states remember **which block
did what** when distinct tuples became indistinguishable.

For the three-lamp device, separating the rows $\{a,b\}$ and
$\{c,d\}$ needs $4\cdot4=16$ states. Either row on its own
can produce four distinct lamp patterns. Together the lamps
have just eight patterns, each predicting all future readings
because the measurements are linear. The extra bit buys a
specific freedom in the design.

## How often can more observations reverse the answer?

Keep the controls and preparation fixed. Retain all old readings as
new ones are added. Assume all controls permute the $N$ reachable
physical states. Fix two initially separate, active controls.

**Bound.** Their status can change at most $\lfloor\log_2 N\rfloor-2$
times. For $N=2^{2k}$ this is attained even with one-site bit flips
and binary lamps.

**Proof.** Each new predictive partition refines the previous one.
Every permutation control permutes the predictive classes, since
its inverse is a positive power. The action is transitive because
every state is reachable from preparation. Thus each old class
contains the same number of new classes. Every strict refinement
at least doubles the number of classes. A change in the answer
requires a strict refinement, and the two active factors initially
need at least four states.

For the construction and the local bound below, suppose the buttons
are independent flips of $n$ physical bits. Write $F(x)$ for all
current readings. The set of invisible changes is the binary
subspace

$$
 K=\{z:F(x+z)=F(x)\text{ for all }x\}.
$$

Two configurations are predictively equivalent precisely when their
difference lies in $K$, since future words realize every translation.
Test 1 holds automatically. Test 2 asks whether projecting any vector
of $K$ onto one block, setting all other coordinates to zero, leaves
it in $K$. Thus a support-minimal nonzero invisible change forces all
its buttons into one block. This suffices too. Any invisible change
is a sum of minimal ones supported inside it, by successively
subtracting a minimal support and reducing the size. For linear
readings this is the usual [circuit description of matroid
components](https://www.mimuw.edu.pl/~athos/matroidcourse/lecturenotes.pdf#page=21).

Take two rows $x_1,\ldots,x_k$ and $y_1,\ldots,y_k$.
Initially read each row parity. Track buttons $x_k,y_k$.
For $i=1,\ldots,k-1$, add the following two lamps in order.

1. $x_i+y_i$. The simultaneous flips of $x_i,x_k,y_i,y_k$
   are invisible. Within that set the row parities require both
   flips or neither in each row. The new lamp ties the two choices
   together. The four flips form a minimal invisible change, so
   $x_k,y_k$ are inseparable.
2. $x_i$. Now any invisible change fixes both $x_i$ and $y_i$.
   Every completed pair of lamps imposes only separate constraints
   on each row. The two rows again give a product.

This gives $2k-2$ changes. The four-switch example is $k=2$.

## A threshold for local sensors

**Claim.** With the independent bit flips just described, if **every**
sensor including those present initially reads at most two bits, the
status of any fixed pair can change at most twice. This is sharp.
Allow three bits per sensor and there are examples on $4k-2$ bits
with $2k-2$ changes. They fit on a line with every sensor supported
inside five consecutive sites. The upper bound allows arbitrary
sensor functions. The construction uses only parity.

**Two bits.** A sensor constrains the invisible change on its input
sites to a subspace of $\mathbb F_2^2$ or $\mathbb F_2$. Every such
subspace is specified by some combination of equations $z_i=0$ and
$z_i=z_j$. Collect the equalities into connected components.
A component containing a forced zero is entirely fixed. Each
remaining component can independently change all of its bits
together. These free components are exactly the minimal nonempty
invisible supports. Fixed sites give singleton factors.

Adding sensors can join free components or fix them entirely.
A fixed site stays fixed forever. Thus after two distinct sites
first belong to the same free component, they stay inseparable
until both become fixed, at which point they remain separate.
The four-switch experiment attains two changes.

**Three bits.** Keep the two rows of the preceding construction.
Add physical bits $u_1,\ldots,u_{k-1}$ and $v_1,\ldots,v_{k-1}$,
each with its own flip button. Use endpoint constants
$u_0=u_k=v_0=v_k=0$. Replace the two long initial parity readings by

$$
 u_{j-1}+x_j+u_j,\qquad v_{j-1}+y_j+v_j
 \qquad (1\le j\le k).
$$

Use the same additional lamps $x_i+y_i$ and $x_i$ in the same order.
The initial sensors separate by rows. After each completed pair
of additions, the rows still separate. After only the first lamp
of pair $i$, the following is a minimal invisible support.

$$
 \{x_i,u_i,\ldots,u_{k-1},x_k\}
 \ \cup\
 \{y_i,v_i,\ldots,v_{k-1},y_k\}.
$$

Indeed each initial sensor meeting this support touches exactly
two selected sites. Invisibility requires flipping both or neither,
propagating all the way along each row. The new lamp requires
matching choices between rows. Earlier lamps miss the support.

Order the physical bits $x_1,y_1,u_1,v_1,x_2,y_2,u_2,v_2,\ldots,x_k,y_k$.
The sensors have the claimed range. The first new sensor merges the
factors of two buttons arbitrarily far from it. There is no rapid
signal to those buttons. The statement concerns a designer with
access to *all* readings across experiments. Collecting those
readings and constructing the simulation have separate costs.

## What the reconstruction leaves open

The controls themselves were given. Treating every composite
operation as another primitive label can destroy the split.
Two independent flips with full readout admit separate registers.
Naming their simultaneous flip as a third button gives a minimal
invisible relation among the three button presses. No split of the
three labels works, although every operation was already available
as a word. The intended application must say which interventions
must stay indivisible, what readings must survive, and whether a
joint decoder is allowed.

[The deadline experiment](deadlines.md) drops the named buttons
and asks about independent operation at a common deadline instead.
The two meanings of independence can give different answers.

The physical assumption of separate bit flips enters the two
constructions and the local threshold. The reconstruction test
and the doubling bound use no bit coordinates. A useful next
question is how many changes remain possible on a line when
every sensor fits inside **three** consecutive sites. The present
construction uses five.

[Replay](check_parts.py) compares the deletion test with direct
product enumeration on all 31,933 reachable rooted tables on up
to four states with two ordered controls and a fixed root. It
computes the lamp examples from their readings through ten bits
and exhausts two-site sensor constraints on four bits. These are
finite checks on the arguments. Priority for the sensor results
is unassessed.

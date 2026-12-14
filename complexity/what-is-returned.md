# What has to come back unchanged?

[Physical computation](physical-computation.md) · [A ring experiment and proofs](erasure/one-record.md) · [Resources](RESOURCES.md)

**Follow-up.** [Four experiments](foundations/README.md) distinguish
a physical part, an interaction in a reading and a register of a
smallest simulator. [One more use](foundations/future.md) connects
the three on this ring.

**A second way to test the loan.** Keep a [noisy copy](foundations/noisy-return.md)
of each borrowed bit. Take notes about the returned data
before the copy arrives. A logarithmic note can force
linear time on the ring. If [the writer must work separately](foundations/private-addresses.md)
from the person holding the borrowed strip, square-root
time can suffice with the very same size note.

## Start with a disagreement that can be settled

I lend you a strip of memory filled with random bits. You do a
calculation, hand it back, and say it is just as I gave it to you.

I agree that the bits are still independent fair coins. I agree
that the *entire distribution* on the strip is unchanged. Give me
any experiment using the strip alone and I will predict exactly
the same statistics before and after your calculation.

I still have a complaint. Yesterday I wrote one bit in my notebook.
It agreed with a particular property of the strip. Will it still agree?

This is a physical question. I can bring the strip and notebook
together tomorrow and check. The notebook can have been sealed in
another room while your machine ran. Nothing about my act of keeping
a note needs to affect a single transition in your machine.

There are at least three perfectly sensible contracts for returning
the strip.

* Tomorrow I will use it as a fresh source of randomness.
* Tomorrow I will check it against my note.
* Tomorrow I may check any position against a full copy.

They require preservation of a distribution, a particular relation,
and an individual configuration, respectively. A physical process
can fulfill the first contract and break the other two.

There is an obvious objection. Of course asking for more can cost
more. So keep **exactly one bit** in either notebook. Give the
two notes the same distribution. Make each note independent of
everything you could learn by inspecting fewer than a third of
the strip. Even make the two notes the same Boolean formula up
to renaming locations. Now ask the same question.

## A difference in the world

Put the strip on a ring, alongside a second strip carrying data.
You have to shift the data clockwise one site and return what
you borrowed. The site labels belong to fixed readers. You may
apply local reversible operations. You cannot touch the notebook.

A trick works beautifully. Shift the borrowed bits counterclockwise
as the data move clockwise. The two moves together take two
layers of parallel local gates. The notebook owner sees exactly the old state
distribution on the returned strip.

In one experiment, divide the strip into three arcs. Take the
majority of the three bits at corresponding positions on the
arcs, then take the parity of these majorities. Write this one
bit down. A rotation permutes the triples, so the trick works.

In the other, reverse the correspondence within two long pieces
of the middle arc. The same trick breaks the record. Perhaps
a clever local transformation can repair it while moving the
data, using the data themselves as temporary storage.

[The calculation](erasure/one-record.md) rules this out. Even if
the gates know the two arrangements and can be different at every
site and time, the second contract takes time proportional to the
ring length. The conclusion survives a substantial chance of error.
Even the collection of reversible operations supported on any one
short interval that preserve the record agrees in the two cases.
Only the identity works on either borrowed strip in isolation.

What differs is a **collective motion**. In one arrangement the
strip can move as a whole without changing its relation to the
notebook. In the other, the local compensations needed at distant
places conflict. That is stronger than saying two tasks with the
same entropy can have different costs. It identifies a particular
operation that one physical arrangement admits and the other excludes.

## Can we discover the parts?

Suppose the experimenter has a way to recalculate the note.
Leave the rest of the strip alone, pick an interval of at most a
sixth of its length and try **every** possible setting there. Keep
the entire table of answers. Even that table has exactly the same
probability law in both arrangements. Each site in the interval
has two partners outside. Whether changing it flips the answer
depends on whether those partners disagree. Those disagreements
are independent fair coins. An untouched triple randomizes the
starting answer.

Now pick two sites anywhere. Read the answer with neither flipped,
the first flipped, the second flipped and both flipped. If the four
answers contain an odd number of ones, the sites belong to the
same triple. Otherwise they don't. This works on every initial
strip. [The calculation](erasure/one-record.md#what-experiment-reveals-the-arrangement)
takes one line.

So there are two ways to discover which pieces go together. Look
at the hardware to find which sites a gate can touch together.
Change the inputs in pairs to find which sites jointly affect the
record. The second experiment discovers a grouping that can span
the whole machine. Neither grouping in isolation explains the
difficulty. We need their **relative placement**. These extra
readings would have a physical cost and are available only to
the experimenter studying the device.

## Why I would put this before counting resources

A state description usually answers “What can I predict from this
alone?” For computation I also want to ask **“What could I replace
this with, while the rest of the world stays as it was?”**

Consider copying and moving a bit. On a blank destination the
receiver sees exactly the same bit in either case. The difference
becomes usable when the original location is touched again. The
same issue appears when a procedure is undone, when two clients
reuse a seed, or when a clock is borrowed to coordinate two actions.
To decide whether a step worked, one often has to include another
system that did nothing during the step.

Here is a deliberately small mathematical version. Fix a set of
possible joint preparations of a device and its surroundings.
Specify which future experiments count and which interventions
can be implemented. A proposed change of the device must work
under every admitted preparation with the **same surroundings**.
In the notebook experiment this gives the relation
$$
                 a\sim_R a' \quad\Longleftrightarrow\quad R(a)=R(a').
$$
A permissible return of the strip has to stay inside this relation.
If two records about the same strip must survive, intersect the
relations. If two successive steps each preserve the relation,
their composition does too. If only the final return is required,
intermediate steps may leave the relation and come back. Requiring
it after each gate would forbid the easy example as well.

There is an important asymmetry here. If I give you two finished
procedures, you can wire them together and predict the result by
composing their actions on the whole state. If I give you two
*requirements*, you have to find a single action that meets both.
For deterministic processes on the same fixed apparatus, write
$P_t$ for the set of transformations physically realizable in at
most $t$ layers and $C$ for the set satisfying a requirement.
With idle layers available,

$$
 P_{t+s}=\{g\circ f:f\in P_t,\ g\in P_s\}.
$$

Two simultaneous requirements are feasible when
$P_t\cap C_1\cap C_2$ is nonempty. Knowing the first time that
$P_t$ meets each $C_i$ separately discards the identity of the
actions that made the two answers possible.

We can try the intersection rule in the experiment. Keep two
notes, one for the even triples and one for the odd triples.
Either note alone leaves nearby bits free to move in both
arrangements. The two notes use disjoint bits and are statistically
independent. [Keeping both](erasure/one-record.md#er174--two-individually-easy-returns-can-conflict)
is still fast in the first arrangement. In the second it is slow,
because retaining both notes retains their parity.

Each solution uses the bits the other one has promised to protect.
The conflict appears when we try to find **one physical process**
that satisfies both.

The relation can itself lose essential structure. Both notebooks
partition the possible strips into two equal parts. An unrestricted
renaming turns one partition into the other. To get the physical
prediction, we had to retain **which coordinates a single operation
can reach together**. The partitions came with an actual placement
of their variables. This is why merely changing from entropy to a
full probability distribution or even an abstract partition does
not finish the job.

## Where the observer enters

A sufficiently inventive observer can label the successive states
of a clock with the successive stages of a calculation that has
already been performed elsewhere. The labels fit the recorded
history. Now change the problem halfway through. Which part of
the clock can receive the change, and what changes downstream?
If the observer has to solve the changed problem to supply new
labels, we have located some of the computation in the observer.

This is close to the causal implementation question raised by
[Chalmers](https://zoo.cs.yale.edu/classes/cs471/13s/13s-papers/chalmers-computation.pdf).
I would make the practical test a **replacement experiment**.
Build a second device that purports to do the same job. Specify
how to prepare, change and read both devices before the input is
selected. Insert either one into a larger apparatus, leaving
the other parts untouched. State a circumstance under which
the two predict different physical outcomes. If no such circumstance
is admitted, the proposed distinction has no operational content
at that interface.

A clock can still be a real computer for a task such as counting
pulses. A lookup table can still compute. And a system can compute
something useful without anyone watching it. The issue is which
ways of preparing and using the system actually exist, and where
the work to support them is done.

There are two limits to this answer.

1. **The notebook exerts no force.** Two identical runs with
   different distant records still have identical local dynamics.
   What changes is whether a larger experiment succeeds. If that
   later comparison is physically impossible and no other operation
   can use the record, I have no operational reason to demand its
   preservation.
2. **The boundary has a cost.** The record has to be prepared
   and might be expensive to check. We charge only the intervening
   transformation. A one-shot demonstration including preparation
   and checking can take linear time in *both* arrangements.
   The distinction matters when the relation already exists and
   the result is due before a later check. The example is finite,
   classical and reversible. It makes no claim that all physically
   possible computation obeys this gate model.

## A narrower research question

Can we infer from the ways a device may be changed, without
disturbing other systems, **what can serve as one of its parts**?

The usual starting point is to hand the model a list of registers
and operations on them. I would like to reverse that step on small
examples. Give the allowed physical interventions and the relations
that have to survive. Look for quantities that can be changed
independently, quantities that can only be transported collectively,
and changes that become possible only with a second device.
[Linear records on the ring](erasure/one-record.md#er173--when-a-linear-record-leaves-room-to-move)
have a depth classification for this particular shift. The two one-bit examples
show precisely where the most obvious extension fails.

That would still leave open what makes a physical process a
computation in the first place. It would give us a way to find
where a computation is taking place when its apparent variables
do not coincide with the pieces of apparatus we started with.

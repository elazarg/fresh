# When the helper is an unknown order or partition

[DT60](helper-cube.md#remaining-question) · [DT71](affine-helper.md) · [Finite checks](check_relational.py)

**DT72.** Suppose an independent helper holds an arbitrary total
order on a known set of objects, but only a specified set of
pair comparisons is available. Even a very incomplete menu
suffices for polynomial transfer of every unique joint task
from polynomial transfer of standalone Boolean tasks and short
B addresses. The same holds for an arbitrary partition queried
by same-block tests.

For example, comparisons between two objects might be possible
only through intermediates. Such chains need not reveal which of
the two objects is smaller. A simulation need not decide this.
It can use **different** hidden orders in different standalone
experiments and keep every comparison on frequently used objects
unchanged.

We give two results. The first needs access to induced structures
and preserves the original source depth in the standalone test.
The second works with arbitrary submenus in the examples above
and pays the larger [DT69](patches.md) test budget.

## What the objects mean

A structure assigns truth values to relations on named objects.
Every probe concerns at most $d$ objects. The structure restricted
to a subset records all the relations on tuples from that subset.
All restrictions must be legal. Assume $d\ge1$ is fixed, with
a fixed finite binary-valued relational vocabulary. The input
family may have arbitrarily many objects. All structural
computations on paper are free. Only probing the actual input
costs anything.

Keep the [DT71 model](affine-helper.md#the-precise-hypothesis).
Use a binary depth-$t$ source tree, $t\ge1$, and a unique output.
A source leaf specifies a set of possible device labels and
conditions on the helper. Its object set $S_i$ contains at most
$q=dt$ objects. Keep leaves consistent on both sides and split
the colors with the [DT69 pair count](patches.md#termination-and-limits).
Each side has mass one half, uniform within that side.

## One test under strong amalgamation

Suppose two legal structures agreeing on their common induced
structure can be combined on their union with all names still
distinct. This is the familiar
[strong amalgamation property](https://sites.math.rutgers.edu/~cherlin/Paper/HOG-MHG_I.pdf#page=32).
Also assume partial structures obtained this way can extend to
the full named set, and that the entire restriction to $h$
objects can be read in $C(h)$ probes for a polynomial $C$.

Take the original-depth parameters $p,D,m$ of DT71. Mark every
object mentioned by leaf mass at least $1/(4m^2 q)$. There are
at most $4m^2q^2$ marked objects. Read their induced structure.
If this removes mass at least $1/8$ the round is done.

Sample $m$ leaves independently using their original masses.
For any pair the chance of sharing an unmarked object is at most
$1/(4m^2)$ by conditioning on the first leaf. With failure
probability less than $1/8$, all sets are disjoint outside the
marked objects. For each surviving sampled leaf choose a legal
witness matching the probes, restricting it to the marked objects
and the leaf's objects. Combine these witnesses one by one.
Overlaps consist of the same marked structure. Extend to the full
domain. Thus one legal input realizes all sampled survivors.

The simultaneous transcript hitting argument of
[DT71](affine-helper.md#a-common-extension-and-one-boolean-test)
has failure probability less than $1/8$. Use one good sample
and a single frozen Boolean test to finish the round. This gives
cost $O(t(p+C(4m^2 q^2)))$. In particular full comparisons admit
this argument. Interleave the objects in each gap of the common
order. For partitions, merge classes touching the same class of
the overlap and keep all other classes separate.

This proof also works with an independent affine helper. Use the
same sample, adding the rank measurement and its failure bound
from DT71. If measurements already remove mass $1/8$, finish
early. Otherwise both extension events and the hitting event can
be met simultaneously.

## Incomplete observations

Now assume instead that structures on two disjoint sets can be
combined by a rule whose answers to every mixed tuple depend
only on the names and the side of each object. The inside of
each set is preserved. Assume legal structures exist on all
subsets. The following choices make the condition concrete.

* Put one order wholly before the other.
* Keep every block of one partition separate from the other.
* For a graph excluding a prescribed connected subgraph, add
  no cross edges. The graph class must be closed under taking
  induced subgraphs. The same construction works when excluding
  a connected induced subgraph.
* For integer metrics with distances in $1,\ldots,D_0$ off the
  diagonal, set all cross distances to $D_0$. This works with
  an arbitrary specified set of binary distance tests, provided
  the number of available tests per tuple is polynomial in $t$.

Use the [DT69 parameters](patches.md#buying-information-from-either-side),
including the enlarged standalone budget $u=t(1+4(t+1))$.
Mark the objects $H$ mentioned with mass at least $1/(mdt)$.
Then $|H|\le m d^2t^2$. Read **only available probes** entirely
on $H$. Their number is polynomial, even if the complete induced
structure is unavailable. If these probes remove at least $1/8$
of the mass, finish the round.

For the fictitious base use any compatible restriction on $H$
and join it to a fixed legal structure on the complement.
For each surviving leaf take a witness consistent with the
actual transcript. Restrict it to $H\cup S_i$ and join that to
the fixed outside structure restricted to what remains. The
result realizes the leaf. For discarded leaves use the base.

A probe avoiding $S_i\setminus H$ is unchanged. Inside $H$ its
answer was read. Outside $H\cup S_i$ it belongs to the fixed
structure. On tuples meeting both regions the same join rule
applies. The chance of changing any fixed probe is therefore
at most $d/(mdt)=1/(mt)$ under the original masses. Every
source path has at most $t$ probes. The
[DT69 vector test](patches.md#why-b-must-eliminate-many-records)
applies, counting only surviving leaves in the transcript
hitting condition. This removes at least $1/8$ of total mass,
and the pair count gives $O(t)$ rounds.

One may also combine this construction with the first argument
on independent factors. Use the larger vector parameters,
and choose a single common extension on the first factors
for all sampled survivors. The second argument controls changes
on every source path regardless of that extension.

## A nonlinear case without objects to reconstruct

More generally, suppose the legal bit strings are the incidence
vectors of any downward-closed family on the probe menu. Take
one object per position. Read the frequent positions. To build
the base, retain the actual ones among them and set everything
else to zero. For each alternative retain also the ones required
by its surviving leaf. Each is legal by taking a subset of that
leaf's witness. This is the same change bound with $d=1$.
It permits arbitrary forbidden sets, with no bound on their
sizes or the complexity of recognizing legality.

The argument needs a common default between regions. Prescribing
the exact number of blocks of a partition can break the disjoint
union rule. A promise with missing observations and no such
default is a natural test for DT60.

[DT73](hidden-choice.md) allows a common hidden choice to
constrain many blocks simultaneously. [DT75](matching-barrier.md)
shows where that argument can fail on a particular source tree.

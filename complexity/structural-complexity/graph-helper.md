# What if the helper only reports parities?

[DT69](patches.md) · [Graph probes](../what-crosses-the-cut/probes.tex) · [Checks](check_patches.py)

**DT70.** Suppose the helper hides an unrestricted binary vector
$x$ and each available probe returns the parity of at most $s$
of its coordinates, with $s$ polynomial in the original joint cost
$t$. There need be **no** probes for individual coordinates.
Under the same [short-address and Boolean transfer assumptions](patches.md)
the unique joint output transfers at polynomial cost. Known
additive constants on probes can be removed for free.

This covers every graph in which an edge probe returns
$x_u\oplus x_v$. The promise consists of all the cycle equations
on the reported bits. A long chain of overlapping triangles
obstructs the overwrite method applied directly to those bits.
In every triangle a universally valid overwrite that touches one
edge has to set all three. Otherwise flip a vertex incident to one
overwritten and one untouched edge. The two resulting words cannot
both have even parity on that triangle after overwriting. This
propagates through edge-sharing triangles even for local legality
when $2t\ge3$. Completing just one edge can require exponentially
many records in the number of vertices.

The useful coordinates for a proof can be hidden from the
algorithm. We need to **agree on what the paths can check**
about a few such coordinates. Learning their actual values
could be impossible.

## One round

Use $k,u,p,b,D,m$ from [DT69](patches.md#buying-information-from-either-side).
Retain original source leaves having a possible B label and
helper equations jointly consistent with the actual helper
transcript. Split colors as in [the pair count](patches.md#termination-and-limits)
and give each side mass $1/2$ uniformly over its leaves.
Let $U_i$ be the union of supports of the helper probes at
leaf $i$. Its size is at most $st$. Assume $s,t\ge1$.

Mark a hidden coordinate if the mass of leaves mentioning it
is at least $1/(mst)$. The marked set $H$ has size at most
$ms^2t^2$. We cannot simply ask for its bits.

For each leaf $i$ let $A_i$ be the span over $\mathbb F_2$
of the helper forms it probes. Write $E_H$ for the space of forms
supported on $H$. Choose a basis of

$$
                  \sum_i (A_i\cap E_H)
$$

from the union of the summands. Each basis element belongs to
**one** leaf span, so we can evaluate it on the real helper by
at most $t$ probes. Record all those raw replies and drop any
leaves now impossible. If we discarded at least $1/8$ of the
original mass the round is done.

Choose a fictitious base vector $x_*$ matching all measured
basis values. For each surviving leaf there is a vector $x_i$
satisfying its required replies and differing from $x_*$ only
on $U_i\setminus H$.

Indeed, substitute $x_*$ outside these free coordinates into the
leaf equations. Inconsistency would yield a linear combination
canceling all free coefficients but with a wrong value on the
base. The combined form belongs to $A_i\cap E_H$, so the base
gives its actual value. The leaf is still possible after the
measurements, a contradiction. This is the same span test used
for [assembling recipes across a cut](../what-crosses-the-cut/probes.tex).

## Why the remaining probes transfer

Give discarded leaves a dummy alternative equal to the base.
Draw records with their original probabilities. For any helper
probe, the chance that the alternative changes its answer is at
most $s/(mst)=1/(mt)$ by a union bound over its unmarked inputs.
This holds even if the probe belongs to another leaf's path.
A base path in the source thus sees changes with probability
at most $1/m$.

Use the [sparse vector argument](patches.md#why-b-must-eliminate-many-records)
with these alternatives, counting only surviving leaves when
forming the transcript tests. It costs $b$ B probes. On the side
opposite the returned base color, less than $1/4$ of the original
mass can remain. That side started with $1/2$. Thus every round
removes at least $1/8$ of total mass by measurements or B probes.

There are at most $2^t$ original leaves. The pair count gives
$O(t)$ rounds and total cost

$$
                       O(t(b+ms^2t^3)).
$$

All the bases, alternatives and retained sets may be recomputed
by finite search. The real algorithm never reads a hidden
coordinate except through allowed probes.

## An example with no global reference bit

In a graph $A_i\cap E_H$ is spanned by endpoint differences of
marked vertices connected by a path of leaf edges. To see this,
each edge contributes two endpoints in one component. Conversely
summing along a path leaves only its endpoints. A spanning forest
of these short connections suffices across all leaves. There
may be no short path to one fixed root. Only agreement within
the connections tested by the current leaves is needed.

## Mixing the two kinds of helper

DT70 also permits an independent [DT69 product](patches.md)
alongside the parity helper. Use its expanded records and pair
count. First handle a balanced literal on that product if present.
Otherwise build its locally legal base and alternatives as in
DT69. For the parity part use the same record distribution, with
threshold $1/(2mst)$ for marking. Discarded records use dummy
alternatives on both parts. If we need a vector step, any base
path sees changes on either part with probability at most
$1/(2m)+1/(2m)$. Local legality on the two independent parts
implies local legality on the product. Each vector entry still
realizes the sampled record's entire path on the appropriate
private witness. Thus the same transcript test works with only
a factor of two change in the marked-set bound.

## What happened to the sparsity question

For an affine promise the allowed reply words can always be
parametrized by unrestricted variables. The hypothesis is that
there is such a parametrization with **sparse probe forms**,
including after changing coordinates. A promise specified by
short parity checks can still have dense generating forms.
The proof does not cover arbitrary affine promises. It suggests
looking at the minimum possible support size after choosing
coordinates, and at whether one can avoid counting individual
coordinates entirely.

[DT71](affine-helper.md) now removes this hypothesis by measuring
overlap with projection ranks. It also gives a stronger
standalone depth bound in the purely affine case.

# Replacing a whole collection at once

**DT78.** A computation can move among independent devices, return
to old ones, and use an arbitrary unchanged helper. Suppose it must
give a **unique** result. To preserve polynomial probe budgets it
suffices to preserve polynomial costs of standalone search tasks
on each device separately. There is no bound on the number of
devices, size of their label alphabets or length of a probe address.

The key parameter is the number of different devices a **single
run** visits. Preserving the timing of partial answers removes even
that factor.

[Finite games](check_many.py) · [A strict timing separation](branch-search.md) · [Resource guide](../RESOURCES.md)

## Statement

Use the finite deterministic model of [DT50](rectangle-transfer.md).
Private rows on device $j$ determine a label in $Y_j$. A and B may
use different rows and probes. Every tuple of rows and helper
input $z$ is possible. Each probe addresses one device or the
helper. The output $F(y_1,\ldots,y_m,z)$ ignores private choices.
Count worst-case probes and allow free local calculation.

Take a source tree of depth $t>0$, visiting at most $h\ge1$
replaced devices per path, with $M$ reachable leaves. Write $b(t)$
for a common upper bound on the B cost of every standalone search
task solvable in $t$ probes on its corresponding A. A task assigns
to each label a nonempty set of legal outputs. Then

$$
 D_B(F)=O\big((t+h b(t))\log(2M)\big).
$$

With binary source replies and $b(t)=O(t)$ this is $O(t^3)$.
The guarantee is uniform across devices. For zero replacements
just use the original tree. Even for large replies one may use
any smaller cover by monochromatic product sets in place of $M$.

**Timing refinement.** Suppose that whenever a standalone A
search tree meets positive integer deadlines $d_o\le t$ for each
returned output $o$, B can solve the same task meeting deadlines
$K d_o$ for $K\ge1$. Then

$$
 D_B(F)=O(Kt\log(2M)).
$$

In particular $O(t^2)$ for binary probes and fixed $K$ is sharp.
In [DT56](private-paths.md) B can follow the table of any one A
tree at its original path length, so it meets even this stronger
hypothesis. Equality with one helper already needs quadratic cost.

## Weight conflicts directly

Project every reachable source leaf onto the labels of each
device and the helper inputs consistent with that path. The product
of the projections is monochromatic. Witness rows may be chosen
independently. These boxes cover all inputs and may overlap.

Keep live boxes, initially all of them. Never discard a box
containing the actual tuple. Count unordered pairs of live boxes
with **different outputs**, say $P$. If $P=0$ return the sole
remaining color. Otherwise distribute unit mass by choosing such
a pair uniformly and one of its endpoints uniformly. No color
gets more than half. Deleting mass $p$ removes at least $pP$
pairs, since every deleted endpoint belongs to a removed pair.
This also simplifies the color split in [DT69](patches.md).

For a set $S$ of labels on device $j$, write $p_j(S)$ for the
mass of boxes whose $j$-th side misses $S$. Use the current
weights throughout a round.

## A round

On each A device separately, play the game of [DT45](exclusion.md).
The questioner can ask up to $t$ probes and stop at any time.
Replies must remain consistent with some private row. Write $S$
for the surviving label set. The questioner wants

$$
                     p_j(S)\ \ge\ 1/(4h).
$$

If the questioner can force this on **any one** device, run a B
solver on that device for the following standalone task. Return
any nonempty set containing the true label and meeting the target.
The winning tree witnesses its A cost. The weights are fixed before
this invocation and so define a genuine standalone relation. Delete
the boxes missed by the returned set. Cost at most $b(t)$.

Otherwise each device has a reply strategy keeping the mass missed
strictly below the threshold, by finite backward induction. Simulate
the source with these independent fictitious replies and real
helper probes. The strategies tolerate the pauses because every
local history has length at most $t$. At its leaf of color $c$,
**every** choice of labels in the final sets $S_j$ gives $c$
with the actual helper. This uses one witness row per device.
Untouched devices have $S_j=Y_j$.

By a union bound, less than $1/4$ of the mass misses some $S_j$.
Delete every box of color different from $c$ meeting all $S_j$.
Such a box cannot contain the actual helper, since one could
choose a label in each intersection and obtain two different
required outputs on the same input. This deletion is computable
from the simulated path. It removes more than $1/4$ of the mass
at cost at most $t$.

Since $P$ starts below $M^2$ and is integral, the sum of deleted
mass fractions until termination is at most $1+2\ln M$ (use
$1-p\le e^{-p}$ before the last round). Charging each kind of
round separately proves the first bound.

## Charging by the actual stopping time

Change the local winning condition. On stopping at positive
depth $s\le t$ require

$$
                       p_j(S)\ \ge\ s/(4t).
$$

A winning tree now returns $(S,s)$ with deadline $s$. The B
solver spends at most $Ks$, so it pays at most $4Kt$ per unit
mass fraction removed. If no device wins, the local reply
strategies keep the sum of missed masses below $1/4$ because the
**actual** depths sum to at most $t$. The helper round is unchanged.
This proves the refinement. Only these particular timed search
tasks are needed.

## DT81 · Is timing needed for the quadratic bound?

**Yes for the exponent.** [DT81](hidden-bank.md) constructs
a total Boolean test where ordinary standalone search transfer
allows nearly cubic cost. [DT162](omitted-column.md) does so
with logarithmic addresses and polynomial-size private inputs.
The relative overhead for every standalone task can even go
to zero. [DT163](exact-depths.md) obtains exact agreement
with longer addresses. [DT170](deadline-levels.md) shows
that allowing $q$ distinct deadlines in each test gives
sharp exponent $2+1/q$ under bounded stretch. [DT181](exact-levels.md)
attains it with exact transfer and logarithmic addresses.
[DT177](deadline-threshold.md) proves that the logarithmic
number of deadlines sufficient for the quadratic bound is
necessary under bounded stretch. [DT79](branch-search.md) treats exact agreement
when the caller accepts multiple outputs. The separate
[DT60 question](helper-cube.md#remaining-question) weakens the
standalone tests to Boolean functions and restricts addresses.

### How close to cubic?

For a fixed transfer factor and binary replies the current
bounds in terms of the source depth $t$ are between
[$\Omega(t^3/\log t)$ along a family](shared-vector.md)
and $O(t^3)$ in general. The lower bound needs no helper.
Each device contributes one bit to a common vector. The
remaining logarithm pays for excluding a whole round of
candidate vectors at once. Is it necessary?

The proof prices queries alone. Finding the replacement trees by
finite search may require enormous work. No uniform time bound or
claim of priority is implicit.

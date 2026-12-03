# What feedback quotient counts recover from two copies

Let `X` be a known finite labeled state set and `A` a known finite set of
action labels. Each action has an unknown deterministic transition
`F_a : X → X`. The experimenter can always idle a state, using a separate
known identity operation. A deterministic feedback experiment assigns an
action or idle to each named state, then returns just the number of classes
of the resulting endomap's coequalizer with the identity. This equals the
number of directed cycles, including self-loops. A stochastic experiment
assigns a nonempty support of controls at each state, uses a time-homogeneous
positive probability on each specified control, and returns just the number
of closed communicating classes. A replicated experiment takes any number of
copies, chooses each coordinate's action or idle independently as a function
of the full labeled tuple, and makes the same scalar observation on the
product. The policy depends on the named states. The observation contains
neither the class partition nor any individual trajectory.

**Classification.** For each action at each state, these experiments
recover its destination if the edge stays within a strongly connected
component of the graph of all actions. They determine which other actions
leave their component, and provide no further constraint on the destinations of outward edges.
Two copies suffice to recover this information. One copy can fail, even
on a single strongly connected component. No number of copies, including
arbitrary stochastic feedback support on them, yields more information.

## What one copy measures

For an assignment `a_x` of action labels on a subset `U` of states, let
`C(S)` count the coequalizer classes obtained by applying the assignment
on `S ⊆ U` and idling elsewhere. Define `L(T)` to be one when the
assigned actions on nonempty `T ⊆ U` form one simple directed cycle
using every vertex of `T`, and zero otherwise. In particular `L({x})`
tests whether the assigned action fixes `x`. Then
```
C(S) = |X| - |S| + sum_{∅ ≠ T ⊆ S} L(T).
```
Every inactive state contributes its own loop, and every remaining cycle
uses only active states. Möbius inversion on subsets recovers all the
values of `L` from these counts. Taking every assignment recovers the
collection of simple cycles represented by their vertex subsets and the
specified action label at each vertex. Cyclic order has been discarded.
[Rota, On the Foundations of Combinatorial Theory I](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/rota1.pdf)

This collection also determines the output of every single-copy stochastic
policy. Include idle loops when supported and retain a recorded cycle if
all of its assigned actions are supported. The nontrivial strongly connected
components are the overlap components of retained cycle vertex sets. Add
singleton states as needed. To see this, each edge internal to a strongly
connected component lies on a simple directed cycle, so all edges of a path
within the component connect vertices through overlapping cycle sets. A
component is closed exactly when every supported action at every state in
it occurs in a retained cycle. Indeed, an edge out of the component cannot
lie on a cycle, and an internal edge always lies on one. This recovers the
closed-class vertex sets, so taking their count adds no information to the
deterministic count oracle. The same argument applies to any finite product.
[Tarjan, Depth-First Search and Linear Graph Algorithms](https://epubs.siam.org/doi/10.1137/0201010)

## A two-copy successor test

Take a recorded simple cycle `U` with at least two states. Its prescribed
actions define an unknown cyclic permutation `u` of `U`. Advancing a
coordinate means taking the prescribed action for its current value and
idling the other coordinate. Choose a state `x ∈ U`, any reference
`z ∈ U`, and a set `Y ⊆ U ∖ {x}`. Use this policy on pairs.

| Input pair | Control |
|---|---|
| `(x,z)` | Advance the first coordinate |
| `(y,z)` with `y ∈ Y` | Advance the second coordinate |
| `(v,w)` with `v ∈ U ∖ {x}`, `w ∈ U ∖ {z}` | Advance the first coordinate |
| `(x,w)` with `w ∈ U ∖ {z}` | Advance the second coordinate |
| All other pairs | Idle |

Every non-idle state off layer `z` eventually reaches `(x,z)`. First,
repeated advances of the first coordinate run around `U` to `x`.
Then advances of the second coordinate run around `U` to `z`. On
layer `z`, the transition out of `(x,z)` reaches `(u(x),z)`.
That pair advances off the layer exactly when `u(x) ∈ Y`, and
otherwise it idles. Consequently the returned number of cycles is the
known number of idle pairs `|X|² - [1 + |Y| + |U|(|U|-1)]`, plus one
exactly when `u(x) ∈ Y`. Non-idle operations on this cycle always change
a coordinate, so there are no extra self-loops. This gives a subset test
and finds a successor using at most `ceil(log₂(|U|-1))` queries after
the labeled cycle support is known. For two-state cycles the successor
is already determined. Single-state cycles come from the one-state
tests, also covering the case `|X|=1`.

Applying the test to every recorded cycle recovers the destination of
every labeled edge that lies within a component of the graph of all
actions. For any such edge from `x` to `y`, choose a shortest return
path from `y` to `x` in that graph. Together they give a simple cycle
containing the edge, including its action label. Parallel actions are
distinguished by their labels in the recorded prescription.

One-copy minimality is already witnessed by a named three-state cycle
and its reverse, with one action and the idle control. Their only
non-idle cycle vertex set is the full triple, with the same labels in
both systems. The two-copy subset query, taking `x=z=0` and `Y={1}`,
distinguishes them by one in the returned count.

## Why no amount of replication reveals outward destinations

Suppose two systems have identical labeled internal edges in the graph
of all actions. Their strongly connected components agree, since a
return path can only use edges internal to the component containing its
start. Consider any simple cycle in a product graph under any feedback
policy. Project its closed walk onto each coordinate. Every non-idle
edge in a projected closed walk is internal to its original component.
Thus every transition in the product cycle is determined by the
common internal edges, and the recorded product cycle supports agree.
This proof also permits a prescribed finite word as an atomic coordinate
control. Expand the word into its letters in the projected closed walk.
The stochastic reconstruction above then shows that all stochastic
closed-class counts agree as well. The full set of compatible systems
can be described directly. Keep all reconstructed internal edges.
Assign the unknown outward destinations to vertices in other components,
subject to the induced edges between components being acyclic. A directed
cycle between components would merge them into one strongly connected
component. Conversely, an acyclic assignment preserves every component
and the reconstructed internal edge data. This also handles degenerate
cases where the known state set and acyclicity force an outward
destination without a separate observation.

For an explicit counterexample, states 0 and 1 are fixed by the only
action, while state 2 moves to 0 in one system and to 1 in the other.
The systems are indistinguishable at every replica count but starting
at 2 and recording which closed class absorbs it distinguishes them.
A labeled deterministic quotient can also distinguish them. In fact,
in the basic feedback model, taking the known idle action everywhere
except at one state `x` reveals `F_a(x)` as the other state in the
joined block, or reveals a fixed point if the partition stays discrete.
The scalar restriction is essential to the classification.

## Relation to existing methods

Subset inversion and the SCC argument are standard. Product-state
experiments are standard in other observation models. Angluin learns
via language membership and equivalence queries, Rivest and Schapire
use output traces and homing experiments, and self-composition in
program verification compares relational properties of paired executions.
Volkov surveys pair automata for synchronization, where the queried
property concerns merging trajectories. Here the policy can read the
labeled pair and the observer sees only one closed-class count. A targeted
search found related methods and cycle equivalence results with access
to directed periodic orbits. It did not establish priority for this
two-copy classification. [Angluin](https://homepages.math.uic.edu/~lreyzin/papers/angluin87.pdf),
[Rivest and Schapire](https://people.csail.mit.edu/rivest/pubs/RS93a.pdf),
[Barthe, D'Argenio, and Rezk](https://www-sop.inria.fr/everest/Tamara.Rezk/publication/Barthe-DArgenio-Rezk.pdf),
[Volkov](https://www.mathnet.ru/eng/rm10005),
[Cycle Equivalence of Graph Dynamical Systems](https://arxiv.org/abs/0802.4412).

Run the independent finite checks with
`python3 programs/cofixed-points/feedback_frontier_check.py`.

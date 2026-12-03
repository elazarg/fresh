# Dynamical fixed points and coequalizer observations

For a family of maps on a finite set, its set coequalizer with the identity
is the quotient identifying every state with each of its images. An observable
factors through the quotient exactly when all the individual maps leave it
unchanged. The quotient is computed from weak components of the update graph.
A joint fixed state instead has every outgoing update end at itself.

## Identical quotient maps and different joint fixed sets

Let the monoid consist of the identity and two nonidentity elements `f,g` with
`uv=u` for `u,v ∈ {f,g}`, composing maps from right to left. Put the two
actions below on the same labeled set, ordered as 0, 1, 2, 3.

| Map | Action A | Action B |
|---|---|---|
| `f` | `(0,0,2,2)` | `(0,0,2,2)` |
| `g` | `(0,0,3,3)` | `(1,1,3,3)` |

Each nonidentity element chooses a representative in each of the blocks
`{0,1}` and `{2,3}`. This verifies the monoid law, and each action is faithful.
The two actions have identical equivalence relations for every word, and
hence identical labeled quotient maps and all factor maps for every family
of words. Any family containing a nonidentity word gives the block quotient.
Action A has the joint fixed set `{0}`. Action B has no joint fixed state.

More generally, choose one representative per block for `f`, and let `g`
agree with it on exactly the desired blocks, taking another representative
elsewhere. This realizes any desired subset of nonsingleton agreeing blocks,
and singleton blocks necessarily agree. Both maps are distinct whenever
there is a disagreement. A spare disagreement block can ensure faithfulness
while the choices on other nonsingleton blocks remain arbitrary.

Four states are minimal for a faithful pair of actions of this same monoid
with identical labeled coequalizers and with a joint fixed state in exactly
one action. In any action, `fg=f` implies that equal `g`-images have equal
`f`-images, and `gf=g` gives the reverse implication. The two kernels
coincide. Since both maps are idempotent, this kernel is also their common
coequalizer partition. Each map selects one representative in every block.
The action without a joint fixed point has no singleton block. The other
action needs an agreement block for its joint fixed point and a disagreement
block for faithfulness. The shared partition therefore has at least two
blocks of size at least two.

## Randomization and a controlled extra test

Mix a finite family of updates with positive probabilities and write
`P` for the Markov kernel. A state `x` is jointly fixed exactly when
`P(x,x)=1`. The random test needs both the input label and the output label.
Equivalently, jointly fixed states are the singleton closed communicating
classes, or the states whose point masses are stationary. These statements
follow because with full support, any update departing from `x` makes the
diagonal entry strictly less than one.

There is a stochastic analogue of the set quotient. In the category of finite
sets and Markov kernels, let `H` send a state to its distribution of eventual
closed-class labels. It is a coequalizer of `P` and the identity. Indeed,
`P H = H`. For any Markov kernel `F` with `P F = F`, each column is
harmonic, constant on each closed class by the finite maximum principle,
and is the absorption-weighted mean of those constants at every transient
state. The latter assertion follows by conditioning on the first entrance
into the closed classes, which occurs almost surely on a finite space.
The class-constant rows give the unique Markov kernel `G` with `F=H G`.
Conversely, any such factorization is harmonic. If `S` sends each closed
class label to its unique stationary distribution on that class, then
`H S` is the Cesàro ergodic projector and `S H` is the identity.
The section `S` retains the supports of the stationary laws and therefore
detects singleton classes. [Berkhout and Heidergott, The Jump Start Power Method](https://doi.org/10.1007/s10915-018-0828-1) The universal property is also the standard
coequalizer property of a split idempotent, applied to the Cesàro projector.
[Jacobs, Probabilistic Reasoning, Lemma 2.11.7](https://www.cs.ru.nl/B.Jacobs/PAPERS/ProbabilisticReasoning.pdf)

The absorption quotient of a full-support mixture is deterministic exactly
when each weak component contains one closed class. One direction follows
because all states in that component then reach its closed class. In the
other direction, if the quotient is deterministic, harmonicity implies that
every positive-probability edge has the same class label at its endpoints.
Then every weak component has a single label, and each closed class gives
a distinct label. In general the two quotient types differ. With two
absorbing states `a,b` and a third state sent to one or the other by the
random update, the set quotient has a single class. The stochastic quotient
has two labels and gives a nontrivial mixture at the branching state.

For actions A and B above, the stochastic coequalizers agree for
every time-homogeneous Markov policy with the same supported words
at every input. The positive probabilities of those words may vary with
the state. If the support includes a nonidentity word, the representatives
selected by those words in each block form its sole closed class. The
identity-only support gives the identity kernel. In both cases the
absorption maps agree when the quotient labels are taken to be the
underlying blocks, or individual input states for the identity policy.
The states inside the closed classes can differ even when the class
labels and absorption probabilities agree. For example, with both
`f` and `g` given positive probability, the class in the first block
is `{0}` for A and `{0,1}` for B. Starting at 0, an update by `g`
stays at 0 for A and moves to 1 for B. The equality concerns absorption
maps. The transition trajectories, stationary sections, and one-step
diagonal probabilities can distinguish the actions.

A feedback policy that changes the support by input can distinguish
the absorption maps too. Apply `f` at states 0, 2, and 3, and apply
`g` at state 1. In the first block A then sends 0 and 1 to 0, making
`{0}` its only closed class. B leaves 0 and 1 fixed, giving two closed
classes. Both send the second block to 2. The full absorption quotient
thus has two labels for A and three for B. A targeted search located
related standard finite-chain results and gives no basis for claiming
priority for the construction.

## Multiple driven copies

The same indistinguishability holds on any number of copies driven
synchronously by the same word. On each product of blocks, every
nonidentity word maps the whole product to one representative tuple.
Thus every nonempty family with a nonidentity word gives the labeled
product-block partition, and every mixture with such a word in its
support has just one closed class per product block.

It also holds if each word can act on selected coordinates, with the
same choice of controls compared on both systems. In a fixed family
or mixture support, call a coordinate active if some supported control
applies a nonidentity word there. The underlying block labels of active
coordinates and the exact labels of inactive coordinates are preserved.
For any two inputs agreeing in those labels, choose a sequence of
supported controls whose masks together cover every active coordinate.
The outputs of the sequence agree, since each active coordinate has
been overwritten with a choice depending only on its block and the
control. Hence all states with the same labels are weakly connected
and also have a unique closed class. Indeed, if there were two closed
classes, no common sequence could send one state in each to the same
state. Both deterministic quotients and stochastic absorption quotients
therefore agree for every such family or time-homogeneous Markov
policy whose supported controls are the same at every input. Weights
may vary with the state because the supported graph stays the same.
In particular, a prescribed supported sequence has positive
probability at any starting state.

The missing test is a comparison between different word outputs.
Evaluating whether `f(0)=g(0)` distinguishes the displayed actions.
Testing this equality at one input from each block identifies which
blocks supply jointly fixed states, and retaining the common output
identifies the state itself.

## One update: powers recover cycle counts

For a finite endomap `f`, let `a_l` count cycles of length `l`. Every component
of the functional graph has one cycle. The components of the graph of
`f^k` have `gcd(k,l)` cycles for each original cycle of length `l`.
Consequently the cardinalities of the power coequalizers are
```
C(k) = sum_l a_l gcd(k,l)
     = sum_{d | k} phi(d) sum_{l : d | l} a_l.
```
Ordinary Möbius inversion recovers the cycle-multiple counts
`B(d) = [sum_{k | d} mu(d/k) C(k)] / phi(d)`. A second inversion,
`a_l = sum_{j >= 1} mu(j) B(l j)`, recovers every cycle multiplicity.
On a set of size `N` the tests `C(1),...,C(N)` suffice. For example,
`a_1` is the actual fixed-point count. This formula is an elementary
application of divisor inversion.

Even the labeled partitions of all powers cannot recover the transient tree
structure. On three states the two maps `(0,0,0)` and `(0,0,1)` have the
same full partition under every positive power and the same fixed root.
Their rooted trees have different depth. In general let `L` be a common
multiple of the cycle lengths and choose a multiple `M` large enough that
`r=f^M` maps every state to a periodic point. It fixes the periodic set
pointwise and commutes with `f`. Every state is equivalent to its `r`-image
under every positive power quotient, since a sufficiently large multiple
of that power and of `L` produces the same image. Thus every quotient
partition comes from pulling back a cycle partition along `r`.

## Permutation actions: counts and their enrichment

For a finite group action, the number of orbits of every subgroup is the
average over that subgroup of the permutation character, by Burnside's
orbit formula. Conversely, cyclic subgroup orbit counts recover the
character. For a cyclic subgroup `C`, all elements generating a subgroup
`D ≤ C` fix the same points. Therefore
```
|C| |X/C| = sum_{D ≤ C} phi(|D|) |X^D|.
```
Divisor inversion gives `|X^C|` and thus `|X^g|` for every element `g`.
Subgroup orbit counts encode exactly the permutation character. The known
kernel of this invariant is the kernel of Burnside ring linearization,
described by Brauer relations. [Bartel and Dokchitser, Brauer Relations in Finite Groups](https://arxiv.org/abs/1103.2047)

For the Klein four group, take the union of the three index-two coset
orbits, or take the regular orbit and two fixed points. Both have six
states and each nonidentity element fixes two states, so every subgroup
has the same orbit count. The common fixed sets have sizes zero and two.
This is the standard Klein-four Brauer relation.

Counting just the singleton quotient fibers for each subgroup
suffices to recover a finite group action up to isomorphism. The singleton
fiber count for subgroup `H` is precisely the number of `H`-fixed points.
These numbers are the marks. The table of marks is triangular with
nonzero diagonal when subgroup conjugacy classes are ordered by size.
For each class of subgroups, the marks of a transitive orbit `G/K`
vanish unless the subgroup is conjugate into `K`, and the diagonal is
`|N_G(K):K|`. The marks therefore recover all transitive orbit
multiplicities. This enrichment distinguishes group actions, whereas the
monoid example already agrees on the entire labeled fibers.
[GAP Reference Manual, Tables of Marks](https://gap-system.github.io/gap/doc/ref/chap70_mj.html)

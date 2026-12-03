# D05 targeted prior screen

The closest state-complexity precedent is Robson’s *Separating Words
with Machines and Groups* (1996). His finite deterministic machines
use permutation transitions, and the number of states measures the
cost of letting two input words reach distinguishable outcomes from
one start. He separates a chosen pair of equal-length binary words
with unrestricted permutation transitions. D05 requires involutions,
separates two orderings of a common list, and requires simultaneous
agreement on every ordering of every proper sublist. There is no
such agreement condition in Robson’s theorem. These quantifiers
leave room for D05’s exponential lower bound even when separating
any one given pair would be easy.
[Robson, §§1–2](https://www.numdam.org/item/ITA_1996__30_1_81_0.pdf)

The upper-bound mechanism is closely related to the standard
multi-controlled NOT in reversible computation. Use $n-1$ ordinary
bit flips and a final gate that toggles a target bit only if all
controls are 1. The target stays zero in every proper-sublist run
from the all-zero start and in full runs in which the gate arrives
early. The entire Boolean register has $2^n$ states. The D05
construction replaces the inactive target-bit layer with one state
and fixes that state under the ordinary moves. This is an elementary
state-set adaptation of familiar controlled-gate behavior. The
resource question is the minimum number of abstract states under the
order-insensitivity constraints, rather than gate count or register
width.
[Toffoli, *Reversible Computing*](https://dspace.mit.edu/entities/publication/06a8b271-428a-4379-955c-8c7334aa0288)

Brunnian deletion gives a concrete algebraic analogy. With a
right-action convention, comparing full orders $u,v$ gives a
word $uv^{-1}$ that moves the marked start. Deleting all occurrences
of any one generator makes the shortened comparison fix that start.
This is membership in the point stabilizer, whereas a Brunnian
braid is required to become the group identity after deleting any
strand. Also, one comparison word of Brunnian type is insufficient
for D05, which constrains all pairs of orders on all proper subsets.
Mikhailov and Wu study Brunnian words and symmetric commutator
subgroups in braid-group free products. Their classification
addresses group identities and does not furnish the pointed-state
count.
[Mikhailov and Wu](https://msp.org/gt/2013/17-1/gt-v17-n1-p06-p.pdf)

The ordinary cube is the action graph of commuting involutions.
Stallings-style folding and finite Schreier automata provide a
general language for prescribed endpoint identifications in actions
of virtually free groups, a class containing free products of
copies of the two-element group. The partial-cube literature
instead concerns metric graph embeddings. Neither reviewed source
imposes the specific proper-subset identifications while retaining
a full-order inequality. The D05 proof's elementary ingredient is
propagation of a collision through a cube punctured at two
vertices, followed by the forced extra state; the resulting
minimizer is a pointed labeled object.
[Silva, Soler-Escrivà and Ventura](https://arxiv.org/abs/1112.5709) ·
[Klavžar and Mulder](https://doi.org/10.1137/S0895480101383202)

I found no direct statement of the $2^{n-1}+1$ minimum or the
pointed minimizer classification. This was a targeted screen of
primary material on permutation word separation, Brunnian deletion,
controlled reversible gates, and cube or Schreier action graphs.
A direct antecedent under other terminology remains possible.

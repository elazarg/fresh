# Can an incomplete list of moves reveal the registers?

[Foundations](README.md) · [Deadlines](deadlines.md) · [Exact ambiguity](shears.md) · [Finite checks](check_noisy_registers.py)

Imagine that each pair of switches shares one actuator. In a tick
we can flip either switch in each pair, or leave both alone. We
are handed the resulting moves in unknown linear coordinates,
with no switch names. Deleting **one** move can leave a list that
admits no independent split at all. Yet we can infer the original
pairs from a fractionally corrupted list. With random examples
alone, a number of examples linear in the number of pairs suffices.

This separates two questions. Does the **observed** relation factor
exactly? Which factorizations could have **produced** the data
under the stated error budget?

## FC21 · Stability for transitive permutation actions

Use [FC13](deadlines.md). Fix the actual permutation group $G$,
its transitive action and a point stabilizer $H$. The true nested
deadline sets $C_t$ contain idle, compose by addition of deadlines
and $C_1$ generates $G$. Take one fully refined split into factors
$A_i$ with projections $P_i$. Both $H$ and every $C_t$ are products
in this split. Write $H_i=H\cap A_i$ and $C_{ti}=C_t\cap A_i$.

We give a **local separation test**. Its inputs involve individual
factors and ordered pairs of factors. It avoids searching all rival
splits of $G$ to define the tolerance. For $b\in A_i$ put

$$
 \beta_{ti}(b)=\Pr_{x\text{ uniform in } C_{ti}}[xb\in C_{ti}].
$$

Use positive deadlines only. A minimum over no candidates below
is defined to be one.

* For $i\ne j$ consider all nontrivial homomorphisms
  $\theta:A_i\to Z(A_j)$ trivial on $H_i$. Set

$$
 \rho=\min_{i,j,\theta}\ \max_{t,b\in A_i}
                \beta_{ti}(b)\bigl(1-\beta_{tj}(\theta(b))\bigr).
$$

* Within each $A_i$, consider each nontrivial internal direct
  product $A_i=U\times V$ splitting $H_i$. Let $s_t(U,V)$ be the
  probability that taking the $U$ coordinate of one uniform member
  of $C_{ti}$ and the $V$ coordinate of a second independent one
  produces a move **outside** $C_{ti}$. Set

$$
                   \sigma=\min_{i,U,V}\ \max_t s_t(U,V).
$$

Irreducibility gives $\sigma>0$, since zero failure at every
deadline is exactly the product condition. Also $\rho>0$ exactly
when the fully refined split is unique. Indeed a map into the
common periods makes its term zero. Conversely if the maximum
vanishes, every $b\in C_{1i}$ maps to a period at every positive
deadline, since idle and $b$ both belong to $C_{ti}$. These $b$
generate $A_i$. Apply the [ambiguity criterion](shears.md#exact-ambiguity-criterion).

**Theorem.** Let a competing split on the same action respect $H$
and make each competing table $D_t$ a nonempty Cartesian product. Put

$$
               \epsilon=\max_{t\ge1}
               \frac{|C_t\triangle D_t|}{|C_t|}.
$$

If $\epsilon<\min(\rho/2,\sigma/3)$, every competing split is a
**coarsening** of the true split. In other words, it can only group
whole true registers together, up to the allowed renamings.

**First exclude changes of coordinates.** Let $Q$ be any one
competing factor projection. For $i\ne j$ the map
$\theta=P_jQ|_{A_i}$ takes values in $Z(A_j)$, since $Q(A_i)$
commutes with $Q(A_j)$ and with every complementary factor of $Q$.
It kills $H_i$ because it sends it into the stabilizer and a
central permutation fixing one point of a transitive action is
the identity.

Fix $b\in A_i$. For $x$ uniform in $C_t$, the event

$$
                 xb\in C_t,\qquad P_j(x)\theta(b)\notin C_{tj}
$$

has probability exactly $\beta_{ti}(b)(1-\beta_{tj}(\theta(b)))$
by independence. On this event $xQ(b)\notin C_t$. But if $x,xb$
are both in $D_t$, mixing their components gives $xQ(b)\in D_t$.
Therefore $x$ or $xb$ is missing from $D_t$, or $xQ(b)$ is an
extra entry. Each right translation is injective, so the event
has probability at most

$$
             \frac{2|C_t\setminus D_t|+|D_t\setminus C_t|}
                  {|C_t|}\le 2\epsilon.
$$

This excludes every nontrivial off-diagonal map. All $Q$ preserve
each $A_i$ and commute with each $P_i$.

**Then exclude cuts inside a register.** Commuting projections
decompose each $A_i$ into its intersections with the competing
factors, respecting $H_i$. If two intersections are nontrivial,
choose a $Q$ selecting one and hence a proper bipartition of
$A_i$. At some deadline mixing two independent uniform $C_t$
moves along $Q$ fails with probability at least $\sigma$, since
it already fails that often on factor $i$.

The uniform laws of $C_t,D_t$ have total variation at most
$\epsilon$, by dividing the common intersection size by the
larger size and subtracting from one. Couple each of the two
inputs to its uniform $D_t$ counterpart, with the two couplings
independent. With probability at most $2\epsilon$ an input differs.
The mixture of the two $D_t$ inputs is itself uniform in $D_t$
by the product property, so falls outside $C_t$ with probability
at most $\epsilon$. Thus the failure probability is at most
$3\epsilon$, impossible. The intersections now give exactly the
claimed grouping, by [the coset description](deadlines.md#turning-a-state-split-into-projections-on-moves).

**Recovery.** Suppose the observed tables are within $E_t$ entry
insertions and deletions of the truth, with known budgets. Among
all admissible explanations within these budgets, maximize the
number of registers. If
$2\max_t E_t/|C_t|<\min(\rho/2,\sigma/3)$ this recovers the true
split exactly. The true explanation is eligible and any rival
differs from the truth by at most $2E_t$ at deadline $t$. This
finite search need only go through $|G|-1$ ticks for nontrivial
$G$, by FC13. It need not recover every table entry. The margins
certify a tolerance for the true apparatus. The search itself
only needs the budgets.

## A single deletion versus a fixed fraction

Take $G=\mathbb F_2^{2r}$ acting by translations. In unknown linear
coordinates each of $r$ independent planes permits
$S=\{00,10,01\}$ in one tick. Thus $C_1=S^r$ and $C_2=G$.
Each nonzero translation within a plane has overlap $2/3$ at one
tick. Each decomposition of a plane into two lines has exactly
one missing corner. The two coordinates needed to hit it each
occur with probability $1/3$. Thus for $r\ge2$,

$$
                    \rho=2/9,\qquad \sigma=1/9.
$$

Any competing split within relative difference $1/27$ (strict)
must group whole planes. In particular for $r\ge4$ delete one move
using all planes. Idle and generators remain. Every nontrivial
grouping of planes still has full projections to its groups,
and is missing a tuple. Hence the damaged tables have **no**
nontrivial exact split. Yet under fewer than $3^r/54$ arbitrary
entry errors in the first table the recovery rule works uniformly,
even allowing competitors outside this family.

## FC22 · Sharp separation and learning from positive examples

Now promise the pair model. A sample is an independent uniform
**allowed** one-tick move, expressed in the ambient $2r$ bits.
No membership queries, forbidden examples or primitive labels are
supplied. Assume the linear structure is known. For $r\ge2$ the
minimum total variation distance of sample laws with **different
register splits** is exactly $1/9$.

**Proof and decoder.** For each nonzero linear form $\ell$ estimate
the bias $\mathbb E(-1)^{\ell(x)}$. In one plane each nonzero
form has absolute bias $1/3$, so independence gives absolute bias
$3^{-h}$ where $h$ counts the planes on which the form is nonzero.
The forms above $2/9$ in absolute bias are exactly the nonzero
members of the $r$ individual dual planes. Two distinct such forms
belong together exactly when their sum is also on the list. Recover
each primal plane by annihilating the other dual planes.

Different splits therefore differ by at least $2/9$ on the bias
of some sign, which gives total variation at least $1/9$. For
equality add the first bit of plane one to the first bit of plane
two. The resulting shear changes the first plane as a subgroup.
It affects a third of the allowed moves, and one third of those
leave the original table. Uniformity and equal table sizes give
the claimed distance.

The sharp radius for **distributional** error in total variation
is consequently $1/18$, with an ambiguous midpoint at equality.
There is also a finite sample guarantee. If an adversary replaces
at most a fraction $\alpha<1/18$ of the independent samples,
each empirical sign mean changes by at most $2\alpha$. All clean
means simultaneously have error less than $1/9-2\alpha$ except
with probability at most $\delta$ using

$$
                 O\left(\frac{r+\log(1/\delta)}
                                  {(1/9-2\alpha)^2}\right)
$$

samples, by Hoeffding's inequality and a union bound over fewer
than $4^r$ signs. Thresholding therefore still works. This decoder
searches exponentially many signs.

At fixed confidence and fixed corruption fraction below the
threshold this sample order is optimal. There are
$|\mathrm{GL}(2r,2)|/(6^r r!)=2^{\Theta(r^2)}$ unordered plane
decompositions, by counting ordered bases. Select one law per
split. For a uniformly chosen split even a randomized decoder
on $N$ samples has average success at most $2^{2rN}$ divided by
the number of splits. Fix the coins and count the distinct sample
lists. Hence $\Omega(r)$ samples are needed even with no corruption.

## FC23 · Polynomial time with clean samples

There is a second route which uses $O(r^2+\log(1/\delta))$ clean
samples and polynomial time. It finds **constraints on actions**
and then recovers the projections themselves by linear algebra.

1. Over $\mathbb F_2$ fit the space of all multilinear polynomials
   of degree at most two that vanish on every sample. Use ordinary
   elimination on the monomial evaluations.
2. For each member $q$ of a basis, form the alternating bilinear
   map $B_q(v,w)=q(v+w)+q(v)+q(w)+q(0)$. Solve for all matrices $X$
   satisfying $B_q(v,Xv)=0$ identically for each basis member.
   These are linear equations in $X$. Testing $v$ on basis vectors
   and their pair sums suffices for a homogeneous quadratic form,
   including square terms.
3. Split the ambient vector space into simultaneous eigenspaces
   of a basis of the solution space, successively intersecting
   with the zero and one eigenspaces. Output the nonzero pieces.

**Why it works.** In the unknown coordinates write a plane as
$(x_i,y_i)$. The only degree-at-most-two relations on $S^r$ are
linear combinations of $x_i y_i$. After removing these terms,
testing the origin, single bits and pairs of bits in different
planes detects every remaining coefficient. Invertible linear
substitution preserves the degree filtration on Boolean functions.

Every polynomial of degree at most two nonzero on $S^r$ is nonzero
on at least a ninth of it. Pick a highest-degree surviving monomial
and freeze all planes outside those it uses. Its coefficient
survives every fixing. On the at most two unfrozen planes at
least one assignment works, by the same independence argument.
A union bound over $2^{1+2r+\binom{2r}{2}}$ polynomials therefore
gives the claimed sample bound for recovering exactly the true
relation space with probability at least $1-\delta$.

The polar forms of the true generators are the ordinary two by
two determinants, each supported on just its plane. The constraint
for plane $i$ says $(Xv)_i$ must be parallel to $v_i$ whenever
$v_i\ne0$. Vary all other components while holding $v_i$ fixed.
Every off-diagonal contribution must lie on **every** line of
that plane, so it vanishes. A linear map preserving every line
in dimension two is scalar, by testing a basis and its sum.
Thus the solution space is exactly the span of the true plane
projections. They separate every pair of planes, giving step 3.

## What is the cost of finding the split?

[FC34](pair-threshold.md) gives the clean threshold to within an
additive constant. Can a polynomial-time decoder use just $O(r)$
samples? FC23 learns a larger space first, with no matching
computational lower bound. With a fixed positive fraction of
adversarial replacements, [FC35](pair-noise.md) would turn an
efficient decoder into an efficient learner for parity with noise.
Can a converse reduction account for the cost of robust decoding?

FC21 presumes the action itself is known. Learning the
action from noisy lamp histories, and controlling error on long
compositions after doing so, are separate questions.

[Replay](check_noisy_registers.py) compares small rival splits,
enumerates the four-bit sample laws and implements both decoders.
The exponential and polynomial analyses above are proofs, separate
from these small checks.

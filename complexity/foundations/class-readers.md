# Two indistinguishable walks can recognize each other

[Theory and scope](README.md) · [Register symmetries](shears.md) · [Finite checks](check_class_readers.py)

[How many buttons?](coalitions.md) starts the device in equilibrium
and asks how many **different** controls are needed to uncover a
change, even with unlimited calls to each.

A machine makes random moves. After each move we see its position
up to conjugacy. Two versions can produce the same observation laws
at **every** time horizon, even jointly, even for strictly positive
rational transition probabilities. The two step tables need not
even have the same multiset of entries. Yet running one step of
the first version and one of the second on the **same state** can
distinguish them from two steps of the first.

The construction uses the [gauge groups](../../geometry-physics/gauge-orders/NOTES.md#1-objects-and-theorem)
inside the experiment of [conjugacy-class walks](../../observation/conjugacy-class-walks/NOTES.md).
It also explains which premise of [the even reading law](replacement.md)
fails. The components can make moves the observer cannot make.
The initial state here is known, and we count **calls**, allowing
a full class reading after each operation.

## Device and available interventions

Use an odd prime $p$, vector spaces $V,Z$ over $\mathbb F_p$ and a
known bilinear map $B:V\times V\to Z$. Multiply by

$$
        (x,z)(y,w)=(x+y,z+w+B(x,y)).
$$

Require $B(x,y)-B(y,x)$ as $y$ varies to fill $Z$ for every
$x\ne0$. Then conjugacy classes reveal the horizontal coordinate
$x$ always, and the vertical coordinate $z$ exactly at $x=0$.
This includes the original Heisenberg groups and the surface
groups with $\dim V=2d$, $\dim Z=2$.

Start at the identity. Each call right-multiplies by a fresh
independent element of the selected device's law. The observer
can interleave known right multiplications with horizontal
coordinates in a subspace $U\le V$, including an offset after
the last call. Known vertical offsets can be included freely,
as they only add known shifts. Decisions can depend on previous
readings. The same interface and coordinate labels are used
under both hypotheses.

Let $\eta(a)$ denote a device's horizontal marginal, positive
everywhere, and $\nu_a$ its conditional vertical law. For
$c\in Z^*\setminus\{0\}$ and $\zeta=e^{2\pi i/p}$ put

$$
                f_a(c)=\sum_z \nu_a(z)\zeta^{c(z)}.
$$

## Exact equivalence and the price of a missing direction

Let $q=\dim(V/U)$. Two devices give the same transcript laws in
**every** experiment using just the candidate and the allowed
controls if and only if their horizontal marginals agree and for
each nonzero $c$ there exists a linear functional $L_c$ on $V/U$
such that for every $a$

$$
                   f'_a(c)=\zeta^{L_c(a+U)}f_a(c).                 \tag{1}
$$

The same statement holds for comparing two menus of devices with
the same labels. For each frequency **the same functional must
work for every device in the menu**. Marginals must agree between
the corresponding devices. Laws may be real.

The sharp worst-case number of candidate calls needed to
distinguish inequivalent devices is

$$
       h(2r)=rp+1,\qquad h(2r+1)=(r+1)p .
$$

This applies also to menus with at least one device and nonzero
vertical space. In particular $h(0)=1$. For instance, with $p=3$
and $\dim V=6$ the horizons as the controllable dimension goes
from zero through six are $10,9,7,6,4,3,1$.

### Proof

A fixed schedule reveals every horizontal increment. Conditional
on that word the vertical increments are independent. At a return
to horizontal zero one learns their sum since the last return,
plus a known correction computed from the horizontal path,
controls and $B$. Thus the data determine the convolution for any
word of increments summing into $U$, by appending an offset
cancelling the sum. Condition on that particular horizontal word,
which has positive probability. Earlier returns do not prevent
reading the final sum.

Conversely, these convolutions determine every fixed schedule's
law by splitting the path at its returns. A transcript of an
adaptive experiment has the same probability as that transcript
under its own fixed sequence of choices, after fixing external
randomness. This proves sufficiency for adaptive schedules too.
In Fourier coordinates the convolution is a product. The phases
in (1) cancel around any such word.

For necessity use the original walk note's
[short relations argument](../../observation/conjugacy-class-walks/NOTES.md#sharp-time-to-identify-a-rational-step-law)
in the quotient $V/U$. If $q=0$ we read every conditional law
with one call. Otherwise repeat each increment label $p$ times,
where a label includes the selected device. This recovers the
$p$th power of each Fourier coefficient. Zeros coincide and
each nonzero coefficient has a phase difference $\zeta^{s_a}$,
suppressing the device index.

At a fixed frequency use only the nonzero labels. Choose labels
whose quotient vectors form a basis of their span. Assign their
phase exponents linearly. Each remaining label has a dependence
on this basis using at most $q+1$ terms, with the new label
occurring. This includes duplicate quotient vectors and zero
vectors. Some nonzero multiple of the dependence has positive
residue representatives of total weight at most $h(q)$.

* Compare it to its negative. The two weights sum to at most
  $(q+1)p$. This suffices for odd $q$, and for even $q=2r$
  whenever at most $2r$ terms occur.
* For $2r+1$ terms, if the coefficient sum vanishes modulo $p$,
  the two weights are multiples of $p$ so one is at most $rp$.
  Otherwise scale to sum $1$ modulo $p$. If its weight exceeds
  $rp+1$ it is at least $(r+1)p+1$, so its negative suffices.

The observed product for that word forces the same dependence
on the exponents. This proves (1) after extending from the span.
All conclusions use at most $h(q)$ calls.

For sharpness, use one device and choose one horizontal lift of
each of $q$ quotient basis vectors. For $q\ge2$ add the lift of
the vector giving the unique relation with alternating coefficients
$1,-1,1,-1,\ldots$ on these $q+1$ labels. They are distinct. Give
these labels the same conditional law
$(1-\epsilon)\operatorname{Unif}(Z)+\epsilon\delta_0$, with
rational $0<\epsilon<1$, and all others uniform conditionals.
Use uniform horizontal marginals. In the second version translate
just the last distinguished conditional by a nonzero vector.

A return segment can differ only if it uses solely the distinguished
labels and the last count is nonzero modulo $p$. Its residue counts
are therefore a nonzero multiple of the one relation. Each opposite
pair contributes $p$ to the minimum length and a possible unpaired
coefficient contributes at least one. This gives $h(q)$ and is
attained by the relation itself. For $q=1$, put the same spike at
one nonzero quotient vector and compare with uniform. The first
distinguishing segment repeats the label $p$ times. For $q=0$ any
unequal laws work.

## Rational ambiguity beyond any relabelling

Take a surface group, so $Z=\mathbb F_p^2$. For each of the $p+1$
lines $\ell$ in $Z^*$ fix a nonzero representative $c_\ell$.
Independently choose linear maps $s_\ell:V/U\to\mathbb F_p$.
With uniform horizontal marginal set

$$
 \nu_a(z)=p^{-2}\left[1+\epsilon\sum_\ell
    \big(p\,\mathbf1_{c_\ell(z)=s_\ell(a+U)}-1\big)\right],
 \qquad 0<\epsilon<1/(p+1).
$$

These are strictly positive rational laws for rational $\epsilon$.
At frequency $t c_\ell$, $t\ne0$, only that line contributes and
the coefficient is $\epsilon\zeta^{t s_\ell(a+U)}$. This follows
by summing each character along a line. All $p^{(p+1)q}$ choices
are distinct, and by (1) **all agree in every solo experiment**.
For rational laws this is the full equivalence class of the
all-zero choice. Indeed the coefficient at $t c_\ell$ is obtained
from the coefficient at $c_\ell$ by the cyclotomic automorphism
$\zeta\mapsto\zeta^t$. The choices in (1) are tied along a line,
but rationality need not tie different lines.

A physical change of central coordinates of the form
$(a,z)\mapsto(a,z+T(a+U))$ with $T:V/U\to Z$ linear realizes
only $p^{2q}$ of these choices starting from zero. They form an
additive action on the family with $p^{(p-1)q}$ orbits. These
transformations are the group automorphisms fixing each class
and each specified control element. Indeed they must fix the center
pointwise and the horizontal quotient pointwise, and the product
law then forces the correction to be additive and zero on $U$.

For $q>0$, change exactly one line by a nonzero functional.
In the original law the largest conditional atom
$p^{-2}(1+\epsilon(p^2-1))$ occurs at zero on every fiber.
On a changed fiber where that functional is nonzero, the lines
cannot all meet. At least two independent unchanged equations
force $z=0$, which violates the changed equation. Thus fewer atoms
achieve the old maximum. Even an arbitrary permutation of the
underlying elements cannot match the two laws.

This effect needs more than the single central dimension of the
old rational [Heisenberg example](../../observation/conjugacy-class-walks/NOTES.md).
The same gauge groups that permit multiple [register decompositions](shears.md)
also show why a visible equivalence need not come from any change
of physical coordinates.

## One reference call changes the experiment

Let $A$ be the zero choice and $B$ the changed choice above.
With either device alone, unlimited use cannot separate them.
Compare the menus $(A,A)$ and $(A,B)$ by calling the first and
then the second. Condition on horizontal increments $-a,a$
where the changed functional is nonzero. After removing the known
correction the central coefficient on that line is respectively
$\epsilon^2$ and $\epsilon^2\zeta^{s_\ell(a+U)}$. Thus the joint
laws differ. One call cannot distinguish the menus.

More generally a single known reference with positive horizontal
marginal and every conditional Fourier coefficient nonzero makes
**any** candidate law with positive horizontal marginal identifiable
in two calls. The two-step return product divides by the known
nonzero coefficient at $-a$. Alternatively, for two specified
unequal laws, a single known displacement cancelling a distinguishing
horizontal increment suffices with just one candidate call if
that displacement is allowed. These are statements about exact
laws. The event being conditioned on can be rare.

This is the sense in which the solo description fails to compose.
An experimenter who gets a second independently randomized component
can compare their responses through the same state even without
learning either component's private randomness. The compatible
description of a menu retains their **relative** phases.

[Finite checks](check_class_readers.py) use a cubic gauge group
over three elements, check the rational profiles and the mixed
two-step witness, and compute shortest distinguishing returns for
the sharp examples. This work transfers the zero-sum method of
the original note, which cites the separating-invariant literature.
Priority for these extensions is unassessed.

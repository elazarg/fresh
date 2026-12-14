# How one marked site can immobilize a strip

[Computational parts](README.md) · [Future presses](future.md) · [Finite checks](check_pair_dials.py)

Three old experiments use the same measurement. The
[invisible flips](../../observation/invisible-flips/invisible_flips.md)
move a sign configuration without changing any of its pair counts.
The [cyclic arrow of time](../../time/cyclic-time-reversal/arrow.md)
is hidden from any two passive binary readings. In the
[borrowed strip](../erasure/one-record.md) an entire rotation can
be fast even when no isolated change is legal. A calibrated operation
has different effects in the three experiments. Here are exact tests.

## The same dials test the direction of time

On a cyclic word $s$ of $n$ signs write
$C_s(g)=\sum_x s(x)s(x+g)$. These are the disagreement dials of
the first experiment, rescaled. In the second, start at a uniform
site and read the sign. One random step goes clockwise with
probability $p$, counterclockwise with probability $q$, and otherwise
stays put. To test the opposite dynamics interchange $p,q$.

Allow one **known** displacement $h$ after that step and before
the second reading. The forward-minus-reverse expectation of the
product of readings is exactly

$$
      (p-q)\,[C_s(h+1)-C_s(h-1)]/n .
$$

This follows by conditioning on the random step. The two marginals
are fixed, so the joint law differs precisely when this expression
is nonzero. The total variation distance is half its absolute value.

For $h=0$ the difference vanishes by symmetry, as it does for any
two passive observations of a stationary bit compared to its reversal.
But **$h=1$ always works** when $p\ne q$ and $s$ is not invariant
under shift by two. Indeed $C_s(0)=n$ and
$n-C_s(2)=\tfrac12\sum_x(s(x+2)-s(x))^2$.
If the shift by two fixes $s$, the induced process on parity
cannot tell the two directions apart, even with arbitrary known
translations and repeated readings. The two random moves induce
the same parity change. This includes the constant case.

Thus the old delay of up to $\lfloor 2n/3\rfloor$ contiguous
readings, and even permanent blindness for some words, can disappear
with one reference step. The reference supplies an orientation.
There is no conflict with the long passive delays in
[blind sampling](../../time/blind-sampling/README.md), which
explicitly excludes control. This is also an example of the
[two-sided reading test](replacement.md#the-even-law), using
only one application of the calibrated displacement. Repeating
that displacement would generate the full cyclic group.

## How many sites must be available for test flips?

On a finite abelian group $G$ use all dials $C_s(g)$. Choose a
set $S$ of addresses in advance. Read all the dials on the original
word and on each word with **one** site $a\in S$ flipped, always
starting again from the same word. The goal is to identify the word
up to a global sign. A site test gives an entire vector of readings.

**Theorem.** For nontrivial $G$ of odd order, these tests work on
every input exactly when the differences $S-S$ generate $G$.
Thus the minimum is one plus the least number of group generators.
Two adjacent sites suffice on every odd ring.

For each nonzero $g$ the change under flipping $a$ is
$-2s(a)(s(a+g)+s(a-g))$, the reflection calculation in
[invisible flips](../../observation/invisible-flips/invisible_flips.md#all-possible-motion).
If $s,t$ pass the same tests put $r(x)=s(x)t(x)$. For $x=a+g$,
$y=a-g$ the two changes agree only if

$$
     s(x)(1-r(a)r(x))+s(y)(1-r(a)r(y))=0.
$$

Exactly one nonzero summand is impossible. Thus $r(x)=r(y)$.
In other words $r$ is invariant under the reflections $R_a(x)=2a-x$
for all tested sites. Products of reflections give translations
by $2(S-S)$. Doubling is invertible in odd order. When the differences
generate $G$, $r$ is constant.

Conversely suppose $S$ lies in a proper coset of a subgroup $H$.
Translate so $S\subset H$ and pick $b\notin H$. Set $s$ equal to
$-1$ on $b+H$ and $+1$ elsewhere. Take $t(x)=s(-x)$.
The two exceptional cosets are distinct by odd order. The words
are neither equal nor negatives. Reflection preserves the dials,
and on these coset-constant words $t=s\circ R_a$ for every
$a\in S$. That reflection fixes $a$, so it also identifies the
flipped dials. This covers an empty $S$ by choosing $H=\{0\}$.
Translating one member of $S$ to zero proves the minimum-size claim.

This is a test-set theorem in the sense of
[the program experiments](../../programs/test-set-principles/NOTES.md).
Here the reconstruction mechanism is orbit invariance of the
**ratio of two proposed inputs**. The universal invariant observation
in [cofixed points](../../programs/cofixed-points/duals.md#what-happens-in-set)
takes the quotient by just such identifications. Applying it to
the original spins would give the wrong argument.

### A limit of the single-press test

On a cyclic group of even order, two adjacent sites already force
$r$ constant on each parity. The only additional ambiguity, up to
global sign, is $t(x)=(-1)^x s(x)$. At a tested site $a$, this
requires $s(a+g)=-s(a-g)$ for every odd $g$. If *all* sites can
be tested, $g=1$ forces $s(x+2)=-s(x)$ everywhere. This is
possible exactly when $4\mid n$. Conversely for such a word the
odd-displacement pair sums cancel at each site and all odd
correlations vanish. Thus the alternating change passes every
single-site test, including the unflipped reading.

One additional test flipping adjacent sites together resolves
the ambiguity. The mixed difference of $C_s(1)$ for these flips
is $4s(a)s(a+1)$ when $n\ge3$, and changes sign under the
alternating change. On the six- and ten-site rings there is no
such ambiguity with all sites tested. The degree-two test in
[FC10](future.md) is over binary polynomials. Integer pair counts
are a different observation.

## One fixed address changes the cost of transport

On the reversible ring of [ER171](../erasure/one-record.md),
interpret each auxiliary bit as a sign. The data must move
clockwise one site. Without a marked site, preserve all pair
dials. Counter-rotate the auxiliary strip, which preserves even
the entire unlabelled pattern. Two layers suffice for even $n$,
four for any $n\ge3$ by using three edge colors after onsite swaps.

Now also preserve the readings after a hypothetical flip at **one
fixed, publicly known site** $a$. We compare the original and
returned word after the same flip. Reference measurements and
verification are outside the circuit. For independent uniform
data and auxiliary bits, let $P_d$ be the best probability of
simultaneously shifting the data correctly and passing both tests.
For $8\le d\le n/24$,

$$
       2^{1-\lceil n/(d-3)\rceil}
       \ \le\ P_d\ \le\
       2^{-\lfloor\lfloor(n-1)/2\rfloor/(6d)\rfloor}.
$$

Thus success is $\exp(-\Theta(n/d))$ in that range. Any fixed
positive success target requires linear depth as $n$ grows.
The direct data-only shift gives the matching linear upper bound.
This holds even when a single marked site leaves many words
indistinguishable.

**Upper bound.** Write $A,A'$ for the bit strips and
$\delta=A'+A$ modulo two. The reflection argument forces
$\delta_x=\delta_{2a-x}$ for every site. In fact the change in
each dial directly reports whether the two reflected partners
agree. It is nonzero exactly when they do, for nonzero displacement.
Thus the test enforces preservation of **all** the parities
$A_x+A_{2a-x}$.

Pack disjoint windows of length $6d$ into the arc of
$\lfloor(n-1)/2\rfloor$ sites immediately clockwise from $a$.
Vary the central $2d$ sites in each window and freeze every other
input. All reflected partners are on the opposite arc. Their output
values are fixed, because the varying inputs are more than $d$
sites from the outside of their windows.

In each window the data shift on the central $4d$ sites and the
prescribed auxiliary changes on the right middle $d$ sites together
have conditional probability at most half. Indeed the
[ER172 label](../erasure/one-record.md#one-window) gives at most
$2^{3d-1}$ labels for $2^{4d}$ assignments to the variable inputs.
On success each label fixes all variable data and the right middle
auxiliary inputs, leaving at most $2^d$ assignments. The tests
are conditionally independent, as each depends only on its own
variable inputs. Multiply, then average over the frozen inputs and
the choice of circuit. This bound works for every $d\ge1$.

**Lower bound.** Cut blocks of length $d-3$, allowing a short
last block. Rotate only the first auxiliary positions among the
blocks in the opposite direction to the data by the
[ER173 construction](../erasure/one-record.md#er173--when-a-linear-record-leaves-room-to-move).
It takes at most $d$ layers. If those slots all agree, the auxiliary
strip is unchanged. This event has the displayed probability.

One marked address changes an allowable motion into an obligation
across opposite sides of the ring. This deduction uses the placement
of the address and the dials together. The number of reported
integers alone gives no such prediction.

[Finite checks](check_pair_dials.py) exhaust small test sets, check
the controlled arrow formula and count the local successes. They
do not determine the general optimal circuit.

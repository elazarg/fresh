# What if the observer chooses when to look?

[ER84–85](two-times.md) allow $s$ coordinate reads at one
time and one read a tick later. Give the observer $d-1$ later
looks, one bit each. Let $s\ge1$, $d\ge2$. Compare two clocks.

* **Consecutive.** The later looks come at the next $d-1$ ticks.
* **Selectable.** They can come at any $d-1$ strictly later times.

The starting time is arbitrary. Shorter transcripts are allowed.
Coordinates and waiting times can depend on earlier replies.
The joint law must be independent of the input for every fixed
program. Every single $s$-coordinate snapshot must also be uniform.
The observer sees one such transcript, while a separate reader
sees the whole register and predicts the most recent input.

We study the cost of a reusable encoding for the reversible
updates of [ER63](one-clean-bit.md). For fixed $s,d$, consecutive
looks need only **constant** extra space. Selectable times cost
asymptotically **$\lfloor d/2\rfloor\log_2 n$** mask bits over
$n$ ticks in this encoding, even allowing nonlinear masks. The
same number of read bits gives different costs. The lower bounds here concern the encoding.
[ER91](hidden-histories.md) treats arbitrary reversible predictors.

## ER88 · A mask criterion for a sequence of observations

Keep $m$ independent uniform base signs $x$ fixed throughout,
plus an independent uniform sign $u$. At time $t$ store
$$
       z=c_t M_t(x),\qquad
       y_0=u M_t(x),\qquad y_i=y_0\ell_{t,i}\quad(1\le i\le b).
$$
Here $M_t$ is a fixed sign function. The logical sign $c$ starts
known, the logical label $\ell$ starts uniform on $b$ bits,
and updates have the form $c'=ca(\ell)$, $\ell'=\pi(\ell)$
for a permutation $\pi$. These can depend on program, tick and
input. There are $m+b+2$ physical bits, since $u$ is decoded
from $y_0$ and is never stored separately. Each encoding is a
bijection of the full register. Composing its inverse with the
logical update and next encoding is reversible. The initial law
is uniform on half the physical cube.

Write $D=s+d$. For every nonempty set $T$ of times fitting one
observation schedule require
$$
     \prod_{t\in T} M_t(x)\quad\text{to have Fourier support
     only in degrees at least }D-|T|.                   \tag{1}
$$
This suffices for **all** such updates. Take a product of any
subset of transcript signs, fixing times and coordinates. Each
selected $z$ or $y$ contributes its time's mask. Let $T$ index
the surviving masks after cancellations. At most
$s+d-1-|T|$ base coordinates can also occur. Base signs are
independent of the entire logical trajectory and $u$, so the
moment vanishes if $T$ is nonempty. If $T$ is empty, all later
reads in the product must be base reads. At the first time,
an odd number of $y$ factors gives zero by $u$. With an even
number, $z$ cannot occur and the remaining label is uniform
by the permutation property. These moments are independent
of the input, and for a nonempty product of distinct snapshot
coordinates they vanish. Moments determine the joint law.
A fixed adaptive transcript imposes exactly the constraints
for its realized schedule, so adaptivity is covered.

Conversely suppose the encoding works for every logical update.
Choose $T$ of positive times with room to observe $d-1$ further
times from its earliest member. In the consecutive case require
$\max T-\min T<d$. In the selectable case it suffices to take
$T\subseteq[1,n-d+1]$ with $|T|\le d$. Read $z$ at those times,
starting with $\min T$. Use the remaining $s+d-1-|T|$ reads
for any desired product of that many or fewer base signs.
The logical sign can flip according to the input at $\max T$
and otherwise stay fixed. Changing just that input negates the
product. Hence its expectation must be zero, proving (1) on
those times. This test uses the requirement of a **universal**
encoding. An individual logical task might pass with less space.

The full reader recovers the logical state. Consequently the
construction attains the entire bias $B(n,2^b)$ of ER63,
including near-optimal prediction for $2^b/\sqrt n\to\infty$.

## ER89 · Consecutive looks and the cost of a period

For $n\ge2d$ the base size in this encoding obeys
$$
                m\ge (2-2^{1-d})(s+d)-d.                  \tag{2}
$$
Equality is achievable whenever $2^{d-1}$ divides $s+d$.
For example, $s=5$ and three times give $m=11$.

Take $d$ consecutive positive times early enough for the converse.
For each nonempty subset $T$, the sum over base coordinates of
the probabilities that flipping that coordinate changes the mask
product is at least $D-|T|$. Indeed Fourier expansion counts each
squared coefficient with multiplicity its degree. For a fixed
base edge, either all masks agree across it or exactly half the
$2^d$ subsets have changing product, by toggling one changing
member. Thus
$$
         2^{d-1}m\ge (2^d-1)D-d2^{d-1}.
$$
This is the [Bierbrauer–Friedman bound](https://digitalcommons.mtu.edu/michigantech-p/3719/)
on the orthogonal array formed by $x$ and the $d$ masks. Here
the temporal tests give its required strength $D-1$.

For linear masks assign each base bit a column of $d$ binary
entries. Mask $j$ is parity of the bits whose column has a one
in row $j$. Use $D/2^{d-1}$ copies of every nonzero column,
then remove **one copy of each unit column**. Each nonempty
subset originally had weight $D$, and now has weight $D-|T|$.
Repeat this list of $d$ masks cyclically. A consecutive schedule
uses no phase twice. This proves equality. Rounding the copy
count up gives an additive $O_d(1)$ overhead for other $s$.

## ER90 · The cost of waiting between observations

For selectable times and fixed $s,d$, set $h=\lfloor d/2\rfloor$.
The minimum base size for universal encoding is
$$
                  h\log_2 n+O_{s,d}(\log\log n).
$$

**Lower bound.** Take all products of at most $h$ masks on
$[1,n-d+1]$, including the empty product. Distinct products
are orthogonal by (1), since their symmetric difference has
size at most $2h$. There are only $2^m$ dimensions. In fact,
put $a=\lfloor(D-2h-1)/2\rfloor$. Multiplying each product by
each base parity of size at most $a$ still gives an orthonormal
family. For the same time subset use ordinary parity orthogonality,
and for different ones use $2a<D-2h$. Hence
$$
  2^m\ge\sum_{j=0}^h\binom{n-d+1}{j}
                \sum_{i=0}^a\binom mi ,
$$
giving $m\ge h\log_2 n+a\log_2\log_2 n-O_{s,d}(1)$.

**Construction.** Use the standard [binary BCH parity checks](https://www.math.toronto.edu/swastik/courses/rutgers/codes-S16/lec5.pdf#page=5).
Give the $n+1$ times distinct nonzero names $v$ in the field
of $2^l$ elements for $l=\lceil\log_2(n+2)\rceil$. Start with
binary rows
$$
                   (1,v,v^3,\ldots,v^{2h-1})
$$
using $l$ binary coordinates per field element. Every nonempty
sum of at most $d$ rows is nonzero. Odd sizes use the first bit.
If an even sum vanished, squaring in the field would give zero
power sums of all orders $1,\ldots,2h$. For $j$ distinct names,
$j\le2h$, the matrix of powers $1,\ldots,j$ is invertible by
Vandermonde and nonzero names. Its columns cannot sum to zero.

Finally append $O_{s,d}(\log l)$ binary linear checks to the
$1+hl$ coordinates to give every nonzero vector weight at
least $D-1$. Only $O_{s,d}(l^{D-2})$ low-weight vectors need
attention. For independent uniform check columns each fixed
nonzero vector has independent fair added bits. With $R$ columns
the chance of fewer than $D-1$ added ones is
$O_{s,d}(R^{D-2}2^{-R})$. A union bound works for a sufficiently
large multiple of $\log l$ and finite enumeration finds such
columns. Use these extended rows as parity masks. Every relevant
sum has weight at least $D-1$, sufficient for (1).

[ER91–94](hidden-histories.md) show that waiting costs logarithmic
extra space even for a reversible machine built solely for prediction.
The leading coefficient remains open. [ER96–97](approximate-observations.md)
show how strongly this depends on exact observation laws.

[Try four looks](observation-times.html) with $s=1$, $d=4$.
In the example the eight ticks use names $0,1,2,4,3,6,5,7$.
For name $v$, the first eight mask entries indexed by three-bit
$j$ are $1+v\cdot j$ over the binary field. Every nonzero affine
function has weight at least four. Odd sums and distinct pairs
therefore pass (1). A four-row sum vanishes exactly when the
names XOR to zero. No four consecutive names do, yet ticks
1, 2, 3 and 5 do. Appending $v^3$ in the field of eight elements
prevents all four-row cancellations by the power-sum argument
above, including when one name is zero (use the nonzero names).

[Finite checks](check_observation_times.py) · [Two times](two-times.md)

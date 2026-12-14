# Three-party group products require at least square-root communication

[Rank example](three-blocks.md) · [Checks](check_group_powers.py) · [Literature](../LITERATURE.md#streams-and-promises)

Let $H$ be any finite nonabelian group. Three players hold respectively
$X,Y,W\in H^n$. They must decide if $XYW=1$ on every input, with
worst-case error at most $1/3$. Allow public randomness and any number
of rounds of ordinary interactive communication. We count worst-case
bits, with the next speaker specified by the protocol tree.

**Result.** If the protocol uses $C$ bits, then
$$
                     C > \frac{\sqrt n}{4}-9 .
$$
The constant is uniform in $H$. In particular $R_3(H^n)=\Omega(\sqrt n)$.
[Theorem 7 of Gowers and Viola, ITCS 2022](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.80/LIPIcs.ITCS.2022.80.pdf#page=3)
gives $\Omega(\log n)$ and asks whether a linear lower bound holds.
Their smaller error convention is covered here. This proof draft
leaves the linear question open. It has not received independent
review and no priority claim is intended.

The proof looks at **every pattern of altered coordinates together**.
A cheap protocol would turn them into a low-degree real polynomial
approximating the test for zero. The key estimate cuts off the
whole high-degree tail at once, without paying for the number
of Fourier terms.

## TM54 · From communication to a weighted sum of local functions

Take $G=H^n$ and fix any $h\ne 1$ in the commutator subgroup
$[H,H]$. This exists because $H$ is nonabelian. For
$u\in\{0,1\}^n$ let $g(u)_j=h^{u_j}$. Write $Z=W^{-1}$ so we
are testing $XY=Z$. Sample $X,Y$ independently and uniformly
and set $Z=XYg(u)$. Every pair is independent uniform for each
$u$. The correct answer is $[u=0]$ on every sample.

Let $p(u)$ be the expected acceptance probability including coins.
For each $S\subseteq[n]$ there exist real functions $p_S$ of the
indicated bits such that
$$
 p(u)=\sum_S p_S(u_S),\qquad
       \sum_S 2^{|S|/2}\|p_S\|_\infty \le 2^{C/2}. \tag{1}
$$
The statement applies to any acceptance rule with this communication
budget, without a correctness assumption.

### One box

Use uniform probability for all group norms. For an irreducible
unitary representation $\rho$ of dimension $d_\rho$ write
$\widehat A(\rho)=\mathbb E_x A(x)\rho(x)$. We use the usual
finite-group identities, as in [Gowers and Viola on finite group Fourier analysis](https://eccc.weizmann.ac.il/report/2021/017/download/#page=10).
In particular
$$
      \sum_\rho d_\rho\|\widehat A(\rho)\|_F^2=\|A\|_2^2 .
$$
The irreducibles of a direct product are tensor products of those
of its factors. Indeed these tensor characters are orthonormal by
factorization and their squared dimensions sum to $|G|$. Define
$S(\rho)$ to be the coordinates whose factor has dimension greater
than one. Then $d_\rho\ge 2^{|S(\rho)|}$, and $\rho(g(u))$ depends
only on those bits. Every one-dimensional representation kills
commutators.

For a product of three real indicators $A(X)B(Y)D(Z)$ its expectation
is
$$
 \sum_\rho d_\rho\operatorname{tr}\left(
      \widehat A(\rho)\widehat B(\rho)\rho(g(u))
      \widehat D(\rho)^*
 \right). \tag{2}
$$
For clarity, insert the character expansion of
$|G|[xyg(u)z^{-1}=1]$ under three independent uniform draws.
This yields (2) directly, including the order of the factors.
The shift need not be central.

Put $a_\rho=\sqrt{d_\rho}\|\widehat A(\rho)\|_F$ and analogously
$b_\rho,e_\rho$ for the other two indicators. By unitarity and
the Frobenius norm inequality, the absolute value of the **whole**
$\rho$ term is at most
$$
                 d_\rho^{-1/2}a_\rho b_\rho e_\rho .
$$
Group the terms by $S(\rho)$ and take real parts. Their weighted
sum of sup norms is therefore at most
$$
       \sum_\rho a_\rho b_\rho e_\rho
       \le \|A\|_2\|B\|_2\|D\|_2 ,
$$
by Cauchy–Schwarz, bounding the largest $e_\rho$ by its Euclidean
norm. Taking a separate pointwise supremum in each term costs
nothing further.

### The full protocol

Fix the coins. Each accepting leaf is a box in the independent
input space. If only a local player knows the answer, intersect
the leaf with that player's acceptance set. The resulting boxes
are still disjoint. Their product masses sum to at most one,
and the last displayed bound is the square root of such a mass.
Thus the sum over at most $2^C$ boxes is at most $2^{C/2}$.
Averaging over coins preserves (1). The use of product mass
here does not require the three players' inputs to be jointly
independent in the experiment.

## TM55 · Approximate degree forces communication

Keep terms with $|S|\le d$ in (1). Each is exactly a multilinear
polynomial of degree at most $d$ on the Boolean cube, and the
uniform truncation error is at most
$$
                         2^{(C-d-1)/2}. \tag{3}
$$
More generally, if on every shifted experiment the correct value
is a prescribed Boolean function $F(u)$, then
$$
             \widetilde{\deg}_{\,1/3+1/32}(F)\le C+9
$$
by taking $d=C+9$. Here approximate degree is the least degree of
a real polynomial uniformly approximating the function to the
specified absolute error. This also gives linear communication
for a different total task, deciding whether an odd number of
coordinates fail the identity. On the shifts this gives parity,
which is orthogonal in sign form to degree less than $n$.

For the identity test itself we need the familiar square-root
lower bound for approximating NOR. Here is a short verification
with constants. Symmetrize the polynomial over all inputs of
weight $t$. A monomial of size $j$ averages to
$\binom{t}{j}/\binom{n}{j}$, so the result $P(t)$ has degree
at most $d$. Put $\eta=1/3+1/32$. We have $P(0)\ge 1-\eta$ and
$|P(t)|\le\eta$ for integer $1\le t\le n$.

Suppose $16d^2\le n$. Interpolate at $1$ and $16i^2$ for
$i=1,\ldots,d$. The absolute coefficient for extrapolating from
$1$ to $0$ is
$$
   \prod_{i=1}^d (1-1/(16i^2))^{-1}\le 8/7,
$$
using $\sum_{i\ge1} i^{-2}<2$ and $\prod(1-a_i)\ge1-\sum a_i$.
For $16i^2$ the absolute coefficient is
$$
 \frac1{16i^2-1}\prod_{j\ne i}\frac{j^2}{|j^2-i^2|}
 =\frac{2(d!)^2}{(16i^2-1)(d-i)!(d+i)!}
 \le\frac{2}{15i^2}.
$$
Hence $1-\eta\le\eta(8/7+4/15)$, a contradiction. This proves
the claimed bound. A machine making $q$ changes among the three
input blocks with $B$ bits of memory induces a protocol of cost
$qB$. The lower bound holds equally with arbitrary erasure or
reversible transitions.

## TM56 · Why the same estimate stops at square root

Can a better application of (1) alone prove a linear bound? No.
Even requiring a function with values in $[0,1]$ and error at most
$1/3$, the smallest possible logarithm of the weighted sum in
(1) for NOR is $\Theta(\sqrt n)$ for large $n$.

For the upper bound take $n\ge2$ and the Chebyshev polynomial
$T_j$, defined by $T_0=1,T_1=x,T_{j+1}=2xT_j-T_{j-1}$.
Let $t=\sum u_i$, $x(t)=1+2(1-t)/(n-1)$, and $j=\lceil2\sqrt n\rceil$.
Use
$$
            p(u)=\left(\frac{T_j(x(t))}{T_j(x(0))}\right)^2 .
$$
On $1\le t\le n$ the numerator before squaring has magnitude at
most one, by the cosine identity. At zero the denominator before
squaring is at least $\cosh 4$, since
$\operatorname{arcosh}((n+1)/(n-1))=2\operatorname{artanh}(1/\sqrt n)$.
At zero the answer is exact.

The weighted sum for a chosen decomposition is submultiplicative
under multiplication of functions by taking unions of supports.
The displayed affine $x(t)$ has a decomposition of cost at most
$3+4\sqrt2$. The recurrence thus gives a decomposition of $T_j$
of cost at most $20^j$ by induction. Squaring yields cost
$2^{O(\sqrt n)}$. The reverse bound follows from (3) and
interpolation with twice the logarithm of the cost rounded up in
place of $C$.

This polynomial is a witness for the relaxation only. No protocol
for it has been constructed.

## TM57 · What is missing from a box decomposition?

[TM58–60](split-factor.md) impose a necessary condition on all
three sides of a common transcript. They settle the linear lower
bound for the order-eight example when one party is restricted to
adaptive parity replies.

Is $R_3(H^n)=\Omega(n)$ for every fixed nonabelian $H$, as asked by
Gowers and Viola? A first test case is the order-eight group in
[TM51](three-blocks.md#tm51--which-local-tests-have-to-agree-across-cuts)
with $x,y$ two-bit vectors and bilinear term $x_2y_1$.
A protocol needs a **common partition** into boxes whose indicators
produce all terms in (2). TM56 discards this requirement. Can
nonnegativity or compatibility across the same protocol tree
prevent the cancellations that make the Chebyshev example cheap?

[Checks](check_group_powers.py) · [Research priorities](../FRONTIERS.md)

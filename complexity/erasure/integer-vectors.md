# A fixed number of hidden bits gives one prediction exponent

[Snapshot model](local-marginals.md) · [Checks](check_integer_vectors.py) · [One known bit](one-clean-bit.md)

**ER77, resolved.** Let an observer inspect any $w-h$ of the
$w$ physical bits after any prefix. Every such snapshot must be
uniform, even conditional on the fixed input and the program.
A separate reader sees the full state, the program and the time.
The machine starts uniformly on half the cube and uses a
permutation for each tick and input bit. We maximize the bias
(twice success probability minus one) in predicting the latest
bit, guaranteed at each tick and fixed prefix. As in
[ER74](local-marginals.md), the random program is independent
of the inputs and free.

For **every fixed** $h\ge2$,

$$
        \sup_{w\ge h} A_{w-h}(n,w)=\Theta_h(n^{-2/3}).
$$

For $h=1$ it is $1/n$. For $h=3$ the allowed distributions can
now involve quadratic Boolean functions, yet the exponent stays
the same. Arbitrarily many physical bits do not change it.
The estimate concerns the best width. We give separate bounds
below when width is limited.

The main obstacle is that the possible density deviations can
be highly correlated. Tracking a probability for each deviation
and treating them as orthogonal would give a false inequality.
Instead we separate out components shared by many deviations.
The separation has to work simultaneously for **all future input
words**, since a choice of basis made afresh at each tick could
invent apparent progress.

## From snapshots to integer vectors

Write $P(x)=\prod_{j=1}^w x_j$ for $x_j\in\{-1,1\}$. At any
prefix and fixed program the density relative to the uniform
cube is $1+f$ for a balanced sign $f$. By the Fourier test in
[ER74](local-marginals.md#er74--what-can-remain-hidden), $g=Pf$
has degree at most $h-1$. Its Fourier coefficients lie in
$2^{2-h}\mathbb Z$. To see this, express $(1-g)/2$ as a multilinear
polynomial in the bits $(1-x_i)/2$. Its coefficients are integers
by inclusion-exclusion on subsets, and substitution introduces
denominators at most $2^{h-1}$. Multiplying by two gives the claim.

Use the Fourier coefficients of $2^{h-2}g$ as the vector.
It has integer entries and squared norm $R=4^{h-2}$ by Parseval.
Its dimension is $D=\sum_{i=0}^{h-1}\binom wi$. Products of
two copies of $P$ cancel, so inner products are exactly $R$
times the inner products of the corresponding deviations.

Fix a program. At a cut, index each past by the **function**
taking a future word to the vector at the end of that word.
Applying the same suffix to two states preserves the inner
product of their deviations because it permutes the physical
cube. In particular these vector functions satisfy the following
condition for every pair $v,w$ of functions, including the same
function twice. For any equal-length future prefixes $a,b$,

$$
       \langle v(az),w(bz)\rangle
                  \text{ is independent of the common tail }z. \tag{1}
$$

The prefixes $a,b$ need not be equal. Taking them both empty
shows that functions agreeing at one word are identical. Our
proof only uses the integral vectors at the **terminal** layer
and (1). In particular the same upper bound holds if the
uniformity test is performed only at the end, for each fixed
word and program.

## ER78 · Separating a common component across every continuation

Consider a finite family of functions as in (1), with values
in $\mathbb Z^D$ of squared norms between one and $R$. Put

$$
              H=16R^2,\qquad M=(2R^2 H)^R.
$$

**Splitting rule.** Suppose $H$ distinct functions $v_i$ have
the same squared norm $r$ and common pairwise inner product
$c$ with $0<c<r$. At each future word take the mean $\mu$
of these vectors there, and round it coordinatewise to the
nearest integer $u$. Then $u$ has squared norm $c$ and
$\langle u,v_i\rangle=c$ for every $i$. One may therefore
replace $v_1$ by the two orthogonal functions $u,v_1-u$
with squared norms $c,r-c$. The enlarged family still obeys (1).

**Proof.** The centered vectors have Gram matrix
$(r-c)(I-\mathbf 1\mathbf 1^\top/H)$. Hence the variance of
each coordinate over the $H$ vectors is at most $R/H$, by the
operator norm of the centered matrix squared and divided by $H$.
An integer-valued variable with mean of fractional part $t$
has variance at least $t(1-t)$, by taking the expectation of
the product of its differences from the two adjacent integers.
Consequently $\|u-\mu\|_\infty\le 2R/H$, with no rounding tie.
We have $\|\mu\|_1\le R$ because each integer vector has
one-norm at most its squared norm. Also $\|u\|_1\le2R$.

For each old vector $x$ at any word, the integer $u\cdot x$
is within $2R^2/H$ of $\mu\cdot x$. It is uniquely determined
by rounding that inner product. Moreover for two means made
this way, even at different words,

$$
                |u\cdot u'-\mu\cdot\mu'|\le 6R^2/H<1/2.
$$

All the mean products in (1) are independent of the common
tail by linearity. Rounding their values proves the same for
the new products, including comparisons of $u$ with itself on
two different future prefixes. Subtraction then covers $v_1-u$.
Finally $\mu\cdot v_i=\|\mu\|^2=c+(r-c)/H$ at the same word.
Rounding gives $c$ in both cases, proving the rule.

**When the rule stops.** At any chosen word each coordinate
belongs to the support of at most $M$ distinct remaining
functions. Here is a direct counting argument. Among more
than $(2R^2H)^s$ distinct integral vectors of common squared
norm $s\le R$ one can find $H$ with constant pairwise inner
product, possibly zero. At $s=0$ the premise is impossible.
Otherwise take $H$ disjoint supports if available. Failing
that, a maximal disjoint collection covers at most $RH$
coordinates and each support meets their union. Some coordinate
and common nonzero value occur on more than $(2R^2H)^{s-1}$
vectors, since there are at most $2R$ possible nonzero values.
Delete that coordinate and induct on the smaller squared norm.
Restoring it gives positive common inner product.

Now if more than $M$ distinct remaining functions use one
coordinate, select a common norm and common nonzero value there
(at most $2R^2$ choices). Delete the coordinate and apply the
count just proved. Restoration gives a family to split.
Distinctness ensures $c<r$. This contradiction proves the bound.

**Example.** With three missing bits use a selector coordinate
$x_1$, a common coordinate $x_2$ and fresh $x_i$ for each
possible past. The allowed functions

$$
    g_i=\tfrac12(1+x_1)x_2+\tfrac12(1-x_1)x_i
$$

have pairwise inner product $1/2$. Their scaled coefficient
vectors have squared norm four and share two of the four entries.
Splitting separates the selector's two branches. In general
(1) makes such a split usable even when future permutations
change which coordinates exhibit the common part. The pieces
are auxiliary vectors and need not be physical densities.

## ER79 · Paying for every split

Here is the resulting bound, valid for any integer $L\ge1$,

$$
 n A_{w-h}(n,w)
 \le \sqrt{M/2}\;R\min\{8MD,\;8L+4\sqrt{n/L}\}. \tag{2}
$$

The large constants make this a structural bound. They are far
from the sharp estimates known at $h=2$.

**Track the average.** Average over fair independent inputs.
Start with mass one on the function describing all futures from
the initial state. After each bit, restrict each current function
to each of its two possible next bits, giving each restriction
half its mass. Combine identical functions by adding masses.
Apply ER78 until no further split is possible. When splitting,
give **both** pieces the whole mass of their parent. This
preserves the weighted vector sum at every future word.
Condition (1) persists under restrictions, since we can prepend
the two chosen bits to $a,b$.

The mass weighted by squared norm is always exactly $R$.
Unweighted total mass starts at one and increases by the
parent mass at each split. Thus it stays at most $R$ and
**the sum of all masses ever split is at most $R-1$**.
Each round of splitting is finite. Within one round, the
nonnegative integer $\sum_v(\|v\|^2-1)$ over the current
pieces strictly decreases at each split and cannot increase
when identical pieces combine.

Let $p$ be the mass list just before a tick. In the union of
the two sets of restrictions let $a,b$ be the two lists
conditional on the input bit. Each is a permutation of $p$
padded with zeros. Two distinct current functions cannot
coalesce on the **same** input, by (1) with empty prefixes.
Put $q=(a+b)/2$, the masses before the next splits.

Fix a common remaining word and let $v_i$ be the restricted
vectors there. At this word at most $2M$ vectors use any one
coordinate, since each input side was already split at the
previous cut. If $G$ is the best signed prediction score on
this tick under fair inputs, then

$$
 G\le \frac{1}{2\sqrt R}\left\|\sum_i(a_i-b_i)v_i\right\|_2
 \le \sqrt{M/2}\,\|a-b\|_2.
$$

Indeed $G$ is the total variation between conditional laws.
Pushing them through the **same** suffix preserves this distance.
The first bound follows by Cauchy–Schwarz and Parseval applied
to the difference of terminal densities. The second uses
Cauchy–Schwarz on at most $2M$ terms in each coordinate, then
$\|v_i\|^2\le R$. The ability to choose a common suffix is
what lets a terminal observation rule control earlier readouts.

**Charge the larger entries.** Write $V_L(x)$ for the sum of
the largest $L$ entries in decreasing order with weights
$L,L-1,\ldots,1$, padding with zeros. For nonnegative permutation
images $a,b$ of a vector with at most $L$ nonzero entries,

$$
            \|a-b\|_1\le4\left(V_L(a)-V_L(q)\right).
$$

To verify this, first take indicator vectors of size $k\le L$
with $j$ elements unique to each. The potential drop is $j^2/2$
if $k+j\le L+1$, and otherwise one subtracts
$(k+j-L-1)(k+j-L)/4$. This leaves at least $j/2$.
Integrate the indicators of exceeding each height. The
potential of an average is bounded above by integrating the
averaged indicator potentials, by subadditivity. For a single
vector its corresponding integral is exact by sorting.

Put $\alpha=R/L$, $C(x)=\min(x,\alpha)$ and $E(x)=x-C(x)$
coordinatewise. The preceding inequality applies to $E(a),E(b)$,
and $E(q)\le(E(a)+E(b))/2$. Thus the sum of
$\|E(a)-E(b)\|_2$ over ticks is bounded by four times the
available potential $V_L(E(p))$. Initially this is at most $L$.
A split of mass $s$ can increase it by at most $2Ls$, even if
the pieces join existing entries, by monotonicity and the
one-Lipschitz property of $E$. So the sum is at most $8LR$.

**Charge the smaller entries.** Use the clipped quadratic
$J(x)=\sum_i(x_i^2-E(x_i)^2)$. The [ER75 clipping inequality](local-marginals.md#er75--a-bound-independent-of-the-number-of-physical-bits)
gives $\|C(a)-C(b)\|_2^2\le4(J(p)-J(q))$. The initial value
is at most $2\alpha$, and a split of mass $s$ increases $J$
by at most $4\alpha s$ since the scalar derivative is bounded
by $2\alpha$. The sum of the norms over ticks is therefore
at most $4R\sqrt{n/L}$ by Cauchy–Schwarz. Adding the two
estimates proves the second bound in (2).

For the first bound take $L=MD$. There are at most $MD$
distinct active functions at a cut by counting nonzero
coordinates. Use the larger-entry inequality on the whole
list with no clipping. Finally average over programs. Every
guarantee on each word must hold on fair inputs.

Taking $L=\lceil n^{1/3}\rceil$ proves the upper half of ER77.
The [two-hidden-bit construction](local-marginals.md#er76--one-operation-per-tick-suffices-for-the-order)
already supplies the lower half for $w\ge\max(h,\lceil n^{1/3}\rceil)$.
It preserves the stronger condition at every prefix.

## ER80 · When the number of hidden bits grows

The proof gives a quantitative gap between two regimes. If
$2\le h\le(\tfrac12-\epsilon)\log_2\log_2 n$ for any fixed
$\epsilon>0$, then $R\log R=o(\ln n)$ and $M=n^{o(1)}$.
The best bias over widths is still $n^{-2/3+o(1)}$.

At the other end, take $h-1$ label bits and represent the known
bit by the parity of all $w-h+1$ remaining bits. Start with
uniform labels and a uniform encoding of parity zero. Implement
[ER63](one-clean-bit.md#er63--preserving-a-uniform-law) by permuting
labels and conditionally flipping one bit of the parity block.
The label remains uniform and conditional on it the block is
uniform on one parity class. A snapshot of $w-h$ bits always
omits a block coordinate and therefore sees independent fair
bits. The reader can decode parity. Thus for every $w\ge h$,

$$
           A_{w-h}(n,w)\ge B(n,2^{h-1}).
$$

If $h-\tfrac12\log_2 n\to+\infty$ this approaches the universal
one-known-bit ceiling $\mathbb E|S_n|/n$ in relative error by
[ER65](one-clean-bit.md#er65--the-width-for-near-equality).
Every initial half-cube can be renamed to the known-bit
initialization, giving the matching upper bound.

**Open.** At what growth rate of $h$ does the exponent first
change? The proof loses a large factor when extracting common
components. At fixed $h=3$ a different gap concerns width.
The upper bound for total bias grows at most quadratically
in $w$, whereas the known construction grows linearly before
saturation. Can general reversible transitions exploit the
additional directions? [ER81–83](exchangeable.md) rule out a
superlinear gain for freely rearrangeable families. [ER84–85](two-times.md)
change the test itself by looking across one tick.

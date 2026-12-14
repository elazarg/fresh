# When can two families of averages share their subtractions?

[One family](negative-gates.md) · [Composition guide](../RESOURCES.md) · [Checks](tests/check_two_tables.py)

Take a table of $N=2^n$ scores in $[0,1]$. A binary labeling of
the points requests the ordinary mean and all conditional means
on the two halves of each nonzero parity test. Give the same table
two different labelings. We require all the answers.

As in RU21, use exact real binary linear gates with arbitrary
coefficients and free fan-out. Every value must stay in $[0,1]$
on all inputs. Charge any gate with a negative coefficient as a
subtraction. Seek circuits with $o(N\log N)$ total gates. Normalize
nonzero signals as in RU21 so every value is a genuine average.

## RU24 · Disjoint requests that share almost everything

For arbitrarily large odd $n$ there are two ways to choose the
second labeling, with the first one fixed.

| Pair | Common requested means other than the grand mean | Subtractions needed in a fast circuit |
|---|---:|---:|
| One labeling and a permutation acting within common groups | None | $(1+o(1))N$ |
| One labeling and field cubing | None | $(2+o(1))N$ |

Each labeling separately needs $(1+o(1))N$. The lower bounds and
the circuit conversions are unconditional. The existence of fast
unrestricted Walsh circuits used for all the upper bounds follows
from the [Fourier preprint](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex).
Counting identical final answers misses the entire difference.
If even one negative intermediate is allowed, [RU20](negative-gates.md)
uses a single shared subtraction for both pairs.

**The first permutation.** Split each point into $x$ of $t$ bits
and $z$ of $l=n-t$ bits. Take $t$ odd with $t=O(\log n)$
and $2^t>n+t+1$. On $x$ take $\sigma(x)=x^3$ in the binary
field of size $2^t$. By the calculation in RU25 this permutation
has no nonzero affine output component for $t\ge3$.

Choose $l$ Boolean functions of $x$ linearly independent modulo
the span of $1$, the $t$ coordinates of $x$ and the $t$ coordinates
of $\sigma(x)$. This is possible by dimension since there are $2^t$
dimensions in all. Write their values as the vector $h(x)$. Use
the second labeling
$$
                      (x,z)\longmapsto(\sigma(x),z+h(x)).
$$
It is bijective. A mask with nonzero $z$ part cannot agree with
an original parity, even up to complementation, by independence
of the chosen functions modulo that span. A nonzero mask on the
first part alone cannot agree by the property of $\sigma$.
Thus no requested half is shared.

**The common computation.** Group the nonzero masks on $z$ into
$d$-dimensional spaces by [RU22](negative-gates.md#ru22--approaching-one-subtraction-per-input),
using $d=\lceil\log_2 n\rceil$ for large $n$. There are
$2^{l-d}$ groups intersecting only at zero, and fewer than
$2^{l-d}$ leftover nonzero masks. For a basis matrix $B$ of
one group, produce the means on the joint labels $(x,Bz)$.
This is a uniform table of $2^{t+d}$ cells. Under the second
labeling these same cells are simply permuted by
$$
                   (x,y)\longmapsto(\sigma(x),y+Bh(x)).
$$
The averaging recursion of RU17 on each ordering of the cells
therefore gives all requested masks with $z$ part in that group.
Use the same procedure with one-row matrices for leftover masks.

To obtain the cell means, take the original Walsh transform once
and invert on each of the indicated mask subspaces, exactly as
in RU22. The number of cell means is at most
$2^{l-d}2^{t+d}+2^{l-d}2^{t+1}=N+2N/2^d$. The signed transform
and local inversions need the original transform cost plus
$O(N(t+d))$ gates. The two-part conversion of RU22 realizes
these cell means with at most one subtraction each and genuine
averages throughout. Both final recursions cost $O(N(t+d))$
convex gates. The lower bound already holds for one labeling.

## RU25 · When the second labeling costs a full second budget

Here is a sufficient condition on a permutation $\pi$ of the
binary cube. Suppose all pairs of nonconstant parity signs in
the two coordinates have correlation $N^{-1/2+o(1)}$ **or less**
in absolute value on the uniform cube. Then every fast circuit
for the joint request has at least $(2-o(1))N$ subtractions.

**Proof.** For any two affine subspaces $A,B$ of densities
$\alpha,\beta$ in their respective labelings,
$$
 \Pr[x\in A,\ \pi(x)\in B]\le\alpha\beta+N^{-1/2+o(1)} .
$$
Each affine indicator is a signed sum of parity characters with
coefficient absolute values summing to one, by expanding the
defining independent equations. Only the two constant terms
supply the product, and single nonconstant terms average to zero.

Use the backward mixture walks of [RU21](negative-gates.md#ru21--an-entropy-bound-when-every-value-is-nonnegative),
stopping at each subtraction. Discard the ordinary mean from the
output list. For a node with distribution $D$ let $s$ be its
support size. Take $A,B$ to be its affine spans in the two
labelings. The sum $P$ of probabilities of reaching this node
over both lists of outputs is bounded by
$$
               P\le \frac{2s}{N}(1/\alpha+1/\beta-2)\le4 .
$$
Indeed a reachable half contains the support, at most
$1/\alpha-1$ halves qualify in the first labeling and each
contributes at most $2s/N$. Repeat for the second.

Every source contributes at most $(2+o(1))n$ bits of output
entropy in total. To see this, let $e_N$ bound the correlations,
taking $e_N=N^{-1/2+o(1)}$. For $s\le Ne_N\log N$,
use $P\le4$ and $H(D)\le\log_2 s\le(1/2+o(1))n$.
Otherwise $s/N\le\alpha\beta+e_N$ implies
$s/N\le(1+o(1))\alpha\beta$. Consequently
$$
                P\le(2+o(1))(\alpha+\beta-2\alpha\beta)
                  \le 2+o(1).
$$
All ordinary gates contribute $o(Nn)$ since each costs at most
four bits in the entropy inequality. The outputs have total
entropy $4(N-1)(n-1)$. Dividing proves the bound. Two separate
RU22 circuits attain it given a fast Walsh circuit.

**A concrete permutation.** For odd $n\ge3$ cubing in the field
$F$ of order $N$ is bijective because $3$ is coprime to $N-1$.
For completeness here is the usual Gold-function calculation.
Write $\mathrm{Tr}$ for absolute trace to the binary field.
Every linear functional is $\mathrm{Tr}(ax)$ since the trace
pairing is nondegenerate (for $a\ne0$ take $x=a^{-1}$ and use
odd $n$). For $b\ne0$, square the mean of
$(-1)^{\mathrm{Tr}(ax+bx^3)}$ and write the two arguments as
$x,x+u$. Averaging over $x$ gives zero unless
$$
           (bu)^{2^{n-1}}+bu^2=0,
$$
by trace invariance under squaring. Squaring the equation leaves
$bu+b^2u^4=0$. Only $u=0$ and the unique cube root of $1/b$
survive. Hence the absolute mean is at most $\sqrt{2/N}$.
This proves the correlation hypothesis and excludes a common
nonconstant half. The character estimate is classical. Here
it limits sharing inside a circuit.

## RU26 · What predicts the amount shared?

Can one characterize the leading subtraction cost by efficient
families of common partitions? RU24 constructs such partitions,
while RU25 prices every possible source separately. Are there
pairs for which the entropy accounting permits sharing almost
everything but every realization requires two full budgets?

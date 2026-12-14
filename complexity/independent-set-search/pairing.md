# One archived bit at the width where pairs start to fit

[Wide feedback](wide.md) · [Model](feedback.md) · [Finite certificates](check_pairing.py)

**IS11.** The width threshold in [IS10, (4)](wide.md) has an
integer formula. The same argument gives the cost a little below
that width. One bit of memory at the decoder can save exactly one
test here, even though no remaining test can read it.

Use one common delay $\ell=\lfloor\lambda d\rfloor$ with fixed
$0<\lambda<1$, followed by one of $W$ private batches. Allow any
integer $W$. Write $B$ for the number of labels available to the
decoder and $e=1$ for $B=1$, $e=0$ for $B\ge2$.

Along any sequence satisfying
$(d/2+\sqrt{\ell/2}-W)_+=o(\sqrt d)$, for all sufficiently
large $d$, **use the IS8 minimum with just one added constraint**

$$
                 g\le 2(W-1)-d-e. \tag{1}
$$

Explicitly put $D(j)=j(j+1)/2$, $J(x)=\max\{j\in\mathbb Z_{\ge0}
\mid D(j)\le x\}$, $p=d-1-g$. Then the cost is

$$
  2d+\ell-1-\max_{0\le g\le J(\ell),\ g\text{ satisfies (1)}}
  \left(g+J(p+\ell-D(g))\right). \tag{2}
$$

In this range the possible $n=J(p+\ell-D(g))$ are much smaller
than $p$, so (2) uses the short form of IS8. Let $g_*$ be the
smallest maximizer **without** (1). The least width attaining
the unlimited-width optimum is exactly

$$
           W_*=1+\left\lceil\frac{d+g_*+e}{2}\right\rceil .
           \tag{3}
$$

Indeed $g_*=\sqrt{2\ell}+O_\lambda(1)$ by IS10, so (2) applies
at this width and one below. Monotonicity in $W$ handles all
smaller widths. Removing one unit of allowed $g$ increases cost
by at most one, since $J(p+\ell-D(g))$ increases weakly as $g$
falls. Thus recall in this range is worth zero or one test.
A single archived bit realizes its entire value.

## Upper bound by pairing

Use the [IS8 construction](wide.md). Leave the smallest $n+1$ parts
untouched, for one default instruction. Test each other part once.
The $g$ exponents above $p$ take $1,\ldots,g$ common slots and
one private batch each. The remaining common slots and the default
private batch suffice for the untouched parts.

Put $P=p-e$. Among touched exponents from $0$ through $P$, pair
$m$ with $P-m$ whenever available and distinct. If $e=0$, give
the two partners different archive labels. They can both use a
zero signature, spending $P=p$ binary coordinates together.
If $e=1$, one partner spends an extra coordinate to exclude zero.
Again the pair fits. An unpaired exponent gets a private batch
to itself, as does the exponent $p$ when $e=1$. Counting the
orbits of $m\mapsto P-m$ gives at most
$1+\lceil(d+g+e)/2\rceil$ instructions including the default.
This proves sufficiency.

## Why an arbitrary split cannot do better

The difficulty is that a split first test can place some vertices
of a part in the default instruction, or use multiple instructions
for one part. We count the load forced by a single first pattern
in each part. The default batch will be almost entirely occupied
by the untouched parts.

### Locating the private batch length

Fix an optimal strategy. Use its actual private length $p$ and
$g=d-1-p$. Write $m_i$ for the exponent of part $i$ in the
extremal graph with exponents $0,0,1,\ldots,d-1$. Write $x_i,u_i$
for its first and common test counts, $U=\{i\mid x_i=0\}$,
$n=|U|-1$, $r=\sum_i(x_i-1)_+$. Discard empty first tests.
The first cost is $d-n+r$. The construction above with
$g=\min(J(\ell),2(W-1)-d-e)$ comes within $o(\sqrt d)$ of the
unlimited-width optimum in IS10. Hence

$$
 g+n-r=\sqrt{2\ell}+\sqrt{2d}+o(\sqrt d). \tag{4}
$$

We record why this forces
$g=\sqrt{2\ell}+o(\sqrt d)$, $n=\sqrt{2d}+o(\sqrt d)$ and
$r=o(\sqrt d)$. First $m_i\le x_i+u_i+p$ by counting signatures,
so $D((g-1)_+)\le\ell+r$. The cost is $O(d)$ and
$n\le J(p+\ell)$, so (4) first gives
$|g|+|n|+r=O(\sqrt d)$. Now $g\le\sqrt{2\ell}+O(1)$ and
$n\le\sqrt{2(d+\ell)}+O(1)$, so both are positive. On the
default path the untouched parts need $n+\sum_{i\in U}m_i$
slots. The touched parts charge $(m_i-p-1)_+$ to common slots
and extra first tests. The sum of these two charges is minimized
when the untouched parts are smallest, since the extra charge
for an untouched exponent is $\min(m_i,p+1)$. Therefore
$D(n)+D(g-1)\le p+\ell+r$. As in IS10, the function
$x+\sqrt{2(d+\ell)-x^2}$ has slope at least
$1-\sqrt\lambda>0$ up to $\sqrt{2\ell}$. Equation (4) now
forces the stated estimates.

### Controlling the exceptions

For each touched part choose a realized first pattern maximizing
the number $c_i$ of private tests of that part on its instruction.
Then

$$
 m_i\le u_i+c_i+x_i-1+\epsilon_i,\qquad
 \epsilon_i\in\{0,1\},\quad \sum\epsilon_i\le1 .
$$

Indeed equality in the elementary count
$2^{m_i}\le 2^{x_i}2^{u_i+c_i}$ requires every first pattern to
occur and saturate every available signature. In particular such
a part uses the zero second signature on the zero first pattern.
Only one part can do that, even with perfect recall.

Let $a_i=(m_i-p)_+$, $b_i=(u_i-a_i)_+$ and set

$$
 A=\ell-D(g)+r+1,\qquad T=p+A-D(n).
$$

The total deficit $\sum(a_i-u_i)_+$ is at most $r+1$ by the
previous count, since untouched parts have no deficit. Thus
$\sum b_i\le A$. On the default path,

$$
 n+\sum_{i\in U}\min(m_i,p)\le p+A.
$$

The smallest possible left side is $D(n)$. Both $A$ and $T$
are nonnegative and $o(d)$. Consequently no untouched exponent
exceeds $p$, since even one would increase the minimum by at
least $p-(n-1)>T$. The sum of the untouched exponents exceeds
the minimum by at most $T$. At most $T$ default private tests
can lie outside $U$.

Call a touched part regular if $x_i=1$, $u_i=0$ and its entire
part gives the positive first answer. At most

$$
 I=r+g+A+T+1
$$

touched parts fail this condition. Extra first tests account for
at most $r$, positive common allocations for at most $g+A$.
Of the rest, any part with a vertex on the zero first pattern
needs a private default test or the unique zero signature.

### A weight that counts the nearly full batches

Simply summing all coordinates overlooks wasted space next to
large parts. We use the following weight on exponents, in units
of tests. Choose $0<s\le n$ and assume $2n\le P$. On the left
half $[0,P/2]$, set

$$
 w(x)=
 \begin{cases}
 0 & x\le n-s,\\
 n(x-n+s)/s & n-s\le x\le n,\\
 x & n\le x\le P/2 .
 \end{cases}
$$

Reflect by $w(P-x)=P-w(x)$ and extend by $P$ above $P$.
This function is nondecreasing and $L=n/s$ Lipschitz.
For any list of nonnegative numbers summing to at most $P$,
their weights sum to at most $P$. Indeed below the midpoint
$w(x)\le x$ and $w(x)/x$ is nondecreasing for $x>0$.
If one entry exceeds the midpoint, the others therefore have
combined weight at most the weight of their sum, and reflection
finishes the proof. A list of sum at most $P+\delta$ has weight
at most $P+L\delta$ for $\delta\ge0$ by trimming.

All parts together have weight exactly $P(d+g+e)/2$, by
reflection on the integers $0,\ldots,P$. The extra singleton has
weight zero. We upper-bound this total as follows.

* The untouched parts contribute at most $ns+LT$ for integer
  $s$. The smallest $n+1$ parts have at most $s$ nonzero
  weights of at most $n$, and the sum of increases in sorted
  exponents is at most $T$.
* On each touched part, $\min(m_i,p)\le c_i+b_i+x_i-1+\epsilon_i$.
  The weights are unchanged by clipping at $p$. The total
  perturbation $b_i+x_i-1+\epsilon_i$ is at most $A+r+1$
  across all touched parts. Those assigned to the default
  instruction have $\sum c_i\le T$, so they cost at most
  $LT$ in weight plus their perturbations times $L$.
* In each other instruction $\sum c_i\le p$. If $e=0$ this
  suffices to bound the weight by $P$ plus the perturbations
  times $L$. If $e=1$, any instruction containing an irregular
  part pays up to $L$ more, for at most $I$ instructions. With
  only regular parts, one part has weight at most $P$ by itself.
  Two or more require at least one private test beyond the sum
  of their exponents, since only one gets the zero signature.
  Their exponents therefore sum to at most $p-1=P$.

Combining gives the finite inequality

$$
 P\left(\frac{d+g+e}{2}-(W-1)\right)
 \le ns+L(2T+A+r+1+eI). \tag{5}
$$

Choose $s=\lceil\sqrt{1+T+A+r+g}\rceil$. This is $o(\sqrt d)$
and the right side is $o(d)$. The parenthesis is a half-integer
and $P\sim d$, so it must be nonpositive. This proves (1)
for the actual $g$. By the [IS9 allocation](wide.md), replacing
the extra first tests by private time gives an IS8 candidate
with $g'=g-r$ and the same $n$ and cost. It still satisfies (1).
Thus (2) is necessary as well.

## IS12 · An infinite family that needs the archive bit

Take odd $k\ge3$ and

$$
 d=2k(k+1),\quad \ell=D(k)=d/4,\quad W=1+(d+k-1)/2 .
$$

For large $k$, the exact costs are $2d+\ell-3k$ with the bit
and one more without it. Indeed $g\le k$ and the objective
$g+J(p+\ell-D(g))$ is nondecreasing as $g$ runs to $k$.
One increment removes at most $k+1$ slots and the smallest
value of $J$ is $2k-1$, so $J$ drops by at most one.
The values at $k-2,k-1,k$ are $3k-2,3k-1,3k-1$. The bit moves
the cap in (1) from $k-2$ to $k-1$.

### A finite certificate

At $k=101$ this is depth **20,604**, delay **5,151**, width
**10,353**. With no decoder archive it takes **46,057** tests.
One archive bit brings it down to **46,056**, which is optimal
even with unlimited instructions. The following check avoids
any reliance on the asymptotic qualifiers.

Suppose a strategy attained the latter cost without an archive.
Then $g+n-r=3k-1$ and $D(g_+)\le\ell+r+1$ by the signature
count above. If $n=-1$, then $g=3k+r$, which violates that
inequality. Therefore the IS9 allocation applies with nonempty
$U$. Write $j=g-r$. If $j<0$ we would have
$D(3k-1-j)\le d-1-j+\ell$ from the default slots, impossible
already at $j=0$ and only worse as $j$ decreases. Hence the
allocation is an IS8 optimum at $j\ge0$, forcing
$j\in\{k-1,k\}$. Also $g\le k$, as $D(g)\le\ell+g-j+1$ fails
at $k+1$ and above. Only three pairs $(j,g)$ remain.

[The checker](check_pairing.py) verifies $T<p-(n-1)$ and
$2n\le P$ for each pair, so every step leading to (5) holds
at this finite depth. With $e=1$ and integer $s$ near
$\sqrt{2T+A+r+1+I}$ it finds a strict violation of (5) in
all three cases. It also checks the two achieving pairings.
Run `python3 check_pairing.py` for this certificate and two
larger ones. The script separately checks the weight inequality
by integer knapsack on 1,632 small weight functions.

## IS13 · Crossing half the depth

We can follow the cost farther, losing only a bounded number of
tests. Keep $0<\lambda<1$ and suppose
$2W-d\ge-(\sqrt{2(1+\lambda)}-\eta)\sqrt d$ for fixed $\eta>0$.
Put $x=\min(2W-d,\sqrt{2\ell})$. Uniformly over all archive sizes,
the answer is

$$
  2d+\ell-x-\sqrt{2(d+\ell)-(x_+)^2}+O_{\lambda,\eta}(1).
$$

Above half the depth, more instructions can shorten the private
batch by starting long parts early. Below half, the private batch
must already be longer than the largest exponent, and the common
slots can all go to the default.

For the upper bound take $g=\min(2(W-1)-d-e,J(\ell))$,
$p=d-1-g$, $n=J(p+\ell-D(g_+))$. Thus $g=x+O(1)$ and $n$
equals the displayed square root to bounded error. Positive $g$
uses the previous pairing. When $g\le0$, the reflection axis
moves right. Use the same pairs with $P=p-e$. All touched
exponents lie in $[0,P]$ except possibly $p$ when $g=0,e=1$,
which was already handled. For $g<0$, each reflection pair with
smaller member $0\le m\le P-d$ misses the entire touched set,
since $P-d<n$ by the assumed margin. Deducting these $-g-e$
empty pairs from $\lceil(P+1)/2\rceil$ again gives at most
$\lceil(d+g+e)/2\rceil$ nondefault instructions.

For necessity take an optimum. As in (4), the upper bound gives
$g+n-r\ge-O(\sqrt d)$, sufficient to deduce
$|g|+|n|+r=O(\sqrt d)$ by the same initial estimates.
In particular $g\le\sqrt{2\ell}+O(1)$. Concatenating all
tests gives $q+\ell+Wp\ge D(d)$, since first answers determine
the private batch and archive. As $p=d-1-g$ and $q=O(d)$ this
implies $W\ge(d+g)/2-O(1)$ by division. Hence $g\le x+O(1)$.
The default charge gives
$D(n)+D((g-1)_+)\le p+\ell+r$ when $n\ge0$. Thus
$n\le\sqrt{2(d+\ell)-(g_+)^2}+O(1)$, also immediate for $n=-1$.
On this range the function
$t+\sqrt{2(d+\ell)-(t_+)^2}$ increases with bounded slope for
large $d$. Substituting $x$ for $g$ in the bound on $g+n-r$
proves the formula.

Here the archive is worth at most a bounded number of tests.
For a width deficit of order $\sqrt d$, $A,T$ in the sharper
argument can be linear in $d$. Do two decoder labels still suffice?

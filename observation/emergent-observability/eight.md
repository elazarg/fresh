# A first bit with memory at any prescribed power

[Research register](../../research/README.md) · [Matrix and readout](lib/persistent.py) · [Exact checks](tests/check_persistent.py) · [Three-state obstruction](memory.md)

**Theorem.** For every integer $m\ge1$ there is a rational symmetric stochastic matrix $P_m$ of order **eight** such that

* all entries are at least $1/16$ and every eigenvalue lies in $[1/134,1]$,
* no power with $1\le k<m$ admits a nonconstant autonomous binary observation,
* at $k=m$ there is a balanced observation with strictly positive temporal correlation.

The copies update independently and simultaneously. An indicator $f$ is autonomous when $P_m^{\otimes k}f=\alpha+\beta f$ at **every** starting word. Thus $a(P_m)=a_+(P_m)=m$ in the [notation of the program](memory.md). In particular neither singularity, near-singularity nor slow mixing is necessary for an arbitrarily late first appearance.

Set $q=(2m+1)/(2m+2)$ and $\delta=m\bmod 2$. The constructed correlation is
$$\beta=67^{-m}q^\delta.$$
It vanishes exponentially with the desired threshold. The [positive memory floor bound](NOTES.md#memory-floor) explains why a uniform gap would be impossible here.

## An integer problem

A letter has a tag $A$ or $B$. Assign an integer to every position using these lists.

| Tag | Allowed integers |
|---|---|
| $A$ | 0, 1 |
| $B$ | $-1,-2,m$ |

How long must a word be before one total $D$ can be reached for **every** tag pattern of that length? The choices can depend on the whole pattern. The answer is exactly $m$.

**Upper bound.** At length $m$ target $D=\delta$. With $r$ letters $B$, use the following assignments, breaking ties by position.

* If $r\le\lfloor m/2\rfloor$, give every $B$ the value $-1$. Give $r+\delta$ letters $A$ the value 1 and the rest zero.
* Otherwise give one $B$ the value $m$. Of the remaining $r-1$ letters $B$, give $m-\delta-(r-1)$ the value $-2$ and the rest $-1$. Give all letters $A$ zero. The indicated number lies between zero and $r-1$.

**Lower bound.** At length $d\ge1$ the all-$A$ pattern forces $0\le D\le d$. Try
$$r=\lfloor(d-D)/2\rfloor+1$$
letters $B$. This lies between one and $d$. Without using $m$ the total is at most $d-2r<D$. Using $m$ at least once gives a total at least $m-2(r-1)$. Consequently $m\le D+2(r-1)\le d$.

## Turn the integers into a Markov chain

A state is $(\text{tag},x,y)$ with $x,y\in\{-1,1\}$. Write $A x$ for $x$ on the four $A$ states and zero elsewhere, and similarly for the other functions. Let $T$ be $+1$ on $A$ and $-1$ on $B$. The following mutually orthogonal vectors specify a real symmetric matrix by prescribing their eigenvalues.

| Vector | Eigenvalue | Integer cost |
|---|---|---|
| $\mathbf1$ | $1$ | |
| $z=T+12Axy$ | $1/17$ | |
| $w=6T-Axy$ | $1/19$ | |
| $Ax$ | $1/67$ | 0 |
| $Ay$ | $q/67$ | 1 |
| $Bx$ | $q^{-1}/67$ | $-1$ |
| $By$ | $q^{-2}/67$ | $-2$ |
| $Bxy$ | $q^m/67$ | $m$ |

Call the last five vectors the local characters. Compute $P_m$ by summing $\lambda vv^{\mathsf T}/(v^{\mathsf T}v)$ over the table. Constants are fixed, so rows sum to one. We have $q\ge3/4$ and $q^m\ge1-m/(2m+2)>1/2$. All centered eigenvalues are between $1/134$ and $1/16$. The operator norm of $P_m-J/8$ is at most $1/16$, where $J$ is all ones. Every entry therefore differs from $1/8$ by at most $1/16$. In particular this is a strictly positive rational reversible chain with a uniform stationary distribution.

**Why the other two vectors?** If we retained only the local characters and constants, the tag alone would give an immediate fresh bit. Giving the tag itself a nonzero eigenvalue would give an immediate persistent bit. Instead $z,w$ mix it with the remaining direction $Axy$. Their values on three classes are

| Class | $z$ | $w$ |
|---|---:|---:|
| $A$ with $xy=1$ | 13 | 5 |
| $A$ with $xy=-1$ | $-11$ | 7 |
| $B$ | $-1$ | $-6$ |

Every local character has mean zero on each of these three classes. The primes in the first row will exclude unwanted products.

## The readout at onset

For each of the $2^m$ tag words, choose the assignment from the integer upper bound. Take the product of the matching local characters across all $m$ positions. It is zero outside that tag word and equals a sign on it. Sum these products to obtain $H$.

Exactly one summand is nonzero on each input, so $H$ takes values $\pm1$. Each summand has mean zero and the same eigenvalue $67^{-m}q^\delta$. Hence $f=(1+H)/2$ has uniform mean $1/2$ and
$$P_m^{\otimes m} f=(1-\beta)/2+\beta f.$$
The signs on every position are essential to this argument. A rule that simply locates a $B$ and reads its sign would test other positions' tags without multiplying by their characters. Those tag tests have their own dynamics and the eigenvalue calculation would fail.

For example, at $m=3$ the patterns $AAA,AAB,ABB,BBB$ admit respective costs $(1,0,0),(1,1,-1),(0,3,-2),(3,-2,-1)$. All have sum one. To evaluate the readout one only needs the observed tag pattern.

## Why every smaller power fails

Let $f$ be any nonconstant autonomous indicator at $k$ copies. Set $g=f-\mu$, where $\mu$ is the uniform mean in $(0,1)$. Then $g$ is an eigenvector, necessarily with nonzero eigenvalue by invertibility.

**Step 1. Recover the counts.** A tensor basis term using $a$ copies of $z$, $b$ of $w$, and $d$ local characters of total cost $D$, with constants elsewhere, has eigenvalue
$$17^{-a}19^{-b}67^{-d}q^D.$$
Every term present in $g$ has the same four numbers. Indeed the exponent of two in this rational eigenvalue determines $D$ because $q$ has odd numerator and even denominator. Divide out $q^D$ and use the three distinct odd primes. This also works for negative costs.

**Step 2. Exclude the two extra directions.** If $d=0$, evaluate $g$ on constant words, taking one representative of each of the three classes above. Up to a common coefficient sum the absolute values are
$$13^a5^b,\qquad 11^a7^b,\qquad 6^b.$$
The coefficient sum cannot vanish because $f-\mu$ is nowhere zero. For $a+b>0$ these magnitudes are pairwise distinct by prime factorization. A centered indicator takes at most two values, a contradiction. With all counts zero the function is constant.

Suppose $d>0$. Condition all positions to belong to the first class, $A$ with $xy=1$, with independent uniform choices inside that class. The conditional mean of $g$ is zero since every term contains at least one local character. Thus $f$ takes both values there.

The coefficients in the orthogonal expansion of $g$ have denominators prime to 5 and 13. Indeed $\mu$ has denominator dividing $8^k$ and the squared lengths in the table are $8,584,292,4,4,4,4,4$. If $a>0$, every term of $g$ vanishes modulo 13 on this restricted product. If $b>0$, every term vanishes modulo 5 there. Either would force the two values of $f$ to agree modulo that prime, impossible. We conclude $a=b=0$.

**Step 3. Unused positions cannot bypass the integer problem.** The surviving expansion consists of products of $d$ local characters and $k-d$ constants. Different products can use different subsets of the $k$ positions. We must rule out the possibility that each input can avoid a difficult tag pattern by ignoring some coordinates.

Give the positions independent tags with probability $p$ of $B$ and uniform independent signs within each tag. For every $0<p<1$ the constant and five local characters remain pairwise orthogonal. This is just a change of averaging measure. The expansion still gives $\mathbb E_p g=0$, so $\mathbb E_p g^2=\mu(1-\mu)$ by binarity. Group the squared expansion coefficients into sums $C_r$ according to the number of $B$ characters. Their squared norms under this measure give
$$
 \mu(1-\mu)=\sum_{r=0}^d C_r p^r(1-p)^{d-r}.
$$
The displayed basis is linearly independent, as seen by dividing by $(1-p)^d$ and setting $t=p/(1-p)$. By the binomial theorem
$$C_r=\binom dr\mu(1-\mu)>0$$
for every $r$. Thus the **same total $D$ must occur for every number of $B$ characters at length $d$**. The integer lower bound forces $k\ge d\ge m$. This rules out all smaller powers without assuming any symmetry or particular form of the readout.

## A consequence at the threshold

At $k=m$ every term must use all positions. Averaging over any single position kills $g$. On an input line where all other positions are fixed and the tag of this position is fixed to $A$, the slice is $\mu+c x+e y$. Reversing both signs makes the two indicator values sum to $2\mu$. As $\mu$ lies strictly between zero and one, it must equal $1/2$. Consequently **every** first readout is balanced and independent of every proper subset of its inputs at stationarity. Nevertheless its time series has nonzero correlation.

## Keeping all eigenvalues apart

In the integer family some eigenvalues approach one another. A variant rules this out as an explanation for long delays. Keep the same eight eigenvectors. Replace the last cost $m$ by a reduced nonintegral fraction $s/t$ strictly between one and three. Put $Q=(4t-1)/(4t)$ and use $q=Q^t$ in the table, so the special eigenvalue is $Q^s/67$. All entries remain rational. We have $3/4\le q<1$ and $q^{s/t}>(3/4)^3$, giving a lower eigenvalue bound $1/160$ and the same entry bound as before.

**Exact threshold.** In this family the answer is
$$d_* = s+3t-2.$$
The previous eigenvector proof applies verbatim after multiplying costs by $t$ and using the exponent of two in $Q$. We need the least length $d$ for which a common total $D$ in the original cost units works for all $r$.

The all-$A$ case forces $D$ integral and $0\le D\le d$. Therefore the number of special $B$ choices is $lt$ for some integer $l\ge0$. At $r$ letters $B$ the exact feasibility test is
$$
 lt\le r,\qquad l(s+2t)\le 2r+D\le l(s+t)+d.
$$
Indeed, start the $r-lt$ ordinary $B$ choices at $-2$ and all $A$ choices at zero. Each of those $d-lt$ positions can increase its value by one.

**Lower bound.** At $r_1=\lfloor(d-D)/2\rfloor+1$, zero special blocks no longer suffice. Thus $s+2t\le 2r_1+D\le d+2$. To reach the all-$B$ pattern with only one block would require $d+D\le s+t$. These inequalities are incompatible for $t>2$. At $t=2$ they force $D=0$ and $d=s+2$, which is odd by coprimality. Then $2r_1=d+1<s+4$, also impossible. Hence $d+D>s+t$.

Now take $r_2=\lfloor(d+s+t-D)/2\rfloor+1\le d$. At least two blocks are necessary, giving $2(s+2t)\le 2r_2+D\le d+s+t+2$ as claimed.

**Upper bound.** For $d=s+3t-2$ take $D=0$. Use zero blocks for $2r\le d$, one block for $2r>d$ and $r<s+2t$, and two thereafter. In the middle interval $s+2t\le 2r\le 2s+4t-2$. In the last interval $2(s+2t)\le 2r\le 2d\le 2(s+t)+d$. There are enough special positions in each interval. This verifies the feasibility test. The resulting first bit has correlation $67^{-d}$.

**Uniform separation.** Set $s=2t+1$ and let $t\ge2$ grow. The thresholds are $5t-1$. The five local eigenvalues, after multiplication by 67, tend to
$$1,\quad e^{-1/4},\quad e^{1/4},\quad e^{1/2},\quad e^{-1/2}.$$
They are distinct for every $t$ and have pairwise distinct limits. The other three eigenvalues are fixed and separated from them. Thus a single positive lower bound works for every pairwise eigenvalue distance along this entire sequence. Even the limiting chain is nonsingular with simple spectrum. Its special cost is exactly 2 relative to $q=e^{-1/4}$, so the two-position construction works at the limit. No one-copy observation works since none of its seven simple centered eigenvectors is two-valued.

## Next tests

* **Dimension.** Find the least number of states supporting unbounded finite thresholds for positive rational symmetric invertible chains. Two states already give a binary observable and the [three-state theorem](memory.md) bounds finite minima by two. Can the two sets of local functions above be realized with fewer than eight states? The [disjoint-group obstruction](four.md#eight-is-minimal-for-constructions-using-disjoint-groups-of-states) now rules out the same technique below eight states.
* **Gap.** At fixed alphabet size and a uniform bound below one on the maximum total variation distance between two rows, how large can the gap at first appearance be as the threshold grows? The [tuned construction](gap.md) achieves arbitrarily close to the full-degree bound. The question remains open for general readouts of lower degree.

## Working with the examples

From the topic directory the implementation uses zero-based state indices in the order `LETTERS`. The matrix is always eight by eight. Computing one readout only takes a scan of the word.

~~~python
from fractions import Fraction
from lib.persistent import chain, onset, readout

P = chain(3)
bit = readout([0, 2, 7])

parameter = Fraction(7, 3)
assert onset(parameter) == 14
Q = chain(parameter)
other_bit = readout([1, 6] * 7, parameter)
~~~

## Reproduction

Run `.venv/bin/python -B observation/emergent-observability/tests/check_persistent.py`. It applies the actual rational matrix tensor to every starting word through $m=5$, verifies character products on every tag pattern through $m=10$, and independently enumerates attainable total costs through $m=22$. Spectral checks include $m=50,101$. The variant tests cover 42 fractions with denominators through eight, including independent enumeration of all smaller lengths for denominators through four. These computations test instances. The all-$m$ proof above awaits independent review.

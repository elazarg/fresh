# The extra cost of forcing every history to have length two

Let $D_r$ be the least degree of a rational offspring law having exactly
$r$ complete histories, all of length two, with the full-support
requirements of [BR3](cost.md). Write $M(s)$ for the least integer with
at least $s$ positive divisors. Each history uses a different proper
divisor of the final degree, by uniqueness of the normalized right factor.
The two trivial divisors give the lower bound $m=M(r+2)$.

**BR4.** As $r\to\infty$, with natural logarithms,

$$
\boxed{\displaystyle
\log\frac{D_r}{m}=
\left(\frac{1}{2\log 2}+o(1)\right)(\log\log m)^2 .}
$$

In particular $D_r/m$ exceeds every fixed power of $\log r$ eventually.
The [short-interval construction](cost.md#counting-histories-and-the-cost-of-support)
already gives the upper bound with this constant.

The difficulty with a lower bound is that one legal right degree can
divide another without giving a legal refinement. The transition
between them could have a negative coefficient. We show that this
cannot happen when we vary a large, carefully chosen set of primes in
the degree. If there are $l$ such primes, only an $O(1/\sqrt l)$
fraction of divisors can give legal cuts. That loss accounts for the
leading term in the box.

## 1. A transition that must be legal

Take an extremal law $P$ of degree $D=D_r$. Call its $r$ intermediate
cuts legal. For a legal right degree $a$ write $P=U_a\circ R_a$, with
both factors full-support atomic laws. We use the partial order from
[section 1 of the fixed-length proof](fixed_length.md#1-encode-every-possible-cut-in-one-partial-order).
Each prime occurrence in $D$ is a symbol. Symbols selected together
in all complex polynomial right degrees are merged into a single
element, whose weight is the product of its symbols. Available degrees
correspond to order ideals and divisibility to inclusion.

Suppose $a<b$ are legal and $a\mid b$. The transition $H$ is defined by

$$
R_b=H\circ R_a,\qquad U_a=U_b\circ H.
$$

The second identity follows by right cancellation. The polynomial $H$
fixes zero and one, and it is real by conjugation and uniqueness.
Its degree $n=b/a$ is greater than one. It cannot be an offspring law,
since that would split the atomic law $R_b$.

**Claim.** $H$ cannot be special, meaning a power or a Chebyshev
polynomial up to affine changes on the two sides.

Indeed $R_a$ maps $[0,\infty)$ onto itself, and $R_a',R_b'$ are strictly
positive there. Hence $H'$ is strictly positive there, and $H$ has
positive leading coefficient. Its coefficient in degree $n-1$ is also
positive. In $U_b\circ H$, the top two coefficients come entirely from
the leading term of $U_b$ since $n\ge2$, and $U_a$ has full support.

For $n=2$ this already gives an offspring law. For $n\ge3$, if $H$ were
special it would have the form $C E_n(z+c,\alpha)+C_0$ with $C>0$, using
the [monic Dickson polynomials](fixed_length.md#2-which-composite-stages-must-split).
The terms of degrees $n-1,n-2$ force $c>0$ and $\alpha$ real, since
$E_n(x,\alpha)=x^n-n\alpha x^{n-2}+\cdots$. If $\alpha\le0$, the
recurrence gives nonnegative coefficients in $E_n$. If $\alpha>0$,
its derivative has only real roots, all strictly less than $c$ by
positivity of $H'$ on the nonnegative ray. Thus $H'$ is a positive
multiple of a product of linear factors $z+t$ with $t>0$. Either way,
$H$ has nonnegative coefficients in all positive degrees and would be
an offspring law. This proves the claim, also for prime $n$.

Let $B$ denote the difference of the two ideals. It forms a
consecutive block in a linear extension obtained by listing first the
smaller ideal, then $B$, then the rest. The [incomparability bound
in section 3](fixed_length.md#3-moving-a-group-of-factors-past-a-witness)
therefore gives

$$
\prod_{x\text{ incomparable to every member of } B}\mathrm{weight}(x)
 \ \le\ \prod_{x\in B}\mathrm{weight}(x). \tag{1}
$$

That proof only uses that the block is consecutive and its transition
is nonspecial. It applies to blocks of any size, including one element.

## 2. Almost all large primes vary independently in the complex cuts

Put $X=\log D$, $Y=X/(\log X)^3$, $s=X/\log X$. By the leading term
of [BR3](cost.md), $\log r=(\log 2+o(1))s$. Write $\tau(D)$ for the
divisor count. Primes at most $Y$ contribute at most
$Y\log(1+X/\log 2)=o(s)$ to $\log\tau(D)$. For $p>Y$ write
$e_p=v_p(D)$. Then

$$
\log r\le\log\tau(D)
\le o(s)+(\log 2)\sum_{p>Y} e_p
\le o(s)+(\log 2) X/\log Y=(\log 2+o(1))s .
$$

In particular $\log(\tau(D)/r)=o(s)$. The middle bound loses a
fixed positive amount per occurrence with $e_p\ge2$, since
$\log(e+1)/e\le(\log 3)/2<\log 2$ for integers $e\ge2$.
Consequently the set $S$ of primes $p>Y$ with $e_p=1$ has size
$N=(1+o(1))s$.

Condition on all divisor exponents outside $S$. There are $2^N$
choices left for a divisor. An element containing any symbol outside
$S$ already has its membership fixed in any compatible ideal.
Let $q$ be the number of elements made entirely of symbols from $S$.
At most $2^q$ of the choices can be ideals. Therefore
$r/\tau(D)\le 2^{q-N}$ and $N-q=o(s)$. Among these $q$ elements,
at most $N-q$ can contain two or more symbols, since each needs
at least one extra symbol. Thus $(1+o(1))s$ elements each consist
of a single prime of $S$.

Among those single-prime elements, take a maximal collection of
disjoint comparable pairs. If its size is $t$, at most $(3/4)^t$
of all divisors can correspond to ideals. For each pair the four
equally frequent choices lose the one taking the larger element alone,
and the pairs involve disjoint primes. Again $r/\tau(D)\ge\exp(-o(s))$
forces $t=o(s)$. Removing both ends of every pair leaves an antichain
$\mathcal A$ of size $(1+o(1))s$.

## 3. A square-root loss for legal cuts

Let $\mathcal C$ be the lightest $l=\lfloor|\mathcal A|/3\rfloor$
elements of $\mathcal A$. Fix all divisor exponents outside
$\mathcal C$. The legal cuts within these $2^l$ possibilities form
an antichain under inclusion on $\mathcal C$.

Otherwise the difference $B$ of two nested legal ideals lies entirely
in $\mathcal C$. All elements of $\mathcal A\setminus\mathcal C$ are
incomparable to every element of $B$. Their weight product exceeds
that of $B$, since they are at least as heavy individually and more
numerous. This contradicts (1).

For completeness, a random ordering of the $l$ elements gives a chain
of initial segments containing any prescribed $j$-set with probability
$1/\binom lj$. It meets the antichain at most once, so the antichain
has size at most $\binom l{\lfloor l/2\rfloor}$. Dividing this bound
by $2^l$ gives $O(1/\sqrt l)$. For $l=2u$ the quotient is
$\prod_{j=1}^u(1-1/(2j))\le (u+1)^{-1/2}$ by taking logs, and
for $l=2u+1$ it is no larger. Summing over the fixed exponents gives,
for some absolute $c>0$ and all sufficiently large $r$,

$$
                       \tau(D)\ge c\,r\sqrt{s}.
$$

## 4. Convert lost divisors to extra degree

Remove $k=\lfloor\log_2(c\sqrt{s}/2)\rfloor$ distinct primes from
$S$. There are enough since $k=O(\log s)$. Each removal halves the
divisor count, so at least $2r\ge r+2$ divisors remain. The resulting
integer is at least $m$. As each removed prime exceeds $Y$,

$$
\log(D/m)\ge k\log Y
=\left(\frac{1}{2\log 2}+o(1)\right)(\log X)^2 .
$$

Here $\log s\sim\log Y\sim\log X$. The [upper bound in BR3](cost.md)
gives $X\sim\log m$, proving the stated equivalent.

**Scope.** The same asymptotic holds for the least degree of a real law
with *at least* $r$ atomic histories of length two, even allowing missing
sizes and other history lengths. This minimum still lies between $m$
and $D_r$, so its leading log asymptotic is unchanged. Choose $r$ of
its length-two histories. In section 1 we now get $H'>0$ on $(0,\infty)$
and a nonnegative coefficient in degree $n-1$. This gives $c\ge0$ in
the Dickson representation. When $\alpha>0$ all derivative roots are
at or to the left of the center, enough for nonnegative coefficients.
The rest of the proof uses only the chosen cuts.

[Finite checks](check_fixed_length.py) · [Survey](README.md) · [Register](../../../research/README.md)

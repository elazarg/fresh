# The cost of a million incompatible histories

A history is an ordered list of irreducible offspring laws in the
[branching model](generations.md). Let $D_r$ be the least degree of a
rational final law with exactly $r$ histories, all of length two. Require
full support from one to the degree in every law used. Count competitors
even if they have real coefficients or missing sizes.

**BR3.** With natural logarithms,

$$
\boxed{\displaystyle
\log D_r\sim \frac{\log r\log\log r}{\log 2}.}
$$

In particular the required maximum population grows faster than every
fixed power of $r$ but slower than every exponential in $r$. Restricting
the degree to powers of two costs at least $2^{r+1}$, so this answers
the [original cost question](generations.md#br3--how-much-offspring-support-is-necessary)
quite differently from what the first construction suggested.

Here is the more general mechanism. Pick **any** nonempty interval of
divisors of **any** integer $N\ge1$. A rational law of degree $15N$ can
have exactly these divisors as its possible intermediate cuts, with
right degrees multiplied by five. Its histories correspond to maximal
chains in this set ordered by divisibility, with a bottom and top added.
A short enough interval forces every chain to have exactly one interior
point. The two sides of the cut enforce opposite inequalities.

## The interval construction

Fix integers $1\le L\le U\le N$ with at least one divisor of $N$ in
$[L,U]$. Put $K=\lceil N/U\rceil$ and

$$
b_e=\frac{13e-7}{4e-2},\qquad
t=\begin{cases}
2 & K=1,\\
(b_{K-1}+b_K)/2 & K>1.
\end{cases}
$$

Choose a prime $p>15N$, and set

$$
v=1+1/p,\quad \delta=1/(16N^3),\quad c=(2L-3)/4,
$$

$$
W(z)=1+\delta z-c\delta^2 z^2+z^3+v z^4+z^5,\qquad
A(y)=4y-ty^2+y^3 .
$$

Write $\mathcal N(H)(z)=(H(z)-H(0))/(H(1)-H(0))$ when defined. Use the final
law $P=\mathcal N(A(W^N))$. The exponent here is an ordinary power. For $d\mid N$
and $e=N/d$ the candidate factorization has inner law $\mathcal N(W^d)$ and
outer law $\mathcal N(A((1+s_d z)^e))$ where $s_d=W(1)^d-1>0$.
All normalizing denominators are positive since $W(1)>1$ and
$A'(y)=4-2ty+3y^2>0$ for real $y$ ($t<13/4<\sqrt{12}$).

### The inner law requires $d\ge L$

The linear coefficient in $W^d$ is positive. The quadratic is
$d\delta^2((d-1)/2-c)$, strictly positive exactly when $d\ge L$.
All coefficients from degree three through $5d$ are positive.

Here is a uniform check of the last assertion, to make the recipe explicit
even for enormous $N$. Put $B=1+z^3+vz^4+z^5$ and $b_j'=[z^j]B^d$.
The intervals $[3s,5s]$ for $1\le s\le d$ cover $[3,5d]$.
For $4\le j\le5d$,

$$
b'_{j-1}\le 2d^2 b'_j .
$$

In each ordered selection of $d$ terms of total degree $j-1$, increase a
3 or 4 by one if possible. Otherwise replace a 5 and a 0 by two 3s.
Such a pair exists in that case. Use a fixed tie rule. Each image has at
most $d+d(d-1)$ preimages by specifying the changed positions, and
the weight drops by at most a factor two. Also $b'_0=1\le b'_j$ for
$j\ge3$. Thus $b'_{j-i}\le (2d^2)^i b'_j$ for $3\le j\le5d$ and $i\ge0$,
including the two zero coefficients and negative indices.

Expand $W^d=(B+\delta z-c\delta^2 z^2)^d$ and bound each $B^{d-s}$
coefficientwise by $B^d$. The absolute perturbation at $j\ge3$, relative
to $b'_j$, is at most

$$
(1+u+|c|u^2)^d-1\le \exp(1/8+1/64)-1<1,
\qquad u=2d^2\delta\le 1/(8N),
$$

using $|c|\le N$ and $d\le N$.

### The outer law requires $e\ge K$

In $A((1+x)^e)$ the linear coefficient is $e(7-2t)>0$.
The quadratic is $\binom{2e}{2}(b_e-t)$, with $b_e$ strictly increasing
to $13/4$. This gives precisely the required threshold. At degrees
$3\le j\le2e$ the contribution from the cubic already beats the negative
term because

$$
\binom{3e}{j}/\binom{2e}{j}\ \ge (3/2)^j\ge 27/8>t.
$$

Above $2e$ only the positive cubic contributes through degree $3e$.
The substitution $x=s_d z$ preserves signs. Thus both laws have full
support exactly for $L\le d\le U$. At least one such cut exists, so $P$
itself is a full-support law by composition.

## Why no other degree can intervene

Use $H=A(W^N)$, monic of degree $15N$. Affine normalization of the
output preserves polynomial cuts. If $R$ is a monic right factor of
degree $m>1$ normalized at zero, then as in the
[uniqueness argument](generations.md#2-prove-there-are-no-other-cuts),

$$
H^{m/(15N)}=R+\text{constant}+O(z^{-m})
$$

at infinity, using leading coefficient one. In particular $m\mid15N$,
the positive powers determine $R$, and the coefficient of $z^{-1}$
must vanish.

**If $5\nmid m$**, then $m\le3N$ and the expansion agrees with
$W^{m/5}$ through $z^{-1}$, since corrections start at $z^{m-5N}$.
But the coefficient of $z^{-1}$ in $W^{m/5}$ is a polynomial in $v$
of degree $m+1$ with leading coefficient $\binom{m/5}{m+1}$. Indeed
this top power comes from taking $v/z$ every time after factoring out
$z^5$. All coefficients have denominators prime to $p$. The leading
coefficient has numerator prime to $p$ too, since the nonzero factors
$m-5i$ for $0\le i\le m$ have absolute value at most $4m<p$.
Substitute $v=1+1/p$, multiply by $p^{m+1}$ and reduce modulo $p$.
Only the leading term survives, a contradiction.

**If $m=5d\le5N$**, the positive powers come from $W^d$, so the
normalized right factor is $W^d-1$. This requires $A(y^N)$ to be a
polynomial in $y^d$, by injectivity of substitution $y=W(z)$. The
nonzero term $4y^N$ forces $d\mid N$.

**If $5N<m<15N$**, the only possible degree is $15N/2$, for even $N$.
Writing $Y=W^{N/2}$, the positive powers of the square root determine
the inner polynomial up to a constant as $T=Y^3-(t/2)Y$. Then
$Y^6-tY^4+4Y^2$ must be $T^2+aT+b$. Comparing $Y^2$ forces $t^2/4=4$,
impossible.

Finally if $d\mid d'$ are two allowed divisors, the transition from
$\mathcal N(W^d)$ to $\mathcal N(W^{d'})$ is the full-support law
$\mathcal N((1+s_d z)^{d'/d})$. Incomparable divisors cannot occur successively
since degrees multiply. Every refinement supplies another cut in the
full composition. Hence histories correspond exactly to maximal chains,
and all their factors have full support.

## Counting histories and the cost of support

Write $\tau(n)$ for the number of divisors and $M(s)$ for the least
integer having at least $s$ divisors. The uniqueness of a normalized
right factor at each degree gives $D_r\ge M(r+2)$. Conversely, if any
$[x,2x)$ contains at least $r$ divisors of $N$, take the first $r$ of
them and use their extreme values as $L,U$. No distinct pair is
comparable. Thus $D_r\le15N$. This is the ratio-two version of the
[short divisor interval question](https://mathworld.wolfram.com/Erdos-HooleyDeltaFunction.html).

We can compare directly with the arithmetic minimum $m=M(r+2)$.
For $r\to\infty$ we have the stronger bound

$$
0\le\log(D_r/m)\le
\left(\frac{1}{2\log 2}+o(1)\right)(\log\log m)^2 .
$$

**Proof.** The $j$th prime is $O(j\log j)$. For completeness,
$2^a\le\binom{2a}{a}\le(2a)^{\pi(2a)}$ for $a\ge3$, with $\pi$ counting
primes. The lower bound follows from the central term being largest,
and the upper from each prime power contributing at most one to
the factorial valuation difference. This gives the asserted prime bound.

Put $X=\log m$. The least unused prime $q$ is $O(X\log X)$ since $m$
has at most $X/\log 2$ prime factors. Every exact prime power $p^a$
in $m$ has $a\log p=O(\log X)$. Indeed $p<q$ by minimality, and for
$b=\lfloor\log q/\log p\rfloor+1$ we must have $a<2b-1$.
Otherwise replacing $p^b$ by $q$ decreases $m$ and multiplies its
divisor count by $2(a-b+1)/(a+1)\ge1$.

Multiply $m$ by the first $k=\lceil(\log X)/ (2\log 2)+
2\log\log X/\log 2\rceil$ unused primes to get $N$. Each is at most
$O(X\log X)$, so the logarithmic cost is at most
$(1/(2\log 2)+o(1))(\log X)^2$. For a uniform random divisor of $N$,
prime exponents are independent and uniform on their ranges. Its logarithm
has variance bounded by $\sum_{p^a\parallel N}(a\log p)^2=O(X\log X)$.
By Chebyshev at least half the divisors lie in a log interval of length
$O(\sqrt{X\log X})$. Partition it into half-open intervals of length
$\log 2$. Since $\tau(N)=2^k\tau(m)$ and $2^k\ge\sqrt X(\log X)^2$,
one interval contains at least $r$ divisors for all sufficiently large $r$.
The factor 15 adds only a constant to the logarithmic cost.

**Leading term.** Taking the first $\lceil\log_2(r+2)\rceil$ primes once
shows $\log m\le(1/\log 2+o(1))\log r\log\log r$. For the reverse bound,
primes up to $Y=X/(\log X)^3$ contribute at most
$Y\log(1+X/\log 2)=o(X/\log X)$ to $\log\tau(m)$. For larger primes use
$a+1\le2^a$ and $\sum a\le X/\log Y$. Thus
$\log r\le(\log 2+o(1))X/\log X$. Since $m\ge r$, these inequalities
give the claimed asymptotic for $m$, hence also for $D_r$.

## A numerical certificate

For a million histories the [integer check](check_cost.py) gives

$$
278\,914\,005\,382\,139\,703\,576\,000
\le D_{1\,000\,000}\le
2\,352\,592\,872\,676\,206\,030\,120\,858\,447\,840\,000 .
$$

The lower bound enumerates nonincreasing positive exponent lists on
consecutive primes. Swapping inverted exponents or filling a skipped prime
would lower the candidate with the same divisor count. The initial upper
candidate for $M(1\,000\,002)$ is the product of the first 20 primes,
so no longer list needs inspection.

For the upper bound take the first 19 primes with exponents
$8,5,3,2,2$ followed by fourteen ones. Of their product's 31,850,496
divisors exactly one million lie between $8\,855\,493\,347\,213\,366$
and $16\,514\,119\,486\,398\,996$ inclusive. The check counts them by
binary search on two lists of partial products. It also recovers every
possible polynomial cut directly from final coefficients for degrees
15, 30, 75, 90 and 180. The million-history certificate uses the theorem
and divisor counts, without expanding the final polynomial.

## BR4 · How close can the two minima get?

**Update.** The [matching lower bound](surcharge.md) shows that the
upper bound here has the correct leading constant in the logarithm of
the ratio.

Is $D_r/M(r+2)$ bounded by a fixed power of $\log r$? Short intervals
lose divisors outside the chosen window. Another construction might
allow nested divisor degrees while preventing stochastic refinement,
as the signed stages in [BR2](generations.md) do.

[Survey](README.md) · [Register](../../../research/README.md)

# Adding one compulsory generation

**BR5.** Let $P$ be any nonidentity offspring law in the
[branching model](generations.md), and let

$$
T_v(z)=\frac{z^2+vz}{1+v}.
$$

For every sufficiently large real $v$, the complete histories of
$T_v\circ P$ are exactly those of $P$ with $T_v$ prepended.
Simultaneously those of $P\circ T_v$ are exactly the old histories
with $T_v$ appended. One can take $v$ integral, preserving rationality.
Both extensions preserve full support if the original law and histories
have it. They double the final degree, the least possible multiplier
for adding one specified irreducible generation.

The issue is that a previously forbidden signed stage might become a
law after composition, or a new polynomial cut could cross the join.
We verify both points. Throughout, $D=\deg P$, and right factors fixing
zero and one are unique at a given degree by the
[expansion at infinity](generations.md#2-prove-there-are-no-other-cuts).
Any algebraic right factor can be normalized this way since $P$ takes
different values at zero and one. There are finitely many candidate
degrees. Every normalized algebraic factor is real by uniqueness and
complex conjugation. A forbidden normalized factor has a strictly negative
coefficient. This persists under coefficientwise convergence to the factor,
including composition on either side by $T_v$ as $v\to\infty$.

## Prepending

Each proper right degree $d$ of $T_v(P)$ satisfies $d\le D$. The monic
right factor with constant zero, if it exists, is independent of $v$.
Indeed after normalizing the leading term, the Laurent series at infinity
with leading power $z^d$ has the form

$$
(P/\operatorname{lc} P)^{d/D}(1+v/P)^{d/(2D)}.
$$

The correction starts at degree $d-D\le0$, leaving the positive part
unchanged. Call that positive part $R$. If $P^2+vP$ is a polynomial
in $R$ for two distinct values of $v$, subtraction shows that $P$ is
already a polynomial in $R$. Thus each new degree can occur at most
once. Exclude those finitely many parameters.

For an old cut $P=U\circ V$, the only possible normalized split there
is $(T_v\circ U)\circ V$. The sign observation shows that precisely the
old legal cuts persist for large $v$, together with the cut at $P$ itself.
In a complete history the first stage must then be $T_v$. Otherwise
it would be $T_v\circ U$ with $U$ a nonidentity law and would split.
Cancelling the known outer polynomial is valid here because it is strictly
increasing on $[0,1]$.

## Appending

For even right degree $2d$, the right factor, if present, must be a
polynomial in $T_v$ by divisibility of right degrees. Cancel $T_v$
on the right to get a cut of $P$. The only normalized possibility is
$U\circ(V\circ T_v)$, with $P=U\circ V$. Again precisely the legal cuts
persist for large $v$, including $T_v$ itself as a right factor.

An odd right degree $m>1$ would force the coefficient of $z^{-1}$ to
vanish in the Laurent expansion with leading power $z^m$. Write

$$
(P(y)/\operatorname{lc}P)^{m/(2D)}
=y^{m/2}\sum_{j\ge0}c_j y^{-j},\qquad c_0=1.
$$

Substitute $T_v$ for $y$ and normalize the leading coefficient. The term
indexed by $j$ is

$$
c_j(1+v)^j z^{m-2j}(1+v/z)^{m/2-j}.
$$

At $z^{-1}$ its coefficient has degree at most $m+1-j$ in $v$.
Only $j=0$ contributes to degree $m+1$, with nonzero coefficient
$\binom{m/2}{m+1}$ since $m$ is odd. Excluding finitely many roots
removes all such cuts. Therefore every complete history ends with $T_v$,
as any longer suffix $V\circ T_v$ at a legal cut would split.

## A step that fails

Take the [interval construction](cost.md) with $N=6$, $L=2$, $U=3$,
$p=1009$. The law has degree 90 and legal proper right degrees 10 and
15. At $v=10^6$ prepending yields right degrees 10, 15, 90 and appending
yields 2, 20, 30. But at $v=1$ appending yields 2, **10**, 20, 30.
The previously negative quadratic of $W$ is repaired by substituting
$(z+z^2)/2$. The [exact check](check_cost.py) recovers the cuts from
the coefficients without assuming the theorem.

## Consequence and a limit of the argument

For $r$ histories all of length $h\ge2$, write $D_{r,h}$ for the
minimum degree with the same full-support conditions as [BR3](cost.md).
Repeating the extension gives

$$
2^h\le D_{r,h}\le 2^{h-2}D_{r,2}.
$$

Consequently if $\log r\log\log r=o(h)$ as $r$ grows,
$\log_2 D_{r,h}=h+o(h)$. For fixed $r$ the additive overhead in bits is
bounded independently of $h$.

**Update.** The [fixed-length theorem](fixed_length.md) gives the
upper endpoint of the interval below for every fixed length at least two.

**BR6.** For exactly $r$ histories of length three, can the exponent
in BR3 be improved? A history now has two ordered interior cuts, with
degrees $a\mid b\mid D$. Such pairs number at most
$\prod_{p^e\parallel D}\binom{e+2}{2}$ by choosing the two exponents.
Applying the small-prime split in [BR3](cost.md) with
$\binom{e+2}{2}\le3^e$ gives

$$
\frac1{\log 3}\ \le\ \liminf_{r\to\infty}
\frac{\log D_{r,3}}{\log r\log\log r}
\ \le\ \limsup_{r\to\infty}
\frac{\log D_{r,3}}{\log r\log\log r}
\ \le\ \frac1{\log 2}.
$$

The middle stage is unique given the two suffixes, by right cancellation.
In the short-interval construction, longer chains arise only by including
comparable divisors. Every intermediate divisor between comparable cuts
then appears too. This obstructs using an arbitrary pair of dense layers
of the divisor lattice there.

[Exact checks](check_cost.py) · [Register](../../../research/README.md)

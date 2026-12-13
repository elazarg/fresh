# Extra generations do not change the leading cost of ambiguity

In the [branching model](generations.md) a history is an ordered factorization
of the final probability generating polynomial into irreducible offspring
laws. Write $D_{r,h}$ for the minimum degree of a rational law with exactly
$r$ histories, all of length $h$, requiring full support in the final law
and in every stage of every history. The minimum is over final laws,
not over lists of chosen explanations. Competing histories are allowed
arbitrary real probabilities and missing positive sizes.

**BR6.** For every fixed $h\ge2$, with natural logarithms,

$$
\boxed{\displaystyle \log D_{r,h}\sim
\frac{\log r\,\log\log r}{\log 2}.}
$$

The lower bound holds even if one drops rationality and full support,
asks for at least $r$ length-$h$ histories and allows histories of
other lengths as well. In particular a third generation cannot improve
the constant. Merely counting ordered chains of divisors would have
given $1/\log h$.

The [two-stage construction](cost.md) and [compulsory quadratic
extensions](extension.md) give $D_{r,h}\le 2^{h-2}D_{r,2}$. The work
is to bound the number of histories of an arbitrary degree-$D$ final
law $P$. The argument uses two facts from polynomial decomposition and
a counting argument about partial orders.

## 1. Encode every possible cut in one partial order

Consider **complex polynomial** right factors of $P$, including degrees
one and $D$. For each available degree there is just one right factor
fixing zero and one. This follows from the [Laurent expansion at
infinity](generations.md#2-prove-there-are-no-other-cuts), since the
values at zero and one must differ. The same argument shows that when
one degree divides another, the larger factor is a polynomial in the
smaller. Write $R_d$ for the normalized factor at degree $d$.

The available degrees are closed under gcd and lcm. This is the
polynomial decomposition correspondence and Corollary 2.6 in
[Zieve and Müller, *On Ritt's polynomial decomposition theorems*](https://websites.umich.edu/~zieve/papers/peter.pdf#page=7).
We use their Theorem 2.17 below as well. Neither assertion requires
a positivity condition.

For each prime $p\mid D$ put one symbol $(p,j)$ for each
$1\le j\le v_p(D)$. A divisor $d$ selects the symbols with $p^j\mid d$.
Merge symbols that always occur together among available degrees.
Call each resulting class an **element**, of weight the product of its
prime symbols with repetition. Put $x\le y$ if selecting $y$ always
selects $x$. The selected sets are precisely the order ideals.

Indeed they are closed under intersection and union by gcd and lcm.
Intersecting all sets containing one element gives its principal ideal,
and unions of these give all ideals. The product of the weights in an
ideal recovers its degree. Incomparable elements have coprime weights,
since the symbols belonging to a single prime form a chain.

Between nested ideals $I\subset J$ there is a unique transition $F$ with
$R_{\deg J}=F\circ R_{\deg I}$. It fixes zero and one. For three nested
ideals the transitions compose. Thus a history of length $h$ assigns
each element a label from $1$ to $h$, starting at the **innermost**
stage. Labels are nondecreasing along the order. They determine the
history uniquely. Only assignments for which each stage is a probability
law and irreducible count. Refine each stage to a linear extension of
its elements to get a chain of complex polynomial factors. These
intermediate factors need not be probability laws.

## 2. Which composite stages must split?

Call a complex polynomial of degree $n>1$ special here if it is
$z^n$ or the Chebyshev polynomial $T_n$ up to invertible affine changes
on both sides. We use $T_n(\cos u)=\cos(nu)$.

**Lemma.** A special probability generating polynomial of composite
degree is reducible as an offspring law, even with gaps in its support.

Use the monic Dickson polynomials $E_0=2$, $E_1=x$,
$E_{j+1}=xE_j-aE_{j-1}$. The identity
$E_j(u+a/u,a)=u^j+(a/u)^j$ follows by induction. It gives
$E_{md}(x,a)=E_m(E_d(x,a),a^d)$ and
$E_n(x,a)=2a^{n/2}T_n(x/(2\sqrt a))$ for $a\ne0$.
At $a=0$ we get powers for positive indices.

A special law of degree $n=md$, $m,d>1$, is
$C E_n(z+c,a)+B$ for complex $a,c$, with $C>0$ its leading
coefficient. Since $E_n=x^n-na x^{n-2}+\cdots$, the next two
coefficients imply $c\ge0$ and $a$ real. Its derivative is positive
for every $z>0$.

* For $a>0$ the largest critical point of $E_n$ is
  $2\sqrt a\cos(\pi/n)$, by the cosine formula. Thus $c$ is at
  least that large. It lies beyond the largest critical point of $E_d$,
  and $E_d(c,a)\ge 2a^{d/2}\cos(\pi/m)$ by monotonicity. Both inner
  and outer polynomials therefore expand with nonnegative positive-degree
  coefficients at the required centers. Indeed the derivative in each
  case is a positive multiple of a product of linear factors with real
  zeros at or to the left of the center.
* For $a\le0$ the recurrence gives nonnegative coefficients in $E_d$.
  If $a^d\le0$ the outer polynomial has the same property. Otherwise
  $d$ is even and $E_d(c,a)\ge E_d(0,a)=2|a|^{d/2}$, again beyond the
  largest outer critical point.

Subtract the inner constant and scale its value at one to one.
The induced outer shift and positive scaling are exactly those just
checked, with zero constant and value one after normalization. This
gives a legal split.

**Short witnesses.** In a refined stage with at least two elements,
some consecutive two or three factors have **nonspecial** composite.
For two elements this follows from the lemma. Otherwise, if every
triple were special, the triples would glue into a single special
polynomial. Here are the details of gluing.

A decomposition of a special polynomial into any specified degrees is
its standard power or Chebyshev decomposition up to affine insertions,
by uniqueness of the right factor at each degree. Neighboring triples
overlap in a polynomial of degree $s\ge4$. This polynomial distinguishes
the two types by the number of distinct finite critical points. The
affine descriptions of this overlap agree up to a symmetry
$H\circ L=M\circ H$ of $H=z^s$ or $T_s$. Comparing degrees $s-1$
forces $L(z)=cz$. For a power the output scaling is $c^s$.
For $T_s$ comparison at degree $s-2$ forces $c^2=1$, and the output
scaling is $c^s$ by parity. Such scalings pass through the adjacent
outer standard factor, so appending that factor preserves the common
type. Induction glues the whole stage, contradicting the lemma.

## 3. Moving a group of factors past a witness

Let $B$ be the elements of any consecutive block with nonspecial transition, of any size, in a linear extension of the order.
Let $X_B$ be all elements incomparable to **every** element in $B$.
Write $b$ and $w$ for the products of weights in $B$ and $X_B$.
The key constraint is

$$
                         w\le b.
$$

To prove it, collect into $L$ the outside elements below some member
of $B$. They precede the block in the refined chain, by consecutiveness.
All remaining outside elements other than $X_B$ lie above a member of
$B$ and follow the block. In particular $L$ is an ideal, and between
$L$ and $L\cup B\cup X_B$ we may add $B,X_B$ in either order.
The original block occurs after $L$ and some ideal of $X_B$.
The degrees $b,w$ are coprime.

Suppose $w>b$. The transition across this entire interval has two
decompositions interchanging degrees $b,w$. By
[Ritt's second theorem, Theorem 2.17](https://websites.umich.edu/~zieve/papers/peter.pdf#page=11),
after affine changes the total is either $T_{bw}$ or

$$
                       R(z)^b,\qquad R(z)=z^s H(z^b),
                       \qquad \deg R=w .
$$

Indeed a nonmonomial factor $z^s H(z^n)$ in the power collision has
degree greater than $n$ when the two degrees are coprime and exceed
one. Thus the smaller degree $b$ is the pure power. If both are
powers the formula also applies.

It is essential to check the position of $B$ in the **original**
chain, which need not be either extreme position. Let $d\mid w$ be
the weight product of the part of $X_B$ preceding it there.
In the Chebyshev case the suffixes of degrees $d$ and $bd$ are
affinely equivalent on the output to $T_d$ and $T_{bd}$ in the same
input coordinate. Thus the intervening polynomial is special.

In the power case, the suffix of degree $d$ is also a right factor
of $R$, by divisibility. Normalize it to a monic $V$ vanishing at zero
in the chosen coordinates and write $R=U\circ V$. If $\zeta^b=1$,
$R(\zeta z)=\zeta^w R(z)$. Uniqueness of the monic right factor at
degree $d$ gives $V(\zeta z)=\zeta^d V(z)$. Cancelling $V$ gives
$U(\zeta^d y)=\zeta^w U(y)$. Since $d$ is coprime to $b$, the
polynomial $U(y)^b$ is a polynomial in $y^b$. Hence $V(z)^b$ is a
right factor of the total at degree $bd$. Uniqueness makes the
intervening degree-$b$ polynomial a power up to affine maps.
Both cases contradict the choice of $B$. This proves the constraint.

## 4. Count histories without paying for every label

For each interior stage $i=2,\ldots,h-1$ mark one witness $B_i$ as
above, or mark the single element of that stage if it has only one.
Record which case applies. Group the histories by these marks. There
are at most $(1+\log_2 D)^{O(h)}$ groups since each mark has size at
most three. The marked sets in a group are disjoint, with fixed labels.

For an unmarked element $x$ let $A_x$ be its possible labels within
one nonempty group. Every label $i$ strictly between the least and
greatest labels **and belonging to $A_x$** must have a nonsingleton
stage. Moreover $x$ is incomparable to every element of $B_i$.
Otherwise its label could never lie on one of the two sides of $i$.
Thus, counting only nonsingleton marks,

$$
\log |A_x|\le \log 2+
\log(3/2)\sum_i \mathbf 1_{\{x\in X_{B_i}\}} .
$$

This follows from $2+k\le2(3/2)^k$. For $h=3$ it simply says that
all elements having three choices must be able to move past the middle
witness. Their combined log weight is at most that of the witness itself.

Put $Z=\log D$, $Y=Z/(\log Z)^3$. Symbols at primes $p\le Y$ have
nondecreasing labels within each prime. Their total log count is at
most $hY\log(1+Z/\log 2)=o(Z/\log Z)$ for fixed $h$, by recording
the multiplicities of the labels. For elements containing large primes,
let $w_x$ be the log of the element's full weight. Each such element
has $w_x\ge\log Y$. We can overcount choices independently, even if
a small prime has already fixed some of them. With $M$ the marked
elements, the log count from the unmarked large elements is at most

$$
\begin{aligned}
\frac1{\log Y}\sum_{x\notin M} w_x\log|A_x|
&\le \frac1{\log Y}\left(
(\log 2)\bigg(Z-\sum_{x\in M} w_x\bigg)
+\log(3/2)\sum_i\sum_{x\in X_{B_i}} w_x\right)\\
&\le \frac{(\log 2) Z}{\log Y}.
\end{aligned}
$$

The last step uses the constraint from section 3 separately for each
nonsingleton mark. The sets of incomparable elements may overlap.
The disjointness needed here is that of the **marks**.

Adding the log count of groups and the small-prime contribution gives

$$
\log r\le(\log 2+o(1))\frac{\log D}{\log\log D}.
$$

Inverting as in [BR3](cost.md) and using the upper construction proves
the result.

## BR8 · When does length begin to matter?

The argument also works for $h=(\log r)^{o(1)}$. Indeed the upper
construction still has $\log D=O(\log r\log\log r)$, and
$r\le h^{\log_2 D}$ gives $\log D\ge(\log r)^{1-o(1)}$.
Replace $Y$ by $Z/(h(\log Z)^3)$, so $\log Y\sim\log Z$ and the
group count is still negligible. This leaves room before the regime
where the elementary lower bound $2^h$ takes over.

What is the cost when $h=\lceil(\log r)^{1/2}\rceil$? The small-prime
estimate is now too expensive. Repeated powers of a small prime can
encode many distinct increasing chains even when the number of
individual degrees is small.

For this square-root scale the same count with $Y=Z/(h(\log Z)^3)$
gives a lower constant $1/(2\log 2)$, since $\log Y\sim(\log Z)/2$.
The upper constant is still $1/\log 2$. One possible route for products
of multiplicities is to concatenate independent two-stage examples,
trying to preserve each sign obstruction at a different polynomial degree.
The main hazard is that composition can repair a negative coefficient,
as the [failed extension](extension.md#a-step-that-fails) demonstrates.
One would have to exclude unexpected complex cuts across joins too.
This is a proposed construction, with no claim of realizability yet.

[Finite checks](check_fixed_length.py) · [Register](../../../research/README.md)

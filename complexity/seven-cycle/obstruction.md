# How much does approximate orthogonality miss?

Take $K$, $a$ and $t$ from [the distance argument](masks.md). Write
$G_R=(K^{\otimes n}(x,y))_{x,y\in R}$ for the Gram matrix on a set of
words. An exact code has $G_R=I$. Define

$$
  L=\frac{2}{1+a}=1.28620826\ldots,\qquad
  t/L=2.57941680\ldots .
$$

**Claim.** Along multiples of seven there exist sets $R$ with all of
the following properties.

* Every word contains each letter exactly $n/7$ times.
* $|R|=t^{n-o(n)}$ and every row sum of $G_R-I$ is at most
  $\eta=\exp(-\sqrt n/2)$. In particular $\|G_R-I\|_2\le\eta$ in
  operator norm.
* $R$ is covered by at most $(t/L)^n$ cliques of confusable words.
  Every genuine code contained in $R$ has at most $(t/L)^n$ words.
  Even the Shannon capacity of the confusability graph induced on
  $R$, per original coordinate, is at most $t/L$.

The last assertion follows by taking products of the covering cliques.
The base $t/L$ is sharp for the *clique covering number*, including
fractional covers, under the first two conditions.

## Construction

Independently sample $B=\lfloor(t/L)^n\rfloor$ uniform centers in
$(\mathbb Z/7)^n$. For each center add $m=\lfloor L^n e^{-\sqrt n}\rfloor$
independent uniform offsets in $\{0,1\}^n$. Keep labels for now, even
when words coincide.

For each label the expected sum of its Gram entries against the other
labels, conditional on its center and offset, is

$$
    (m-1)L^{-n}+(B-1)m\,t^{-n} \le 2e^{-\sqrt n}.
$$

Indeed another offset in its cluster has one-letter mean kernel
$(1+a)/2$, and a uniform word from a different cluster has mean
$(1+2a)/7$. The probability of exceeding $\eta$ is at most $2\eta$
by Markov's inequality. The probability of exact letter balance is at
least $(n+1)^{-7}$, since the balanced multinomial count is maximal.
Hence some realization retains at least
$Bm((n+1)^{-7}-2\eta)$ balanced labels of small row sum. Every
repeated word had row sum at least one off the diagonal, so these are
distinct. Deletion can only decrease off-diagonal sums. Each cluster
lies in a translate of the binary cube and is a clique.

## Sharpness for covers

Every clique $Y$ in $R$ lies in a translate of the binary cube since
each coordinate uses at most two consecutive letters. On the whole
cube the kernel is the tensor power of the positive matrix with
diagonal $1$ and off-diagonal $a$. Its constant eigenvalue in length
$n$ is $(1+a)^n$. Retaining just that eigenspace gives

$$
   |Y|^2 L^{-n}\le \sum_{x,y\in Y} K^{\otimes n}(x,y)
       \le (1+\eta)|Y|.
$$

Consequently every fractional clique cover costs at least
$|R|/((1+\eta)L^n)=(t/L)^{n-o(n)}$. This argument also works with
only the operator norm assumption. It gives no matching lower bound
on the independence number.

## Why the distance tests still pass at the exponential scale

For arbitrary nonempty subsets $A,B$ of $R$, even after separate
isometries, the vectors used in [the mask proof](masks.md) have norms
at most $\sqrt{1+\eta}$. Thus $W(S)\le 1+\eta$, and in (1) one need
only multiply the first term on the right by $1+\eta$. For
$|A|,|B|=t^{n-o(n)}$ the same conclusion for every target holds.
We can insist that the witness mask be nonempty. If a target has at
most $d$ elements, first enlarge it to $d+1$ and allow radius $2d+1$
about the original target. Here $d=o(n)$ is chosen as in the mask
proof with $2\sqrt n$ replaced by $2(1+\eta)\sqrt n$.

For the ball estimate (5) the coefficient upper bounds acquire the
same factor $1+\eta$. The positive-operator lower bound is unchanged.
There is a further issue since confusable partners can be numerous.
Their entire contribution to $G(z)$, including self-pairs, is at most

$$
  (1+\eta)\left(1+\frac{1-a}{a}z\right)^n.
$$

This follows by factoring out $a^{m_1}$ and applying the row bound.
For any fixed $0<z<1$ this is exponentially smaller than
$(1+(t-1)z)^n$, since $(1-a)/a<t-1$. Subtract it before the binomial
truncation. All exponents in the mask and ball conclusions persist
even when counting only genuinely distinguishable pairs. Applying the
argument to large subsets also preserves the conclusion for all but
an exponentially small fraction of the words.

Thus the distance conclusions alone are consistent with exponentially
many conflicts per word on average. Any proof by such tests needs
another use of exact separation. This construction is an example for
the relaxation and gives no improved bound on $\Theta(C_7)$.

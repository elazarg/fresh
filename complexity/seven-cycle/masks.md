# A necessary pattern of distances at the Lovász rate

This argument applies to all seven-cycle codes. It was motivated by
the erasure question in the sibling project
`open-math-agents/reductions/itp-shannon-capacity-c7.R2.H1.R1.lean`.
It is independent of the [five-coordinate search](NOTES.md).
The upper bound comes from [Lovász's orthogonal representation](https://doi.org/10.1109/TIT.1979.1055985).
The extra step here uses a polynomial on the number of coordinates in
the constant Fourier mode.

Write $a=1/(2\cos(\pi/7))$, $t=7/(1+2a)=3.31766720739\ldots$,
$b=a/2$, $c=(1+a)/2$. Define the two functions below by cyclic distance
from zero.

| distance | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $K$ | 1 | $a$ | 0 | 0 |
| $F$ | 0 | 0 | $b$ | $c$ |

For nonempty codes $A,B\subseteq(\mathbb Z/7)^n$, define the
distinguishing set $D(x,y)=\{i:\operatorname{dist}(x_i,y_i)\ge2\}$.
Let $m_j$ count coordinates of cyclic distance $j$ for that pair. Set

$$
 \rho=\frac{\sqrt{|A||B|}}{t^n},\qquad
 W(S)=\frac1{\sqrt{|A||B|}}
 \sum_{x\in A,\ y\in B:\ D(x,y)=S} a^{m_1} b^{m_2}c^{m_3}.
$$

**Finite bound.** For every target $S\subseteq[n]$ and $0\le d<n$,

$$
 0\le W(S)\le1,\qquad
 \rho\le
 \left(\frac{n}{2d+1}\prod_{i=1}^d\frac{n-i}{n+i}\right)^{1/2}
 +\left(\frac{12}{bt}\right)^d
 \max_{|S\triangle T|\le d} W(T). \tag{1}
$$

Thus if $|A|,|B|=t^{n}\exp(-o(n))$, **every** prescribed set of
distinguishing coordinates is within $o(n)$ changes of one for which
$W(T)\ge\exp(-o(n))$. This includes pairs of different codes.
The quantifiers allow the target to vary with $n$.

## Constructing the two operators

Use the matrix $K(x-y)$ on seven letters. Its Fourier eigenvalues
$1+2a\cos(2\pi k/7)$ are nonnegative and the constant eigenvalue is
$7/t$. Take its positive square root and write $u_x$ for column $x$
and $h$ for the constant unit vector. Then
$\langle u_x,u_y\rangle=K(x-y)$ and $\langle h,u_x\rangle=1/\sqrt t$.
The products $u_x=\bigotimes_i u_{x_i}$ for the words in a code are
orthonormal. The two vectors
$v_A=|A|^{-1/2}\sum_{x\in A}u_x$ and $v_B$ defined likewise have unit
norm. In particular $|A|\le t^n$ by projecting onto $h^{\otimes n}$.

Let $P=hh^*$ and let $R$ average the cyclic permutation matrices shifting
by $3$ and $-3$. It is a contraction fixing $h$. The square root commutes
with shifts, so $\langle u_x,Ru_y\rangle=F(x-y)$ for letters, and
$\langle u_x,Pu_y\rangle=1/t$. Consequently $W(S)=\langle v_A,Tv_B\rangle$
where $T$ uses $R$ on $S$ and the identity elsewhere. This proves the
first bound in (1).

## Extracting the constant component

The following calculation works with any tensor product $T$ of
contractions that fix $h$ and preserve $h^\perp$. Let $Q_j$ project onto
the direct sum of tensor subspaces with exactly $j$ factors in the line
of $h$ and the remaining factors in $h^\perp$. Write
$f_j=\langle Q_jv_A,TQ_jv_B\rangle$. Cauchy–Schwarz gives
$\sum_j|f_j|\le1$, and $f_n=\rho$.

Replace the operators on a set $E$ by $P$ and call the resulting matrix
element $M(E)$. If $M_k$ averages $M(E)$ over all $k$-sets, then

$$
 M_k=\sum_{j=0}^n \frac{\binom jk}{\binom nk} f_j. \tag{2}
$$

Indeed a tensor subspace survives precisely when the replaced positions
all lie among its $j$ constant factors.

For the forward difference $\Delta g(j)=g(j+1)-g(j)$ use the polynomial

$$
 g(j)=\binom jd\binom{j-n}d,\qquad p(j)=\Delta^d g(j).
$$

Binomials at negative arguments use the polynomial convention. We need
three identities

$$
 p(n)=\binom{n+d}d,\qquad
 \sum_{j=0}^{n-1}p(j)^2=\binom{2d}d\binom{n+d}{2d+1},
$$
$$
 p(j)=\sum_{k=0}^d(-1)^{d-k}
 \binom{d+k}k\binom{n-1-k}{d-k}\binom jk. \tag{3}
$$

Only the last term of the forward difference survives at $n$.
For the squared norm, move the $d$ differences onto the other copy of
$p$ in $\sum_j p(j)\Delta^d g(j)$. The boundary terms vanish since $g$
vanishes at $0,\ldots,d-1$ and $n,\ldots,n+d-1$. The $d$-th backward
difference of $p$ is $\binom{2d}d$ by its leading coefficient.
The remaining sum is
$\sum_{j=d}^{n-1}\binom jd\binom{n-j+d-1}d=\binom{n+d}{2d+1}$
by Vandermonde convolution. For (3), the Newton coefficient
$\Delta^{d+k}g(0)$ equals $\binom{d+k}k\binom{d-n}{d-k}$ by expanding
the difference and canceling $\binom id$ against $\binom{d+k}i$.

It follows that $|p(j)|/p(n)$ for $j<n$ is at most the first term in
(1), by the squared norm. Expand $p(j)/p(n)$ in the basis of (2).
The absolute sum of its coefficients is at most

$$
 \sum_{k=0}^d \binom{d+k}k\binom dk \le 6^d,
$$

since $\binom nk\binom{n-1-k}{d-k}\le\binom nd\binom dk$
and $\binom{d+k}k\le 2^{d+k}$.
Applying this polynomial to the $f_j$ therefore bounds $\rho$ by the
first term of (1) plus $6^d\max_{|E|\le d}|M(E)|$.

For our particular $T$, a pair contributing to $M(E)$ must have
$D(x,y)$ agreeing with $S$ off $E$. On $E$, each factor $1/t$ costs at
most $1/(bt)$ times the corresponding positive factor in $W(D(x,y))$.
There are at most $2^{|E|}$ choices for $D(x,y)$. This proves (1).

## Growth rates and the unresolved step

The first term of (1) is at most
$\sqrt n\exp(-d(d+1)/(2n))$. For $\rho=\exp(-o(n))$ choose
$d=\lceil\sqrt{2n\log(2\sqrt n/\rho)}\rceil$.
Then $d=o(n)$, eventually $d<n$, and the first term is at most $\rho/2$.

Fix $0<p<1$. The preceding uniform conclusion gives

$$
 \sum_{T:\,\left|\,|T|-pn\,\right|\le d+1} W(T)=2^{n H_2(p)+o(n)}, \tag{4}
$$

where $H_2$ is binary entropy in bits. Indeed each target of size $\lfloor pn\rfloor$
has a nearby witness, and each witness accounts for at most
$\sum_{i\le d}\binom ni=2^{o(n)}$ targets. The upper bound uses $W\le1$.

For a single code $C_n$ with $|C_n|^{1/n}\to t$, any fixed $p\in(0,1)$
and $\varepsilon>0$, all but an exponentially small fraction of its
words have at least

$$
 2^{n(H_2(p)-p\log_2 c-\varepsilon)}
$$

partners in $C_n$ satisfying $\big|\,|D(x,y)|/n-p\,\big|<\varepsilon$.
Otherwise along a subsequence the exceptional words form a code $A$
of size $t^n\exp(-o(n))$. Use $B=C_n$ in (4). Each pair there contributes
at most $c^{pn-o(n)}$ before normalization, so the average number of
partners per member of $A$ is at least
$\sqrt{|B|/|A|}\,2^{n(H_2(p)-p\log_2 c)-o(n)}$, a contradiction.

At $p=1/200$ the exponent is $0.0472303\ldots$. This argument also
applies after translating or permuting the second code, with exceptions
allowed to depend on the chosen transformation.

## A stronger count if only the upper cutoff matters

For one code $A$, there is a shorter proof giving a larger exponent for
the ball $|D|\le rn$. Let $J$ be the all-ones matrix. Define

$$
 G(z)=\frac1{|A|}\sum_{x,y\in A}
    z^{|D(x,y)|}\left(a+(1-a)z\right)^{m_1(x,y)}
    =\sum_{k=0}^n g_k z^k.
$$

For $0<z<1$ the operator on each coordinate of this expression is
$(1-z)I+ztP$, since its letter kernel is $K+z(J-K)$.
Keeping the constant component in this positive operator gives
$G(z)\ge (|A|/t^n)(1+(t-1)z)^n$.
Moreover $0\le g_k\le\binom nk(t-1)^k$. Nonnegativity follows from
the polynomial, and the upper bound follows by expanding the operator
product and using $\|tP-I\|=t-1$.

Let $0<u<p<r<1$ with $p<1-1/t$, set
$z=p/((t-1)(1-p))$, and take $Y\sim\mathrm{Binomial}(n,p)$.
The average number of partners per word of $A$ with $|D|\le rn$,
including the word itself, is at least

$$
 z^{-un}(1-p)^{-n}
 \left(\frac{|A|}{t^n}-\Pr[Y\notin[un,rn]]\right). \tag{5}
$$

Indeed the discarded terms in $G(z)$ have total at most
$(1-p)^{-n}\Pr[Y\notin[un,rn]]$. For the remaining terms divide
by $z^{un}$. Each contributing pair has $|D|\le rn$ and contributes
at most one before normalization, since its polynomial has value one
at $z=1$.

For $|A|=t^n\exp(-o(n))$ the binomial tail is exponentially smaller
than $|A|/t^n$. Letting $u,p$ approach $r$ from below, for any
$0<r<1-1/t$ every exponent below
$H_2(r)+r\log_2(t-1)$ is forced. Again this holds for all but an
exponentially small fraction of words, by applying (5) within the
exceptional subcode if necessary. At $r=1/200$ the exponent tends to
$0.0514780\ldots$. Taking $u=0.00498$ and $p=0.00499$ already gives
$0.0513010\ldots$ in the prefactor in (5), so $2^{0.051n}$ distinct
other partners are forced for almost every word at sufficiently large
lengths.

These results supply no contradictory upper bound on the number of
partners. In fact the maximum of $H_2(r)+r\log_2(t-1)$ is exactly
$\log_2 t$. Proving that all the pattern requirements cannot hold
simultaneously would give a strict upper bound. It would still take a
matching construction to determine the exact value.

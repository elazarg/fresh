# An arbitrarily late first observation on five reversible states

[Definition and three-state results](NOTES.md) · [Live register](../../research/README.md) · [Constructions](lib/coins.py) · [Checks](tests/check_coins.py)

How many independent copies of a Markov chain must update in parallel before a deterministic binary observation has an autonomous transition law from every input? Write $a(P)$ for that minimum, allowing infinity. A fresh random bit with a fixed bias counts. It has zero temporal memory.

**Theorem.** For every $m\ge1$ there is a strictly positive rational reversible **five-state** chain with $a(P)=m$. There is also a four-state example without the reversibility requirement. In both families we can require all entries to be at least $1/32$, the only nonzero eigenvalues to be $1$ and $1/24$, and the output probability at onset to tend to $1/2$ as $m$ grows.

More precisely, each family is parametrized by $0<p<1$. Both have the following properties.

* If $p=A/2^m$ in lowest terms, the minimum is exactly $m$. The only possible probabilities of output one at the first successful power are $p$ and $1-p$.
* For rational $p$, a finite power works exactly when its reduced denominator is even.
* For arbitrary real $p$, a finite power works exactly when $p$ is algebraic and its primitive integral minimal polynomial reduces to the **constant polynomial one** modulo two.

This answers the [survey question about bounding finite thresholds by the number of states](../../sources/missing-fields/copies.md#scope-and-next-tests). All exact readouts in these families have zero memory. The problem with nonzero memory remains separate.

## The coin experiment

Use four symbols in two labelled pairs. The two rows
$$
 U=(1/2,1/2,0,0),\qquad V=(0,0,p,1-p)
$$
offer a fair or a biased coin, revealing which was offered. We want one deterministic rule giving the same output probability for every string of coin types.

For $p=A/2^m$, read the first biased coin if present. If all $m$ coins are fair, accept exactly $A$ of the $2^m$ equiprobable strings, for instance the first $A$ in lexicographic order. Conditional on every type pattern the output probability is $p$. The same is true when the factors are arbitrary mixtures of $U,V$.

More generally, if $l$ biased flips can give an event of probability $h/2^r$, then $l+r-1$ positions suffice. Use the first $l$ biased flips if available. Otherwise there are at least $r$ fair flips. The input types are fixed before sampling. This differs from [generalized Santha–Vazirani sources](https://arxiv.org/abs/1709.03053), where later choices can depend on earlier outcomes.

## Two chains

**Four states.** Row $i$ is $U+t_i(V-U)$ with
$$ t=(1/4,1/2,5/12,5/12). $$
The image is spanned by $\mathbf1,t$. The nonconstant eigenvalue is $(V-U)t=1/24$. A corresponding right eigenvector is $t$ shifted by a constant and takes three values.

**Five reversible states.** Split the first fair symbol into two states. Put $z=p(1-p)$ and use the affine line through
$$
 W=(1/2,0,1/2,0,0),\qquad Z=(-z,z,0,p,1-p).
$$
$Z$ is a signed row of mass one. Merging the first two columns sends $W,Z$ to $U,V$. Define
$$
 \pi=(3W+Z)/4,\qquad u_i=(Z_i-W_i)/\pi_i,\qquad D=\sum_i \pi_i u_i^2,
 \qquad P_{ij}=\pi_j\left(1+\frac{u_i u_j}{24D}\right).
$$
Every entry of $\pi$ is positive. The vector $u$ is centered for $\pi$ and has three values, namely $-(1/2+z)/(3/8-z/4)$ on state one, $-4/3$ on state three and $4$ elsewhere. The first lies in $[-12/5,-4/3)$. States four and five alone give $D\ge4$. Thus $P_{ij}\ge(9/10)\pi_j$. Detailed balance follows by inspection. The image is spanned by $\mathbf1,u$, with eigenvalues $1,1/24$. Its rows lie on the indicated affine line and span it. After merging, the rows are probability mixtures of $U,V$.

**Uniform bounds.** For $p\in[1/4,3/4]$, the four-state entries are at least $1/16$ and all five stationary masses in the second construction are at least $3/64$. Thus both matrices have entries above $1/32$. Take $p=1/2$ at $m=1$ and $p=1/2-2^{-m}$ thereafter. These chains converge to chains with threshold one even though their thresholds tend to infinity.

## Why no other binary readout gets there sooner

**Rank-two observation lemma.** Suppose a positive stochastic matrix has rank two, with nonzero eigenvalues $1,\lambda$, $0<|\lambda|<1$, and a right $\lambda$-eigenvector $v$ taking at least three values. Every exact binary readout of every power has zero memory.

Indeed $P^{\otimes k} f=\alpha+\beta f$ with $\beta\ne0$ would put $f$ in the image of the tensor power. The image is spanned by products of $\mathbf1$ and $v$ in the different positions. Thus every one-coordinate slice is affine in $v$, and a binary-valued such slice is constant. This holds in every coordinate.

Consequently the expectation of any exact readout must be a single number $t\in(0,1)$ under every product of rows. By multilinearity it is still $t$ under products of **affine combinations** of the rows, including signed ones. Use $U,V$ or $W,Z$ as appropriate.

The fair endpoint forces $t=h/2^k$ with $0<h<2^k$. At the other endpoint $t=G(p)$ for an integer polynomial $G$ with $G(0),G(1)\in\{0,1\}$. For five states this uses the choice $z=p(1-p)$, which makes the signed endpoint a point mass at both boundary parameters. For a fixed readout $G$ need only represent its expectation at this endpoint. No readout equation at other parameter values is assumed.

**Dyadic lower bound.** Write $M=2^m$, $B=M-A$ with $A,B$ odd. Reducing $G(A/M)$ modulo $A$ and $B$ gives
$$
 h\equiv 0\ \text{or}\ 2^k\pmod A,\qquad
 h\equiv 0\ \text{or}\ 2^k\pmod B.
$$
If both choices agree, $AB$ divides $h$ or $2^k-h$. Since $AB\ge M-1$, this requires $2^k\ge M$. If they differ, $h$ and $2^k-h$ are positive multiples of $A,B$ in some order, giving the same bound by addition. At equality the only possible numerators are $A,B$, including when one modulus is one. The coin experiment attains both by complementation. This proves the first theorem.

## The entire set of attainable probabilities

Let $F$ be the primitive integral minimal polynomial of an algebraic $p$. A reduced dyadic $t=h/2^r\in(0,1)$ is attained at some finite power of **either** family precisely when
$$
 F\equiv 1\pmod 2,\qquad
 h\equiv 0\ \text{or}\ 2^r\pmod {|F(0)|},\qquad
 h\equiv 0\ \text{or}\ 2^r\pmod {|F(1)|}.
$$
In particular the two families have the same attainable probabilities, even though the second endpoint of the reversible construction is signed.

**Necessity.** The nonzero polynomial $2^r G-h$ vanishes at $p$, so transcendental parameters are excluded. By primitivity, $F$ divides this polynomial in $\mathbb Z[x]$. Reducing modulo two gives a product equal to one. Evaluating at the endpoints gives the other two tests.

**Sufficiency.** Put $R=(1-F)/2\in\mathbb Z[x]$. Then $H=hR^r$ satisfies $H(p)=t$. At $e=0,1$, $2^r H(e)\equiv h\bmod |F(e)|$. Since $F(e)$ is odd the tests allow values $b_e\in\{0,1\}$ with $H(e)\equiv b_e\bmod |F(e)|$. Adding $F$ times an integral affine polynomial sets the two endpoints to $b_0,b_1$. Denote the result by $J$.

We need an integer polynomial representing $t$ that stays strictly between zero and one throughout the open interval. First add $x(1-x)F$ times an integral affine polynomial to make the derivatives at both endpoints point strictly into the interval when moving inward. This is possible independently at the two ends since $F(0)F(1)\ne0$. Continue to call the polynomial $J$. It now works near the endpoints, and $J=t$ at every real root of $F$ in the interval.

Choose a continuous cutoff $\chi$ on $[0,1]$ equal to zero near the endpoints and these roots, equal to one outside slightly larger neighborhoods on which $J$ already works in the interior, with $0\le\chi\le1$. The continuous function
$$
 L(x)=\frac{\chi(x)(t-J(x))}{x(1-x)F(x)}
$$
is defined as zero near the excluded points. The corrected function $J+x(1-x)FL$ lies strictly between zero and one in the interior. Its distance from either boundary is at least $c x(1-x)$ for some $c>0$ by the strict endpoint slopes and compactness.

Approximate $L$ uniformly by integer polynomials. Explicitly, in its degree-$N$ Bernstein approximant round each $\binom Ni L(i/N)$ to the nearest integer, leaving the factors $x^i(1-x)^{N-i}$ unchanged. The endpoints already have zero coefficients and $\binom Ni\ge N$ in the interior, so the extra uniform error is at most $1/(2N)$. For a close enough approximant $K$, the integer polynomial $J+x(1-x)FK$ still works and equals $t$ at $p$.

Now apply [Dougherty, Mauldin and Yingst, Theorem 5](https://sites.cos.unt.edu/~mauldin/papers/no137.pdf#page=5). An integer polynomial taking $(0,1)$ into $(0,1)$ is a partition polynomial, hence the probability of an event on finitely many biased flips. The mixed coin construction above completes the proof.

**Existence and decision.** When $F\equiv1\bmod2$, take $h=|F(0)F(1)|$ and $2^r>h$. Both endpoint tests hold. For a rational $p=a/b$ in lowest terms the polynomial is $bx-a$, giving the even-denominator criterion. For example $1/\sqrt{2}$ works in exactly two copies by accepting two biased successes, or using one fair flip when present. The irrational $(\sqrt5-1)/2$ never works. Every open subinterval contains both finite and infinite thresholds, and the finite ones are unbounded there.

## Scope and next test

Define $a_+(P)$ by minimizing only over exact readouts with $|\beta|>0$, even if a fresh bit is available earlier. Finite $a_+(P)$ is unbounded even on [eight symmetric invertible states](eight.md). The rank-two lemma rules out using the examples above. For strictly positive chains a sequence with diverging finite thresholds must either lose uniform contraction or have vanishing memory at onset by the [memory bound](NOTES.md#memory-floor). The [three-state reflection proof](memory.md) settles the initial example with a repeated product eigenvalue.

The partition-polynomial result is established literature. The constructions, reductions and proofs here have not been independently reviewed. The five-state argument leaves open whether three states suffice for arbitrarily large finite thresholds, or four under reversibility.

# Which random subsampling rates reveal all group-valued records?

Each entry of an arbitrary finite multiset of records in a known finite abelian group $G$ is retained independently with probability $h$. The only reported statistic is the **sum in $G$** of the retained records. Suppose its exact probability law is known. The record count can be arbitrarily large.

**Theorem.** At every rational $0<h<1$ other than $1/3,1/2,2/3$, the law uniquely determines the multiplicity of every nonzero record in every finite abelian group. At $h=1/3$ or $2/3$ this remains true precisely for groups with no element of order three. If the group has such an element, the smallest population permitting a collision is **six** at $1/3$ and **two** at $2/3$. Here the population is the larger of the two sizes after zero records are discarded.

Zero records can never change the sum. A known total population determines their multiplicity once the nonzero records are known. These claims concern identifiability from the full law, not sample complexity or a differential privacy guarantee.

Even on $G=\mathbb Z/3$, the real values of $h$ permitting ambiguous populations are dense in $(0,1)$. All of them are algebraic, and exactly three of them are rational. In contrast, on $\mathbb Z/5$ there are exactly **seven** ambiguous rates in the entire real interval, with smallest collision sizes ranging from three to thirty.

## Three possible record values

Let $z=e^{2\pi i/3}$. If the population contains $u$ records of value $1$ and $v$ of value $-1$, its nontrivial Fourier datum is
$$
 w^u\bar w^v,\qquad w=1-h+hz .
$$
The other nontrivial datum is its conjugate. Since $0<|w|<1$, the modulus determines $u+v$. At fixed sum, moving one record from $-1$ to $1$ multiplies the datum by $w/\bar w$. Two different populations coincide precisely when this number is a root of unity and their values of $u$ differ by a multiple of its order. At $h=1/3$, the argument of $w$ is $\pi/6$, giving order six. At $2/3$ it is $\pi/2$, giving order two. Six copies of $1$ and six of $-1$ therefore collide in the first experiment, and two copies of each sign collide in the second. These examples embed unchanged in any group containing an element of order three.

As $h$ varies from zero to one, $\arg w$ increases continuously and strictly from zero to $2\pi/3$ along the line segment from $1$ to $z$ (its derivative is $\Im z/|w|^2>0$). The ambiguous rates correspond exactly to the rational values of $\arg w/\pi$. For example $h=1-1/\sqrt3$ gives argument $\pi/4$ and the smallest collision has four records per population. The value $h=1/2$ gives argument $\pi/3$. The assertion about the remaining rational rates follows from the next argument.

## A prime distinguishes one root of unity

Write $h=a/(a+b)$ for coprime positive integers $a,b$, and assume $a\ne b$. For one character, a record with phase $\xi$ multiplies the Fourier coefficient by $(b+a\xi)/(a+b)$. Every such factor is nonzero. Equal laws can therefore be compared after canceling common records, either by Fourier inversion or by dividing these factors on every character.

**Prime lemma.** For any $d\ge3$ there is a prime $\ell\nmid ab(a+b)$ for which $-b/a\pmod\ell$ has multiplicative order exactly $d$, except when $d=3$ and $\{a,b\}=\{1,2\}$.

Put $A=\max(a,b)$ and $B=\min(a,b)$. By the Bang–Zsigmondy primitive divisor theorem, a prime divisor of $A^s-B^s$ at which $A/B$ has exact order $s$ exists for $s>2$, with the sole exception $(A,B,s)=(2,1,6)$. The order of $b/a$ is the same as that of its inverse. Use $s=2d$ for odd $d$, $s=d$ for $4\mid d$, and $s=d/2$ for $d\equiv2\pmod4$. In the first case $-b/a$ has order $d$, since multiplying a generator of even order $2d$ by its $d$th power gives order $d$ when $d$ is odd. For $4\mid d$, adding $d/2$ to the unit exponent preserves its coprimality to $d$. In the last case $s$ is odd and the order doubles. All these primes are odd and coprime to $ab$; the order $d>1$ excludes $\ell\mid a+b$. Among the three choices of $s$, the only possible exception is the claimed one, where $(2/1)^6-1=63$ has no primitive prime divisor. [Zsigmondy's theorem and proof](https://bartmichels.github.io/files/zsigmondy_en.pdf)

**Cyclic recovery.** Represent the cyclic group by the complex $m$th roots of unity, with multiplication as its group operation. Take the faithful character, so the Fourier datum is the product of the displayed factors with $\xi$ ranging directly over the phases of the records. After canceling common entries, pick a remaining phase $\eta$ of maximum order $d$, on either side. Suppose $d\ge3$ and the prime lemma applies. There is a homomorphism from $\mathbb Z[\zeta_m]$ to an algebraic closure of $\mathbb F_\ell$ which sends $\eta$ to $-b/a$. To see this, write $m=\ell^v M$ with $\ell\nmid M$. A primitive $M$th root $\beta$ modulo $\ell$ is a root of $\Phi_m$ modulo $\ell$: for $v>0$ use $\Phi_{\ell^v M}(X)=\Phi_M(X^{\ell^v})/\Phi_M(X^{\ell^{v-1}})$ and Frobenius. For $v=0$ the assertion is immediate. Mapping $\zeta_m$ to $\beta$ preserves the order of every root of unity of order prime to $\ell$, in particular that of $\eta$ since $d\mid\ell-1$. Raising $\beta$ to a suitable exponent coprime to $M$ chooses any desired primitive $d$th root as the image of $\eta$ (units modulo $M$ surject onto units modulo $d$).

Under this reduction, any record whose factor vanishes must have image $-b/a$ of order $d$. Its original order must be a multiple of $d$ and at most $d$, hence exactly $d$. Reduction is injective on the $d$th roots, so the original phase must be $\eta$. Since common records were canceled, one side of the product equality vanishes and the other does not. The denominator $a+b$ is invertible modulo $\ell$. This contradiction rules out $\eta$ and proves that no such maximum order is possible.

In the nonexceptional cases only the order-two phase $-1$ and the identity can remain. The absolute value of its factor is $|b-a|/(a+b)\in(0,1)$, so the number of $-1$ records agrees as well. This proves recovery in cyclic groups. At either exceptional rate the same prime argument still rules out all residual orders greater than three. In this case use the character $\xi\mapsto\xi^3$ after cancellation of the common records. It kills all order-three contributions and leaves $-1$ unchanged, so the order-two multiplicities agree. What remains is exactly the calculation for three record values. Thus on every cyclic group the only remaining difference transfers a multiple of six (respectively two) records between the two primitive cube roots.

## Passing from cyclic groups to arbitrary finite abelian groups

Apply each character $\chi$ of $G$ to the released sum. The output is exactly the same experiment on the cyclic image, with records $\chi(g)$. Pad the two populations with zeros to make their sizes equal. Away from the exceptions the projected multiplicities coincide for all phases, including the identity by cardinality. Their character sums $\sum_g m_g\chi(g)$ therefore agree for every $\chi$, and Fourier inversion on $G$ recovers the original multiplicities. If $G$ has no three-torsion no cyclic image can trigger the exception.

This gives a finite exact criterion even on an exceptional group. Project both populations onto each character. Their nonidentity multiplicities must agree except at the primitive cube roots, where their two changes must be opposite multiples of six at $1/3$, or opposite multiples of two at $2/3$. These conditions are necessary by the cyclic argument and sufficient since every released Fourier coefficient then agrees. In particular if each population has fewer records than the relevant threshold, all its projected multiplicities agree and inversion again identifies it. The cyclic examples prove sharpness for every $G$ with three-torsion.

At $h=1/2$ the unnormalized output counts, given the number of records, are the multiset of all subset sums. This is a separate classical reconstruction problem with additional ambiguities. For instance a zero-sum subcollection may be negated without changing its subset-sum multiset, by complementing its chosen subset. [Ciprietti and Glaudo](https://arxiv.org/abs/2301.04635) · [Glaudo and Kravitz](https://arxiv.org/abs/2305.11062)

## Exact identification at transcendental rates

For fixed populations each output mass is an integer polynomial in $h$. At a nonzero output $g$ its derivative at $h=0$ is exactly the multiplicity of $g$, coming from singleton selections. Distinct nonzero populations therefore have unequal output polynomials, and their exceptional rates are algebraic. Taking all finite abelian groups up to isomorphism and all finite populations is still countable. The preceding order-three construction alone makes this countable exceptional set dense. A rational rate outside the theorem's three exceptions or any transcendental rate gives exact recovery for all groups, while arbitrarily close algebraic rates permit collisions.

At the identifying bias $h=1/4$, exact recovery can require exponentially many independent releases even to distinguish two specified neighboring populations. On $C_3$ take $n$ positive records, or $n-1$ positive and one negative. Their nontrivial Fourier coefficients differ by magnitude $|w|^{n-1}|w-\bar w|$, with $|w|^2=7/16$. Fourier inversion on three points shows both output laws approach uniformity; Parseval gives squared Euclidean distance of order $(7/16)^n$. Since all three atom masses are then bounded away from zero, the squared Hellinger distance $1-\rho$, where $\rho=\sum\sqrt{p_i q_i}$, has the same order. For $N$ independent releases the affinity is $\rho^N$ and the total variation lies between $1-\rho^N$ and $\sqrt{1-\rho^{2N}}$. Thus the least $N$ giving optimal equal-prior error at most $1/4$ is $\Theta((16/7)^n)$ for this pair.

## Five possible values give exactly seven exceptional rates

Set $\zeta=e^{2\pi i/5}$ and $w_j=1-h+h\zeta^j$. Let $\theta=\arg w_1$ in $(0,2\pi/5)$. A collision on $C_5$ is possible **exactly when**
$$
 \theta=j\pi/30,\qquad j\in\{3,4,5,6,7,8,9\}.
$$
Equivalently $h=\sin\theta/[\sin\theta+\sin(2\pi/5-\theta)]$. These seven rates include $1/2$ at $j=6$; the rational-bias theorem makes the other six irrational.

| $30\arg(w_1)/\pi$ | $30\arg(w_2)/\pi$ | Fewest nonzero records per population in a collision |
|---:|---:|---:|
| 3 | 3 | 10 |
| 4 | 5 | 30 |
| 5 | 8 | 30 |
| 6 | 12 | 3 |
| 7 | 16 | 18 |
| 8 | 19 | 18 |
| 9 | 21 | 10 |

**Two ratios must both have finite order.** Let $d_1,d_2,d_3,d_4$ be the signed differences in multiplicity of the four nonzero records. Taking log absolute values for characters one and two gives a homogeneous system on $d_1+d_4,d_2+d_3$ with rows $(A,B),(B,A)$ for $A=\log|w_1|$, $B=\log|w_2|$. These numbers are distinct and negative because $|w_j|^2=1-2h(1-h)(1-\cos(2\pi j/5))$. Both sums vanish. Writing the differences as $(s,t,-t,-s)$ leaves the two phase equations
$$
 r^s R^t=1,\qquad R^s r^{-t}=1,\qquad
 r=w_1/\bar w_1,\quad R=w_2/\bar w_2 .
$$
For $(s,t)\ne(0,0)$, elimination shows $r^{s^2+t^2}=R^{s^2+t^2}=1$. Conversely, if both have finite order, take $s$ a common multiple of their orders and $t=0$. These equations suffice, since the other characters are conjugates.

**A finite bound on the orders.** Eliminating the real parameter $(1-h)/h$ gives
$$
 (\zeta^2-\zeta)+(\zeta^{-1}-\zeta^2)r+
 (\zeta-\zeta^{-2})R+(\zeta^{-2}-\zeta^{-1})rR=0.
$$
This is a rationally signed relation among eight roots of unity. Partition the terms into minimal vanishing subsums. Mann's theorem says that ratios of two roots in a minimal rational relation on at most eight terms have orders dividing $2\cdot3\cdot5\cdot7=210$. [Mann, *On linear relations between roots of unity*](https://doi.org/10.1112/S0025579300005210)

Form a graph on the four formal terms $1,r,R,rR$, joining any two when a single minimal subsum uses both. Along every edge the ratio of the terms is a 210th root, since the extra factors are fifth roots. No vertex is isolated: neither of its two signed summands vanishes, and their sum is nonzero. If the graph is connected, both orders divide 210. The only other possibility is two components of size two. Pairing $(1,r)$ and $(R,rR)$ would force both coefficients of the displayed relation, viewed as a polynomial in $R$, to vanish at the same $r$. This cannot happen because the relation is the graph of an invertible Möbius transformation from $r$ to $R$: each is itself an invertible Möbius transform of $(1-h)/h$. The same argument excludes pairing $(1,R)$ and $(r,rR)$. The diagonal pairing gives that $rR$ and $r/R$ are 210th roots, so **both orders divide 420**.

**Exact enumeration.** Put $x=e^{2\pi i/420}$. The continuous arguments of $w_1,w_2$ range from zero to $2\pi/5,4\pi/5$, respectively. Thus $r=x^J,R=x^K$ with $1\le J<168$, $1\le K<336$. The checker substitutes $\zeta=x^{84}$ in the eight-term relation and reduces modulo $\Phi_{420}$. The surviving $(J,K)$ are exactly 14 times the first two columns of the table. There are no spurious pairs: each allowed arc value of $r$ determines a unique $h\in(0,1)$, and the Möbius relation then determines the unique $R$.

For table entries $(j,k)$, a nonzero multiplicity change satisfies $js+kt\equiv ks-jt\equiv0\pmod{30}$. A least-size collision minimizes $|s|+|t|$, by placing its positive and negative multiplicities in the two populations. Since $(30,0)$ always works, checking $|s|,|t|\le30$ gives the last column.

## A finite-or-dense dichotomy for all finite abelian groups

Let $E(G)$ be the set of real $h\in(0,1)$ at which the law fails to identify all nonzero record multiplicities. If $G$ has exponent $n$, then
$$
 E(G)=E(C_n),\qquad
 E(G)\text{ is countable dense if }4\mid n\text{ or some }p\equiv3\pmod4\text{ divides }n;
$$
in every other case $E(G)$ is finite. In particular changing the number of factors in $C_5^d$ for $d\ge1$ leaves the same seven exceptional rates.

**Reduction to the exponent.** Pad two colliding populations with zeros to the same size. The difference vector of their multiplicities is nonzero and has total zero, so some group character has a nonzero Fourier coefficient on this vector. Project the populations by this character. They still differ on its cyclic image, including at some nonidentity element since the totals agree, and their sum laws there coincide. That image embeds into $C_n$. Conversely $G$ contains an element of order $n$ by the finite abelian group decomposition, so any collision on $C_n$ embeds into $G$.

**The dense cases.** If $p\equiv3\pmod4$ is a prime divisor, it suffices to construct collisions on $C_p$. Let $\zeta$ be a primitive $p$th root, $w_a=1-h+h\zeta^a$, and $\chi$ the quadratic character on the nonzero residues. The rational function
$$
 F(h)=\prod_{a\ne0}w_a^{\chi(a)}
$$
is nonconstant because these linear factors have distinct zeros. Negation interchanges the two signs of $\chi$, so $|F(h)|=1$. On every nonempty open parameter interval its image contains a nontrivial arc, and thus it takes root-of-unity values densely. Whenever $F(h)^k=1$, compare one population with $k$ copies of every quadratic residue to another with $k$ copies of every nonresidue. Every nontrivial Fourier ratio is $F(h)^{\pm k}=1$, since multiplication by a unit preserves or interchanges the two classes.

If $4\mid n$, work in $C_4$ and compare $k$ copies of $1$ with $k$ copies of $-1$. The order-two character sees the same phases on the two populations. At a faithful character their ratio is $[(1-h+ih)/(1-h-ih)]^k$. Again the unpowered ratio is a nonconstant unit-circle function, giving a dense exceptional set. Countability in all these cases follows from the earlier polynomial argument.

**The finite cases.** Suppose $4\nmid n$ and all odd primes dividing $n$ are $1\pmod4$. Then $-1$ is a square modulo $n$: it is a square modulo each such odd prime, a nonzero square root lifts to every prime power since its doubled value is invertible, and the Chinese remainder theorem combines the roots (modulo two take one). These conditions pass to divisors.

Induct on $n$, starting with $E(C_1)=\varnothing$. Discard the single bias $1/2$ so that every factor below is nonzero, and also the finite union of $E(C_j)$ over proper divisors $j$ of $n$. If a collision remains, its nonzero integer difference vector $d$ padded to total zero has **identical projections to every proper quotient**, i.e. each projected difference vanishes. Its additive Fourier coefficients at nonfaithful characters therefore vanish. Put $V$ equal to the rational space of all vectors with these vanishing projections. The multiplicative group $\Gamma=(\mathbb Z/n)^*$ permutes record coordinates and preserves $V$.

There are only finitely many rational $\Gamma$-invariant subspaces of $V$. Indeed over $\mathbb C$ the additive Fourier transform identifies $V\otimes\mathbb C$ with arbitrary functions on the indices of the faithful characters, exactly the elements of $\Gamma$. The group permutes these indices regularly. Its multiplicative Fourier basis diagonalizes this regular representation with one line per complex character. Any invariant subspace is a sum of some of these distinct lines (the character averaging projectors extract each line), giving only finitely many possibilities. A rational subspace is determined by its complexification.

The nonzero rational span $S$ of the multiplicative translates of $d$ is one of this fixed list of subspaces. For an integer vector $v\in S$, define
$$
 W_v(h)=\prod_{a\in C_n}(1-h+h\zeta^a)^{v_a},\qquad \zeta=e^{2\pi i/n}.
$$
A positive integer multiple of $v$ is an integer combination of the translates of $d$, and each translate gives value one by equality of released Fourier coefficients. Thus $W_v(h)$ is a root of unity at this bias. As a rational function $W_v$ is nonconstant for every nonzero $v\in V$: the factors for $a\ne0$ have distinct simple zeros, and $v$ has total zero, so it cannot be supported only at zero.

If $S$ has dimension one, every unit acts on it by a rational scalar of finite order, hence by a sign. The square $-1\in\Gamma$ then acts trivially, so every $v$ in this line satisfies $v_a=v_{-a}$. The function $W_v$ takes real values on the real parameter interval since complex-conjugate factors pair off. For a nonzero integral $v$ in the line, torsion requires $W_v(h)=\pm1$, leaving finitely many parameters.

If $S$ has dimension at least two, fix independent integral vectors $v,v'\in S$ and put $X=W_v(h),\ Y=W_{v'}(h)$. These rational functions of one parameter over $\mathbb Q(\zeta)$ satisfy a nonzero polynomial relation over that field. Combine equal monomials and expand each nonzero coefficient in powers of $\zeta$ with rational coefficients. At torsion values $(X,Y)$ this becomes a rationally weighted sum of some fixed number $D$ of roots of unity. In any partition into minimal vanishing subsums, at least one subsum uses two distinct monomials, since otherwise each whole monomial coefficient would vanish. Mann's theorem gives $X^uY^w\in\mu_{nM}$ for one of the finitely many nonzero exponent differences $(u,w)$, where $M$ is the product of the primes at most $D$ and $\mu_{nM}$ is the set of $(nM)$th roots. But $X^uY^w=W_{uv+wv'}(h)$ is nonconstant by independence and the distinct zeros above. Each such condition leaves finitely many $h$. This argument is also the curve case of the torsion theorem for algebraic tori. [Curve formulation](https://doi.org/10.1112/plms.12561)

Every possible span $S$ thus contributes only finitely many exceptional rates. Restoring the previously discarded finite set completes the induction.

Run `python3 -B observation/thinned-group-sums/check.py` for exact release-law computations, minimum-size collision searches and modular order certificates. This result concerns biased retention. The reconstruction results cited above treat the fair-subset case; priority for the rational-bias classification is unverified.

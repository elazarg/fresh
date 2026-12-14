# Recovering the order of buried layers from reflected power

A wave at normal incidence encounters $n$ interfaces in a lossless one-dimensional stack. The data are the reflected fraction of power at every real frequency. With distinct subset sums of the travel times between interfaces, these data recover the order of the layers, their travel times and their interface contrasts up to two elementary symmetries. With equally spaced interfaces in travel time, exponentially many strictly increasing impedance profiles can have the same power curve. In this second case the worst-case number of shallow contrasts needed for oriented recovery is exactly $\lfloor n/2\rfloor$.

## What the power curve gives

The real contrast at interface $i$ is $r_i=(Z_{i+1}-Z_i)/(Z_{i+1}+Z_i)$, where $Z_i>0$ is the acoustic impedance, $0\le i<n$, and $0<|r_i|<1$. The $d=n-1$ gaps have positive round-trip times $\tau_1,\ldots,\tau_d$. An absolute impedance scale and the distance to the first interface are external to the model. Put
\[
 S(r)=\frac1{\sqrt{1-r^2}}\begin{pmatrix}1&r\\r&1\end{pmatrix},
 \quad D_j=\operatorname{diag}(1,e^{-s\tau_j}),\quad
 \binom AB=S(r_0)D_1S(r_1)\cdots D_d S(r_d)\binom10 .
\]
With the reference plane at the first interface the reflection amplitude is $R=B/A$. Equivalently, prepending a gap and contrast sends the deeper amplitude $R'$ to $(r+zR')/(1+rzR')$, $z=e^{-s\tau}$. These are the standard layer-stripping relations for the scalar acoustic model. [Bruckstein, Kailath, Koltracht and Lancaster on reflection inversion](https://freddy.cs.technion.ac.il/wp-content/uploads/2018/01/ON-THE-RECONSTRUCTION-OF-LAYERED-MEDIA-FROM.pdf) · [Gibson on travel times and the acoustic reflection problem](https://arxiv.org/abs/1206.2695)

On $s=i\omega$ the transfer matrices preserve $|A|^2-|B|^2=1$. Hence the measured $|R|^2$ gives $|A|^2=1/(1-|R|^2)$. It determines the entire exponential polynomial $A$. Indeed, in the closed right half-plane the recursion keeps $|R|<1$ by the disk automorphism above. Each new $A$ is the previous one times $(1+rzR')/\sqrt{1-r^2}$, bounded in magnitude above and away from zero. For two candidate stacks the quotient $F=A_1/A_2$ and its reciprocal are therefore bounded there. Equality of boundary magnitudes extends $F$ to the left by $1/\overline{F(-\bar s)}$. This gives a bounded entire function, hence a constant. As real $s\to+\infty$ both $A$'s have positive limits, so that constant is one. The argument includes all multiple reflections.

## Distinct subset sums reveal adjacency

**Theorem.** Suppose all $2^d$ subset sums of the gap times are distinct. Within this class the power curve determines the gap times and the contrasts up to reversing the order of both lists and simultaneously negating every contrast. The same uniqueness holds against all competitors with the specified number of interfaces. For increasing impedances only the order reversal remains.

Divide $A$ by $A(+\infty)=\prod_i(1-r_i^2)^{-1/2}$. In the matrix product, index the gaps on which a term uses the second diagonal entry by a set $U\subseteq\{1,\ldots,d\}$. The coefficient at time $\sum_{j\in U}\tau_j$ is the product of the contrasts at the two ends of each maximal consecutive run of $U$. This follows because the matrix index starts and ends in state one and incurs a factor $r_i$ precisely when it changes state. Every coefficient is nonzero. Distinct real exponentials are linearly independent, so the support and coefficients are determined. Another stack with $d$ gaps needs distinct sums itself to supply $2^d$ support points.

Recover the unordered gap times by starting with the empty subset and repeatedly taking the smallest support point not explained by subsets of the gaps already found. Positivity makes this the next smallest gap. Write $b_j$ for the coefficient of the singleton gap $j$, labeled for now only by its recovered time, and $b_{jk}$ for the coefficient at the sum of two times. Then
\[
 \frac{b_{jk}}{b_j b_k}=
 \begin{cases}
 1 & \text{if the gaps are separated},\\
 1/r_i^2 & \text{if they share interface }i .
 \end{cases}
\]
Thus all adjacency relations are visible, and their graph is a path. Reading it from either end gives the order. The ratios give the magnitudes of the shared contrasts, and $b_j=r_{j-1}r_j$ then gives the remaining magnitudes and all relative signs. For one gap its coefficient gives the product of the two contrasts, while $A(+\infty)^{-2}=(1-r_0^2)(1-r_1^2)$ gives the sum of their squares once the product is known. With no gap the intensity is simply $r_0^2$. Global negation preserves $A$ by the run formula, and reversal transposes the transfer product and preserves its top-left entry. Both ambiguities are genuine.

## Equal travel times and a sharp depth threshold

Take the common gap time as a known unit so $z=e^{-s}$. Here $A$ and $B$ are ordinary real polynomials of degree at most $d$, and $B$ has degree exactly $d$. Assume all $r_i>0$. The data determine $A$, the autocorrelation $|B|^2$ on the unit circle, and $B(1)=|B(1)|>0$.

**Theorem.** With $n$ specified, the least number of initial contrasts which in the worst case suffice for oriented recovery is $\lfloor n/2\rfloor$. For recovery up to reversal of the contrast sequence it is $\lfloor(n-1)/2\rfloor$.

For two stacks with equal power, knowing the same first $k$ contrasts is equivalent to equality of the first $k$ Taylor coefficients of $R$, hence of $B$, since $A(0)>0$ is common. For the equivalence, $r_0=R(0)$ and the deeper amplitude is $(R-r_0)/(z(1-r_0R))$. Stripping one equal contrast reduces the order of contact by one, and prepending it increases the order by one.

Write $B=\sum_{j=0}^{n-1}b_jz^j$. For $1\le l\le k$, autocorrelation at lag $n-l$ gives $\sum_{j=0}^{l-1}b_j b_{n-l+j}$. The first $k$ coefficients therefore recover the last $k$ successively, since $b_0>0$. If just one central coefficient remains, $B(1)$ fixes it. This proves the oriented upper bound, including $n=1$. For even $n=2q$ and $k=q-1$, two central coefficients remain with known sum. Two different possibilities $B,C$ then have a difference proportional to $z^{q-1}(1-z)$. Write $P^*(z)=z^{n-1}P(1/z)$. Since $(B-C)^*=-(B-C)$, equality $BB^*=CC^*$ implies $(B+C)^*=B+C$ and thus $C=B^*$. Transposing the transfer matrix reverses the contrasts and changes its lower-left entry $B$ into $B^*$: on the gaps the complementary matrix-index path contributes the complementary power of $z$, with the same factors from the interfaces. This proves the remaining upper bound. Recovery of a finite signal from its Fourier magnitude and a known half-prefix is classical. Here layer stripping translates the supplied contrasts to a numerator prefix, and the parity calculation gives the separate threshold up to reversal. [Nawab, Quatieri and Lim, Theorem 2](https://doi.org/10.1109/TASSP.1983.1164162)

**Sharpness with strictly increasing impedances.** Every length-$n$ polynomial with strictly positive coefficient vector $b$ occurs as the normalized transfer numerator $B=\epsilon\sum b_jz^j$ for all sufficiently small $\epsilon>0$. The map from signed contrasts to the coefficient vector of $B$ is real analytic near zero; its derivative there is the identity, since an individual reflection at interface $j$ contributes $r_jz^j$ at first order. The inverse function theorem gives $r_j=\epsilon b_j+O(\epsilon^2)>0$. The same scale works for any prescribed finite family. Equal $|B|$ gives equal $|A|$ and equal power.

* For the oriented lower bound take $k=\lfloor n/2\rfloor-1\ge0$. Choose a positive length-$n$ list with the first and last $k$ entries all ones and an asymmetric middle. The list and its reverse agree on the prefix and have identical Fourier magnitude.
* For the lower bound up to reversal take $k=\lfloor(n-1)/2\rfloor-1\ge0$. Form a length-$2k+2$ polynomial $U$ with coefficient list consisting of $k$ ones, then $2,3$, then $k$ ones. Multiply $U$ and $U^*$ by the same positive nonpalindromic polynomial $V$ of degree $n-2k-2$ (one or two). The products agree on their first $k$ coefficients and have identical magnitude. They are distinct and cannot be reverses, because reversal of the product would require $V=V^*$. When a threshold is zero the upper bound already settles minimality.

**How large can the ambiguity be?** Take $B$ proportional to a product of $d$ factors, choosing independently between $1+t_jz$ and $t_j+z$ for distinct $t_j>1$. These $2^d$ choices have positive coefficients and identical magnitude on the circle. Their root sets distinguish them. Small common scaling realizes all as increasing stacks, with common near-side impedance if desired and common far-side impedance since $R(1)$ is the same. This factor exchange is classical in one-dimensional Fourier phase retrieval. [Beinert and Plonka on additional time-domain data](https://arxiv.org/abs/1604.04493)

## Three interfaces that give the same power at every frequency

Two oriented contrast lists, neither the reverse of the other, are
\[
 (1/20,50/203,3/10),\qquad (1/10,10/29,3/20).
\]
For equal delays, divide each transfer column by its value of $A(0)$ in the polynomial variable. Both denominators become $1+(5/58)z+(3/200)z^2$. The numerators become $(1+2z)(1+3z)/20$ and $(2+z)(1+3z)/20$. Their magnitudes agree for every $|z|=1$. Giving the two gaps even slightly different positive delays makes their four subset sums distinct, and the adjacency theorem distinguishes the profiles. This assertion concerns exact data over all frequencies. How much finite-band precision is needed as two subset sums approach one another?

Run `python3 -B geometry-physics/layer-power-inversion/check.py` from the workspace root. The literature above supplies the transfer and Fourier tools. Priority for the stated reconstruction thresholds has not been established.

# Hamming distance composition loses associativity when only the best intermediate distance is kept

Let \(P_n(a,b;k)\) be the probability that the XOR of independent uniform vectors of weights \(a,b\) in the binary \(n\)-cube has weight \(k\). Equivalently, make two uniformly chosen jumps of lengths \(a,b\) from a fixed vertex and record the distance from that vertex. If \(j=(a+b-k)/2\) is an admissible intersection size, then

\[
 P_n(a,b;k)=\frac{\binom aj\binom{n-a}{b-j}}{\binom nb}.
\]

The coefficient is zero for all other \(k\). Permutation invariance lets us compose these laws by summing over intermediate distances. This is the binary Hamming scheme convolution. Feinsilver treats the corresponding Krawtchouk convolution. [Krawtchouk transforms and convolutions](https://doi.org/10.1007/s13373-018-0132-2)

## Finite obstruction

Replace the sum over intermediate distances by the largest contribution. Write

\[
 L=\max_d P_n(a,b;d)P_n(d,c;k),\qquad
 R=\max_d P_n(b,c;d)P_n(a,d;k).
\]

At \(n=4\) and \((a,b,c;k)=(1,1,2;2)\), the two nonzero left contributions are \(1/2,1/4\). The two right contributions are \(3/8,3/8\). The ordinary sums are each \(3/4\), while the ratio of the maxima is \(4/3\). Another rule retains every single-step output of probability at least \(1/4\). With this rule, the left bracketing of \((1,1,2)\) gives \(\{2\}\) and the right bracketing gives \(\{0,2,4\}\). Every pair has a retained output. Exact exhaustion in dimensions 1 through 3 finds no defect for the maximum rule or for any positive threshold under which every pair has a retained output.

## Worst-case defect grows logarithmically

For a feasible output, the common sum \(S\) satisfies \(S/(n+1)\le L,R\le S\). Thus \(|\log L-\log R|\le\log(n+1)\). Infeasible outputs have \(L=R=0\).

For a lower bound, take \(m=\lfloor\sqrt n/4\rfloor\), \(c=\lfloor n/2\rfloor\), \(k=n-c\), and \((a,b)=(m,n-m)\). The target \(k\) has the same parity as \(a+b+c\). For sufficiently large \(n\), the following bounds hold with absolute constants.

- On the left, take \(d=n-2m\). This occurs when the support of the first vector and the complement of the second are disjoint, which has probability at least \(1-m^2/n\). After this step the final XOR has weight \(n-c\) exactly when the \(2m\) zero coordinates of the intermediate vector contain \(m\) of the \(c\) ones of the third vector. The overlap probability is \(\Theta(m^{-1/2})\). Hence \(L\ge C_1 m^{-1/2}\).
- On the right, \(P_n(n-m,c;d)\) is a point probability for the overlap of a sample of size \(m\) with \(c\) marks. It is \(O(m^{-1/2})\) and can only be nonzero for \(|d-(n-c)|\le m\). The second factor \(P_n(m,d;n-c)\) is also a point probability for a sample of size \(m\), now from \(d\) marks. Uniformly for those \(d\), it is \(O(m^{-1/2})\). Hence \(R\le C_2/m\).

For the probability estimates, a hypergeometric variable with sample size \(s\le 2m\) and \(u=n/2+O(m)\) marks has point probability

\[
 \binom{s}{r}\frac{(u)_r(n-u)_{s-r}}{(n)_s}
 =\binom{s}{r}2^{-s}\exp\bigl(O((s^2+s|u-n/2|)/n)\bigr).
\]

Here \((x)_r\) is a falling factorial. The estimate follows by comparing each factor with \(n/2\) in the numerator and with \(n\) in the denominator. The exponential factor is bounded above and below by absolute constants. The central binomial estimate bounds all point probabilities from above and the central probability from below.

Consequently \(\log(L/R)\ge \tfrac14\log n-O(1)\). The upper and lower bounds give a worst-case defect of order \(\log n\).

Run `python3 algebra/hamming-composition/check.py` from the workspace root to reproduce the finite checks.

## Associativity on the entropy scale

With \(x=a/n, y=b/n, z=k/n\), the cost \(-n^{-1}\log P_n(a,b;k)\) differs from \(I(x,y;z)\) by \(O(\log n/n)\) uniformly over admissible integer arguments. Here \(I(x,y;z)=H(x)+H(y)-H(X,Y)\), where \(H(x)\) is Bernoulli entropy and the law of \((X,Y)\) is determined by the marginals \(x,y\) and XOR marginal \(z\). Infeasible triples have cost \(+\infty\). This estimate follows by applying \(\log\binom{N}{K}=NH(K/N)+O(\log(N+1))\) to the three binomial coefficients above.

The real-valued kernel satisfies exact associativity with minimum in place of summation and addition in place of multiplication. For three bits \(X,Y,Z\), fix their marginals at \(x,y,w\) and fix the final XOR marginal at \(z\). Put \(D=X\oplus Y\). At fixed \(d=\Pr(D=1)\), the pair laws of \((X,Y)\) and \((D,Z)\) are prescribed. Their maximum joint entropy is \(H(X,Y)+H(D,Z)-H(D)\), achieved by sampling \((X,Y)\) and \(Z\) independently conditional on \(D\). Minimizing \(I(x,y;d)+I(d,w;z)\) over \(d\) therefore gives \(H(x)+H(y)+H(w)\) minus the maximum joint entropy under the final XOR constraint. The other bracketing gives the same expression.


# How many binary questions can hide every impossibility in plain sight?

Eight possible states answer 31 yes/no questions. Every pair of questions gives all four answers with positive probability. Checking the support of every pair therefore accepts all \(2^{31}\) answer sheets. Nevertheless the **numerical pair frequencies uniquely determine the full distribution**, including the eight sheets that can actually occur.

At 32 questions the situation reverses. If there are exactly eight occupied states and every pair still gives all four answers, every such distribution has a second joint explanation.

Here are the eight possible answer sheets for the 31-question example. The first bit is the special question in the construction. The other thirty are grouped in fives for readability. Any positive probabilities on these eight rows work.

~~~text
1  11011 01101 00110 11010 01101 00100
1  10110 11010 10101 10101 01010 10010
1  01101 10110 01011 01100 10110 01001
0  11111 10001 11111 00011 10001 11000
0  11100 01111 11000 11111 10000 00111
0  00011 11111 11000 00000 01111 11111
0  00000 00000 00111 11111 11111 11111
0  00000 00000 00000 00000 00000 00000
~~~

## The sharp cutoff

Let \(m\ge7\) denote the number of distinct answer sheets of positive mass, let \(k=\lfloor m/2\rfloor\), and put \(Q=\binom{m-1}{k-1}\). We seek the most binary questions with both properties:

1. Every pair of columns realizes \(00,01,10,11\).
2. A distribution with this support is uniquely determined by its pair marginals among **all** laws on the binary cube, with no restriction on the competing support.

The maximum is

\[
                   Q+m-3k.
\]

The constructions below work for every choice of positive masses on their rows. The capacities for \(m=7,8,9,10\) are respectively \(13,31,53,121\). If only the first requirement is imposed, the classical maximum is \(Q\). The proof of the combined result uses the stability theorem of Choi, Kim and Oh and a construction certified by second moments. [Choi, Kim and Oh, Theorem 3.6 for the maximum and Theorem 3.9 for stability](https://arxiv.org/pdf/1111.0587)

## Why one more question costs identifiability

Regard the \(m\) sheets as the rows of a strength-two binary covering array. Choi, Kim and Oh proved that above the stated cutoff, every such array comes from the standard maximal array by deleting columns, permuting rows and columns, and interchanging the two answers in individual columns. In the standard array there is a distinguished row answering one to every question. The questions are all \(k\)-subsets of the rows containing that distinguished row. [Choi, Kim and Oh, Theorem 3.9](https://doi.org/10.1016/j.disc.2012.06.013)

Assign mass proportional to \(m-2k+1\) to the distinguished row and mass proportional to one to each ordinary row. Call this law \(U\). Every column is fair, since its mass before normalization is \(m-k\), half the total. For two fair bits the probability of \(00\) equals that of \(11\), and the probability of \(01\) equals that of \(10\). Flipping *all* bits preserves every pair marginal of \(U\).

It suffices that \(U\ne\bar U\). In fact their supports are disjoint. The flipped distinguished row is the all-zero sheet, whereas each ordinary row starts with \(\binom{m-2}{k-2}\) ones, more than the number of columns deleted above the cutoff. Two ordinary rows start with \(\binom{m-3}{k-1}\) simultaneous zeros, also more than the number deleted, so neither can be the complement of the other. Now take *any* positive law \(P\) on the \(m\) original rows. For sufficiently small \(\epsilon>0\), \(P-\epsilon U+\epsilon\bar U\) is a different probability law with exactly the pair marginals of \(P\). Bit flips and permutations transport the argument to any equivalent array.

**Independent upper-bound argument for even \(m=2k\).** Complement columns to make all their sizes at most \(k\). If all have size \(k\), orient every column to contain a specified row. This is a subfamily of the standard maximal array, so the nonuniqueness argument above applies whenever the number of columns is above the cutoff.

Otherwise let \(\mathcal S\) be the \(t>0\) columns of size below \(k\), and let \(N\) be the number of \(k\)-sets containing some member of \(\mathcal S\). Two complementary \(k\)-sets cannot both contain members of \(\mathcal S\), since the smaller columns pairwise intersect. Exactly \(N\) complementary pairs are excluded from the balanced columns, so the column count is at most \(t+Q-N\).

The smaller columns form an antichain. They can be assigned distinct \((k-1)\)-set supersets by Hall's theorem. Indeed, for any subfamily of the smaller columns, a uniformly random maximal chain hits at most one member. Its probability of hitting one is the sum of reciprocals of the binomial coefficients at the members' sizes, at least the subfamily size divided by \(\binom{2k}{k-1}\). A hit puts the chain's \((k-1)\)-set in the subfamily's upper shadow, proving Hall's condition. Complement the assigned supersets to get \(t\) sets of size \(k+1\). Their lower shadow has size at most \(N\). Write \(t=\binom{x}{k+1}\) for real \(k+1\le x\le2k\). The Lovász form of Kruskal–Katona gives
\[
N-t\ge \binom{x}{k}-\binom{x}{k+1}
=\binom{x}{k}\frac{2k+1-x}{k+1}.
\]
The final expression is a product of positive affine factors times a constant and is log-concave on this interval. Its minimum is at an endpoint. The two endpoint values are \(k\) and \(\binom{2k}{k}/(k+1)\ge k\). Thus an array with a smaller column has at most \(Q-k\) columns, giving the even cutoff independently of the even case of the covering-array stability theorem. [Keevash, Lovász's shadow bound](https://arxiv.org/abs/0806.2023)

## How the pair frequencies force the rows

There is an equivalent formulation in the correlation polytope \(\operatorname{conv}\{rr^\top:r\in\{0,1\}^n\}\), where \(n\) is the number of questions. Pair marginals determine the point \(\mathbb E[rr^\top]\). A law giving positive mass to all its chosen rows is unique exactly when their vertices span a simplex face of this polytope. Indeed, the chosen vertices lie in the minimal face containing the mean, and a mean in the relative interior of that face admits a representation with positive weights on all its vertices. Any extra vertex, or an affine dependence among the chosen vertices, allows a second law. [Kueng and Tropp, simplicial faces and unique decomposition](https://tropp.caltech.edu/papers/KT21-Binary-Component-I.pdf)

For any proposed design, let \(r_1,\ldots,r_m\) be its answer sheets. If a law is supported in their affine hull \(H\), pair marginals certify this. Indeed the expected square of every affine equation defining \(H\) depends only on the first and second moments and equals zero. Every competing law must satisfy the same equations almost surely. Thus it suffices to arrange that the only cube vertices in \(H\) are the chosen \(m\) affinely independent sheets. Their probabilities are then fixed by the means. This geometric certificate is related to binary component decomposition. [Kueng and Tropp](https://tropp.caltech.edu/papers/KT21-Binary-Component-I.pdf)

Represent each question by a subset \(A\) of the \(m\) row labels. In affine coordinates \(w=(w_i)\) with \(\sum_i w_i=1\), its answer is \(w(A)=\sum_{i\in A}w_i\). We allow negative weights while testing the affine hull. We prove that whenever every answer is binary, \(w\) must be a coordinate unit vector. This also gives affine independence, since a dependence would supply infinitely many representations of any one chosen row.

**Even number of states, \(m=2k,\ k\ge4\).** Choose a special set \(B\) of \(k-1\) labels. Include its question. From the balanced \(k\)-sets take one from each complementary pair that crosses \(B\) in all four ways. The omitted pairs are precisely those containing a superset of \(B\), of which there are \(k+1\). This leaves \(Q-k\) questions after adding \(B\). Distinct balanced queries other than complements automatically cross, and crossing \(B\) was required.

Whenever the chosen answers are binary, so are the answers to their complements. For any two labels \(i,j\), choose \(k-1\) other labels containing exactly one member of \(B\). This is possible even after excluding \(i,j\), since \(k\ge4\). Extending those labels by either \(i\) or \(j\) gives two legitimate balanced queries up to complementation. Their difference puts \(w_i-w_j\) in \(\{-1,0,1\}\). Thus all weights have the same fractional part \(t\). One balanced answer and the answer to \(B\) imply \(kt\) and \((k-1)t\) are integers. All weights are integers, their spread is at most one, and their sum is one. This forces exactly one weight equal to one, with all others zero.

**Odd number of states, \(m=2k+1,\ k\ge3\).** Mark a row \(0\), and choose a \(k\)-set \(B\) of ordinary rows. Include \(B\), and all questions consisting of \(0\) and \(k-1\) ordinary labels that meet \(B\). This is the Hilton–Milner intersecting family. Of the \(Q\) standard questions, \(k\) are disjoint from \(B\). Adding \(B\) brings the count to \(Q-k+1\). Any two chosen sets meet, are distinct of the same size, and together occupy fewer than \(m\) labels. All four answers occur.

For any two ordinary labels, exchange them against a common background of \(k-2\) other ordinary labels that meets \(B\). Their weights differ by \(0\) or \(\pm1\). Exchanging \(0\) with any \(i\in B\) against the background \(B\setminus\{i\}\) also gives \(|w_0-w_i|\le1\). Write \(t\) for the common fractional part of the ordinary weights. The \(B\) answer gives \(kt\in\mathbb Z\). The total mass minus any ordinary question gives \((k+1)t\in\mathbb Z\). So all weights are integral. The ordinary weights have spread at most one and their sum on \(B\) is zero or one. If they are nonpositive, every member of \(B\) has weight zero, so \(w_0\le1\) and the total forces \(w_0=1\). Otherwise the ordinary weights are zeros and ones. If there are \(p\) ones, then \(w_0=1-p\). The bounds from \(B\) give \(p\le2\). At \(p=2\) both ones would have to lie outside \(B\), but a question containing \(0\) and \(k-1\) members of \(B\) would then have answer \(-1\). This leaves only the coordinate unit vectors.

## The three small exceptions

With at least two questions, four states give a maximum of two questions, five states admit no design, and six states give a maximum of four questions. For the six-state example, take every four-bit string satisfying \(x_1+x_2=x_3+x_4\). Every pair has full support. The expectation of the squared equation certifies the six allowed rows. The probabilities of \(0000\) and \(1111\) are read from the first pair, and each mixed row is isolated by a cross-pair event after subtracting the \(1111\) mass. These six rows are affinely dependent in the original four coordinates, so the preceding affine-independence certificate is sufficient only.

The upper bounds in these three small cases were checked by exhaustive finite enumeration. Up to complement, the possible columns are subsets with at least two labels on each side. Enumerate every pairwise-crossing family, discard duplicate rows and quotient by row permutations. For each surviving family use rational linear feasibility on the full cube to test for any alternative to unit mass on each occupied row. This one choice of masses suffices: any feasible perturbation from a positive law on a fixed support has a nonnegative increment at every missing row. A small positive multiple therefore gives a perturbation of *every* positive law with that support, including the uniform law.

The [checker](pair_shadows_check.py) runs the small-case enumeration, verifies every pair's support in the general construction and enumerates the binary points of the affine hull in exact arithmetic for \(m=7\) through \(11\). The latter needs at most \(2^{m-1}\) assignments to independent questions, even though the example at \(m=11\) has 206 questions. The covering-array stability threshold is established prior work. Priority for its sharp interpretation as a threshold for uniquely determined joint laws is unverified.

# A Ptolemy certificate for the seven-cycle graph tensor

Working research note, 1 December 2026. This is a newly derived consequence of published/preprint inputs, not a claim of independently verified literature novelty. The external spectral curvature theorem is used as stated; its proof has not been audited here. The finite linear algebra below is checked with exact rational arithmetic by `verify_graph_results.py`.

## Statement

**Literature update, 8 December 2026.** Wang, Cao, Li and Gao's 27 November preprint gives the exact exponent $121/20$ for the unit-weight seven-cycle over every field. It predates the certificate below. The certificate remains a shorter argument for a weaker upper bound. [Exact value in §5.3](https://arxiv.org/html/2611.37796v1#S5.SS3.p4) · [Dated literature note](../../../../sources/public-results-2026-12-08.md#graph-tensors--a-closed-numerical-target-and-an-open-conversion-problem)

Let P be the distance matrix of seven points in a CAT(0) space, allowing repeated points. Suppose J−2P is copositive. Then

\[
\sum_{i\in\mathbb Z/7}P_{i,i+1}\leq
\frac{49}{8}-\frac{1}{131072}
=\frac{802815}{131072}
\approx 6.124992370605469.
\]

The proof only needs that P is a pseudometric satisfying Ptolemy, together with copositivity; it does not use other CAT(0) properties.

Consequently, using the spectral curvature theorem and the graph-tensor spectral formula recalled in Anand's Section 2.2, over every field F,

\[
\Gamma_F(C_7)=\log_2\widetilde R_F(\mathsf{GT}_2(C_7))
\leq \frac{802815}{131072}<\frac{49}{8}.
\]

For historical comparison, this improves Zhou's $49/8$ upper bound.
[Wang et al., Corollary 17](https://arxiv.org/pdf/2611.37796#page=21)
already give the stronger equality $121/20=6.05$. The point of the
calculation below is the short certificate for the weaker inequality.

## External inputs and their scope

1. Huanyi Zhou, *Asymptotic Rank of Weighted Graph Tensors via Completely Positive Bounds*, arXiv:2610.34273v3, Theorem 6.6, gives the upper bound m²/(m+1) for odd cycles and an optimizer of the CP-plus-triangle relaxation. [Primary PDF](https://arxiv.org/pdf/2610.34273).
2. Emile Anand, *The Asymptotic Rank of the Five-Cycle Tensor*, arXiv:2611.36285, equations (6)–(7), Theorems 2.2–2.3, states the spectral formula, copositivity, and isometric CAT(0) embedding for every spectral wire-price pseudometric over every field. Proposition 6.5 gives the lower bound m−1+1/[4(m−2)]. [Primary PDF](https://arxiv.org/pdf/2611.36285).
3. The CAT(0) curvature input is attributed there to OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 November 2026, main theorem of `build/curvature.tex` at commit 3344da59991ed94f9ba711217b29c1d760badfa6. [Pinned source directory](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026).
4. CAT(0) spaces satisfy Ptolemy: for any four points, d(a,c)d(b,d)≤d(a,b)d(c,d)+d(a,d)d(b,c). See Foertsch–Lytchak–Schroeder, *Non-positive curvature and the Ptolemy inequality*, 2007. [Primary preprint](https://arxiv.org/abs/0705.1042). Anand also explicitly recalls this fact in Section 7.

## Proof

All subscripts below are taken modulo seven. Write

\[
A=\sum_iP_{i,i+1},\qquad T=\sum_{i<j}P_{ij},\qquad Q=J-2P.
\]

The pseudometric assumption gives P_ij≥0, and copositivity at e_i+e_j gives P_ij≤1. Copositivity at the all-one vector gives T≤49/4.

For v∈Z/7 and r∈{1,2}, define the nonnegative triangle slack

\[
\eta_{v,r}=P_{v,v+2r}+P_{v,v+2r+1}-P_{v+2r,v+2r+1}.
\]

Every chord occurs twice and every cycle edge is subtracted twice when these fourteen slacks are summed, so

\[
E:=\sum_{v,r}\eta_{v,r}=2T-4A\geq0.
\]

It follows that A≤49/8. Set δ=49/8−A≥0. Then

\[
0\leq E\leq4\delta,\qquad
0\leq s:=\mathbf1^TQ\mathbf1=49-4T\leq8\delta. \tag{1}
\]

Assume for a contradiction that δ≤2^-17.

### 1. Near-tight copositivity controls every row sum

For q_i=(Q1)_i, copositivity at 1+t e_i, valid for t≥−1, gives

\[
s+2tq_i+t^2\geq0.
\]

Taking t=−1 gives q_i≤(1+s)/2<1. Therefore t=−q_i is permitted, whether q_i is negative or nonnegative, and gives q_i²≤s. Consequently

\[
\left|\sum_jP_{ij}-\frac72\right|
=\frac{|q_i|}{2}\leq\sqrt{2\delta}. \tag{2}
\]

### 2. A finite linear system identifies the nearby equality face

Put a=7/8 and b=P_02. Define a circulant reference matrix P⁰ by cyclic distance:

\[
P^0_{ij}=\begin{cases}
0&i=j,\\
a&\min(|i-j|,7-|i-j|)=1,\\
b&\min(|i-j|,7-|i-j|)=2,\\
a-b&\min(|i-j|,7-|i-j|)=3.
\end{cases} \tag{3}
\]

This reference matrix has every row sum 7/2 and all fourteen slacks η_v,r equal to zero. It need not itself be a metric for an arbitrary b; that will follow in the limited sense needed below.

The 21 independent coordinates are P_ij for 0≤i<j≤6 in lexicographic order. Take the following 21 linear equations:

- the seven row sums, in vertex order 0,…,6;
- the thirteen slacks η_v,r in lexicographic (v,r) order, omitting η_6,2;
- the coordinate P_02.

The coefficient matrix B has determinant −4. Its inverse recovers P from these data. If R_ij is the sum of the absolute values of the first seven coefficients of row (i,j) of B^-1, and D_ij is the corresponding sum for the thirteen slack coefficients, exact rational inversion gives

\[
\max R_{ij}=39/4,\qquad \max D_{ij}=32.
\]

The last input P_02 agrees exactly between P and P⁰. Equations (1)–(2), with each η_v,r≤4δ, therefore give

\[
|P_{ij}-P^0_{ij}|\leq\epsilon,
\qquad \epsilon:=\frac{39}{4}\sqrt{2\delta}+128\delta
\leq\frac5{128}. \tag{4}
\]

All of this linear algebra, including B, its inverse, its determinant, the reference matrix, and the coefficient norms, is explicitly regenerated and checked in `verify_graph_results.py` and recorded in `graph_certificates.json`. This step makes no symmetry assumption on P.

For manual comparison, the row/slack coefficient norms in lexicographic edge order are:

| ij | R_ij | D_ij |
|---|---:|---:|
| 01 | 11/4 | 11/2 |
| 02 | 0 | 0 |
| 03 | 11/4 | 13/2 |
| 04 | 33/4 | 61/2 |
| 05 | 6 | 32 |
| 06 | 11/4 | 21/2 |
| 12 | 11/4 | 11/2 |
| 13 | 4 | 10 |
| 14 | 25/4 | 31/2 |
| 15 | 25/4 | 55/2 |
| 16 | 4 | 16 |
| 23 | 11/4 | 11/2 |
| 24 | 6 | 16 |
| 25 | 33/4 | 43/2 |
| 26 | 11/4 | 23/2 |
| 34 | 11/4 | 11/2 |
| 35 | 8 | 22 |
| 36 | 39/4 | 49/2 |
| 45 | 11/4 | 11/2 |
| 46 | 8 | 24 |
| 56 | 11/4 | 21/2 |

### 3. One Ptolemy inequality gives the contradiction

The triangle inequalities P_04≤P_02+P_24 and P_01≤P_04+P_14 imply, using (4),

\[
\frac a3-\frac{2\epsilon}{3}\leq b\leq\frac a2+\frac{3\epsilon}{2}.
\]

For ε≤5/128 these bounds become 17/64≤b≤127/256. Hence b and c:=a−b are in [0,1], as are the actual entries of P.

Ptolemy on the ordered quadruple (0,2,6,3) requires

\[
D:=P_{06}P_{23}-P_{02}P_{36}-P_{03}P_{26}\leq0. \tag{5}
\]

For the reference matrix the left side is

\[
D^0=a^2-bc-c^2=ab.
\]

For numbers in [0,1], changing each factor of a product by at most ε changes the product by at most 2ε. The middle product in (5) changes by at most ε because P_02=b is exact. Thus |D−D⁰|≤5ε, and

\[
D\geq a\left(\frac a3-\frac{2\epsilon}{3}\right)-5\epsilon
=\frac{49}{192}-\frac{67}{12}\epsilon
\geq\frac{49}{192}-\frac{67}{12}\frac5{128}
=\frac{19}{512}>0.
\]

This contradicts (5). Therefore δ>2^-17 for every such P; taking the supremum gives the claimed non-strict upper bound.

## Why simply adding pentagon exponents does not give this improvement

For every odd m≥7, Zhou's optimum has the form P=c times an average of cut semimetrics, with c=m²/(m²−1). It is feasible for the CP-plus-triangle program and has cycle objective m²/(m+1).

Every cut crosses at most four edges of any five-cycle. Therefore every five-cycle in this complete price matrix has total price at most

\[
4c=\frac{4m^2}{m^2-1}\leq\frac{49}{12}.
\]

Consequently adding all scalar pentagon inequalities ∑_C P_e≤49/12 cannot lower the odd-cycle relaxation optimum for any m≥7.

This also covers precisely the weighted upper bounds of Anand Proposition 6.3, and the fractional packing consequences of Proposition 6.4. Indeed, with t=min_e w_e and P_e≤1,

\[
\sum_{e\in C_5}w_eP_e
=t\sum_{e\in C_5}P_e+\sum_e(w_e-t)P_e
\leq\sum_e w_e-\frac{11}{12}t.
\]

It does **not** establish a barrier for all true weighted pentagon exponent inequalities, nor for the full CAT(0) geometry. The improvement proved above uses a four-point multiplicative distance inequality that the relaxed optimum violates.

## A simple exact-family corollary

Let H_t=C5[t,t,t,t,t] be the independent blowup of the pentagon with t vertices in each part. Zhou Proposition 6.9 and Anand Theorem 1.3 give

\[
\Gamma_F(H_t)=t^2\Gamma_F(C_5)=49t^2/12.
\]

There are 5t² edges and maximum cut 4t². The exact gap above maximum cut is t²/12. This is an immediate combined corollary, not a separate breakthrough. A direct proof uses a fractional pentagon decomposition for the upper bound, and grouping the five parts into three blocks with edge weights (3t²,t²,t²) for the matching rectangular matrix-multiplication lower bound.

More generally, if a graph has a fractional decomposition into pentagons and a proper three-coloring with edge counts (3r,r,r), then both bounds coincide at 49r/12. In particular this applies to a bouquet of r pentagons sharing a single vertex, and to pentagon cacti with r blocks and no bridge edges: their block-tree structure permits a compatible (A,B,A,B,C) coloring. The same argument is a useful sufficient condition; originality has not been established.

## Literature overlap and limits

Anand Proposition 6.5 already proves m−1+1/[4(m−2)] as a lower bound for every odd cycle. It must not be advertised as a new formula or as an exact value for C7 or C9. The paper's Section 7 explicitly leaves the gap for lengths at least seven open. Zhou's Theorem 6.6 shows its relaxation optimum is m²/(m+1), so changing a numerical optimizer within that relaxation cannot improve the theorem.

Searches for seven-cycle asymptotic tensor rank, C7/Ptolemy/rank, and odd-cycle 49/8/curvature did not locate this improvement. That is a limited literature check, not proof of priority. The explicit decrement 2^-17 is deliberately coarse; the present purpose is a short exact certificate of a strict improvement, not numerical optimization of the constant. Neither the source preprints nor the spectral curvature result were fully audited here.

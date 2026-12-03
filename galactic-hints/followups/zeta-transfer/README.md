# Fourier-to-zeta transfers and convolution consequences

Research note, 1 December 2026. These are elementary reductions derived in this session. Their asymptotic consequences are **conditional on the stated Fourier and polynomial-convolution theorems in OpenAI's 24 November 2026 preprint**. That preprint's long proof has not been independently verified here. Novelty of the consequences is not established by the literature search.

## 1. Main conclusions

Put `N = 2^m`. Let `K` be any field of characteristic other than two. In the unrestricted weighted binary linear-circuit model of the Fourier preprint:

1. The Boolean-lattice subset-zeta transform, its inverse Möbius transform, and their transposes have logarithmic circuit exponent exactly `1/2`: for every fixed `epsilon > 0`, their complexity lies between `Omega(N sqrt(m))` and `O_epsilon(N m^(1/2+epsilon))`. The upper endpoint with `epsilon=0` is not claimed.
2. The same statement holds per copy for an arbitrary direct sum of `J` such transforms, even if gates mix inputs from different copies.
3. More generally, for every fixed invertible nonmonomial `2 x 2` matrix `A`, the tensor powers `A^(tensor m)` have this same exponent. Singular and monomial seeds have `O(N)` circuits. This gives a complete coarse classification of fixed `2 x 2` seeds in this model.
4. Union/covering convolution and intersection convolution have arithmetic circuit complexity between `Omega(N sqrt(m))` and `O_epsilon(N m^(1/2+epsilon))`.
5. Disjoint subset convolution has an arithmetic circuit of size `O_epsilon(2^m m^(3/2+epsilon))`, by replacing the transforms in the classical ranked-zeta algorithm and using fast polynomial multiplication for its pointwise stage. This is an upper bound, not a matching exponent theorem; the reduction here gives only `Omega(N sqrt(m))` as a lower bound.

The first two statements use a fixed identity of size two, rather than finding a new large cancellation gadget. The transfer does not cover characteristic two. A separate October 2026 repository already claims a smaller logarithmic exponent for the GF(2) Möbius transform; its status is described below.

## 2. Model and imported theorem

For a matrix `T` over a field `K`, write `C_K(T)` for its smallest acyclic linear circuit. A gate computes `a u + b v`, where `a,b` are arbitrary prescribed elements of `K`. An output may select and scale one available value or return zero. In this model, invertible input/output diagonal scalings and coordinate permutations preserve complexity exactly. In an ordinary arithmetic-operation count, the same scalings add at most `O(N)` operations.

The imported Fourier theorem states that, for a direct sum `T` of Fourier transforms of `J` finite abelian groups of common order `N`, over any admissible field,

\[
cJN\sqrt{\log_2N}\le C_K(T)\le C_\epsilon JN(1+\log_2N)^{1/2+\epsilon}.
\]

Admissible means that `N` is invertible in `K` and `K` contains the necessary roots of unity. For `(Z/2Z)^m`, this means precisely `char(K) != 2`. Its Fourier matrix is

\[
H_m=H^{\otimes m},\qquad H=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]

The same preprint also states that formal polynomial multiplication of two coefficient lists of length `n`, over **every field**, has a division-free arithmetic circuit of size

\[
O_\epsilon\bigl(n(1+\log n)^{1/2+\epsilon}\bigr).
\]

These are circuit-size statements. This note does not establish efficient uniform circuit construction, coefficient bit bounds, numerical stability, bounded-coefficient circuits, or useful crossover sizes.

Primary source: [OpenAI, The logarithmic exponent of finite Fourier transforms, introduction and theorem statements](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex). The source file was fetched directly and read on 1 December 2026.

## 3. An exact two-by-two equivalence

Let

\[
Z=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

In mask order, `Z_m=Z^(tensor m)` sends `f` to

\[
(Z_mf)(S)=\sum_{T\subseteq S}f(T).
\]

The rational identity found in this session is

\[
Z=\operatorname{diag}(1/6,1/10)\,H\,
  \operatorname{diag}(2,1)\,H\,
  \operatorname{diag}(1,3)\,H\,
  \operatorname{diag}(1,-5/4).
\tag{1}
\]

Multiplying the seven `2 x 2` factors proves (1) exactly. Tensoring an identity preserves the number of factors:

\[
(A_1\cdots A_s)^{\otimes m}
=A_1^{\otimes m}\cdots A_s^{\otimes m}.
\]

Every tensor power of a diagonal factor remains diagonal. Therefore (1) gives

\[
C_{\mathbb Q}(Z_m)\le 3C_{\mathbb Q}(H_m).
\tag{2}
\]

The reverse reduction is even shorter:

\[
H=Z\operatorname{diag}(1,-2)Z^T,
\qquad Z^T=PZP.
\tag{3}
\]

Consequently, over every field of characteristic other than two,

\[
C_K(H_m)\le 2C_K(Z_m).
\tag{4}
\]

The Möbius inverse satisfies

\[
Z^{-1}=\operatorname{diag}(1,-1)Z\operatorname{diag}(1,-1).
\tag{5}
\]

Equations (2)--(5) give both directions of the complexity transfer. In particular the lower bound does not follow from input/output density or rank alone; it follows from computing Hadamard with two zeta calls.

For `J` copies, take a direct sum of each stage. The stage containing the transposes is permutation-equivalent to a stage of zeta transforms. Thus the same reductions apply to the joint minimum circuit, including circuits that mix copies, and the imported joint Fourier lower bound proves the claimed per-copy lower bound.

## 4. Removing the exceptional primes

The denominators in (1) should not be mistaken for a restriction to characteristic other than `2,3,5`. There is a parameterized identity.

Choose `t` satisfying

\[
t(t^2-1)(t^2+1)\ne0.
\]

Then

\[
Z=D_L H\operatorname{diag}(t,1)H
       \operatorname{diag}(t-1,t+1)H D_R,
\tag{6}
\]

where

\[
D_L=\operatorname{diag}\left(\frac1{2(t^2-1)},
                            \frac1{2(t^2+1)}\right),\qquad
D_R=\operatorname{diag}\left(1,-\frac{t^2+1}{2t}\right).
\]

Indeed, the middle five factors multiply to

\[
H\operatorname{diag}(t,1)H\operatorname{diag}(t-1,t+1)H
=\begin{pmatrix}2(t^2-1)&0\\2(t^2+1)&-4t\end{pmatrix}.
\]

At most five values of `t` are excluded. Every odd-characteristic field with more than five elements therefore admits (6). `t=2` recovers (1) over the rationals.

For `F_3`, work in `F_9=F_3[u]/(u^2+1)` and take `t=1+u`. For `F_5`, work in `F_25=F_5[u]/(u^2-2)` and take `t=u`. Both choices meet the nonvanishing condition. These two identities are checked in the accompanying script.

A weighted gate over a quadratic extension can be simulated over the base field with a constant number of gates. Expressing each value in the basis `1,u`, each of the two output coordinates is a linear combination of four input coordinates and uses at most three weighted binary gates. At most six base-field gates simulate one extension gate, with `O(N)` additional output work. The desired map has base-field entries, so inputs from the base field have outputs in the base field. This proves the zeta upper bound over **every** field of characteristic other than two. All arithmetic constants are fixed scalars in the respective circuit model.

For lower bounds no descent overhead is needed: a base-field circuit is also a circuit over an extension field, and the imported Fourier lower bound applies there.

## 5. All fixed two-by-two seeds

This is a useful strengthening, although the underlying ability to generate matrices using a nonmonomial seed and monomial maps is related to earlier work in the September 2026 Fourier papers. The novelty of this particular explicit classification is unconfirmed.

Let `A` be an invertible nonmonomial `2 x 2` matrix over an odd-characteristic field.

If `A` has exactly three nonzero entries, row/column permutations and diagonal scalings turn it into `Z`. If all four entries are nonzero, diagonal scalings turn it into

\[
A_r=\begin{pmatrix}1&1\\1&r\end{pmatrix},\qquad r\ne0,1.
\]

For example `r=ad/(bc)` for the original matrix `[[a,b],[c,d]]`. The upper reduction is

\[
A_r=Z\operatorname{diag}(1,r-1)Z^T.
\tag{7}
\]

For the reverse reduction, direct multiplication gives

\[
A_r\operatorname{diag}(x,1)A_r
\operatorname{diag}(r(x+r),-(x+1))A_r
=\begin{pmatrix}a_x&0\\b_x&c_x\end{pmatrix},
\tag{8}
\]

where

\[
a_x=(r-1)(x+r)(x+1),\quad
b_x=(r-1)(x^2+(r+1)x+r^2),\quad
c_x=-rx(r-1)^2.
\]

Choose `x` avoiding `0,-1,-r` and the at most two roots of the displayed quadratic. Then `a_x,b_x,c_x` are nonzero, and

\[
Z=\operatorname{diag}(a_x^{-1},b_x^{-1})
\begin{pmatrix}a_x&0\\b_x&c_x\end{pmatrix}
\operatorname{diag}(1,b_x/c_x).
\tag{9}
\]

Again a field with more than five elements suffices, and a quadratic extension handles `F_3,F_5`. The lower bound for `A_r^(tensor m)` can be applied over that extension, since every original circuit is still valid there. Equations (7)--(9), tensoring, and the zeta theorem prove

\[
\Omega(N\sqrt m)\le C_K(A^{\otimes m})
\le O_\epsilon(Nm^{1/2+\epsilon}).
\]

For the remaining seeds, an invertible monomial matrix only permutes and scales coordinates. A singular `2 x 2` seed has rank at most one, so its tensor power is also rank at most one; it can be evaluated with one weighted dot product and output scalings, using `O(N)` gates. Thus these are all cases.

## 6. Union and intersection convolution

Define the union (also called covering or OR) convolution

\[
(f\star_\cup g)(S)=\sum_{A\cup B=S}f(A)g(B).
\]

Expanding the zeta transform gives

\[
Z_m(f\star_\cup g)=(Z_mf)\odot(Z_mg),
\tag{10}
\]

because the pairs with `A union B subseteq S` are exactly the pairs with `A subseteq S` and `B subseteq S`. Hence two zeta transforms, `N` products and one Möbius transform evaluate the convolution using

\[
O_\epsilon(Nm^{1/2+\epsilon})
\]

field operations, in the arithmetic circuit model. Complementing every subset gives the same bound for intersection/AND convolution.

There is also a matching logarithmic-exponent lower bound. Set `g(B)=1` for every `B`. For each fixed `A subseteq S`, there are `2^|A|` admissible choices of `B`, so

\[
(f\star_\cup \mathbf1)(S)=\sum_{A\subseteq S}2^{|A|}f(A)
=Z_mD f(S),\qquad D_{A,A}=2^{|A|}.
\tag{11}
\]

The diagonal is invertible in odd characteristic. Given a formal division-free arithmetic circuit for convolution, specialize `g=1`, then take the linear part of every gate. The linear part of a product `uv` is `u_0v_1+v_0u_1`, so this converts the specialized circuit to a weighted linear circuit with constant overhead. Equation (11) and the zeta lower bound yield `Omega(N sqrt(m))` arithmetic gates. This argument concerns exact formal arithmetic circuits; arbitrary finite-field algorithms with branching or table lookup are a different model.

The union identity itself is classical and also appears in the classical subset-convolution framework. The consequence here is the conditional exponent transfer.

## 7. Disjoint subset convolution

For

\[
(f*g)(S)=\sum_{A\mathbin{\dot\cup}B=S}f(A)g(B),
\]

use the rank decomposition of Björklund, Husfeldt, Kaski and Koivisto (2007). Define

\[
f_i(T)=\mathbf1_{|T|=i}f(T),\qquad
F_i=Z_mf_i,
\]

and similarly `g_i,G_i`, for `0 <= i <= m`. At each `S`, multiply the two degree-at-most-`m` polynomials

\[
F_S(z)=\sum_{i=0}^mF_i(S)z^i,\qquad
G_S(z)=\sum_{i=0}^mG_i(S)z^i,
\]

keeping coefficients `R_k(S)=[z^k]F_S(z)G_S(z)` only for `0 <= k <= m`. Set `h_k=Z_m^{-1}R_k` and output `h_{|S|}(S)`.

To see correctness, the union-convolution identity gives

\[
h_k(S)=\sum_{\substack{A\cup B=S\\|A|+|B|=k}}f(A)g(B).
\]

At `k=|S|`, the equality

\[
|A|+|B|=|A\cup B|+|A\cap B|
\]

forces `A cap B` to be empty. This is exactly the desired convolution.

The transform count is `3(m+1)` transforms of length `N`. Its cost is

\[
O_\epsilon(Nm^{3/2+\epsilon}).
\]

The pointwise polynomial stage costs

\[
O_\epsilon\bigl(Nm(1+\log m)^{1/2+\epsilon}\bigr)
\]

by the imported all-field formal-polynomial multiplication theorem, which is lower order than the transform budget. An `O(m log m)` or `O(m log m log log m)` field-operation polynomial multiplier would also be sufficient. **Using naive `O(m^2)` polynomial multiplication would erase the improvement**, so replacing that stage is necessary.

The total is therefore

\[
\boxed{O_\epsilon(2^m m^{3/2+\epsilon})}.
\tag{12}
\]

The standard input/output tables take `O(Nm)` space. Sequentially evaluating the transforms uses at most `O(Nm)` live values as well if a Fourier exponent below one is selected; an arbitrary circuit of `S` gates can always be evaluated while storing all its gate values. This space statement is about scalar storage, not bit lengths.

Setting `g=1` in disjoint subset convolution directly gives `Z_mf`, so the same specialization/linearization argument gives `Omega(N sqrt(m))`, leaving a factor about `m` between this lower bound and (12).

Primary classical source: [Björklund, Husfeldt, Kaski and Koivisto, Fourier meets Möbius: fast subset convolution](https://arxiv.org/abs/cs/0611101), with the `O(m^2 2^m)` arbitrary-ring bound and rank separation. This note proves the replacement bound only over fields of odd characteristic, not over every arbitrary ring or over min-plus semirings.

## 8. Characteristic two and prior-art status

In characteristic two, `H` is singular and (3) contains a zero diagonal coefficient. The present Fourier equivalence therefore provides no GF(2) zeta bound and no polar/Reed--Muller encoding consequence over GF(2).

However, it is no longer accurate to say that nobody has carried the ideas to GF(2) Möbius transforms. The primary repository [Swapnil Jain, The GF(2) Möbius transform below N log N](https://github.com/Swapnil-jain/mobius-x1) claims

\[
L_{\mathbb F_2}(Z_m)=O(N(\log N)^{1-\delta}),
\qquad \delta\approx4.37127524\cdot10^{-11}.
\]

Its README explicitly labels the claim as a preprint, reviewed by AI agents rather than human referees, and asymptotic only. It describes finite network checks and Lean proofs for numeric identities and word identities. It also explicitly states that the network lemmas, recursion, and transfer are not formalized in Lean. We read the README and its novelty audit, not the full proof. Its correctness is not endorsed here. There is a minor internal status inconsistency: the table still says no full seven-set network was run, while the later credits and status table report a subsequently added full-network check. The limitations on the main theorem's review/formalization remain explicit.

The 11 October novelty audit in that repository focuses specifically on GF(2), so it does not establish the novelty of the odd-characteristic reductions in this note. Searches on 1 December 2026 for subset convolution with exponent `3/2`, zeta with square-root logarithmic complexity, and fixed `2 x 2` tensor-power classifications did not reveal an exact prior statement of (12) or the half-exponent zeta corollary. This is incomplete evidence: elementary consequences may be known without separately indexed papers, and the September Fourier work already discusses matrix-generation reductions for nonmonomial seeds.

A separate genuinely recent adjacent paper is [Perles and Weinstein, A Fast Algorithm for Subspace Convolution, 9 November 2026](https://arxiv.org/abs/2611.13134). Its abstract claims `Theta_q(N_q log N_q)` zeta and related algorithms on the lattice of subspaces, with accompanying code and formalized identities. It is not the Boolean-lattice exponent improvement proved conditionally above. We inspected its abstract only.

## 9. What has actually been checked

`verify.py` uses exact rational arithmetic and explicit quadratic finite fields. It checks:

- the seven-factor rational identity and the two-zeta converse;
- the Möbius conjugation and transposition identities;
- the parameterized identity over a range of rational choices and specifically over `F_9` and `F_25`;
- the general dense `2 x 2` reduction over exact rationals;
- full basis-vector checks at small tensor sizes and deterministic vector checks through `N=256`;
- union convolution, its specialization to scaled zeta, and ranked disjoint subset convolution against direct enumeration;
- the characteristic-two obstruction.

These checks validate the finite reductions and implementation of the ranked identity. They do not test the galactic Fourier algorithm or prove any asymptotic theorem beyond the written reduction.

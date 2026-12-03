# One number for three questions in Ideas 2

The entries on judging diacritics (DL 14–15), jointly plausible lies (Complexity/Crypto/Proofs 2–3), and reversible inductive invariants (Other 9) meet in a single finite experiment. The least number of positions that can refute a claim also determines the shortest clause width of a safety invariant and the leading power at which a noisy local proofreader can detect the disagreement. [Original brainstorm](../../sources/ideas-2.md)

## The experiment

Let \(V\) be a linear space of binary strings of length \(n\), and \(x+V,y+V\) two distinct translates. A word is drawn uniformly from one of them. A *separating parity check* is a bit mask \(h\) satisfying \(h\cdot v=0\) for all \(v\in V\) and \(h\cdot(x+y)=1\), with all dot products taken modulo two. Its weight is the number of positions it reads. Write \(d\) for the smallest weight of such a check. In coding terms, \(d\) is the first relative generalized Hamming weight of the nested pair \((V^\perp,(V+\langle x+y\rangle)^\perp)\). The shared fact is that a coordinate set distinguishes the projected cosets exactly when it supports such a check. The confidence expansion below also gives the leading coefficient and an analogue for arbitrary source laws. [Luo, Mitrpant, Han Vinck and Chen, relative generalized Hamming weights and the wiretap-II channel](https://comlab.ecs.syr.edu/private/wiretap/Luo1.pdf)

| Experiment | Exact answer |
| --- | --- |
| Verifier \(i\) checks coordinate \(i\) of the claimed transcript \(y\). What is the size of the smallest coalition whose checks no word in \(x+V\) can satisfy? | \(d\) verifiers. |
| A reversible machine starts at \(x\) and may flip by any of a generating set of masks for \(V\). How wide must a CNF safety invariant be to exclude \(y\), and how many clauses does it require, on the original bits? | Minimum width \(d\), minimum count \(2^{d-1}\), simultaneously attainable. |
| Flip each mark independently with probability \(e\). A proofreader reports the posterior probability that a specified mark in a proposed word is correct. As \(e\) approaches \(1/2\), what is the largest confidence difference between the two languages? | \(M(1-2e)^{d-1}+O((1-2e)^d)\), with the explicit integer \(M\) below. |

For the first answer, let \(S\) be the pooled coordinates. The claim is impossible on \(S\) exactly when \(y_S\) falls outside the projection of \(x+V\). A linear functional separating this point from that affine space extends by zero to a separating parity check supported on \(S\). Conversely every separating check supplies a rejecting coalition. The [invariant proof](../binary-verification/reversible_invariants.md) gives the second answer, including the lower bound for **every** choice of clauses. The [coalition note](../binary-verification/verifier_coalitions.md) explores how large the gap can be between local agreement and global rejection.

## Why the proofreader measures the same number

Put \(a=1-2e\), let \(u\) denote an observed word and write \(p_x(u)\) for its noisy probability under the first language. Independent flips multiply each parity function on \(k\) bits by \(a^k\) in expectation. Averaging a parity function on \(x+V\) gives zero unless its mask is orthogonal to \(V\). Expanding the binary channel kernel as a product, one obtains

\[
A_x(u)=2^n p_x(u)=\sum_{h\in V^\perp} a^{|h|}(-1)^{h\cdot(x+u)} .
\]

The analogous polynomial \(A_y\) changes sign on exactly the separating masks. Hence, with \(\mathcal H\) the set of separating masks of minimum weight \(d\),

\[
A_x(u)-A_y(u)=2a^d S(u)+O(a^{d+1}),\qquad
S(u)=\sum_{h\in\mathcal H}(-1)^{h\cdot(x+u)} .
\]

Both \(A_x,A_y\) have constant term one. Writing \(u^i\) for a single-bit flip, subtraction of the neighbor ratios therefore gives

\[
 \frac{A_x(u^i)}{A_x(u)}-\frac{A_y(u^i)}{A_y(u)}
 =2a^d\{S(u^i)-S(u)\}+O(a^{d+1}).
\]

Let \(C_i^x(u)\) be the probability that the proposed mark \(u_i\) is correct in language \(x+V\), conditional on the entire proposed word. The [one-bit channel calculation](local_correction.md) expresses its neighbor ratio as \(\kappa-(\kappa-\kappa^{-1})C_i^x(u)\), where \(\kappa=(1-e)/e\) and \(\kappa-\kappa^{-1}=4a/(1-a^2)\). Only masks containing position \(i\) change sign at \(u^i\). Consequently

\[
C_i^x(u)-C_i^y(u)
=a^{d-1}\sum_{\substack{h\in\mathcal H\\h_i=1}}
     (-1)^{h\cdot(x+u)}+O(a^d).
\]

The remainder is uniform in \(u,i\) for fixed \(n,V,x,y\), which range over finite sets of words and indices. Take \(u=x\) to align all the signs. The exact leading coefficient of the largest absolute difference is therefore

\[
 M=\max_i|\{h\in\mathcal H:h_i=1\}|.
\]

The exponent measures how many verifiers a contradiction needs. The coefficient counts how many smallest contradictions one especially informative position participates in. In particular a measured leading power \(a^r\) gives an optimal safety invariant of exactly \(2^r\) clauses in this model.

## What survives for arbitrary languages?

For any two distinct laws \(P,Q\) on binary words, let \(t\) be the fewest positions whose *joint marginal laws* differ. Even with arbitrary word probabilities and overlapping supports, the largest single-mark confidence gap has first nonzero power exactly \(a^{t-1}\). In fact its leading coefficient as a function of the proposed word identifies **every** distinguishing marginal of minimum size.

For a set \(S\) of positions, put \(\chi_S(u)=(-1)^{\sum_{j\in S}u_j}\) and \(\delta_S=\mathbb E_P\chi_S-\mathbb E_Q\chi_S\). A marginal on \(S\) is specified by its parity expectations on all subsets of \(S\), by Fourier inversion on that smaller cube. Thus \(t=\min\{|S|:\delta_S\ne0\}\). The same ratio expansion, starting from \(2^np_P(u)=\sum_S a^{|S|}\chi_S(u)\mathbb E_P\chi_S\), gives

\[
 L_i(u):=\lim_{a\downarrow0}
 \frac{C_i^P(u)-C_i^Q(u)}{a^{t-1}}
 =\tfrac12\sum_{\substack{|S|=t\\i\in S}}\delta_S\chi_S(u).
\]

Each \(\delta_S\) of minimum degree is \(2\mathbb E_{u}[L_i(u)\chi_S(u)]\) for any \(i\in S\), with \(u\) uniform. This both proves the exponent is attained somewhere and gives an explicit inverse. In particular,

\[
 \frac1n\sum_i \mathbb E_u[L_i(u)^2]
     = \frac{t}{4n}\sum_{|S|=t}\delta_S^2 .
\]

The first measurable power counts how many observers must combine their observations. The mean-square coefficient measures the strength of their disagreement. This interpretation does not require a linear code. It assumes the full table of calibrated confidences at noise levels tending to one half.

## Two small illustrations

- For all even words versus all odd words, the sole separating mask reads all \(n\) bits. Thus \(d=n\), \(M=1\), and the leading confidence difference is \(a^{n-1}\). The general [proofreading note](local_correction.md) also gives the exact finite-noise confidence, the effect of clean hints, and a worst-case exponential rate for arbitrary disjoint sources.
- Take \(V=\{000,111\}\), \(x=000\), \(y=100\). The two smallest contradictions compare positions \(1,2\) or \(1,3\). Each language has the same single-coordinate marginals. Two verifiers suffice, and two binary clauses expressing equality of positions \(1,2\) give an optimal safety invariant. At the proposed word \(000\), the leading confidence gap at position one is \(2a\); at either other position it is \(a\).

The [exact checker](proofreader_witness_check.py) builds the posterior probabilities directly as integer polynomials from all clean and observed four-bit words and checks the leading coefficients. It independently obtains the smallest rejecting coalition by projecting the two sets of words. Bitwise decoding with a dual code and the discrete score are established tools. Priority for the joint interpretation and the exact proofreader coefficient is unverified. [Hartmann and Rudolph on symbol-by-symbol decoding](https://www.ee.iitm.ac.in/~andrew/ee512/projects/HartmannRudolph.pdf) · [Meng et al. on discrete scores](https://proceedings.neurips.cc/paper_files/paper/2022/hash/df04a35d907e894d59d4eab1f92bc87b-Abstract-Conference.html)

The proposal to “increase the number of actions” (DL 5) has a direct known reduction if actions are distinguished by their observable consequences. From a fixed state, let \(f(A)\) be the deterministic observation produced by action \(A\). Then \(\max I(A;f(A))=\log_2|\operatorname{im} f|\), attained by choosing one representative per distinct outcome uniformly. Giving a second name to an action has no effect. The corresponding channel capacity with stochastic outcomes is called empowerment. [Klyubin, Polani and Nehaniv](https://doi.org/10.1109/CEC.2005.1554676)

The separate suggestion to turn repeated safe plans into actions (RL 1) raises another question. In a finite model the observer's information can shorten execution exponentially, while changing the shortest shared macro dictionary only linearly. The repeated action sequence here is the known Zimin word. [Construction and exact counts](../action-macros/action_macros.md)

# Trading a higher polynomial degree for a second parameter

Over an algebraic closure of characteristic two, consider
\[
 y^2-y=t(x^7+x^{96})+u(x^{56}+x^3).
\]
The jump is 7 unless \(u=t^8\). On that graph it is 3 unless \(t^{256}=t\), in which case the cover splits. Thus a chosen \(t\) admits exactly one splitting completion \(u\) if \(t\in\mathbb F_{256}\), and none otherwise. The largest input exponent is 96. In one parameter, a generic jump of 7 and splitting at those same 256 scalars require degree at least 1,792.

Here is the exact degree tradeoff. The freedom in this question is to choose the other parameter coordinates of the splitting points. Prescribing those coordinates in advance is a different interpolation problem.

## Theorem

Let \(K=\overline{\mathbb F}_p\), and fix \(m\) positive labels \(d_1>\cdots>d_m\) prime to \(p\). Allow \(m\) independent scalar parameters in
\[
 y^p-y=\sum_{j=1}^m t_j f_j(x),\qquad f_j(0)=0.
\]
Require that the attained positive reduced degrees be exactly the stated labels. Prescribe a finite additive subspace \(W\subset K\) of size \(p^r\). Require projection onto \(t_1\) to give a bijection from the full splitting locus to \(W\).

The minimum possible \(D=\max_j\deg f_j\) is the smallest integer \(D\ge d_1\) such that
\[
               \sum_{i=1}^m \left\lfloor\log_p(D/d_i)\right\rfloor\ \ge r.
\]
If \(W\) is stable under \(q\)-th powers, the optimum is attained with coefficients in \(\mathbb F_q\). For the example above, degree 95 gives capacities 3 and 4, one short of the required 8. Degree 96 gives 3 and 5.

## Lower bound

For each label \(d\), collect the coefficients of \(x^{d p^j}\) into linear forms \(\ell_j(t)\). Put \(H=\lfloor\log_p(D/d)\rfloor\). The reduced coefficient at \(x^d\) vanishes precisely on
\[
                         \sum_{j=0}^H\ell_j(t)^{p^{H-j}}=0.
\]
This polynomial has ordinary total degree at most \(p^H\). Conversely, every sum of powers \(t_k^{p^i}\) with scalar coefficients and \(i\le H\) occurs in this way, since Frobenius is invertible on coefficients.

It suffices to intersect the equations at the attained labels. At any nonsplit point the highest surviving coefficient belongs to one of these labels. The common zero set therefore consists of exactly \(p^r\) points. Affine Bézout bounds the number of isolated points by the product of these \(m\) ordinary degree bounds. This gives the inequality even if there are unattained labels among the input chains.

## Construction

Pick \(0\le h_i\le\lfloor\log_p(D/d_i)\rfloor\) with \(\sum h_i=r\). Write the monic subspace polynomial \(S_W(T)=\prod_{v\in W}(T-v)\) in \(m\) blocks as follows. Set \(B_m=S_W\). Starting with \(i=m\) and proceeding backwards, write uniquely
\[
 B_i(T)=B_{i-1}(T)^{p^{h_i}}+L_i(T)
\]
where \(L_i\) contains the terms in \(T^{p^k}\) with \(k<h_i\). Take inverse Frobenius powers of the other coefficients to find \(B_{i-1}\). Each step preserves monicity, and \(B_0=T\). If \(h_i=0\), take \(L_i=0\).

At label \(d_i\) for \(i<m\), encode the equation
\[
                     t_i^{p^{h_i}}+L_i(t_1)-t_{i+1}=0.
\]
At the last label encode \(t_m^{p^{h_m}}+L_m(t_1)=0\). The first \(m-1\) equations determine \(t_{i+1}=B_i(t_1)\) successively, and the last imposes precisely \(S_W(t_1)=0\). Each equation uses only powers allowed by its chain, so the degree budget holds. Every label occurs: after satisfying all earlier equations one can violate the next graph equation by choosing the next coordinate, and one can violate the last equation by choosing \(t_1\notin W\). For \(m=1\) only the last step is needed. For descent to \(\mathbb F_q\), stability of \(W\) fixes the coefficients of \(S_W\), and every subsequent operation stays in that perfect field.

## Checks and scope

The checker forms \(S_W\) by multiplying its linear factors, constructs the input polynomials and reduces each specialized curve by substitutions in \(y\). It checks all 256 parameter pairs over \(\mathbb F_{16}\) for a degree-24 family and all 729 pairs over \(\mathbb F_{27}\) for a degree-15 family whose projected splitting locus is a nine-element plane. In the first run \(W\) is the entire test field, so the intermediate jump occurs only over a larger field. The second run sees both jumps. A third run checks the opening degree-96 example at all 65,536 pairs over the 256-element field. From the repository root run `.venv/bin/python -B algebra/scalar-artin-schreier/check_parameters.py`. [Checker](check_parameters.py)

The ingredients include classical Bézout and linearized polynomial maps. The calculation here concerns the optimal input degree for prescribed jump labels and a projected splitting locus. I found related work on linearized maps and Frobenius matrix representations. Priority for this particular formulation is unresolved. [Berson, *Linearized polynomial maps over finite fields*](https://arxiv.org/abs/1201.1137) · [Ben-Sasson et al., *Subspace polynomials and cyclic subspace codes*](https://arxiv.org/abs/1404.7739)

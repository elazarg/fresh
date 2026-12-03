# When small verifier coalitions can all be satisfied

A set of binary checks can accept a common witness for every small coalition, with exactly the same distribution on exposed witness bits, while every fixed witness fails a constant fraction of all checks. This formalizes “Lies w.r.t multiple verifiers. Pseudo-consistency” and the adjacent idea about adding public assumptions to a verifier's context. [Ideas 2](../../sources/ideas-2.md)

The coding mechanism is dual distance and a far word. Small check sets remain independent even after deleting exposed witness coordinates. The resulting full-rank projections give uniform marginals, as in the orthogonal-array property of a code with large dual distance. Independently, a right-hand side far from the column code forces a large rejection fraction. The existence proof uses Gilbert-type Hamming-ball counting for both conditions.

## Model and result

Verifier \(i\) accepts a proposed common witness \(x\in\mathbb F_2^m\) when \((Ax)_i=b_i\), where \(A\) is an \(n\times m\) binary matrix and \(b\in\mathbb F_2^n\). A coalition can choose one witness jointly. The public part of that witness consists of a subset of its coordinates, which may differ between coalitions.

Let \(H(t)=-t\log_2 t-(1-t)\log_2(1-t)\), with \(H(0)=0\). For \(0<\delta,\varepsilon<1/2\) and \(0\le\rho<1/2\), suppose
\[
\frac{H(\delta)}{1-H(\rho)}+H(\varepsilon)<1.
\]
For all sufficiently large \(n\), some \(A,b\) have both properties:

- Every coalition of at most \(\lfloor\delta n\rfloor\) verifiers admits a common accepted witness for every fixing of up to \(\lfloor\rho m\rfloor\) public witness bits. The uniform distribution on the coalition's accepted witnesses has an exactly uniform marginal on each such public subset. In particular, different coalitions agree on all these marginal laws.
- Every common witness fails more than \(\lfloor\varepsilon n\rfloor\) checks. A uniformly random verifier therefore rejects with probability greater than \(\varepsilon\) even when the witness is randomized, provided the witness is fixed before the verifier is sampled.

For example, one may take \(\delta=\varepsilon=\rho=1/16\) with \(m=\lfloor 3n/5\rfloor\) for sufficiently large \(n\). With no exposed bits, one may take \(\delta=\varepsilon=1/10\).

## Proof

Write \(B(N,t)=\sum_{j=0}^t\binom Nj\). Choose \(A\) uniformly with independent entries and \(b\) independently and uniformly. For any fixed nonzero \(y\in\mathbb F_2^n\), the vector \(y^\top A\) is uniform on \(\mathbb F_2^m\). The probability that some combination of between one and \(\lfloor\delta n\rfloor\) rows has Hamming weight at most \(\lfloor\rho m\rfloor\) is at most
\[
\frac{(B(n,\lfloor\delta n\rfloor)-1)B(m,\lfloor\rho m\rfloor)}{2^m}
\le 2^{nH(\delta)-m(1-H(\rho))}.
\]
Here \(B(N,\lfloor tN\rfloor)\le 2^{NH(t)}\) for \(0\le t<1/2\). For \(t>0\), each outcome of a Bernoulli-\(t\) product law with weight at most \(\lfloor tN\rfloor\) has probability at least \(t^{tN}(1-t)^{(1-t)N}\), and their total probability is at most one. At \(t=0\) the bound is equality.

Outside this bad event, no nonzero combination of rows from a small coalition is supported entirely on the exposed coordinates. After deleting those columns, the coalition matrix still has full row rank. The remaining private bits therefore have the same positive number of completions for every public assignment. This proves the local assertions.

For each fixed \(x\), the vector \(Ax-b\) is uniform because \(b\) is independent. The probability that some witness fails at most \(\lfloor\varepsilon n\rfloor\) checks is at most
\[
2^{m-n}B(n,\lfloor\varepsilon n\rfloor)
\le 2^{m-n(1-H(\varepsilon))}.
\]
Take \(m=\lfloor Rn\rfloor\) for any fixed \(R\) strictly between \(H(\delta)/(1-H(\rho))\) and \(1-H(\varepsilon)\). Rounding \(m\) changes each exponent by at most one. Both exponents tend to minus infinity linearly, so the sum of the two failure probabilities is below one for all sufficiently large \(n\).

## Finite examples

For any positive integer \(r\), a deterministic algebraic example has \(4^r\) verifiers indexed by pairs \(p,q\in\mathbb F_2^r\). The witness is an affine function \(f(p,q)=c+a\cdot p+d\cdot q\), and the required output is \(p\cdot q\). Every three verifiers can be satisfied. Their three distinct row vectors \((1,p,q)\) are independent, since a pair of distinct rows cannot sum to zero and the first coordinate of any odd sum is one. The four pairs \((0,0),(e_1,0),(0,e_1),(e_1,e_1)\) are inconsistent, since the affine outputs on these four pairs always sum to zero while \(p\cdot q\) sums to one.

For each witness \(f\), average \((-1)^{p\cdot q+f(p,q)}\) over \(p,q\). Summation over \(q\) cancels every term with \(p\ne d\), leaving \(2^{-r}(-1)^{c+a\cdot d}\). Thus the minimum rejection fraction is \((1-2^{-r})/2\). This is the usual bent-function distance from the code of affine functions. [Rothaus, On “Bent” Functions](https://doi.org/10.1016/0097-3165(76)90024-8)

For a finite example with public witness bits, take \(n=64\), \(m=32\), four verifiers per coalition, and up to two exposed bits. The two failure probabilities sum to at most
\[
\frac{(B(64,4)-1)B(32,2)+B(64,4)}{2^{32}}
=\frac{359933601}{4294967296}<1.
\]
A reproducible instance is given by the first 64 outputs of `getrandbits(32)` from Python's `Random(153)`, used as row masks, followed by one `getrandbits(64)` output for the right-hand side. The [finite checker](verifier_coalitions_check.py) certifies that every such local coalition has uniform marginals on the exposed bits and every common witness fails at least five checks.

## Coding interpretation

A coalition \(C\) is inconsistent exactly when there is a vector \(y\) supported on \(C\) with \(y^\top A=0\) and \(y^\top b=1\). Thus the smallest coalition that can detect the contradiction is the minimum weight of a dependency with an odd right-hand side. The minimum number of checks a committed witness fails is the Hamming distance from \(b\) to the column code \(\{Ax:x\in\mathbb F_2^m\}\). The two bounds in the proof count low-weight row combinations and the volume of balls around the column code, respectively. They use the same Hamming-ball counting as the classical Gilbert bound. [Gilbert, A Comparison of Signalling Alphabets](https://doi.org/10.1002/j.1538-7305.1952.tb01393.x)

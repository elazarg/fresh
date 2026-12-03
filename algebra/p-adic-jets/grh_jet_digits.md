# When is the formal-jet divisibility bound attained?

The GRH Lean development uses the ultrametric inequality to show that a single monomial maximizes the norm of a prescribed jet over integral input series. The one-variable model developed here asks exactly when a valuation bound for such a jet is attained. [Lean proof of monomial attainment](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/OneCurve.lean#L41-L70)

## The criterion

Fix a prime \(p\), put \(q=p^h\) for an integer \(h\ge1\), and let \(E\) be the formal inverse of \(L(X)=\sum_{j\ge0}X^{q^j}/p^j\). The series \(L\) satisfies \(L(X)=X+p^{-1}L(X^q)\). This is the functional equation for a Lubin–Tate logarithm over the ring of integers of the unramified degree-\(h\) extension of \(\mathbb Q_p\). Its formal group law has coefficients in \(\mathbb Z_p\) and reduces to height \(h\), since its \(p\)-series reduces to \(X^q\). This particular logarithm is the choice made for the model here. [Hazewinkel, *Formal Groups and Applications*, §8.3](https://math.bu.edu/people/jsweinst/AWS/Files/HazewinkelFormalGroups.pdf)

For \(n\ge1\), write \(n=(q-1)A+k\) with \(1\le k\le q-1\). Normalize \(v_p(p)=1\) and set \(v_p(0)=+\infty\). For every \(f\in\mathbb Z_p[X]\),
\[
v_p\bigl(n![t^n]f(E(t))\bigr)\ge v_p(n!)-A.
\]
Write \(n=\sum_jd_jq^j\) in base \(q\). Some \(f\) attains equality exactly when the digits \(d_j\) sum to \(k\) and adding them in base \(p\) produces no carries. Whenever equality is possible, \(f(X)=X^k\) attains it.

## Proof

Choose \(\lambda\) with \(\lambda^{q-1}=p\). The coefficient of \(T^{q^j}\) in \(\lambda^{-1}L(\lambda T)\) has valuation \((q^j-1)/(q-1)-j\). This vanishes for \(j=0,1\) and is positive for \(j\ge2\). The normalized series is integral with linear coefficient \(1\). Its inverse \(B(T)=\lambda^{-1}E(\lambda T)\) is integral by recursive coefficient comparison. In the residue field its inverse identity gives \(\overline B+\overline B^q=T\), which is solved by
\[
\overline B(T)=\sum_{j\ge0}(-1)^jT^{q^j}.
\]
Applying Frobenius and cancelling successive terms verifies the displayed solution.

Every degree of \(L\) is \(1\) modulo \(q-1\), and recursive inversion preserves that property. Thus only powers \(E^r\) with \(r\equiv n\pmod{q-1}\) and \(1\le r\le n\) can contribute in degree \(n\). For each such power,
\[
[t^n]E(t)^r=\lambda^{r-n}[T^n]B(T)^r.
\]
Its valuation is at least \((r-n)/(q-1)\ge-A\). The ultrametric inequality extends the bound to \(f\). Every \(r>k\) has a strictly stronger bound, so some \(f\) attains equality exactly when \([T^n]\overline B^k\ne0\).

In a term of \(\overline B^k\), the multiplicity \(m_j\) at degree \(q^j\) is at most \(k<q\). Consequently \(\sum_jm_jq^j=n\) forces \(m_j=d_j\) for every \(j\). Such a term exists when \(\sum_jd_j=k\), and its coefficient is a sign times \(k!/\prod_jd_j!\). By Legendre’s formula its valuation is \((\sum_js_p(d_j)-s_p(k))/(p-1)\), where \(s_p\) is the base-\(p\) digit sum. This vanishes exactly when the addition has no carries.

## Worked examples

- For \(p=2,\ q=4,\ n=5\), the base-\(4\) digits \(1,1\) sum to \(k=2\), and adding them in base \(2\) carries. The bound is \(v_2(5!)-1=2\). Inverting through degree \(5\) gives \(E=t-t^4/2+O(t^6)\), so \([t^5]E^2=-1\) and \([t^5]E^5=1\). These are the only contributing powers. The actual minimum is \(3\).
- For \(p=2,\ q=4,\ n=6\), the digits \(1,2\) sum to \(k=3\) without a binary carry. The coefficient \([t^6]E^3=-3/2\) gives the predicted \(v_2(6!)-1=3\).
- Every power \(q^r\) attains equality. Its sole nonzero digit is \(1\), so \(k=1\) and \(f(X)=X\) suffices.

The criterion is a direct application of formal series inversion, reduction modulo the maximal ideal, and Legendre’s factorial formula. The novelty of this digit criterion remains unverified. The repository credits Katz for the motivating CM derivative divisibility at inert primes. [Lean source on the CM valuation rate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/OneCurve.lean#L24-L30) · [Katz, *Divisibilities, Congruences, and Cartier Duality*](https://web.math.princeton.edu/~nmk/old/divcongCartier.pdf)

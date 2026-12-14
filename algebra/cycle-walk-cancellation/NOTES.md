# A cycle whose modular walk scores have arbitrarily deep sets of limits

Start at a marked vertex on a directed cycle of length \(b\). Each tick either waits, scoring one, or moves one edge clockwise, scoring zero. Count the length-\(n\) walks which return to the marked vertex and move at least once. The maximum score is \(n-b\) for \(n\ge b\). Now discard every score achieved by a multiple of \(p\) walks, where \(p\) is prime. Write \(b=p^h c\) with \(p\nmid c\).

**Proved.** Let \(K\) be the set of limits, along \(n\to\infty\), of the fraction of the length lost between the ordinary maximum and the highest surviving score. Use lengths with at least one surviving score. Every point of \(K\) is rational, and
\[
                    K^{(c)}=\{0\},\qquad K^{(c+1)}=\varnothing.
\]
Here \(K'\) consists of the limits of sequences of **distinct values** in \(K\), and superscripts iterate this operation. Thus a single cycle can give arbitrarily many levels of accumulation even in characteristic two, by taking any odd cycle length. For \(b=3,p=2\) the set of limits has limits which themselves have limits, with zero alone at the third derivative.

## The walk count and its first surviving coefficient

Exactly \(\binom nj\) walks make \(j\) moves. Write the base-\(p\) expansion \(n=\sum_i d_i p^i\) as a multiset of tokens, \(d_i\) copies of weight \(p^i\), and denote their number by \(T(n)\). A binomial coefficient survives modulo \(p\) exactly when its lower argument can be made by selecting tokens, by the factorization \((1+x)^n=\prod_i(1+x^{p^i})^{d_i}\) in characteristic \(p\). Hence the highest surviving score is \(n-J(n)\), where \(J(n)\) is the least weight of a nonempty subset of tokens whose sum is zero modulo \(b\). If no subset qualifies, every score vanishes. First assume \(p\nmid b\). For \(n=b p^a\), the least qualifying subset has weight \(n\), since each subweight is \(p^a v\) for \(0<v\le b\) and \(b\mid v\) is required. Along this subsequence the surviving score is always zero.

Put \(\gamma(n)=J(n)/n\) when defined. The actual loss fraction \((J(n)-b)/n\) differs by \(b/n\), so both have limit set \(K\). Multiplication of \(n\) by \(p\) shifts every token by one place and preserves \(\gamma\), since \(p\) is a unit modulo \(b\). Thus \(K\) is also the closure of the set of all defined values of \(\gamma\).

Among any \(b\) residues modulo \(b\) there is a nonempty zero-sum subset: two of the \(b+1\) partial sums agree. For \(T(n)\ge b\), the \(b\) smallest tokens have total weight at most \(bn/T(n)\), and consequently \(\gamma(n)\le b/T(n)\). Given fixed \(0<\varepsilon\le1\), at most \(O_{b,p,\varepsilon}((1+\log N)^{\lfloor b/\varepsilon\rfloor})\) lengths \(n\le N\) can have \(\gamma(n)\ge\varepsilon\) or lose every score. Indeed the number of tokens must then be at most \(\lfloor b/\varepsilon\rfloor\); count their possible digit positions with repetition. Large losses occur along unbounded sequences but have natural density zero.

For \(b=q-1\) with \(q\) a power of \(p\), the walk polynomial is the negative of the degree-one polynomial power sum
\[
 \sum_{a\in\mathbf F_q}(t+a)^n
       =-\sum_{\substack{j>0\\q-1\mid j}}\binom nj t^{\,n-j}.
\]
The constant-in-\(a\) contribution is zero in the field, and summing \(a^j\) filters the displayed multiples. Degrees of these sums and their relation to carry-free digits belong to the classical Carlitz–Goss theory. Max-plus walk theory supplies the underlying maximum-score interpretation. The limit-set calculation below concerns the normalized degree loss; priority is unverified. [Thakur's survey of polynomial power sums](https://doi.org/10.1016/j.ffa.2014.08.004) · [Max-plus walk weights](https://arxiv.org/abs/1111.4600)

## All limit points, including those from widely separated digits

Let \(R\) be the multiplicative order of \(p\) modulo \(b\) (use \(R=1\) for \(b=1\)). Enlarge the token calculation for an integer \(N>0\) by allowing a finite list \(G\) of **extra residues of zero cost**, each a power of \(p\) modulo \(b\). Ordinary tokens retain their integer costs and residues. Minimize total cost over nonempty selections of combined tokens with zero residue sum, and divide the minimum by \(N\). Call the resulting fraction \(c(N,G)\), omitting infeasible inputs. Thus \(c(N,\varnothing)=\gamma(N)\). Zero-cost residues represent digits which disappear after rescaling but still affect divisibility.

For \(0\le j\le b\) let \(A_j\) consist of zero and all defined \(c(N,G)\) with \(j\le |G|<b\). In particular \(A_b=\{0\}\). We claim \(K=A_0\) and \(A_j'\subseteq A_{j+1}\) for \(j<b\).

To prove the inclusion, take any convergent sequence of distinct values in \(A_j\), discarding zero if present. The lists \(G\) have bounded length and take values in a finite set, so pass to a subsequence with a common list. If the ordinary token counts are unbounded, pass to a subsequence tending to infinity. The same \(b/T(N)\) bound using ordinary tokens alone forces limit zero.

Otherwise pass to a fixed number of ordinary tokens. Divide their weights by the largest one. Each resulting weight is a nonpositive power of \(p\); along a subsequence it is either fixed and positive or tends to zero. At least one survives. Divide instead by the smallest surviving weight before normalization, a power \(p^e\) common to that input's rescaling. The surviving weights are now fixed integer powers of \(p\), the token list of some integer \(N_*\); the other costs tend to zero. Multiply all residues, including the original list, by the invertible \(p^{-e}\) modulo \(b\). This preserves feasibility and makes the surviving residues agree with their integer costs. Passing to a subsequence fixes all remaining residues. There are finitely many possible selections in this fixed-length list, so minimizing and passing to the limit commute. The limit is \(c(N_*,G_*)\) with one extra zero-cost residue for every ordinary token lost. If none were lost the fraction was already constant along the subsequence, contrary to distinctness. Thus \(|G_*|\ge j+1\); at \(|G_*|\ge b\) a selection of zero-cost residues alone gives zero. This proves the inclusion.

It follows that \(A_0\) is closed and contains \(K\). For the reverse inclusion, realize each extra residue of \(G\) at a different digit position having that residue and let \(u\) be the sum of the resulting powers of \(p\). For large \(a\), the integer \(p^{aR}N+u\) has disjoint lower and upper digit positions. After rescaling by \(p^{aR}\) the lower digits retain the prescribed residues and have costs tending to zero. The upper digits have exactly the data of \(N\), proving convergence to \(c(N,G)\). Zero itself is reached in the limit by taking \(T(n)\to\infty\). Hence \(K=A_0\). This description by integer costs and finite residue lists proves that every limiting fraction is rational. Iterating the inclusion gives \(K^{(b)}\subseteq\{0\}\).

## Why all \(b\) levels occur

Restrict to integers with every occupied digit position divisible by \(R\). All their tokens have residue one modulo \(b\). For \(0\le j\le b\), let \(D_j\) be the set of fractions \(s_j(N)/N\) on these inputs with \(T(N)>j\), where \(s_j\) sums the \(j\) cheapest ordinary tokens and \(s_0=0\). Now \(D_b\subseteq K\) since the cheapest allowable selection uses exactly \(b\) tokens.

For \(1\le j\le b\), take an input representing a point of \(D_{j-1}\). The inputs \(p^{aR}N+1\) for \(a\ge1\) give points of \(D_j\) of the form
\[
             \frac{p^{aR}s_{j-1}(N)+1}{p^{aR}N+1}.
\]
These are distinct since \(s_{j-1}(N)<N\), and they converge to \(s_{j-1}(N)/N\). Hence \(D_{j-1}\subseteq D_j'\). Iteration puts zero in \(K^{(b)}\), completing the proof. For instance at \(p=2,b=3\), the token lists of \(21=1+4+16\) and \(5=1+4\) show \(5/21\in K'\) and \(1/5\in K''\).

## Cycle lengths divisible by the characteristic

Write \(b=p^h c\) as above and \(n=p^h N+r\), \(0\le r<p^h\). Use a subscript on \(J\) to indicate the cycle length. A token sum divisible by \(b\) must have every one of its bottom \(h\) digits zero. Indeed selected tokens never carry, and the value using those lower positions is at most \(r<p^h\). The rest of the tokens, divided by \(p^h\), are exactly the tokens of \(N\). Thus existence of a qualifying subset for \(b,n\) is equivalent to existence for \(c,N\), and whenever defined,
\[
               J_b(n)=p^h J_c(N).
\]
For \(n\to\infty\), the normalized fractions differ by a factor \(p^hN/n\to1\). Conversely, take \(r=0\) to realize every subsequential limit for \(c\) at length \(b\). The limit sets are identical, proving the rank \(c+1\) in full generality. For example cycles of lengths 3, 6, and 12 have exactly the same limiting loss fractions when counts are taken modulo two.

**Open here.** How does the limit set change when a walk can advance by either one or two edges, both at score zero? Different choices of advance can now cancel even at a fixed set of moving ticks.

Run `python3 -B algebra/cycle-walk-cancellation/check.py` from the workspace root. The checker compares the digit rule with direct modular walk counts, exhausts small carry-free selections, and verifies explicit sequences producing successive limits.

# A permutation action with one wrong fixed-point count

Choose commuting permutations of order dividing a prime \(p\), giving an action of \(G=\mathbf F_p^d\) on a finite set \(Y\). A query specifies a subgroup \(H\le G\) and returns the number of points fixed by every element of \(H\). Can one prepare a **single** reference \(Y\) such that, for each possible secret \(k\)-dimensional subspace \(K\), there is an alternative action \(X_K\) of the same size that changes precisely the answer at \(K\)?

**Proved.** For fixed \(p,k\ge2\) and growing \(d\), a reference tailored to a single secret needs \(\Theta(p^d)\) points. A reference prepared for every secret needs \(\Theta(p^{kd})\) points. Exact formulas follow below. For an arbitrary list of allowed secrets the minimum reference size is a minimum cut in a finite directed network. This uses the Burnside-ring and extremal-graph entries in the draw.

## The price of a single change

Write \(1\le k\le d\), \(q=p^{d-k+1}\), and \(B(d,h)={d\brack h}_p\) for the number of \(h\)-subspaces. Let \(n_H\) count transitive orbits of type \(G/H\) in an action. Its mark at \(U\) is
\[
                   |Y^U|=\sum_{H\supseteq U}p^{d-\dim H}n_H .
\]
If a signed change of orbit multiplicities changes just the mark of \(K\), by \(t\), triangular inversion gives
\[
   p^{d-\dim H}\Delta n_H =
   \begin{cases}
     t(-1)^j p^{\binom j2}, &H\le K,\quad j=k-\dim H,\\
     0,&H\not\le K.
   \end{cases}
\]
This is the subspace-lattice Möbius function. To check it, sum upward from \(U\le K\) and use the polynomial identity
\(\sum_{j=0}^\ell B(\ell,j)p^{\binom j2}z^j=\prod_{i=0}^{\ell-1}(1+p^i z)\), where \(\ell=\dim K-\dim U\). The identity follows by induction using the Gaussian binomial recurrence, and evaluation at \(z=-1\) gives zero unless \(U=K\).

Integrality at \(j=1\) forces \(q\mid t\); \(t=q\) works everywhere since \(1-j+\binom j2=(j-1)(j-2)/2\ge0\) for integer \(j\). Write \(\Delta_K\) for this primitive signed change. Its positive and negative orbit parts have the same number of points since the trivial subgroup's mark is unchanged. Each part has size
\[
 n_{\rm single}=q\prod_{i=1}^{k-1}(1+p^i).
\]
Indeed their sum of sizes follows by evaluating the same identity at \(z=1\). The two parts give an attaining pair of actions. Any pair must contain these parts on opposite sides because its change is a nonzero integer multiple of \(\Delta_K\). In Burnside-ring language the direction is the classical rational mark idempotent. [Gluck's idempotent formula](https://doi.org/10.1215/ijm/1256047365)

## The price of a common reference

For \(b=0,1\), put
\[
 C_b=q\sum_{\substack{0\le j\le k\\j\equiv b\pmod 2}}
                 B(d,k-j)\,p^{\binom j2}.
\]
**The least possible size of a reference for all \(k\)-planes is \(\min(C_0,C_1)\).** A reference paying the even cost contains enough copies of every stabilizer \(H\) of the corresponding dimensions to subtract the positive part of any \(\Delta_K\) with \(H\le K\). Hence \(X_K=Y-\Delta_K\) is an actual action. Paying the odd cost instead permits \(Y+\Delta_K\).

For the lower bound, each alternative requires its reference to contain either the even or the odd part of \(\Delta_K\), even if it changes the mark by a larger multiple. Suppose a fraction \(\alpha\) of all \(K\) require their even parts. In dimension \(k-j\), the fraction of subspaces lying in at least one of those planes is at least \(\alpha\). To see this choose a uniform \(K\) and then a uniform \((k-j)\)-subspace of it. The marginal subspace is uniform by linear symmetry. At even \(j\) each covered subspace costs \(q p^{\binom j2}\) points of the reference. The same argument with the complement of the chosen planes applies at odd \(j\). The reference thus has at least \(\alpha C_0+(1-\alpha)C_1\) points, proving the minimum.

**Which parity wins?** For every \(1\le k<d\) the odd reference is the unique minimizer up to isomorphism. To see the strict inequality, set \(f(d,k)=(C_0-C_1)/q\) by its alternating sum; put \(f(d,0)=1\). The Gaussian binomial product above gives \(f(d,d)=0\) for \(d\ge1\). The row polynomials \(P_d(z)=\sum_h B(d,h)z^h\) satisfy
\[
 P_{d+1}(z)=(1+z)P_d(z)+(p^d-1)zP_{d-1}(z)
\]
by the Gaussian binomial recurrence and \((p^{d+1-h}-1)B(d,h-1)=(p^d-1)B(d-1,h-1)\) for \(1\le h\le d\). Multiply by the formal series \(\sum_{j\ge0}(-1)^j p^{\binom j2}z^j\) and take coefficients. The resulting recurrence \(f(d+1,k)=f(d,k)+f(d,k-1)+(p^d-1)f(d-1,k-1)\), the boundary values, and \(f(2,1)=p\) give \(f(d,k)>0\) for \(1\le k<d\) by induction. Consequently any minimizing reference must have \(\alpha=0\) in the incidence bound and must contain all requisite odd orbits. Their total size already equals the optimum, giving uniqueness.

For fixed \(p,k\), \(B(d,h)=\Theta(p^{h(d-h)})\) for fixed \(h\), by counting ordered bases. The largest-dimensional term eventually dominates each parity sum. The odd cost has order \(p^{kd}\), the even cost order \(p^{(k+1)d}\), and the single-secret formula has order \(p^d\). The asymptotic constants here may depend on \(p,k\).

For \(p=k=2,\ d\ge2\), the common reference uses \(N=2^{d-1}(2^d-1)\) points. Indeed \(C_1=qB(d,1)\), while \(C_0=q(B(d,2)+2)\) is at least as large by the Gaussian binomial formula. A deterministic fixed-count oracle algorithm must ask every one of the \(B(d,2)=(2^d-1)(2^{d-1}-1)/3\) plane queries to certify the reference against all alternatives. Until the exceptional plane is queried all its answers coincide with the reference, including queries at larger subgroups. This bound is attained by querying the planes. The ratio of queries to points tends to \(1/3\). Here the only information returned by a query is the fixed-point count. A query returning the full restricted action would reveal more.

## An arbitrary family is a graph cut

For a nonempty list \(\mathcal F\) of candidate \(k\)-planes, make a node for each \(K\in\mathcal F\) and a separate node for each \(H\) contained in at least one candidate (the two node types remain distinct even for \(H=K\)). Put \(w_H=q p^{\binom{k-\dim H}2}\). The source side of a cut assigns a candidate its even orientation. For even \(k-\dim H\), put large-capacity arcs \(K\to H\) for all incident candidates and an arc \(H\to t\) of capacity \(w_H\). For odd \(k-\dim H\), reverse this construction, putting arcs \(H\to K\) and an arc \(s\to H\) of capacity \(w_H\). Take the large capacity to exceed \(\sum_H w_H\).

For a fixed choice of sides for the candidate nodes, a minimum completion pays \(w_H\) exactly once if some candidate requires that stabilizer. Buying the requisite orbit copies gives an actual reference realizing the completion. Conversely every reference faces those costs for some assignment of orientations. This proves that the minimum cut is the minimum reference size.

**A mixed optimum.** In \(\mathbf F_2^8\) take all 35 planes in the first four coordinates, together with one plane on coordinates 5,6 and another on coordinates 7,8. Here \(q=128\). Buying the odd part of every candidate costs \(21q\) (15 core lines and six outside lines). Buying all even parts costs \(39q\) (one charge per plane and \(2q\) for the common trivial stabilizer). Buying odd parts for the core and even parts for the outside planes costs just \(19q=2432\). To prove optimality, the plane and line charges in the core alone cost at least \(15q\) by the same incidence averaging, since paying all plane charges costs \(35q\) there. Each outside plane costs at least \(q\) in charges distinct from the core. If any candidate is even there is also the shared \(2q\) charge; if none is even, the cost is \(21q\). This gives the matching lower bound.

The fixed-count transform and the isolated rational mark are classical. Webster studied small pairs of linearly equivalent permutation sets, which in characteristic zero imposes equality of cyclic marks. The common-reference objective here prescribes simultaneous alternatives and specifies the entire mark difference of each one. Priority of the minimum-cut formulation and extremal formulas is unverified. [Gluck](https://doi.org/10.1215/ijm/1256047365) · [Webster](https://arxiv.org/abs/math/0610205)

**Open here.** For a general finite group the orbit coefficients of isolated marks can mix signs across incidence levels. Which groups admit a comparable minimum-cut algorithm for a common reference?

Run `python3 -B algebra/hidden-subgroup-marks/check.py` from the workspace root. It inverts small mark tables directly, checks all mark differences, compares cut values with exhaustive orientation choices, and verifies the mixed example.

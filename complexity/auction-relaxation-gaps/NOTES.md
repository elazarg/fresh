# Identical assignment cost spectra can hide different relaxation times

Two four-by-four assignment markets can have exactly the same multiset of all 24 matching costs and different exponential relaxation times under entropic matrix scaling. Four is the smallest size where this happens. More generally, applying the same alternating walk to entry-entropy and whole-matching-entropy marginals yields different low-temperature spectra. For corresponding modes, the exponents differ by a factor between two and the number of buyers, with both limits attained.

## Two soft assignments, one dynamical observable

Use a finite real \(n\times n\) cost matrix \(C\), \(n\ge2\), with a unique minimum-cost matching. Relabel the winning matching as the identity and subtract each diagonal entry from its row, so \(c_{ii}=0\). Every nontrivial directed simple cycle then has positive total cost. Use inverse temperature \(\beta\) in both models.

- \(X_\beta\) is the doubly stochastic matrix minimizing \(\sum_{ij}c_{ij}X_{ij}+\beta^{-1}\sum_{ij}X_{ij}\log X_{ij}\). It is the Sinkhorn scaling of \((e^{-\beta c_{ij}})\).
- \(G_\beta\) is the marginal matrix of a random permutation of probability proportional to \(e^{-\beta\sum_i c_{i,\pi(i)}}\).

For either marginal \(M_\beta\), use the same alternating walk. From a buyer sample a seller using \(M_\beta\), then sample a buyer using that seller's column. Its two-step transition matrix is \(M_\beta M_\beta^\mathsf T\). We compare eigenvalues of \(I-M_\beta M_\beta^\mathsf T\), with the zero eigenvalue omitted. For \(M_\beta=X_\beta\), the same spectrum controls the derivative of the usual alternating Sinkhorn updates in logarithmic scaling variables, after removing their common-scale direction. For the Gibbs law this comparison is a walk constructed from its marginals. A price on each entire column adds the same constant to every perfect matching and hence has zero Gibbs covariance.

Let \(s_1\le\cdots\le s_{n-1}\) be the limits of \(-\beta^{-1}\log\lambda_j(I-X_\beta X_\beta^\mathsf T)\), with nonzero eigenvalues ordered largest first. Define \(g_j\) similarly for \(G_\beta\). The reciprocal gap has exponential rate \(s_{n-1}\) or \(g_{n-1}\).

## Computing the spectra from merge levels

Define the reduced costs \(b_{ij}=c_{ij}+u_i-u_j\) by choosing \(u\) so that for every nonempty proper cut \(S\), the minimum reduced cost of an arc leaving \(S\) equals the minimum entering \(S\). This is the usual minimum-balanced potential. Define \(d_{ij}\) for \(i\ne j\) to be the minimum total cost of a directed simple cycle containing \(i\to j\), and \(d_{ii}=0\).

**Spectrum formula.** The \(s_j\) are the successive component merge levels of the undirected graph that admits \(ij\) at level \(\min(b_{ij},b_{ji})\). The \(g_j\) are the same merge levels using \(\min(d_{ij},d_{ji})\). Equivalently, these are the edge weights selected by Kruskal's minimum spanning tree algorithm, with multiplicities.

First \(X_\beta\to I\) by compactness, bounded entropy, and uniqueness of the minimizer of the linear objective. Write
\[
-\beta^{-1}\log X_{ij}=c_{ij}+u_i(\beta)-u_j(\beta)+a_i(\beta),
\qquad a_i(\beta)=-\beta^{-1}\log X_{ii}\longrightarrow 0.
\]
This is the scaling relation with the row factors eliminated. Normalize \(u_1(\beta)=0\). Nonnegativity of the left side for all \(i,j\) bounds the \(u_i(\beta)\) using the entries to and from vertex one. In a doubly stochastic matrix every cut has equal total mass in both directions. Taking exponent limits along a convergent subsequence gives equality of the two reduced-cost minima. Uniqueness of the potential modulo constants follows by taking the cut where the difference of two candidate potentials attains its maximum. If the potentials are genuinely different, changing from the first to the second strictly increases every outgoing arc cost and decreases every incoming one, contradicting balance of both potentials. Thus the entry exponents converge to \(b_{ij}\). In particular \(b_{ii}=0\) and \(b_{ij}\ge0\).

For \(G_\beta\), finite sums of exponentials give entry exponents directly. Any permutation containing \(i\to j\) decomposes into the directed simple cycle containing that arc and disjoint cycles. Dropping every other nontrivial cycle saves cost. The winning permutation has cost zero, so the entry exponent is \(d_{ij}\).

In either case let \(a_{ij}\) denote the entry exponents of \(M_\beta\). The positive weights of off-diagonal edges of \(M_\beta M_\beta^\mathsf T\) have exponents
\[
w_{ij}=\min_k(a_{ik}+a_{jk}).
\]
The threshold graphs with weights \(w_{ij}\) or \(\min(a_{ij},a_{ji})\) have the same connected components at every level \(r\ge0\). An admitted edge in the latter is admitted in the former by taking \(k=i\) or \(k=j\), since the diagonal exponent is zero. In the other direction, any admitted \(w_{ij}\) is supplied by two nonnegative exponents each at most \(r\), giving a path through \(k\).

For completeness, fix a minimum spanning tree for the \(w_{ij}\). Each nontree edge has exponent at least every tree exponent on its connecting path. The Laplacian quadratic form, on vectors of sum zero, is comparable up to multiplicative factors \(e^{o(\beta)}\) to the form using only tree edges with weights \(e^{-\beta w_{ij}}\). The lower bound keeps only tree terms. The upper bound uses the path inequality for a squared difference and the exponent inequality for every edge on its path. On the sum-zero space the map to differences along tree edges is a fixed linear isomorphism, so the min–max principle compares the ordered tree-form eigenvalues to the ordered diagonal tree weights up to fixed constants. This proves the spectrum formula including ties.

## Sharp comparison at every mode

For a cut \(S\), let \(b(S)\) be its minimum outgoing reduced cost and \(d(S)\) the least total cost of a directed simple cycle crossing the cut. These are respectively the first levels at which the two threshold graphs have a crossing edge. The latter identification follows from the definition of \(d_{ij}\).

Every cycle crossing \(S\) contains an outgoing and an incoming arc, each of reduced cost at least \(b(S)\). Its true total cost equals its total reduced cost, so \(d(S)\ge2b(S)\). Conversely, every arc of reduced cost at most \(r\) lies in a directed simple cycle of arcs of cost at most \(r\). Indeed, for any such arc, the set reachable from its head in the threshold graph must contain its tail. Otherwise the arc enters a cut with no outgoing arc at that level, violating balance. Apply this at \(r=b(S)\) to an arc crossing the cut to obtain \(d(S)\le nb(S)\).

Take any component of the entry-entropy threshold graph at \(r/2\). No whole-matching-entropy edge at level \(r\) crosses its boundary, by the lower cut bound. Take instead a component of the whole-matching threshold graph at \(nr\). No entry-entropy edge at level \(r\) crosses its boundary, by the upper cut bound. These component refinements and the spectrum formula imply
\[
2s_j\le g_j\le n s_j\qquad(1\le j\le n-1).
\]
All-equal positive off-diagonal costs attain the lower bound in every mode. Cheap arcs forming only a directed Hamiltonian cycle of equal cost \(a>0\), with all other off-diagonal costs larger than \(na\), attain the upper bound in every mode. These costs are already minimum-balanced.

The change is not a uniform temperature rescaling even within one market. On four vertices with zero diagonals, give arcs \(1\leftrightarrow2\) cost \(a\), arcs \(1\to3\to4\to1\) cost \(b>a\), and every other arc cost \(c>3b\). The cut balance holds by the displayed cycles and the common cost of all remaining arcs. The two merge lists are \((a,b,b)\) and \((2a,3b,3b)\). The cheaper mode and the slower modes would require different rescalings.

## Identical partition functions and different relaxation gaps

Consider
\[
C_1=\begin{pmatrix}0&1&1&1\\1&0&1&1\\1&2&0&2\\1&2&2&0\end{pmatrix},
\qquad
C_2=\begin{pmatrix}0&1&1&1\\1&0&1&1\\1&1&0&2\\2&2&2&0\end{pmatrix}.
\]
Both have a unique best matching of cost zero and partition polynomial
\(1+3q^2+4q^3+5q^4+8q^5+3q^6\), where \(q=e^{-\beta}\).
For \(C_1\) the minimum-balanced potential is zero, and the level-one graph is already connected. For \(C_2\) the potential is \((0,0,0,-1/2)\). The first three vertices connect at level one, and vertex four connects at \(3/2\). To verify this adjustment, all level-one arcs lie in the first three vertices, and each of those arcs has a return path there. At level \(3/2\) the graph becomes strongly connected. Each arc at its own level thus belongs to a directed threshold cycle, which implies cut balance. The entry-entropy exponents are \((1,1,1)\) and \((1,1,3/2)\). The second inverse gap divided by the first grows at rate \(e^{\beta/2+o(\beta)}\). All full-matching energy histograms and their induced Gibbs partition functions nonetheless agree.

This separation needs at least four vertices. For three, the five positive nonidentity matching costs consist of three two-cycle costs and two triangle costs. Both categories sum to the same number \(Q\). The pair with sum \(Q\) is unique as a multiset of values. Two disjoint candidate pairs would leave a positive singleton despite the total being \(2Q\), and two pairs sharing an occurrence must have equal complementary values. Thus the multiset determines the two classes of costs. Relabel vertices to align the two-cycle costs, and transpose one matrix if needed to align the triangle costs. Now all cycle sums agree. Subtracting these aligned matrices gives a skew-symmetric cost difference of zero triangle sum, hence a potential difference. Relabeling, transposition and this potential reweighting preserve the two walk spectra. For \(n=2\) the unique two-cycle sum alone suffices.

## Prior work and reproduction

The use of entry entropy as a tractable replacement for entropy on permutations is established in variational marginal inference. The minimum-balanced potential is classical, and finite optimal transport already has entrywise exponential asymptotics. The tree calculation is the constant-stationary-mass case of established low-temperature spectral theory. Local Sinkhorn convergence via the scaling Jacobian is also established. The application here compares the entire spectra of the two walks and constructs two minimal-size markets with identical cost multisets and different relaxation exponents. Targeted searches did not establish priority for those comparisons. [Mena et al. on the marginal relaxations](https://proceedings.mlr.press/v118/mena20a.html) · [Schneider and Schneider on balancing](https://doi.org/10.1287/moor.16.1.208) · [Sharify, Gaubert and Grigori on diagonal scaling limits](https://arxiv.org/abs/1104.3830) · [Bernton, Ghosal and Nutz on entry exponents](https://arxiv.org/abs/2102.04397) · [Cameron on low-temperature tree spectra](https://arxiv.org/abs/1402.2869) · [Lehmann et al. on the scaling Jacobian](https://arxiv.org/abs/2012.12562)

Run the exact rational checks and high-precision finite-temperature checks from the workspace root.

    .venv/bin/python -B complexity/auction-relaxation-gaps/check.py

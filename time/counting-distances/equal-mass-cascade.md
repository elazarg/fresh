# An equilateral space can take arbitrarily long to build its hierarchy

Keep a finite set of observers and its probability measure fixed. At each tick replace a distance by the probability that an observer reads different distances to its two endpoints. Even an initially equilateral geometry can have an arbitrarily long transient, detectable just by its diameter. The transient builds a hierarchy by repeatedly merging pieces of equal mass.

There is also a sharp limitation. From **any finite ultrametric**, the eventual period is at most two. From an equilateral \(n\)-point start the longest possible transient is \(2(n-2)\) ticks for \(n\ge2\), with initial distance normalized to one. Both conclusions concern the original metric update on a fixed measured space.

## Two ticks merge equal masses

Write \(F d(x,y)=\mu\{z:d(x,z)\ne d(y,z)\}\). All atom masses are positive. The updated distances are a metric by the Hamming triangle inequality and the positive weight of a target observer.

Suppose a set of mass \(M\) is partitioned into pieces that are individually metric modules, and have a common distance between different pieces. A module means every outside observer reads the same distance to all its points. Suppose every within-piece distance is strictly smaller than the common cross distance. Use the original observer measure throughout. Outside observers of the whole set are assumed to read constant distances to it, which is automatic if this set is the whole space.

Let \(w_i\) be the piece masses. At the first tick the distance between different pieces \(i,j\) is \(w_i+w_j\). Only their own observers distinguish the two targets. Internal updates happen independently and thereafter within-piece distances are at most the mass of that piece. The new cross distances still exceed those bounds strictly. At the second tick, every third piece distinguishes the targets exactly when \(w_i\ne w_j\), since it compares \(w_i+w_k\) and \(w_j+w_k\). Hence the second cross distance is
\[
 d_{\mathrm{cross}}^{(2)}(i,j)=
 \begin{cases}
 2w_i,&w_i=w_j,\\
 M,&w_i\ne w_j .
 \end{cases}
\]
We can now regard all pieces of the same mass as one piece. Between the original same-mass pieces in this new module the exact cross distance \(2w_i\) is stationary. All other observers within the module or outside it see the two targets at equal distances, and \(2w_i\) exceeds the internal diameter of each original piece. The new pieces have effective masses obtained by replacing all copies of a mass by their sum. Their mutual distance is \(M\), with strict separation from their interior whenever there is more than one new piece. In particular this is an intrinsic partition at the even tick: its blocks are exactly the classes of distance less than \(M\) within the set.

Repeating this gives the full two-tick recursion. A merge freezes the newly formed cross distances at that level. An individual previously specified piece need not be stationary internally for this argument, since none of the cross comparisons use its internal distances once they are strictly separated.

## Sharp examples measured by diameter alone

For the equilateral unit-distance start, take masses proportional to
\[
1,\ 1,\ 2,\ 4,\ \ldots,\ 2^{N-1}
\]
for \(N\ge1\), where the list for \(N=1\) consists of just the two ones. The total before normalization is \(2^N\), and there are \(n=N+1\) atoms. At each even tick the first \(j\) pair merges have produced an active mass list
\[
2^j,\ 2^j,\ 2^{j+1},\ \ldots,\ 2^{N-1}
\]
up to \(j=N-1\). Until there are just two pieces, their two largest masses sum to \(3/4\) after normalization. The odd-tick diameter is this sum, since all within-piece updated distances are at most their piece mass, strictly smaller than some cross distance. The diameter sequence is therefore \(1,3/4,1,3/4,\ldots,1\) for \(N-1\) low ticks, then stays at one. Internal distances have already frozen and the final two-piece cross distance stays at one. Thus the first stationary tick is \(2(N-1)\), even up to isometry with the mass labels forgotten. For \(N=1\) this is already stationary.

The same mechanism delays a change of **oscillation amplitude**. Put \(D=2^N\), and add two singleton masses \(3D/4\) and \(2D\) to the unnormalized chain. Before its last merge, every active chain mass is at most \(D/2\), so the odd-tick diameter comes from the two new spectators and is \(11/15\). After its last merge the third group has mass \(D\) and replaces the smaller spectator in the largest pair. The odd-tick diameter is now \(4/5\). The even diameter is always one. The first tick on the final nonstationary two-cycle is exactly \(2N\), as witnessed by the change in the diameter sequence. This gives a single arbitrarily delayed change between two specified alternating amplitudes.

More generally the odd-tick diameter can follow any finite increasing staircase, up to a common positive affine rescaling of its plateaus, with independently prescribed stages of strict increase. Choose integers \(1\le N_1<\cdots<N_q\) and distinct \(1<M_1<\cdots<M_q<5/4\). For each \(i\) include a chain with masses
\[
M_i2^{-N_i},\ M_i2^{-N_i},\ M_i2^{-(N_i-1)},\ \ldots,\ M_i/2.
\]
When \(N_i=1\) use just the two copies of \(M_i/2\). Also include two spectator masses \(1\) and \(2\). Before normalization, chain \(i\) first produces \(M_i\) at stage \(N_i\). Chains never merge with one another, since their terminal masses have ratios between \(4/5\) and \(5/4\), and distinct powers of two lie outside that open interval. Every preterminal piece has mass less than \(5/8\), so the spectators do not merge either. If \(Z\) is the total mass, the odd-tick diameter at \(2j+1\) is therefore
\[
\frac{2+\max\bigl(\{1\}\cup\{M_i:N_i\le j\}\bigr)}{Z}.
\]
Every even diameter is one. To fit chosen increasing plateaus \(h_0,\ldots,h_q\), take \(M_i=1+\epsilon(h_i-h_0)\) with sufficiently small positive \(\epsilon\). Rational plateaus give rational masses when \(\epsilon\) is rational. This uses \(2+\sum_i(N_i+1)\) weighted atoms on one measured space. The odd diameter is nondecreasing for every weighted equilateral start. While two or more active groups remain, the largest pair sum cannot decrease under aggregation. If the previous largest two masses enter different groups, compare those new groups. If they enter the same group, its mass alone is at least their old sum. If a single group is formed, the preceding odd metric was already stationary. Thus nonmonotone odd traces require a different initial class, and every orbit in this class still has period at most two.

The transient bounds follow from the recursion. Each strict mass merge lowers the active piece count. If there are exactly two active pieces, their cross distance is already stationary at that even tick, which takes at most \(2(n-2)\) ticks. If all active masses first agree with \(k\ge3\) pieces present, the metric settles on the next odd tick at most \(2(n-k)+1\) ticks after the start. In the other terminal case there are at least three distinct masses and the geometry repeats every two ticks, starting no later than \(2(n-3)\). The overall bound and the two-cycle bound are sharp by the chain and the delayed-amplitude example. The case \(n=3\) has sharp two-cycle preperiod zero, realized by three different masses. A single point is always fixed.

## Arbitrary finite ultrametric starts

A finite ultrametric has a canonical tree of balls with a strict distance gap between each node's children and the distances within any child. At the first update each node therefore evolves on its children exactly as the equilateral quotient above, with the absolute masses of those children and witnesses elsewhere in the tree outside the node silent. At later ticks all of these original tree modules remain insulated. Indeed the quotient recursion keeps every cross distance between different original children above the mass of either child. This is immediate for pair sums and for the total node mass. When two groups merge, their cross distance freezes at the sum of their masses, each of which includes its respective original child. Each original child's interior diameter is already at most its own mass. This proves the simultaneous recursion at all nodes by induction.

Consequently each node has its own nested mass aggregation and eventually freezes or alternates. The global metric has period dividing two. If some node ends with three or more distinct active masses, the even phases are ultrametric and the odd phases fail the ultrametric inequality on three representatives of those groups. Their pair sums have a unique largest value. Thus this is a genuine two-cycle even without measured labels. Otherwise the labelled metric itself is stationary. The first periodic tick is at most \(2(n-2)\) when \(n\ge3\), since no node has more than \(n\) children. A node with two children may take one tick from an arbitrary original scale. On two points with arbitrary starting distance the metric becomes stationary after at most one tick.

## Uniform observers at a cost

For positive integer unnormalized masses \(m_i\) summing to \(L\), replace each original atom by \(m_i\) points, give all \(L\) points equal weight, and put constant distance \(2/L\) between distinct copies of the same atom. These internal equilateral metrics are stationary. Put the original cross distance between different sets of copies. This is an exact simulation of the equilateral-start dynamics. Every cross distance between original atoms is at least \((m_i+m_j)/L\), including during the two-tick recursion. If either set of copies has two or more points, the bound is strictly larger than \(2/L\), so the internal comparisons of its observers always vote as the original atom did. If both sets are singletons there is no internal nonzero distance. Distinct-copy distances consequently do not change any quotient witness count. The initial ultrametric and all the diameter claims persist. The first chain uses \(2^N\) uniform observers, so this yields logarithmic delay in the number of uniform points. The linear statement above counts weighted atoms.

There is a logarithmic upper bound for **every** finite ultrametric with uniform measure. At any original tree node, number merge stages starting with one. A group merged at stage \(j>1\) must contain a block created at stage \(j-1\). Otherwise those blocks of equal mass were already present together and would have merged earlier. Follow this ancestry back to stage one. Each merger multiplies the mass of that chosen constituent by at least two. In units of one point, a stage-\(j\) group therefore has size at least \(2^j\). With \(L\) uniform points there can be at most \(\lfloor\log_2 L\rfloor\) stages at any node, giving a global preperiod at most \(2\lfloor\log_2 L\rfloor\) for \(L\ge2\).

For \(L=2^h\) with \(h\ge2\), the exact maximum is \(2h-2\). A stage-\(h\) merger would use the whole population. It must contain a block of size at least \(2^{h-1}\) from stage \(h-1\), so it joins exactly two equal blocks of size \(L/2\). Their distance already stays fixed from even tick \(2h-2\). Every node with fewer stages also settles into its periodic geometry by that tick. The uniform simulation of the chain attains equality. For two uniform points with arbitrary initial distance the bound is one tick, and one point is fixed.

The module calculation uses the lexicographic-product mechanism already present in [the witness note](witnesses.tex), and its converse is studied in [zoom rigidity](zoom-rigidity.md). Here the modules emerge from a metric and masses without a designated prefix, and each new module changes the next round's input masses. The representation of finite ultrametrics by dendrograms and the distinguishing neighborhoods themselves are established. The prior check did not establish priority for the equal-mass recursion or the resulting transient bounds. [Carlsson and Mémoli on ultrametric hierarchies](https://www.jmlr.org/papers/v11/carlsson10a.html) · [Jannesari and Omoomi on resolving lexicographic products](https://arxiv.org/abs/1103.3336)

Run the direct full-matrix checks with

    python3 -B time/counting-distances/equal_mass_cascade_check.py

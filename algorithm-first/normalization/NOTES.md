# What alternating row and column normalization computes

Take a strictly positive matrix. Divide each row by its kth smallest entry, then divide each resulting column by its ℓth smallest entry. Repeat. One iteration means both passes. A period refers to the actual matrix after complete iterations. Ranks count from one and count repeated entries with multiplicity, and select an observed value even in even-sized samples.

**Square-table dichotomy.** Equal ranks terminate in finitely many passes for every real positive input. For any unequal ranks on an n by n table, one can encode any fixed-point-free permutation of n letters. Each pass then applies that permutation to a vector of relative column scales. Distinct log scales lying in a window narrower than the Latin symbol spacing give a matrix orbit of exactly the permutation's order.

At row rank three and column minimum, every two-input Boolean network on $d\ge2$ bits has an injective encoding by square matrices of side at most $9d$ with entries in $\{1,2,4,8,16\}$. Each pass gives the exact matrix assigned to its successor. General min–max periodicity and the existence of long Boolean cycles in that class have direct antecedents. [Persistent simulation and prior work](interior-periods.md)

Fixed interior ranks can produce longer periods than any permutation on the same number of letters. A 20 by 20 positive integer table at ranks (4, 2) has period 511, above the permutation maximum of 420. The same two ranks simulate any bounded-fan-in-two synchronous Boolean network and realize period 2ᵈ−1 in dimension at most 8d. Deciding whether two marked entries in one row ever appear in a specified strict order after a complete pass is PSPACE-complete, even for input logs from 0 through 13. Changing each permanent zero-level cell to level 12 transfers all these results to row rank 3 and column minimum. [Construction and proof](interior-periods.md)

For instance, take a positive matrix whose base-two logarithms are

```
 4   9  14
12   5  10
 8  13   6
```

Divide by row medians and then column minima. The first row in logarithms cycles through (0,5,7), (0,2,7), (0,5,10), and repeats. A one-rank change in the column statistic turns the guaranteed stabilization for median/median into a three-cycle.

## A common quantile gives finite termination

Write a for the entrywise log of an m by n table. Dividing by an order statistic subtracts the same order statistic in logs. Suppose the open intervals ((k−1)/n,k/n) and ((ℓ−1)/m,ℓ/m) meet, and choose τ in their intersection. The loss is the sum, over all residual entries x, of

    ρτ(x) = τ max(x,0) + (1−τ) max(−x,0).

For a list of n entries, the loss after subtracting a scalar v has slope j−nτ wherever precisely j entries are less than v and none equal v. Thus the kth entry is the unique minimizer. Moving to it from zero reduces the loss by at least the distance moved times min(nτ−k+1,k−nτ), also in the presence of ties. The corresponding positive lower bound holds in each column. The loss is bounded below by zero. Consequently the sum of the absolute sizes of **all** row and column corrections over time is finite. Each cumulative correction converges to a real number. The limiting residual has both designated row and column statistics zero.

There is a further step from convergence to finite termination. Write z for the cumulative column offset added to a. Let

    r_i(z) = kth smallest of a_ij + z_j over j,
    T_j(z) = −ℓth smallest of a_ij − r_i(z) over i.

The next column offset equals T(z). In particular, at each point each coordinate T_j selects one member of a finite list of affine expressions z_h+a_ih−a_ij. At the limit z* we have T(z*)=z*. Close enough to z*, continuity and finiteness exclude every expression which gives a different output at z*. Thereafter each new error coordinate is exactly a copy of one preceding error coordinate. All subsequent coordinates therefore come from the same finite set of errors. Since they converge to zero, they equal zero after finitely many steps. A further row/column pass then makes no changes.

This argument includes odd-sized median polish and the lower median on even square tables. It proves termination with a coordinatewise minimum of the stated loss. Coordinatewise and global minima can differ in median polish. Siegel established finite termination for rational low-median data and unbounded iteration counts in fixed dimensions. Fink established related commensurable-data results and gave a modified algorithm for global least absolute residual. The descriptions of Siegel and Fink here are based on their abstracts. Their exact overlap with the arbitrary-real termination argument requires the full articles. [Siegel](https://doi.org/10.1080/01621459.1983.10477979) · [Fink](https://doi.org/10.1137/0909064)

**The rectangular criterion is necessary as well.** Suppose the two open rank intervals are disjoint. First take k/n ≤ (ℓ−1)/m. In a simultaneously normalized log residual there are at most m(k−1) strictly negative entries, since the kth entry in every row is zero. There are at least nℓ nonpositive entries by the column condition. The number of zeros must therefore be at least nℓ−m(k−1) ≥ m+n. The opposite inequality of intervals follows by transposition. For generic input logs a, no alternating sum around a simple bipartite cycle vanishes. This excludes only finitely many proper hyperplanes and can be achieved by distinct powers of two for the log entries. The zero cells of any residual a_ij+z_j−r_i form a bipartite forest: a cycle of zeros would give exactly such a vanishing alternating sum after canceling the offsets. There are at most m+n−1 zero cells, a contradiction. Thus an orbit with any simultaneously normalized representative for these ranks is confined to the exceptional hyperplanes. Together the two arguments give an exact rectangular criterion for simultaneous normalization of every input.

## How many passes can compatible ranks require?

For integer log entries with |aᵢⱼ| ≤ M, the number of complete passes that change any entry in either half is at most 2(mn)²M. Choose τ at the midpoint of the overlap of the two open intervals. The endpoints have common denominator mn, so τ is at least 1/(2mn) from either endpoint of either interval. Each nonzero correction moves an integer distance at least one and reduces the loss by at least 1/(2mn). The initial loss is at most mnM.

This linear dependence on M is necessary even in fixed dimensions. Consider a 4 by 3 log table, with ranks (1,2) and integer N ≥ 4, from the referee's slow examples.

    N+1   N+1   N+7
    N+8   N+7     0
      N   N+4     0
      8     7   N+3

For z=(−h−e,−h,0), where e is zero or one and 0 ≤ h ≤ h+e ≤ N, the four row minima are (N+1−h−e,0,0,7−h). Taking the second largest of rᵢ−aᵢⱼ in each column gives T(z)=(max(−N,−h−1),−h−e,0). From z=0 it takes exactly 2N steps to reach (−N,−N,0), which is fixed. The fourth row minimum changes by one between steps 2N−1 and 2N, so the residual produced on step 2N still changes in its next row pass. Step 2N+1 first produces a simultaneously normalized table. Any simultaneous table reached earlier would keep both cumulative offsets fixed thereafter. Thus pass counts can be exponential in the binary length of the integer log entries. This bit-length statement uses logs as the input representation. Slow convergence of median polish also appears in the work of Chen and Farnsworth, whose abstract discusses speed and optimality. [Chen and Farnsworth](https://doi.org/10.1016/0167-7152(90)90095-O) · [Referee's examples](slow_examples.py)

## Unequal ranks enact permutations

Fix distinct ranks k and ℓ and a derangement π of n letters. Build a Latin square L with the symbol ℓ in cells (i,i) and the symbol k in cells (i,π(i)). The unused cells form an (n−2)-regular bipartite graph. Hall's theorem gives a perfect matching, since the edges out of a set S of left vertices require at least |S| right endpoints. Removing one matching at a time supplies all the other symbols. This includes n=2 where no unused cells remain.

Set a_ij=L_ij and give column j an initial offset z_j, with max(z)−min(z)<1. In row i the kth entry has value k+z_{π(i)}. After removing row effects, the ℓth entry in column j comes from row j: the integer parts L_ij in that column are all distinct and the perturbations z_{π(i)} have range below one. Thus

    T_j(z) = k−ℓ + z_{π(j)}.

The range is preserved, so this identity applies forever. The residual matrix after one pass has entries L_ij−ℓ+z_{π(j)}−z_{π(i)}. Its column differences determine Pz up to a common constant, where (Pz)_j=z_{π(j)}. A permutation of a finite vector can equal that vector plus a constant only when the constant is zero. With distinct offsets the exact period is the order of π. Scaling all logs by a common integer allows integer log data with distinct integer offsets, hence literal positive integer inputs with no rounding. The statement concerns perturbations of the column offsets for this constructed Latin square.

## Every pair of ranks eventually reaches some exact cycle

There is a direct deduction from the general ultimate-periodicity theorem for min–max systems. With $r_i(z)$ denoting the row pivot, the column-minimum update is $T_j(z)=\max_i(r_i(z)-a_{ij})$. For any other column rank the maximum becomes the corresponding order statistic in descending order. Order statistics are finite combinations of minima and maxima, so each coordinate of $T$ is a min–max expression in translates of the input coordinates. Cheng and Zheng give a proof that after some finite time $z(t+p)=z(t)+p\eta$ for a fixed vector $\eta$. Since $|T_j(z)-T_h(z)|\le\max_i|a_{ij}-a_{ih}|$, all coordinates of $\eta$ must be equal. A common translation changes the row pivots by the same amount and cancels in the normalized matrix. Exact eventual periodicity for arbitrary real entries follows. The argument below also explains why convergence to a limiting cycle becomes exact in this model. [Cheng and Zheng](https://doi.org/10.1109/TAC.2002.804461)

An alternative proof uses the convergence theorem for polyhedral nonexpansive maps. T is order preserving and satisfies T(z+c)=T(z)+c. These facts imply sup-norm nonexpansiveness. The range of T modulo constants is bounded: |T_j(z)−T_h(z)| ≤ max_i |a_ij−a_ih| by the order-statistic formula. On the hyperplane z_1=0 the continuous map T(z)−T_1(z) therefore maps a sufficiently large closed box into itself. Brouwer yields T(v)=v+λ for some v and scalar λ. Sup-norm nonexpansiveness under these hypotheses is the Crandall–Tartar principle. The equation is a nonlinear Perron eigenproblem in the sense of Gaubert and Gunawardena. [Crandall and Tartar](https://doi.org/10.2307/2042330) · [Gaubert and Gunawardena](https://arxiv.org/abs/math/0105091)

The iterates of G=T−λ are bounded since G fixes v and is nonexpansive. A bounded orbit of a sup-norm nonexpansive map on finite-dimensional real space approaches a periodic orbit. Weller proved periodic convergence in the equivalent interior cone metric. Martus, Nussbaum and Sine studied period and limit-set bounds in this setting, as summarized in the cited paper. One can alternatively apply the cone theorem below to exp(G(log u)), which has a continuous extension to the closed positive cone by its finite min/max-of-scaled-coordinates formula. [Akian, Gaubert, Lemmens and Nussbaum](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/iteration-of-order-preserving-subhomogeneous-maps-on-a-cone/972498A51B12C13586AD622917079C79)

At each phase of that limiting orbit, discard the affine selections of G that disagree at the phase, exactly as in the finite termination proof. After the orbit is sufficiently close, every error in every subsequent phase is a copy of an earlier error. Convergence to the finite cycle forces all errors to become zero in finite time. The drift λ cancels from actual normalized matrices. Thus all inputs reach an exact cycle even with irrational logs. Compatible ranks force a fixed simultaneous normalization. For disjoint intervals an eventual cycle can include a fixed full-pass matrix whose two half passes still change the data. For example, logs ((0,1),(1,0)) at ranks (2,1) reproduce themselves after a complete pass, with a nonzero shift at each half.

For logs linearly independent over the rationals, an eventually fixed full-pass matrix must be simultaneous. Every cumulative offset reachable from zero is an integer combination of the original logs. If consecutive full-pass residuals coincide, the corresponding column vectors satisfy T(z)=z+λ for some common λ, by comparing their row-plus-column corrections. This λ is also an integer combination of the logs. In each coordinate choose active row i and input h, so zⱼ+λ=zₕ+aᵢₕ−aᵢⱼ. Sum on any simple cycle of the map j↦h, of length q. This expresses qλ as an integer combination in which each log has coefficient −1, 0 or 1, since each column occurs just once on either side. If q>1, independence forces all coefficients to vanish by divisibility by q. If q=1 the difference cancels directly. Thus λ=0. The next row and column passes using the fixed offsets give a simultaneous residual. In particular, for disjoint intervals and rationally independent logs, the eventual period is at least two.

For all ranks the period is at most binom(s,⌊s/2⌋) with s=min(m,n). Indeed T−λ is order preserving and commutes with uniform translation, so the topical-map period theorem applies to its eventual cycle. The row offsets also evolve under the composition in the opposite order on m coordinates, with the same properties and drift. Either sequence determines the normalized matrices up to uniform drift. The maximum for general interior ranks remains open between that bound and the matrix constructions. [Lemmens and Scheutzow](https://doi.org/10.1017/S0143385704000665) · [Interior-rank periods](interior-periods.md)

## The sharp period for row maximum and column minimum

In this case T is max-plus matrix multiplication with

    M_jh = max_i (a_ih−a_ij),       T_j(z) = max_h (M_jh+z_h).

The row variables separately evolve by a max-plus matrix with m states, since r_i(T(z))=max_b [max_j(a_ij−a_bj)+r_b(z)]. All entries are finite, so both dynamics obey the irreducible max-plus cyclicity theorem. The period up to uniform drift divides the least common multiple of the cyclicities of the strongly connected components of the critical graph. Each component's cyclicity is at most its number of vertices. Their least common multiple is at most g(s), the greatest order of a permutation of s letters, in dimension s. The full residual after a pass is determined by the incoming row vector modulo constants; it is also determined by the incoming column vector modulo constants. Thus its eventual period is at most g(min(m,n)). [Sergeev on the cyclicity theorem](https://research.birmingham.ac.uk/en/publications/max-algebraic-powers-of-irreducible-matrices-in-the-periodic-regim/)

This bound is attained. Take a maximizing permutation on min(m,n) letters, discard its fixed points, and use the Latin construction on the remaining letters, choosing row maximum and column minimum. Duplicate rows or columns until the target dimensions are reached. Duplicates leave minimum and maximum unchanged and follow their originals throughout. For min(m,n)=1 the matrix stabilizes in one pass. In particular a 12 by 9 table can have exact period 20.

**Optimization meaning.** Let λ be the maximum cycle mean of M. The maximum row spread after adding z equals max_j (T_j(z)−z_j). Its minimum over z is λ: the inequalities M_jh+z_h ≤ z_j+t imply t bounds every cycle mean. At t=λ the difference constraints are feasible, since after subtracting λ there is no positive cycle and maximum path weights are finite. Centering each row then gives minimum possible uniform absolute log error λ/2 for approximation by row-plus-column effects. This is the log-Chebyshev positive rank-one approximation problem. The scalar λ is the asymptotic growth per iteration of the cumulative column offsets, even when the normalized matrices have a long period. Tropical solutions of the approximation problem are established. [Krivulin and Romanova on tropical rank-one approximation](https://pureportal.spbu.ru/en/publications/rankone-approximation-of-positive-matrices-based-on-methods-of-tropical-mathematics%2822d1cfd6-44dc-43b1-96a5-b443552061f7%29.html)

## Row sum and column maximum maximize a worst-column share

For a positive A and row ℓᵖ normalization with 1 ≤ p < ∞, write B_ij=A_ijᵖ, and let u be the vector of cumulative column multipliers raised to power p. Column maximum normalization gives the direct recurrence

    F_j(u) = min_i (B_i·u)/B_ij.

There is a unique fixed ray F(u*)=λu*. All positive initializations converge to it projectively at a geometric rate. To see this, take logs and normalize the first coordinate to zero. The map has bounded range there, since the ratios F_j/F_h lie between the extreme ratios B_ih/B_ij. On a compact box containing this range, the log of each positive linear form has gradient a probability vector all of whose coordinates exceed a common ε>0. Along a segment the minimum of the finitely many log forms is absolutely continuous, and its derivative almost everywhere comes from an active form. Each output difference is thus a weighted average of the input differences with each weight at least ε. The oscillation of the output differences is at most (1−nε) times the input oscillation. The contraction principle gives the claim. The normalized matrices at each full pass converge as well, since uniform scale cancels.

Think of a row as assigning column j the share B_ij u_j/(B_i·u). Column j's largest share is u_j/F_j(u). At u*, every column's largest share equals 1/λ. This maximizes the smallest of those best shares over u>0. Indeed monotonicity and homogeneity give max_j F_j(u)/u_j ≥ λ, by comparing u to its largest rescaling of u* lying below it. Alternatively, select one witnessing row σ(j) for each column to form the ordinary positive matrix M^σ_jh=B_{σ(j)h}/B_{σ(j)j}. Every such matrix sends u* to at least λu*, and selecting minimizing rows attains equality. Thus λ=min_σ ρ(M^σ), a Perron-root optimization for a family with independently selected rows. For A=((2,1),(1,8)) and p=1, u*=(2,1) gives best share 4/5 in both columns. The row sums of the limiting full-pass matrix equal 5/4 and its column maxima equal one. [Blondel and Nesterov on independent row uncertainty](https://perso.uclouvain.be/vincent.blondel/publications/09BN.pdf) · [Cvetković and Protasov on optimizing the Perron eigenvalue](https://arxiv.org/abs/1807.05099)

## Evidence and remaining scope

Run `python3 -B algorithm-first/normalization/check.py` from the project root. The checker uses literal complete passes and checks all 1,002 combinations of derangements and distinct ranks in dimensions two through five. It tests 2,916 compatible rectangular inputs, 1,536 equal-rank square inputs, the 101-pass example, the period-20 example and the exact sum/max shares. The separate register checker runs all 511 literal matrix updates. The independent review reports 223,090 exhaustive tied tables, additional irrational inputs and 8,952 Latin constructions. [Review](../REVIEW.md) · [Register checker](interior_periods.py) [Checker](check.py)

The Boolean-register realization at ranks (4,2), the Latin realization for every unequal rank pair and the sharp extremal period for max/min are specific novelty candidates. The finite convergence proof for compatible ranks has close low-median antecedents. The periods of min/max maps, the tropical approximation objective, and the Perron variational theory already have substantial literatures. I found no precise earlier statement of the rank-pair dichotomy in the sources examined. No exhaustive priority claim follows from those searches.

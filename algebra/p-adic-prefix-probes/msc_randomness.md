# How many prefix probes identify a 2-adic point?

**MSC seed.** Algorithmic randomness and dimension (03D32), Hilbert schemes (14C05), local cohomology (14B15), and measures on topological spaces (28C15).

An instrument that reports the local intersection length with a chosen section can identify an \(n\)-bit point in at most \(n\) successive probes. A list of probes fixed in advance needs \(2^{n-1}\) probes for guaranteed identification. Under Haar measure an explicit formula gives the best probability of identification at every fixed-list budget. The Hilbert scheme and local cohomology give an arithmetic model for ordinary binary prefix queries.

## The instrument

Let \(R=\mathbb Z_2\) and take the chart of the Hilbert scheme of one point on the affine line over \(R\). Its sections are the points \(a\in R\), represented by the ideal \((x-a)\) in \(R[x]\). Indeed, a rank-one finite locally free quotient algebra of the polynomial ring is the base algebra, with the class of \(x\) specifying the section.

The scheme-theoretic intersection of the sections at \(a\) and \(q\), truncated modulo \(2^n\), has coordinate ring \(R/(2^n,a-q)\). Declare its length over \(R\) to be the answer \(D_n(a,q)\). There is also a local cohomology realization that works uniformly when the sections coincide. The one-element localization complex gives \(H^1_{(2)}(R)=\mathbb Q_2/R\). Then
\[
 D_n(a,q)
 =\operatorname{length}_R\bigl\{z\in H^1_{(2)}(R):2^nz=(a-q)z=0\bigr\}
 =\min\{n,v_2(a-q)\}.
\]
For the last equality, write \((2^n,a-q)=(2^k)\). The simultaneous kernel is \(2^{-k}R/R\), of length \(k\). Thus \(D_n\) reports the common prefix length in the low-to-high binary digits of \(a\bmod 2^n\) and \(q\bmod 2^n\). On \(\mathbb Z_2\) the normalized Haar probability measure gives each \(d\)-bit prefix mass \(2^{-d}\). [The Stacks Project, local cohomology](https://stacks.math.columbia.edu/tag/0952)

## An exact bound for probes fixed in advance

For \(1\le m\le 2^n\), the optimal probability of identifying all \(n\) bits using \(m\) predetermined probes and a uniformly distributed point is
\[
 2^{-n}\left(1+\sum_{d=0}^{n-1}\min(2^d,m)\right).
\]

To prove it, insert the \(m\) distinct probe words into the binary prefix tree. Call a node occupied if it is on a root-to-probe path. The transcript is constant on an unoccupied child subtree of an occupied node. These subtrees and the occupied leaves are precisely the transcript cells. In fact, a transcript either agrees with a probe at all \(n\) bits or has a maximum agreement length \(d<n\). Any probe reaching this maximum specifies the first \(d\) bits, and the next bit must be the other binary digit. There is no probe in the subtree so specified. This reads off the cell directly from the transcript.

Of the occupied internal nodes, \(m-1\) have two occupied children. This follows by counting tree edges by their parents. Each other occupied internal node contributes one unoccupied child subtree. Thus the number of cells is one plus the number of occupied internal nodes. At depth \(d\) there can be at most \(\min(2^d,m)\) occupied nodes. All bounds are attained together by choosing the probes \(q=0,\ldots,m-1\), whose depth-\(d\) prefixes are exactly their residues modulo \(2^d\). Each prescribed transcript lets the decoder guess one leaf correctly, so its contribution to the success probability is \(2^{-n}\).

In particular, perfect decoding begins at \(m=2^{n-1}\). If \(m=\lfloor 2^{rn}\rfloor\) for fixed \(0<r<1\), optimal success is \(2^{-(1-r)n+O(\log n)}\). Repeated probes do not increase the number of cells.

## Probes chosen from previous answers

An adaptive probe can match the prefix already determined. If the answer is below \(n\), it extends that prefix through the first mismatching digit. If the answer is \(n\), the point is identified. An adversary can always choose the opposite value of the first undetermined digit of a useful probe. Each probe then fixes at most one new bit, so after \(n-1\) probes at least one bit remains free.

For Haar measure, the remaining bits are always fair and independent conditional on the transcript. Given \(k\) undetermined bits, a useful probe yields an agreement of \(j<k\) more bits with probability \(2^{-j-1}\) and leaves \(k-j-1\) bits undetermined. Every useful probe gives this same distribution and leaves the unfixed bits fair. A probe outside the known prefix has a predetermined answer, so spending a probe there cannot improve the strategy. Consequently the optimal expected costs satisfy \(E_0=0\) and
\[
 E_k=1+\sum_{j=0}^{k-1}2^{-j-1}E_{k-j-1}\qquad(k\ge1).
\]
Subtracting the recurrence for \(E_{k-1}\) from twice the recurrence for \(E_k\), or comparing \(E_{k+1}\) to \(E_k\), gives \(E_k=(k+1)/2\) for \(k\ge1\).

## Information density of the record

Suppose a fixed computable schedule chooses at most \(2^{rn}\) nonadaptive probes at precision \(n\), with \(0\le r\le1\). Let \(T_n(a)\) be the ordered transcript, in any fixed computable encoding, and \(K\) prefix-free Kolmogorov complexity. Given \(n\), enumerate the schedule and its possible transcripts and describe the observed one by its rank. The cell count in the fixed-list bound gives at most \(1+n2^{rn}\) possible transcripts, so
\[
 K(T_n(a))\le rn+O(\log n).
\]
For computable \(r\) this bound is attained up to \(O(\log n)\) on every Haar–Martin-Löf-random point. Choose a computable integer \(k_n\in[0,n]\) with \(rn-O(1)\le k_n\le rn\), and probe \(q=0,\ldots,2^{k_n}-1\). For example, compute a rational lower approximation to \(rn\) with error at most \(1\), take its floor, and clamp to \([0,n]\). The transcript identifies the first \(k_n\) bits, since exactly one probe agrees for at least that long. Prefixes of a Martin-Löf-random binary sequence have complexity at least their length minus a constant. Thus the maximum asymptotic density of transcript information, normalized by the precision of the original point, is \(r\). This uses the same scale of prefix information as constructive dimension. [Mayordomo, *A Kolmogorov complexity characterization of constructive Hausdorff dimension*](https://eccc.weizmann.ac.il/eccc-reports/2001/TR01-059/index.html)

The finite formula and the adaptive separation come from the binary prefix tree. The local cohomology computation supplies a geometric source for that query rule. In this example the higher-dimensional Hilbert scheme and its singular strata play no role.

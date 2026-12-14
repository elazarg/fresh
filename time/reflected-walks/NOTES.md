# What is fixed when a finite clock runs backward?

Suppose a directed clock has exactly one walk of length \(k\) from any state to any specified state, including itself. An involution \(R\) reverses arrows, so \(x\to y\) exactly when \(Ry\to Rx\). For even \(k\), **every state has a canonical address consisting of two states fixed by \(R\)**. At odd \(k\), the addresses move to the arrows. With three exits per vertex and a three-tick clock, exactly 3, 5, 7 or 9 of its 27 states can be fixed. All four possibilities occur.

## The midpoint theorem (proved)

Take a finite nonempty directed graph, with loops allowed and at most one arrow per ordered pair. Write \(A\) for its adjacency matrix. The walk condition is \(A^k=J\), the all-ones matrix, for some \(k\ge1\). Since \(AJ=JA\), every row and column sums to the same integer \(d\), and counting walks from one vertex gives \(n=d^k\). Choosing uniformly among the \(d\) exits forgets the starting point exactly at tick \(k\). For \(d>1\), fewer ticks have fewer than \(n\) possible walks from a given start.

**Even time.** Let \(k=2h\), \(F=\{z:Rz=z\}\), and let \(c(x)\) be the midpoint of the unique walk of length \(2h\) from \(x\) to \(Rx\). Reflecting the walk fixes it by uniqueness, so \(c(x)\in F\). In fact \(c(x)\) is the only fixed state reachable from \(x\) in exactly \(h\) steps. Reflect any half-walk to such a state and append its reflection to get the unique full walk. This also proves uniqueness of the half-walk.

Now take any \(a,b\in F\). The unique walk from \(a\) to \(b\) of length \(2h\) has midpoint \(x\). Its second half gives \(c(x)=b\). Reflecting its first half gives \(c(Rx)=a\). Conversely, these two half-walks reconstruct that unique midpoint. Thus
\[
  x\longmapsto (c(Rx),c(x))\quad\text{is a bijection }V\longrightarrow F\times F.
\]
Reversal interchanges the coordinates. In particular \(|F|=d^h\), and every state has exactly one fixed state \(h\) steps upstream and one \(h\) steps downstream.

**Odd time.** For \(k=2h+1\), apply the theorem to the line digraph. Its vertices are the arrows of the original graph, with \(e\to f\) when the head of \(e\) equals the tail of \(f\). A length-\((k+1)\) walk from arrow \(e\) to arrow \(f\) amounts to the unique length-\(k\) walk from the head of \(e\) to the tail of \(f\). The induced reversal takes \((x,y)\) to \((Ry,Rx)\). Consequently **exactly \(d^{h+1}\) arrows have the form \(x\to Rx\)**, and each arrow has a unique ordered pair of these fixed arrows as its address.

Write \(f\) for the number of fixed *vertices* at odd time. Then
\[
 (d\bmod 2)d^h\ \le f\le d^{h+1},\qquad f\equiv d^{2h+1}\pmod 2 .
\]
For the upper bound every pair admits at most one length-\((k-1)\) walk, since appending one common edge would produce two length-\(k\) walks. Each fixed vertex is the center of \(d^h\) reflected walks of length \(2h\), at most one per start. For the lower bound, each start admits exactly \(d\) walks of length \(k+1\) to its reversal since \(A^{k+1}=dJ\). Reflection pairs the walks except those with matching halves. For odd \(d\) there is at least one matching walk per start, hence \(f d^{h+1}\ge d^{2h+1}\). The congruence counts two-element orbits on vertices. Both endpoints of the interval are sharp. On words of length \(2h+1\), shift left and append any letter. Reverse the word and apply a fixed involution to each letter. If that involution fixes \(s\) letters, exactly \(s d^h\) words are fixed, by freely choosing the first half and a fixed middle letter.

## Removing or adding two fixed states at a time (proved)

Word reversal with a letter involution always fixes a multiple of \(d^h\) vertices at odd time \(2h+1\). A change to two arrows breaks this divisibility. For example a ternary five-tick clock has 243 states and can fix exactly 25 of them. The two letter-involution counts are 9 and 27.

More generally, for every \(d\ge3,\ h\ge1\) put
\[
 t_{\max}=(d-1)^{h-1}\lfloor (d-1)/2\rfloor .
\]
Every value \(d^{h+1}-2t\), \(0\le t\le t_{\max}\), occurs. For odd \(d\), every value \(d^h+2t\) in the same range also occurs. The ternary three-tick bounds and parity allow precisely \(3,5,7,9\), and these constructions attain all four.

**The switch.** Start on words of length \(2h\), shifting left and appending any letter. Write \(A\) for this adjacency matrix. Choose a marker letter \(c\). For the upper construction let the letter involution \(\tau\) be the identity. For the lower construction let \(\tau\) fix \(c\) and pair all remaining letters. Write \(R\) for reversal followed by \(\tau\), acting on words of any length. For each word \(W\) of length \(h-1\) avoiding \(c\) and each non-marker letter \(i\), form
\[
                 w_i=c\, W\, i\, R(W).
\]
For a fixed \(W\), the arrow \(w_i\to Rw_j\) is present exactly when \(i=\tau(j)\), by comparing the overlap of length \(2h-1\). In the upper construction group the non-marker letters into arbitrary disjoint pairs, leaving one unused if necessary. In the lower construction use the two-element orbits of \(\tau\). For each pair \(i,j\), interchange the two destinations \(Rw_i,Rw_j\). This removes two fixed arrows in the upper construction and adds two in the lower construction. Distinct choices of \(W\) and letter pair use disjoint sources and disjoint destinations. We may make any \(t\) switches.

**Why every endpoint count survives.** A switch adds a signed rank-one matrix \(\pm uv^T\), where \(u=e_{w_i}-e_{w_j}\) and \(v=e_{Rw_i}-e_{Rw_j}\). Since \(w_i,w_j\) share their prefix of length \(h\), \(A^h u=0\). Indeed a walk of length \(h\) to a given destination is determined by appending its last \(h\) letters and exists precisely when its first \(h\) letters match the starting suffix. By reversal \(v^TA^h=0\).

For *any* two chosen switches, including a repeated one, \(v_1^T A^r u_2=0\) for every \(r\ge0\). For \(r\ge h\) use \(A^h u_2=0\). For \(r<h\) there are no walks of length \(r\) from any reversed source to any original source. The overlapping suffix of a reversed source ends in the marker \(c\). The overlapping prefix of an original source ends at position \(2h-r\ge h+1\), where its letter differs from \(c\).

Write \(B\) for the switched matrix. Expand \(B^{2h}\) as an ordered product. Every term using at least two perturbations vanishes by the preceding identity. A single-perturbation term is a signed \(A^a uv^T A^b\) with \(a+b=2h-1\), so one exponent is at least \(h\) and it too vanishes. Hence \(B^{2h}=A^{2h}=J\). Each switch preserves \(R\) and the in- and out-degrees. Passing to the line graph converts the fixed arrows to fixed vertices at time \(2h+1\). Initially these arrows encode \(R\)-invariant words of length \(2h+1\), numbering \(d^{h+1}\) or \(d^h\) respectively. This proves the claimed ranges.

## The entire ternary five-tick spectrum (proved)

Every odd number from 9 through 27 occurs. The constructions above give \(9,11,13\) and \(23,25,27\). Taking the line graph twice multiplies the fixed count by \(d\), since a reflected two-edge walk has a fixed midpoint and \(d\) choices of its first edge. Thus the three-tick examples also give 15 and 21.

Two explicit switches supply 17 and 19. Build the nine-state two-tick ternary clock with the single switch above, using \(c=2\) and letter pair \(0,1\). Number its two-letter words \(ij\) by \(3i+j\). Pass to its second line graph, the four-tick clock whose states are triples of consecutive base vertices. In each row below interchange the destinations \(Rx,Ry\) at the two indicated sources \(x,y\). The last column counts fixed arrows in this four-tick clock.

| Base construction | \(x\) | \(y\) | \(Rx\) | \(Ry\) | Before and after |
|---|---|---|---|---|---|
| Lower | \((1,3,0)\) | \((1,4,3)\) | \((4,3,1)\) | \((3,0,1)\) | \(15\to17\) |
| Upper | \((0,1,3)\) | \((0,2,6)\) | \((1,3,0)\) | \((2,6,0)\) | \(21\to19\) |

For a direct check, two triples are adjacent exactly when the last two vertices of the first match the first two of the second. The lower row starts with the crossed arrows and the upper row with the uncrossed arrows. Write \(C\) for the four-tick matrix. The shared first vertex in each pair \(x,y\) gives \(C^2 u=0\) for \(u=e_x-e_y\), since appending two vertices to a triple leaves only its last vertex. Reversal gives \(v^T C^2=0\) for \(v=e_{Rx}-e_{Ry}\). The displayed triples give \(v^T u=0\) and \(v^T C u=0\) by equality and two-vertex overlap respectively. The preceding ordered-product proof with \(h=2\) now gives \((C\pm uv^T)^4=J\). Taking one final line graph proves the two remaining vertex counts.

**Open here.** For odd time \(2h+1\) and arbitrary degree \(d\), does every integer of the required parity between the two sharp endpoints occur?

The underlying walk condition belongs to the established literature on unique path property digraphs. At length two these are the graphs of central groupoids. The antecedents below describe the graph class and its constructions. Priority of the midpoint and switched fixed-count statements remains unverified. [Etzion, *Graphs with the unique path property*](https://doi.org/10.1002/jgt.23007) · [Curtis, Drew, Li and Pragel, *Central Groupoids, Central Digraphs, and Zero-One Matrices Satisfying A² = J*](https://coral.ise.lehigh.edu/frankecurtis/files/papers/CurtDrewLiPrag04.pdf)

From the workspace root run `python3 -B time/reflected-walks/check.py`. It computes walk counts from every start and independently reconstructs the midpoint addresses.

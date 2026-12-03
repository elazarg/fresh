# N08. Unbounded transition price for noncongruent layouts

For each integer \(m\ge 4\), there are two non-dihedrally-equivalent layouts on \(5^{2m}\) holes, with \(k=m^2\) pegs and the same shadow, whose transition price is at least \(k-1-m=k-1-\sqrt{k}\). This is the exact minimum charge for a first move from either layout. A first move affects only \(k-1\) pairs, so this bound is within \(\sqrt{k}\) of the maximum possible first-move charge.

## Two layouts with the same shadow

Work in \(\mathbb Z^{2m}\), with standard basis \(e_0,\ldots,e_{m-1},f_0,\ldots,f_{m-1}\). Write \(A=\{e_i\}\), \(B=\{f_j\}\), \(P=A+B\) and \(Q=A-B\). Encode vectors as holes using
\[
 \phi(e_i)=5^i,\qquad \phi(f_j)=5^{m+j}
 \quad\text{in }\mathbb Z/(5^{2m}).
\]
If \(v\) has all coordinates in \([-4,4]\) and \(\phi(v)=0\), then \(v=0\). Indeed, the least-indexed nonzero coordinate would have to be divisible by \(5\). In particular each layout has \(m^2\) distinct holes. All vector relations recovered from cyclic equalities below use this bounded-coordinate fact.

The ordered differences of \(P\), with multiplicity, have the form
\[
 (e_i-e_{i'})+(f_j-f_{j'}).
\]
For \(Q\), the second summand changes sign, which has the same effect as interchanging \(j,j'\). Hence the ordered difference multisets agree after encoding. For a nonzero residue \(r\) represented in \(\{1,\ldots,5^{2m}-1\}\), send \(r\) to its circular distance \(\min(r,5^{2m}-r)\). Each unordered pair contributes two ordered differences, so summing these counts and dividing by two gives the shadow.

If the layouts were dihedrally equivalent, their equivalence would have the form \(z\mapsto t+\varepsilon z\) with \(\varepsilon\in\{1,-1\}\). Choose \(p_0\in P\) and its matched \(q_0\in Q\). For each matched \(p,q\), the equality \(\phi(q-q_0-\varepsilon(p-p_0))=0\) lifts to a vector equality. Thus \(Q=q_0-\varepsilon p_0+\varepsilon P\) in \(\mathbb Z^{2m}\). Project onto the \(f\)-block when \(\varepsilon=1\), or the \(e\)-block when \(\varepsilon=-1\). Either projection would make the positive coordinate basis in a block a translate of its negative. Each coordinate's values force the translation from the positive to the negative basis to have every entry \(-1\). The translated vectors would then have coordinate sum \(1-m\), while the negative basis vectors have sum \(-1\). These sums differ for \(m\ge3\).

## Counting cancellations in the first move

Start with \(\phi(P)\). Move the peg at \(\phi(x)\) to a vacant hole \(z\). The unchanged pairs cancel when subtracting the original histogram. Write \(R_d\) and \(I_d\) for the removed and inserted pair counts at distance \(d\). Both sum to \(k-1\), so the charge is
\[
 \tfrac12\sum_d |I_d-R_d|=k-1-\sum_d\min(I_d,R_d).
\]
A cancellation uses an inserted pair indexed by \(y\in P\setminus\{x\}\) and a removed pair indexed by \(y'\in P\setminus\{x\}\). Their distances agree precisely when
\[
 z-\phi(y)=\pm\phi(x-y').
\]
The two signs give the following bounds.

- With the plus sign, \(z-\phi(x)=\phi(y-y')\). If there is a solution, all solutions have the same vector difference by the bounded-coordinate fact. This difference is nonzero because \(z\) is vacant. In a block where it is nonzero, it determines both basis indices. The other block gives at most \(m\) choices for \(y\).
- With the minus sign, \(z+\phi(x)=\phi(y+y')\). If there is a solution, all solutions have the same vector sum. Each block determines an unordered pair of basis indices, so there are at most four choices for \(y\).

The two signs cannot both occur for a vacant \(z\). If a plus match exists, put \(w=x+y-y'\), so \(\phi(w)=z\). The coordinates of \(w\) sum to one in each block. If all were nonnegative, \(w\) would belong to \(P\), contrary to vacancy. At a negative coordinate of \(w\) the corresponding coordinate of \(x\) is zero. Hence \(w+x\) still has a negative coordinate. A minus match would imply \(\phi(w+x)=\phi(u+u')\) for \(u,u'\in P\setminus\{x\}\). This lifts to the impossible equality \(w+x=u+u'\).

Consequently at most \(\max(m,4)=m\) inserted pairs can cancel with removed pairs, regardless of distance multiplicities. To attain \(m\) matches, choose \(x=e_h+f_c\) and let \(z=\phi(x+e_i-e_j)\) with \(h,i,j\) distinct. This hole is vacant, since the vector has a negative coordinate and equality with a peg would lift. Pair each \(y=e_i+f_b\) with \(y'=e_j+f_b\), for all \(m\) choices of \(b\). These are distinct inserted and removed pairs, so they certify \(m\) cancellations even if counts repeat.

It follows that the cheapest first move costs \(k-1-m\). The same proof applies to \(\phi(Q)\) by using the signed basis \(e_i,-f_j\) throughout the first-move argument. Every route between the layouts begins with a move, so its peak charge is at least \(k-1-\sqrt{k}\).

## Twelve-hole example

The free moves from the starting layout produce this four-cycle:
\[
 \{0,1,4,6\}\ \longrightarrow\ \{0,4,6,7\}\
 \longrightarrow\ \{0,6,7,10\}\ \longrightarrow\
 \{0,1,6,10\}\ \longrightarrow\ \{0,1,4,6\}.
\]
Checking each occupied peg against each vacant hole in these four layouts gives just the two displayed neighbors per layout. Thus the target \(\{0,1,3,7\}\) is unreachable for free. Along the route in N08 the intermediate layout has an extra distance three and lacks distance four, so the price is exactly one. The companion script checks both the component and the first-move bound for \(m=4,5\).

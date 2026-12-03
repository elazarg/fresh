# Rectangular strip collisions for integer cycle products

For any integers \(P>1\) and \(k\ge a\ge1\), \(m\ge2\), the pair
\[
\left(P,\ P^k\bigl(1+P^a+\cdots+P^{(m-1)a}\bigr)\right)
\]
is nonfaithful. The products are multiplicatively independent. This family includes pairs such as \((4,84)\) that the existing counting inequality cannot detect at any block size.

## A criterion from two rectangles

Write \(R_j(z)=1+z+\cdots+z^{j-1}\). By the [full-sweep reduction](lattice-faithfulness.md#ferrers-diagrams-and-symmetry), equal weights of distinct finite Ferrers diagrams give a collision for the joined triangles. The weight of cell \((i,t)\) is \(P^iQ^t\).

Take positive integers \(a,b,c,d,k,h\) with \(k\ge a\) and \(h\ge d\). Start with the common rectangle of width \(k\) and height \(h\). In one diagram add a rectangle of width \(a\) and height \(b\) at \((0,h)\). In the other add a rectangle of width \(c\) and height \(d\) at \((k,0)\). The bounds on \(k,h\) make both augmented sets order ideals. The added cells have weights \(Q^hR_a(P)R_b(Q)\) and \(P^kR_c(P)R_d(Q)\), respectively. Thus a sufficient condition for a collision is
\[
Q^hR_a(P)R_b(Q)=P^kR_c(P)R_d(Q),
\qquad k\ge a,\quad h\ge d.
\]
The associated full-sweep count lists, in chronological order, are
\[
(0^{[c]},h^{[k-a]},(h+b)^{[a]})
\qquad\text{and}\qquad
(d^{[c]},h^{[k]}),
\]
where \(x^{[j]}\) denotes \(j\) copies of \(x\). Both downstream runs can end at sweep count \(h+b\). Applying the [final common upstream sweep](INTEGER-PRODUCT-TEST.md#necessity-and-sufficiency) gives equal update matrices and distinct formal terms.

Set \(b=d=1\) and \(c=ma\). Factoring \(R_{ma}(P)=R_a(P)R_m(P^a)\) reduces the condition to \(Q^h=P^kR_m(P^a)\). Taking \(h=1\) proves the stated family. Since \(R_m(P^a)>1\) and \(R_m(P^a)\equiv1\pmod P\), some prime divides \(Q\) but does not divide \(P\). This proves multiplicative independence. Transposing the two diagrams also gives collisions with the products exchanged.

## Pairs outside the counting inequality

Let \(P\ge4\), \(Q=P^k L\), and \(L=R_m(P^a)\). Suppose \(L\ge 2^{2k+2}\). The divisor used in the [counting inequality](INTEGER-PRODUCT-TEST.md#a-sufficient-inequality-for-collisions) is \(D=\gcd(P^r,Q^s)=P^{\min(r,ks)}\). For every choice of positive block counts \(r,s\),
\[
\frac{\max(P^r,Q^s)}{D}\ge \max\{P^{r-ks},L^s\}.
\]
If \(r\le(2k+1)s\), then \(L^s\ge 2^{r+s}\). If \(r\ge(2k+1)s\), then \(P^{r-ks}\ge 2^{2(r-ks)}\ge 2^{r+s}\). In both cases the normalized maximum is at least \(\binom{r+s}{r}\), so the strict counting inequality fails. Applying that inequality to powers \((P^u,Q^v)\) cannot help here either. The normalized maximum for block counts \((r,s)\) at the powers is the same as for counts \((ur,vs)\) at the original pair, and \(\binom{r+s}{r}\le\binom{ur+vs}{ur}\).

For every \(P\ge4\) and \(k\ge1\), set \(a=k\) and \(m=3\). Then \(L=1+P^k+P^{2k}>2^{2k+2}\), so this gives an infinite subfamily outside counting. At \((P,Q)=(4,84)\), the four-entry sweep lists \((0,0,0,2)\) and \((1,1,1,1)\) both give scalar sum \(7140\). Their diagram weights are \(1+84=1+4+16+64\).

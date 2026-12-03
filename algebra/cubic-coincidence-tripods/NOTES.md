# Pairwise crystal alignments determine the joint index in three dimensions

Place several rationally rotated copies of the same integer lattice at one origin. The coincidence index of two frames is the index of their joint lattice in either frame. Does the full table of two-frame indices determine the index when all frames must align? In three dimensions it determines even the invariant factors of the quotient seen from any one frame. In four dimensions three arrays already give a counterexample. Both triples below have pair indices \(81,81,81\), while their joint indices are \(81\) and \(729\).

## The cubic formula

Write \(\Gamma_i=R_i\mathbb Z^3\) for finitely many \(R_i\in SO(3,\mathbb Q)\), and set
\[
 \Sigma_{ij}=[\Gamma_i:\Gamma_i\cap\Gamma_j],
 \qquad
 \Sigma_*=[\Gamma_0:\bigcap_i\Gamma_i].
\]
All frames have covolume one, so either member works in the definition of \(\Sigma_{ij}\), and any frame works for \(\Sigma_*\). Repeated labels are allowed in the formula
\[
 \boxed{\quad
 \Sigma_*^2=\operatorname{lcm}_{i,j,k}\bigl(\Sigma_{ij}\Sigma_{jk}\Sigma_{ki}\bigr).
 \quad}
 \tag{1}
\]

There is a quotient-group refinement. For a prime \(p\), put \(d(i,j)=v_p(\Sigma_{ij})\), and \(\tau(i,j,k)=(d(i,j)+d(j,k)+d(k,i))/2\). Let \(t_1\ge t_2\ge t_3\ge0\) be the exponents of the cyclic factors of the \(p\)-primary part of \(\Gamma_0/(\bigcap_i\Gamma_i)\), including zero exponents. Then
\[
 \begin{aligned}
 t_1 &=\max_i d(0,i),\\
 t_1+t_2 &=\max_{i,j}\tau(0,i,j),\\
 t_1+t_2+t_3 &=\max_{i,j,k}\tau(i,j,k).
 \end{aligned}
 \tag{2}
\]
All exponents at \(p=2\) vanish. For odd primes, \(d(i,j)\) is a distance between vertices of a tree and \(\tau\) is the number of edges spanning the three named vertices. The largest tripod can be witnessed by different frames at different primes.

For a small example, let \(R(q)\) denote pure quaternion conjugation by \(q\). Use \(\Gamma_0=\mathbb Z^3\), \(\Gamma_1=R(1+\mathbf i+\mathbf j)^2\mathbb Z^3\), \(\Gamma_2=R(1+\mathbf i-\mathbf j)\mathbb Z^3\), and \(\Gamma_3=R(1-\mathbf i+\mathbf j)\mathbb Z^3\). Their pair table and the resulting invariant factors are
\[
 (\Sigma_{ij})_{i,j=0}^3=
 \begin{pmatrix}1&9&3&3\\9&1&27&27\\3&27&1&9\\3&27&9&1\end{pmatrix},
 \qquad
 (t_1,t_2,t_3)=(2,1,1)\quad(p=3).
\]
Thus the joint index is \(81\). One integer basis for the intersection is given by the columns of \(\left(\begin{smallmatrix}3&0&0\\0&3&0\\-3&-6&9\end{smallmatrix}\right)\). These values are also checked directly by integer normal forms.

## Local lattices on a tree

Identify \(\mathbb Q^3\) with pure Hamilton quaternions. Every rational orientation-preserving rotation is conjugation by a nonzero rational quaternion. For example, a reflection in the plane normal to a rational vector \(u\) is minus conjugation by the pure quaternion \(u\). The rational reflection decomposition of an orientation-preserving orthogonal map gives an even number of such factors. [Baake on rational quaternion rotations and cubic coincidences](https://arxiv.org/abs/math/0605222)

For odd \(p\), the integer quaternion algebra after extension to \(\mathbb Z_p\) is \(M_2(\mathbb Z_p)\). Concretely pick \(a,b\in\mathbb Z_p\) with \(a^2+b^2=-1\). There is a solution modulo \(p\), since the sets of squares and of \(-1\) minus squares each contain \((p+1)/2\) residues. At least one of \(a,b\) is a unit, so the solution lifts. Map the quaternion generators to
\[
 \mathbf i\mapsto\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 \mathbf j\mapsto\begin{pmatrix}a&b\\ b&-a\end{pmatrix}.
\]
They anticommute and square to \(-I\). Together with \(I\) and their product they form an integral basis because \(2\) and \(a^2+b^2\) are units. The pure quaternions give the trace-zero lattice.

The vertices of the Bruhat–Tits tree of \(\operatorname{PGL}_2(\mathbb Q_p)\) are homothety classes of rank-two \(\mathbb Z_p\)-lattices \(L\). Its edges join classes with representatives \(pL\subsetneq L'\subsetneq L\). Elementary divisors identify the distance between \([\mathbb Z_p^2]\) and \([\mathbb Z_p u+p^r\mathbb Z_p v]\) as \(r\), for any integral basis \(u,v\). A rational rotation by quaternion \(q\) therefore gives the vertex \([q\mathbb Z_p^2]\) and the rank-three lattice
\[
 V_L=\operatorname{End}_{\mathbb Z_p}(L)\cap\mathfrak {sl}_2(\mathbb Q_p).
\]
These lattices are self-dual for \(\operatorname{tr}(XY)\), since \(2\) is a unit and the standard basis \(H=\operatorname{diag}(1,-1),E=E_{12},F=E_{21}\) has unimodular Gram matrix. The trace pairing is conjugation invariant. [Voight, *Quaternion Algebras*, §23.5](https://jvoight.github.io/quat/quat-book-v0.9.14.pdf)

In the relative basis \(u,v\), the trace-zero lattice at distance \(r\) is spanned by \(H,p^{-r}E,p^rF\). Its intersection with the root lattice thus has index \(p^r\). This proves \(d(i,j)\) equals the claimed tree distance. The same basis describes the entire path by the intermediate exponents \(0,\ldots,r\). Hence any matrix integral in the trace-zero lattices at both ends is integral along the entire path.

At \(2\), every column of a rational orthogonal three-by-three matrix has integral \(2\)-adic entries. Otherwise clearing its largest denominator power of two gives a primitive triple whose sum of squares is divisible by four. Squares modulo four are zero or one, so all three entries would have to be even. Applying this to the transpose also proves that the matrix preserves \(\mathbb Z_2^3\).

## Tripods give the index

For three vertices with median \(m\), let the arm lengths from \(m\) be \(r_1,r_2,r_3\). If the three lie on a path, the two extremes determine the intersection by the path property. Its index exponent is their distance, which is the sum of the arms even when a label repeats.

For a genuine tripod, choose the median's rank-two lattice as the base and write \(V_m\) for its trace-zero lattice. The intersection at the three leaves is contained in \(V_m\) by the path property. Its dual is the sum of the three leaf lattices and therefore contains \(V_m\). Relative to \(V_m\), a leaf at distance \(r_i\) contributes a single enlarged direction \(p^{-r_i}E_i\), where \(E_i\) is a primitive nilpotent mapping into and killing the line of that ray's first edge. The other two relative basis vectors are integral. Thus the sum is \(V_m+\sum_i\mathbb Z_p p^{-r_i}E_i\).

For a primitive line vector \(u=(x,y)\), one may take \(E_u=u(-y,x)\); its coordinates in \(E,H,F\) are \((x^2,-xy,-y^2)\). Three such vectors from distinct lines in \(\mathbb F_p^2\) are independent. To see this, send two lines to the coordinate axes by an integral basis change. The third then has both coordinates units and supplies a nonzero \(H\)-entry. Thus for a tripod the three \(E_i\) form an integral basis at the median. The dual sum has index \(p^{r_1+r_2+r_3}\) above \(V_m\), and the primal intersection has the same index below \(V_m\). Each frame and the median have the same covolume, so this is also the index in any of the leaf lattices.

For an arbitrary finite family, the sum of its trace-zero lattices is free of rank three over \(\mathbb Z_p\). The union of generating bases spans that sum. Choose three vectors from the union whose reductions are a basis modulo \(p\) of the sum. They generate it, so at most three of the *original* local frames suffice. The intersection of all frames at \(p\) is therefore realized by some triple. Its exponent is the maximum tripod length by containment and the formula for each triple. This proves the last line of (2), and hence (1).

## The first two quotient exponents

Use frame 0 as the base. Write \(r_i=d(0,i)\). The dual sum has the form \(S=V_0+\sum_i\mathbb Z_p p^{-r_i}E_i\). Relative to \(V_0\), the greatest denominator in this sum is exactly \(p^{\max r_i}\), since all \(E_i\) are primitive. This is \(p^{t_1}\) by duality.

Likewise the greatest denominator in \(\bigwedge^2 S\) relative to \(\bigwedge^2 V_0\) is \(p^{t_1+t_2}\), by diagonalizing the lattice inclusion over \(\mathbb Z_p\). It suffices to inspect wedges of two generating vectors. Wedges involving a basis vector of \(V_0\) have denominator at most \(p^{\max r_i}\), and this bound is attained by wedging the corresponding primitive \(E_i\) with a suitable basis vector.

For two enlarged directions, let \(u,v\) be the primitive line vectors along their respective rays. The minimum valuation among the coordinates of \(E_u\wedge E_v\) is \(v_p(\det(u,v))\), with infinity for parallel vectors. Indeed send \(u\) to \((1,0)\) by an integral basis change. The only possibly nonzero coordinates of the wedge are then \(-v_1v_2\) and \(-v_2^2\), whose minimum valuation is \(v_p(v_2)\). The tree ray represented by \(u\) at step \(h\) has the cyclic line generated by \(u\) modulo \(p^h\), since a representative is \(\mathbb Z_p u+p^h\mathbb Z_p^2\). Thus for rays that diverge before the shorter one ends, \(v_p(\det(u,v))\) equals their common initial length \(\ell\). Their wedge has denominator \(p^{r_i+r_j-\ell}=p^{\tau(0,i,j)}\). If one ray is an initial segment of the other, the valuation is at least the shorter length, so this wedge gives at most the longer denominator already attained using \(V_0\). The rooted tripod in that case also measures just the longer length. Taking the maximum proves the middle line of (2).

## Three arrays with identical pair tables in dimension four

On \(\mathbb Q^4\), identify the cubic lattice with integer coefficients in the Hamilton basis \(1,\mathbf i,\mathbf j,\mathbf k\), and use three sign pairs \((b,c)=(1,1),(1,-1),(-1,1)\). The unit quaternion \((-1+2b\mathbf i+2c\mathbf j)/3\) gives each of the following two rational rotations, by left multiplication and by conjugation:
\[
 L_{bc}=\tfrac13\begin{pmatrix}
 -1&-2b&-2c&0\\2b&-1&0&2c\\2c&0&-1&-2b\\0&-2c&2b&-1
 \end{pmatrix},
 \qquad
 C_{bc}=\operatorname{diag}\left(1,\tfrac19
 \begin{pmatrix}1&8bc&-4c\\8bc&1&4b\\4c&-4b&-7\end{pmatrix}\right).
\]
The joint lattice of the three \(L\) frames is \(3\mathbb Z^4\). The joint lattice of the three \(C\) frames is \(\mathbb Z\oplus9\mathbb Z^3\). Every pair in either family has index \(81\). Here is an independent integer certificate. Concatenate the frame matrices in each subfamily, multiply by their common denominator \(D\), and take a column Hermite normal form \(H\) of the integer column span. The columns of \(H/D\) generate the sum of the original lattices. Each frame is self-dual for the Euclidean dot product, so the intersection basis is \(DH^{-\mathsf T}\).
 
| Family | \(D\) | Pair values of \(|\det H|\) | Joint \(H\) | Pair indices | Joint index |
| --- | ---: | --- | --- | --- | ---: |
| Left multiplication | \(3\) | \(1,1,1\) | \(I_4\) | \(81,81,81\) | \(81\) |
| Conjugation | \(9\) | \(81,81,81\) | \(\operatorname{diag}(9,1,1,1)\) | \(81,81,81\) | \(729\) |

Dimension four is the first failure for rationally oriented standard cubic lattices. In dimension two the Gaussian integers give the coincidence rotations: at each split prime the orientation has one integer valuation parameter, the pair index exponent is the absolute difference of parameters, and the joint exponent is their range. The range is the largest pair distance. The one-dimensional claim is immediate. Three frames are also the minimum number at which pair indices can fail to determine the joint index. [Baake and Grimm on planar multiple coincidences](https://arxiv.org/abs/math/0511306)

## Relation to the known coincidence-lattice results

The local quaternion-order model is classical. Zeiner gives full quaternion-divisor formulas for cubic multiple coincidence lattices, including the lattice rather than just its index, and shows how to realize arbitrary intersections with at most three ordinary coincidence constraints after choosing replacement rotations. The pairwise formulas above give a geometric re-expression with no quaternion divisors to compute. They select at most three original frames locally and determine the abstract quotient type from pair indices. They do not reconstruct the actual oriented common lattice. The bounded-global-replacement statement and local selection among the given frames are different assertions. The sources located here did not give the dimension-four pair-table counterexample. [Zeiner’s cubic calculation](https://arxiv.org/abs/math/0605521) · [Zeiner, §6.3 and §6.4, especially Theorem 6.3.7](https://d-nb.info/1163013064/34)

The checker uses exact rational matrices and integer Hermite and Smith forms. It compares (2) with the actual quotient for 34 ternary families, then verifies all pair indices and actual joint bases for the dimension-four witness and its second and third powers. The proof of the dimension-four counterexample only needs the first powers in the displayed table.

~~~sh
.venv/bin/python -B algebra/cubic-coincidence-tripods/check.py
~~~

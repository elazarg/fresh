# A three-particle collision can require arbitrarily many spectators

Two elastic particles can rearrange their velocities many times, and then return some borrowed particles to their original velocity counts. Can this implement any three-particle collision with a fixed number of borrowed particles? In a three-row integer velocity strip, two explicit triples conserve the usual moments and belong to the same integral move lattice. A finite catalyst always connects them. Its minimum size nevertheless grows without bound as the triples are spread apart.

## The model and results

The allowed velocities in a strip are the integer points in \([L,R]\times\{-1,0,1\}\). A state is a multiset of velocities with nonnegative integer multiplicities. A binary collision replaces an available unordered pair, allowing repetition, by another pair with the same sum and sum of squared Euclidean norms. All such replacements within the strip are allowed. A catalyst is another multiset in the same strip, with unrestricted positions, rows and repetitions. It is added to both the initial and final multiset. Only its final population matters. Particles are indistinguishable and no borrowing during the path is allowed.

For integer \(D\ge1\), choose the strip \([-D,3D]\times\{-1,0,1\}\) and the middle-row triples
\[
 X_D=\{0,0,3D\},\qquad Y_D=\{-D,2D,2D\}.
\]
Both have mass three, horizontal momentum \(3D\), zero vertical momentum and energy \(9D^2\). Each is isolated under binary collisions. The least catalyst size \(k(D)\) is finite. For every integer \(k\ge0\),
\[
 D>\bigl(8(k+3)^2\bigr)^{k+3}
 \quad\Longrightarrow\quad k(D)>k.
 \tag{1}
\]
Thus \(k(D)=\Omega(\log D/\log\log D)\) as \(D\) grows. Two additional facts delimit the obstruction.

- The binary collision moves generate the full integer kernel of the physical moments. In particular no additional additive invariant, even with values in a finite abelian group, explains the obstruction.
- In strips of width linear in \(m\), \(3m\) particles can have \(2^m\) distinct isolated configurations in one shell of mass, momentum and energy. Allowing a translated version of one ternary collision connects these configurations.

For the relevance and limits of the model, the strip is a space of **velocities**. There are no spatial positions and no continuous approximation in the transition rule. Borrowed particles may be placed anywhere in the strip and need not start or finish at rest.

## Which binary collisions move horizontal coordinates?

A nontrivial binary collision gives the diagonal pairs of a rectangle. Indeed write the input as \(p,p+u+v\) and output as \(p+u,p+v\) by momentum conservation. Energy conservation gives \(u\cdot v=0\). For a nontrivial move both \(u,v\) are nonzero. When one vertical component vanishes, the other side is vertical. This is an axis-aligned rectangle, and the collision preserves the multiset of horizontal coordinates. Its two output particles can be assigned to the input particles by horizontal coordinate.

When both vertical components are nonzero, the vertical range of the rectangle is \(|u_y|+|v_y|\), at most two. Both components therefore have magnitude one. Orthogonality implies \(|u_xv_x|=1\), so both horizontal components have magnitude one too. The nonaxis collision is exactly a unit diamond
\[
 \{(x-1,0),(x+1,0)\}
 \;\longleftrightarrow\;
 \{(x,-1),(x,1)\}.
 \tag{2}
\]
Every diamond input pair has horizontal gap zero or two. Thus \(X_D,Y_D\) are isolated. Each lies on the middle row and its only distinct horizontal gap is \(3D\).

## Large gaps prohibit any small returned catalyst

Suppose a proposed catalyst has at most \(k\) particles, and put \(n=k+3\), \(A=8n^2\). The initial multiset has at most \(n-1\) gaps between successive **distinct** occupied horizontal columns, regardless of where the catalyst particles were placed. Of the \(n\) disjoint scale bands
\[
 (2A^j,2A^{j+1}],\qquad j=0,\ldots,n-1,
\]
at least one contains no gap. For that band put \(r=2A^j\). Divide the initial columns into clusters joined by successive gaps at most \(r\). Each cluster spans at most \((n-1)r\). Successive clusters have gap greater than \(Ar\).

For a cluster \(C\), denote its particle count by \(n_C\) and the mean of the initial horizontal coordinates by \(\mu_C\). Assign every particle a cluster. Axis collisions can preserve each particle's horizontal coordinate, and diamonds within a cluster preserve that cluster's horizontal momentum and particle count. Until the first diamond using particles from two clusters, each cluster therefore has constant count and mean. The global energy minus \(\sum_C n_C\mu_C^2\) equals
\[
 \sum_C\sum_{i\in C}(x_i-\mu_C)^2+\sum_i y_i^2
 \;\le\; n\big((n-1)^2r^2+1\big)
 \;\le\; n^3 r^2 .
\]
The first expression is constant until a cross-cluster diamond, and its value is bounded by evaluating at the initial state. In particular axis collisions may transfer vertical energy and still preserve the displayed global bound.

As a result, every particle in cluster \(C\) stays in the fixed horizontal interval \([\mu_C-n^{3/2}r,\mu_C+n^{3/2}r]\). Successive intervals are separated by more than \(Ar-2n^{3/2}r>2\). That rules out the first cross-cluster diamond, so the intervals and their counts persist throughout every binary path. Each interval has diameter at most \(2n^{3/2}r\le 4n^{3/2}A^{n-1}<A^n\).

If \(D>A^n\), an interval containing \(-D\) cannot also contain a source column 0 or \(3D\). If no interval contains \(-D\), the target is unreachable. If one contains it, that interval initially holds only catalyst particles. Its catalyst population is unchanged in the prescribed final multiset. The additional target particle at \(-D\) would increase its count, contrary to the invariant count. This proves (1). For example any fixed \(c<1/2\) gives \(k(D)> \lfloor c\log D/\log\log D\rfloor\) for sufficiently large \(D\), since \(\log(8n^2)^n=2n\log n+O(n)\).

## Why some finite catalyst always works

Let \(V\) be the set of velocities in the **same** strip \([-D,3D]\times\{-1,0,1\}\). Let \(\Lambda\) be the subgroup of \(\mathbb Z^V\) generated by the population changes from binary collisions. The quotient \(\mathbb Z^V/\Lambda\) classifies all additive invariants with abelian group values. To compute it, let \(f(x,y)\) be any such invariant. Unit axis rectangles imply all mixed unit differences vanish. Telescoping them gives \(f(x,y)=u(x)+v(y)\) in the target abelian group. Equation (2) gives
\[
 u(x-1)-2u(x)+u(x+1)=v(-1)-2v(0)+v(1).
\]
The common second difference is a fixed group element. Integer differences integrate it without division, giving
\[
 f(x,y)=A+Bx+Cy+E\left(\binom{x}{2}+\binom{y}{2}\right)
\]
for group elements \(A,B,C,E\). Here \(\binom{t}{2}=t(t-1)/2\) is integer for every integer \(t\). Conversely these four moment functions are invariant under all binary collisions. The fourth records half the energy minus half the sum of the two momentum components, which is always integral.

Apply the argument to \(f(x,y)=[\delta_{(x,y)}]\) in the quotient itself. It expresses all generator classes through four group elements. The physical moment map to \(\mathbb Z^4\) on the velocities \((0,0),(1,0),(0,1),(-1,0)\) has determinant one. Thus the four moments identify the quotient with \(\mathbb Z^4\), and \(\Lambda\) is exactly their integer kernel. The triples \(X_D,Y_D\) differ by an element of \(\Lambda\). Choose a finite sequence of oriented binary moves having this total increment. That sequence may temporarily require particles it does not yet have. Add a fixed nonnegative buffer large enough at each velocity for every step's required input count. The resulting sequence is legal and ends with the same buffer added to the target, as required. Existence uses no additional velocities.

For \(D=1\), put one spectator at \((1,0)\). Collide \((1,0)\) and \((3,0)\) into \((2,-1),(2,1)\). Two axis collisions exchange those two vertical coordinates onto the two particles at horizontal coordinate 0. The diamond at column 0 turns \((0,-1),(0,1)\) into \((-1,0),(1,0)\), returning the spectator and leaving the desired triple.

## Exponentially many frozen states

Take \(D=3\), giving triples \(\{0,0,9\}\) and \(\{-3,6,6\}\). Translate either triple by \(15j\) independently for \(j=0,\ldots,m-1\). Each gadget has equal moments in the two choices; translation preserves those equalities. Their occupied column ranges are disjoint, so the resulting \(2^m\) states are distinct. All coordinates are multiples of three and all particles lie on the middle row. No axis rectangle can act there, and no diamond input horizontal gap of two occurs. Taking the strip \([-3,15(m-1)+9]\times\{-1,0,1\}\) suffices. A ternary move substituting one triple for the other, with all its translates permitted, flips any single gadget and connects the exhibited configurations.

## Relation to previous work and reproducibility

Normal discrete velocity models already distinguish physical collision invariants from extra additive ones. In algebraic statistics, generating the integer move lattice and connecting every nonnegative fiber are different properties. A buffer can repair some failed paths, and kinetically constrained particle systems are known to fragment into many frozen components. These ideas explain why normality alone cannot imply connectivity. The result here gives an explicit normal elastic velocity strip and a quantitative obstruction for a single local change of three velocities even when the spectator population can be placed arbitrarily and must only be returned at the end. The targeted searches did not establish priority for that specific bound. [Bernhoff on normal discrete velocity models](https://doi.org/10.1007/s10955-016-1624-7) · [Fainsilber, Kurlberg, and Wennberg on lattice collisions and normality](https://arxiv.org/abs/math/0405171) · [Diaconis and Sturmfels on Markov bases](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Diaconis/Diaconis8.pdf) · [Morningstar, Khemani, and Huse on freezing with moment conservation](https://arxiv.org/abs/2004.00096)

The finite check constructs every legal binary transition from pair moments. For \(D=1\) it finds a one-particle catalyst at \((1,0)\) with a four-collision path. For \(2\le D\le4\) it rules out one- and two-particle catalysts in the stated strips. It also checks 128 isolated configurations in one shell and 210 exact large-gap certificates. The universal quantifiers and asymptotic lower bound are proved above.

~~~sh
python3 -B geometry-physics/collision-catalysts/check.py
~~~

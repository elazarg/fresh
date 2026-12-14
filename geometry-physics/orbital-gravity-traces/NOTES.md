# Weighing a finite cloud of masses from one orbital arc

A scalar sensor follows a known track in three-dimensional space. At position $x$ it measures the Newtonian potential $U(x)=\sum_j m_j/|x-s_j|$ of finitely many stationary point masses. Absorb the gravitational constant and its conventional sign into the units. Masses are positive, and coincident sites count as a single site of the combined mass. The conclusions concern exact values on an open arc and require no prior bound on the number of masses. Assume the sources avoid the full measurement track.

* On a **noncircular ellipse**, the potential on any open arc determines every projected location, absolute height and combined mass of sources reflected onto one another across the orbital plane. Sources known to occupy one half-space are determined completely.
* On a **circular helix** of any nonzero pitch, the potential on any open arc determines all masses and their full three-dimensional locations.
* On a **circle** a single mass can mimic another for the whole orbit. For a unit circle in the plane $z=0$, mass $1$ at $(0,0,0)$ and mass $5/4$ at $(0,0,3/4)$ both produce the constant potential $1$.

This is a point-source model. It also describes the exterior readings of disjoint spherically symmetric bodies when the entire measured arc is outside every body, by Newton's shell theorem. The identifiable quantities in that case are the masses and folded or unfolded centers. For general densities, exterior gravitational data have a large kernel. Discrete point-mass models also occur in geodetic potential-field inversion. [Yurtsever, Marzban and Meila on inverse gravimetry](https://arxiv.org/abs/1004.4939) · [Point-mass inversion in a Slepian framework](https://doi.org/10.1080/17415977.2014.906412)

## Why a noncircular ellipse identifies the folded cloud

Use the parametrization $(a\cos t,b\sin t,0)$ with $a>b>0$ and write the folded source as $s=(X,Y,H)$, $H\ge0$. Put $w=e^{it}$, $A=(a^2-b^2)/4$ and $B=(a^2+b^2)/2$. Its squared distance is $P_s(w)/w^2$, where
\[
 P_s(w)= A(w^4+1)+(-aX+ibY)w^3+(B+X^2+Y^2+H^2)w^2+(-aX-ibY)w .
\]
The leading and constant coefficients both equal the same nonzero $A$ for *all* sources. The cubic and quadratic coefficients recover $X,Y,H^2$. Hence distinct folded sites give distinct quartics.

The identity $P_s(w)=w^4\overline{P_s(1/\bar w)}$ pairs its roots at $v$ and $1/\bar v$ with equal multiplicity. No root lies on the unit circle since the source is off the orbit. Consequently either all four roots are simple or there are exactly two distinct double roots. In the latter case $P_s$ is a square up to a constant. Two distinct square quartics cannot share a root, since they would share its partner as well, which with their leading coefficients would determine both polynomials.

Suppose a signed difference of clouds vanishes on an open arc. As algebraic functions over $\mathbb C(w)$ this gives a linear relation among $1/\sqrt{P_s(w)}$, after dividing out the common factor $w$ and choosing the local branches given by the distances. In a field formed by adjoining finitely many square roots, radicals from different square classes are linearly independent over the base field. Indeed, choose a basis for the classes in $\mathbb C(w)^*/\mathbb C(w)^{*2}$. The products of the corresponding independent radicals belong to distinct characters under the sign changes, and averaging with each character isolates its component.

Two squarefree quartics have the same square class only if they have the same four simple zeros. Their common leading coefficient then makes them identical. Each squarefree term thus has zero coefficient in the relation. The remaining terms are rational functions with poles at their own double roots. These pole sets are disjoint, so their coefficients vanish as well. This proves uniqueness, including for sources at the foci, where the usual simple-branch-point argument alone would miss a term.

## A single helical arc identifies the unfolded cloud

Parametrize the helix by $(R\cos t,R\sin t,pt)$ with $R>0$ and $p\ne0$. A signed potential that vanishes on an open arc vanishes on the full helix by real analyticity. Fix an azimuth $\theta$. The sensor revisits the same horizontal point $v=(R\cos\theta,R\sin\theta)$ at heights $h=p(\theta+2\pi n)$ tending to positive infinity in one direction. Along that vertical line the difference has the form
\[
   \sum_j c_j\big((h-z_j)^2+|v-v_j|^2\big)^{-1/2},
\]
where $v_j,z_j$ are the horizontal position and height of the $j$th source. At positive infinity each term has a convergent series in $1/h$ beginning with $1/h$. Zeros at the successive turns give zeros accumulating at $1/h=0$. The line trace therefore vanishes identically as a germ at infinity.

Choose $\theta$ to avoid coincidences among pairs $(z_j,|v-v_j|)$ and to make all distances $|v-v_j|$ positive. This excludes only finitely many angles. For sources with the same height and distinct horizontal positions the bad angles lie on the perpendicular bisector of those positions, which intersects the circle at most twice. The quadratics in $h$ now have pairwise disjoint conjugate roots $z_j\pm i|v-v_j|$. Their reciprocal square roots are independent by their distinct square classes. Every $c_j$ is zero. The argument uses analytic continuation from the measured arc, so it establishes exact identifiability even for an arbitrarily short arc. Its length matters for numerical recovery.

## Two planar orbits and the number of masses they can hide

A vanishing difference $\sigma$ of finite atomic measures on a noncircular elliptical scan is precisely a difference odd under reflection in its plane, by the folded theorem. Two scans in distinct planes impose oddness under both reflections. Parallel planes give uniqueness, since their product translates by a nonzero vector and no nonzero finite atomic measure is invariant under this translation.

For intersecting planes let $\theta$ be their smaller angle. Their product rotates around the intersection line by $2\theta$. If $\theta/\pi$ is irrational, the orbit of every point off the line is infinite. Points on the line are fixed by reflection and must have zero signed mass. Thus the two scans identify every finite cloud.

If $\theta/\pi=k/m$ in lowest terms, the group is dihedral of order $2m$. At any surviving site, the rotations give $m$ distinct sites of the same nonzero mass in the signed difference. Reflection gives $m$ sites with the opposite sign. The two sets are disjoint by oddness, and any site on a mirror has zero difference. Conversely take the two alternating rotation orbits of a point off all mirrors, giving unit mass to every site in each cloud. Their folded measures agree in both planes. Thus **exactly $m$ masses per cloud are necessary and sufficient for an ambiguity**. The orbit can be arbitrarily small around a point of the intersection line away from the tracks.

There is an arithmetic restriction for planes with rational normal vectors. For normals $u,v$, the value $\cos(2\theta)=2(u\cdot v)^2/(|u|^2|v|^2)-1$ is rational. If $\theta/\pi$ is rational then $2\cos(2\theta)$ is also an algebraic integer, the sum of a root of unity and its inverse. Its only possibilities are $-2,-1,0,1,2$. For distinct intersecting planes this gives $m=2,3,4,6$. All four occur. For $m=6$ take normals $(1,-1,0)$ and $(2,-1,-1)$, with angle $\pi/6$. The two reflections have rational matrices. For planes through the origin the two six-mass clouds can therefore even have **integer coordinates**, by starting at a generic rational point and clearing denominators. No pair of five-mass clouds can give the same two complete traces in this example.

## How much accuracy does a nearly circular orbit require?

Let $a^2=1+\delta$ and $b^2=1-\delta$, with $0<\delta<1$. For $r$ positive masses on the positive vertical axis per cloud, one can make the entire difference of traces have sup norm **of order $\delta^{2r-1}$** as $\delta\downarrow0$, keeping the sites and masses fixed. This is the highest possible vanishing order for two distinct fixed axial clouds of at most $r$ sites each. If both must have the same total mass, the sharp order is $\delta^{2r-2}$. In the latter case even the masses can be positive integers and heights rational before a common change of length units.

To see this, put $y_j=(1+H_j^2)^{-1}$. The contribution of a signed mass $m_j$ at height $H_j$ is
\[
 m_j\sqrt{y_j}\,(1+\delta y_j\cos(2t))^{-1/2}.
\]
At order $k$ the coefficient is $\binom{-1/2}{k}\cos^k(2t)\sum_j m_j\sqrt{y_j}y_j^k$. With $n=2r$ distinct nodes $0<y_1<\cdots<y_n<1$, take
\[
 m_j\sqrt{y_j}=\bigg(\prod_{i\ne j}(y_j-y_i)\bigg)^{-1}.
\]
By Lagrange interpolation these sums vanish for $k=0,\ldots,n-2$ and equal one for $k=n-1$. The signs alternate, giving two positive $r$-site clouds. Conversely, vanishing of the first $n$ coefficients forces all signed masses to vanish by Vandermonde independence. The uniform Taylor expansion supplies the upper sup-norm estimate and evaluation at $t=0$ gives the matching lower bound.

When total mass must agree, use the $n-1$ functions $1,y^{1/2},y^{3/2},\ldots,y^{n-5/2}$, with only $1$ in the case $n=2$. Their evaluation matrix on the $n$ ordered nodes has an alternating cofactor null vector. Indeed any nonzero linear combination of $k$ distinct real powers has at most $k-1$ distinct positive zeros, by dividing by the lowest power, differentiating and using Rolle's theorem inductively. All ordered maximal minors are therefore nonzero and have the same sign by continuity on the connected domain of increasing positive nodes. Adding the next power $y^{n-3/2}$ gives an invertible square matrix. So the first uncancelled perturbation coefficient occurs at order $n-2$. The same independence proves sharpness for all smaller supports as well. For rational heights and weights take distinct rational $v_j\in(0,1)$ and set
\[
 H_j=(v_j^{-1}-v_j)/2,\qquad y_j^{-1/2}=(v_j^{-1}+v_j)/2 .
\]
All minors are rational, and a common multiplication gives positive integer masses on both sides. Thus six masses in each of two equal-total-mass clouds can first split at order $\delta^{10}$. Since the usual eccentricity satisfies $e^2=2\delta/(1+\delta)$, this is order $e^{20}$ in eccentricity. These are exact asymptotic orders for fixed configurations.

An explicit six-against-six example uses $H_j=\sqrt{(13/j)^2-1}$ for $j=1,\ldots,12$. Use the positive entries of the following list as masses in the first cloud and the absolute values of its negative entries in the second:
\[
 (-4522,\ 20672,\ -43282,\ 56202,\ -51015,\ 34048,\ -17003,\ 6328,\ -1713,\ 320,\ -37,\ 2).
\]
Each cloud has total mass $117572$. The signed list annihilates the powers $j^d$ at $d=0,1,3,\ldots,19$, and the sum at $d=21$ is nonzero. These integer identities certify the $e^{20}$ claim for these particular clouds.

## With a bound on the number of sources

For clouds of at most $r$ sites, **$8r$ generic scalar readings on a single noncircular ellipse suffice** to determine the folded cloud. This is a sufficient count. Use the rational parameter $\tan(t/2)$ on any proper open subarc avoiding its pole. A nonzero difference at $n\le2r$ distinct folded sites has at most $4n-1$ continuous parameters, three coordinates per site and one coefficient, after dividing out the common nonzero scale. For fixed parameters there are finitely many zeros of the trace on the subarc. Indeed its zero set is semialgebraic there (introduce the positive square roots of the squared distances), and analyticity and the uniqueness theorem exclude any interval. The incidence set of normalized differences and $8r$ measurement parameters all lying in those finite zero sets therefore has semialgebraic dimension at most $8r-1$. Its projection to the schedule space has measure zero. This dimension argument uses the standard finite-fiber and projection properties of semialgebraic dimension.

With two elliptical tracks, $4r$ independently chosen generic readings on each distinguish any pair their full traces distinguish. When both traces of the difference are nonzero, both sets of dates are finite and the preceding incidence bound still applies. If the first trace vanishes identically, its signed difference consists of at most $r$ opposite mirror pairs. Such a normalized measure has at most $4r-1$ parameters. The first $4r$ dates are now free and the second $4r$ are still confined to a finite set, leaving the same dimension bound. The other case follows by exchanging the tracks.

For one source the sharp criterion for four distinct readings is especially simple. The function $U^{-2}$ belongs to the span of $1,\cos t,\sin t,\cos 2t$. Its $\cos 2t$ coefficient gives the mass via $A$, and the remaining three coefficients recover the folded site. The four evaluation rows are singular exactly when
\[
                  t_1+t_2+t_3+t_4=0\pmod {2\pi}.
\]
Indeed multiply a nonzero function in this span by $w^2$ with $w=e^{it}$. To vanish at four distinct angles it must be a quartic with equal nonzero leading and constant coefficients, so its four roots have product one. Conversely, if their product equals one, the monic quartic with those unit roots has constant term one and reciprocal-conjugate coefficients. Dividing by $w^2$ gives the required real trigonometric function. Singularity gives physical ambiguity since the four coefficient vectors attainable at positive height and mass form an open set, by the explicit inverse. The four endpoints of the two ellipse axes determine a single mass in one half-space. Moving each sampling angle forward by $\pi/4$ makes all four sampled positions equidistant from the center, so different axial masses and heights can agree.

Priority of these finite-source track and conditioning results is unverified. Run `.venv/bin/python -B geometry-physics/orbital-gravity-traces/check.py` from the repository root for exact polynomial, reflection-orbit, and near-circle certificates.


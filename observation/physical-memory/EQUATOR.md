# A round sphere can have strictly fewer outcomes

**Theorem.** In every spatial dimension $d\ge2$, a connected closed space
of variable curvature can admit all the finite outcomes of the unit round
sphere $S^d$, and more. This holds with ordinary time and free motion.
There is such a metric on **every** connected closed smooth $d$-manifold.

Even on the sphere itself the second metric can be real analytic, as
close to round as desired, and strictly larger than the round metric
at every point off a single great circle.

This answers the inclusion question in [COLLAPSE](COLLAPSE.md#not-settled).
The argument for inclusion is independent of the proof about limits in
that note. Strictness uses [CLOSED](CLOSED.md#many-copies-beside-one-event)
and TIDES.

## All experiments fit around a great circle

Fix a great circle $C$ in the sphere. Write spatial points as
$x=(p,q)\in\mathbb R^2\oplus\mathbb R^{d-1}$, with $C$ given by $q=0$.
Put $u(t)=(\cos t,\sin t)$. An event on the Einstein cylinder
$\mathbb R\times S^d$ gives a null vector $(u,p,q)$ for the form
$-|u|^2+|p|^2+|q|^2$. Keep the real time, including its number of turns.

Use two simultaneous Lorentz boosts. For $c=\cosh r$, $s=\sinh r$ set
$$
 D=|cu+sp|,\qquad
 u(t')=\frac{cu+sp}{D},\qquad
 x'=\frac{(su+cp,q)}{D}.
$$
Here $D\ge c-s>0$. Take $t'$ continuously from $t$ at $r=0$.
Equivalently add the signed angle from $u$ to $cu+sp$, which is in
$(-\pi/2,\pi/2)$ because their dot product is positive.

This is a time-orientation preserving conformal diffeomorphism of the
whole cylinder. The linear map before division preserves the form.
Derivatives of the normalization add multiples of the null position
vector, orthogonal to all tangent vectors. Thus the metric pulls back
to $D^{-2}(-dt^2+h)$ for the round metric $h$. The inverse uses $-r$
and the same lift convention, by continuity from zero. Hence strict
reaches and strict misses are preserved in both directions. This is the
standard [null cone description of the Einstein universe](https://math.uni.lu/~melnick/docs/esi.pdf).

Fix a finite strict experiment. Perturb its events slightly, which
keeps every required comparison. We may arrange that $|p_i|<1$, no
two vectors $u_i+p_i$ are parallel, and
$$
 B_{ij}=x_i\cdot x_j-\cos(t_i-t_j)\ne0\qquad(i\ne j).
$$
Indeed for fixed $|p_i|<1$ the argument of $u(t)+p_i$ has strictly
positive derivative $(1+u(t)\cdot p_i)/|u(t)+p_i|^2$. Each earlier
event excludes only isolated choices of the next time.

As $r\to\infty$, each $D_i$ grows as a positive constant times $e^r$
and the transformed places tend to
$$
 \left(\frac{u_i+p_i}{|u_i+p_i|},0\right).
$$
The limiting places on $C$ are distinct and no two are antipodal.
Thus **all their round shortest arcs** stay within $O(e^{-r})$ of $C$.
Indeed each point of a short arc of length $a$ is the linear combination
of its ends with coefficients $\sin((1-v)a)/\sin a$ and
$\sin(va)/\sin a$, $0\le v\le1$. The coefficients are uniformly bounded
for the finite set, and the transverse coordinates of the ends are
$O(e^{-r})$.

The margins shrink too. But the preserved bilinear form and the
Lipschitz bound on cosine give
$$
 \left|\, |t_i'-t_j'|-d_h(x_i',x_j')\,\right|
 \ \ge\ \frac{|B_{ij}|}{D_iD_j}
 \ \ge\ b\,e^{-2r}
$$
for a single $b>0$ depending on the finite experiment. This even covers
pairs many turns apart in time.

## The metric can change immediately off the circle

Take $h_a=(1+a|q|^4)^2 h$ with any fixed $a>0$. Distances can only
increase. Along each of the arcs above, the fractional change of
length is $O(e^{-4r})$, so
$$
 0\le d_{h_a}(x_i',x_j')-d_h(x_i',x_j')\le O(e^{-4r}).
$$
For sufficiently large $r$ the error is smaller than every margin.
The transformed experiment therefore works in $h_a$. The choice of
$r$ may depend on the entire experiment. By [PATTERNS](PATTERNS.md#statements)
this proves inclusion of all finite program outcomes.

The metric is analytic. Its curvature at $C$ is still one since its
two-jet agrees there with $h$. If it had constant curvature it would
be the unit round sphere by simple connectivity and completeness, yet
its total volume has strictly increased. Thus some finite outcome of
$h_a$ is impossible on the round sphere by
[CLOSED, Corollary 2](CLOSED.md#many-copies-beside-one-event). In fact
the curvature cannot be constant on any open set by analyticity.
This proves strict inclusion without any open round region.

## Any topology

On any connected closed smooth $d$-manifold $M$, choose a smooth map
$F:M\to S^d$ which identifies an open band in a coordinate ball
diffeomorphically with a neighborhood of $C$ and is constant outside
that ball. For example use polar coordinates in the ball with a smooth
colatitude increasing from zero to $\pi$ and constant near both ends.
It can be strictly increasing near $\pi/2$. This gives a band around
the full equatorial $S^{d-1}$, which contains $C$.

Take a metric $F^*h+\chi g$ where $g$ is any smooth background metric
and $\chi\ge0$ is zero on a smaller closed band and positive elsewhere.
This is positive definite because $F$ is a local diffeomorphism on
that band. Arrange $\chi=1$ and $g$ flat on a small ball outside the
support of the construction, so the curvature takes both zero and one.
Lengths dominate those of projected paths. For every sufficiently
concentrated finite experiment the short arcs lift into the smaller
band, giving equality of the relevant distances. This proves the
same strict inclusion on $M$. $\square$

## What this separates

There is a strict difference between reproducing every finite experiment
and reproducing a single dense countable experiment. The latter would
force a similarity by [RECONSTRUCTION](RECONSTRUCTION.md). Here the
finite placements can approach one light ray, with margins going to
zero. The converse direction of inclusion fails. The result is
consistent with reconstruction from **equality** of all finite outcomes.

Run `.venv/bin/python -B observation/physical-memory/equator_check.py`
for checks on finite experiments. The estimates and the two geometric
constructions are proofs on paper.

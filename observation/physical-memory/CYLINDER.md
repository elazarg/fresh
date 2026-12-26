# A flat cylinder passes the test for tides

**The 43-event order in [TIDES](TIDES.md#three-or-more-dimensions-of-space)
occurs in a spacetime with zero curvature everywhere.** Roll up just one
spatial direction. One group of signals can now arrive by a different
route. The same construction works in every spatial dimension $d\ge3$.

This separates two questions about free motion.

- Which orders can occur in arbitrarily small regions near a given point?
- Which orders occur somewhere in the entire spacetime?

The cylinder agrees with Minkowski space on the first question and has
strictly more orders on the second. All sufficiently small diamonds on the
cylinder are ordinary flat diamonds. Every finite Minkowski experiment
fits inside one by translation and scaling. The reverse inclusion fails
for the whole cylinder by the example below.

## One change of route

Use time and $d$ spatial coordinates, with the usual flat metric. Identify
spatial positions that differ by an integer multiple of
$L=2e_1-2e_d$, leaving time unchanged. This is the static product of time,
a circle of circumference $2\sqrt2$ and $d-1$ infinite lines. Light travel
time is the minimum of the Euclidean distances to the images. For
displacement $v$ the minimizing integer in $\|v-kL\|$ is nearest to
$(v_1-v_d)/4$.

At time zero put $d+1$ signals at

$$
p_1=e_1,\qquad p_2=-e_1,\qquad
p_i=e_{i-1}\ (3\le i\le d),\qquad p_{d+1}=-e_2 .
$$

Put three listeners $y_j$ at $z_j e_d$ at times $\sqrt{1+z_j^2}$,
where $z_j=-3/4,0,3/4$. Each is exactly on every signal's future light
cone. The direct paths are uniquely shortest since $|v_1-v_d|<2$.
The three listeners are mutually spacelike.

For a fourth listener choose $b>0$ sufficiently small, and put

$$
q=b(-e_1+e_2+\cdots+e_{d-1})+e_d,\qquad
T=\sqrt{2-2b+(d-1)b^2}.
$$

This listener is spacelike to the other listeners by continuity from
$b=0$. For $p_2,\ldots,p_d$ the squared distance to $q$ is exactly $T^2$.
For $p_{d+1}$ it is $T^2+4b$, so that signal misses. All these paths
are uniquely shortest when $0<b<1$.

What about $p_1$? The direct squared distance is also $T^2+4b$. But
the image $p_1-L=-e_1+2e_d$ is exactly as close as $p_2=-e_1$,
since $q$ has last coordinate one. It gives the unique shortest path.
Thus the fourth listener has **exactly the first $d$ contacts** and
misses the last one. All curvature tensors vanish.

## Replace contacts by strict comparisons

As in TIDES, first put $2^d$ copies of the fourth listener near it at
time $T$, one for each choice of which of the first $d$ signals it hears.
Indeed the gradients of the squared intervals with respect to listener
position are twice the vectors from $q$ to the relevant source images.
Those $d$ images are affinely independent and span the hyperplane
$-x_1+x_2+\cdots+x_{d-1}=1$. Take $(d-1)b\ne1$, so that $q$ is off
this plane and the gradients are independent. The last signal still misses
every copy.

Next replace each source at position $p$ by eight copies, much closer to
it. To first order a displacement in time $u$ and position
$a p+c e_d+3u w$, with $w$ a unit vector perpendicular to $p,e_d$,
changes half the squared time minus half the squared distance to $y_j$ by

$$
-\sqrt{1+z_j^2}\,u-a+z_j c .
$$

These three linear forms are independent, and the displacements lie in
a spacelike three-plane. Thus all eight lists of signs occur, with the
copies mutually spacelike. All strict comparisons already obtained
persist for small displacements. This gives precisely the order of
[TIDES, Theorem 2](TIDES.md#three-or-more-dimensions-of-space).
No use of limits is needed for the resulting strict order.

## What can be inferred

A program testing this order rules out ordinary Minkowski spacetime.
To infer a local failure of conformal flatness, one also needs control
over the region in which the experiment occurs. The local theorem in
TIDES concerns the possibility of the order in **every** sufficiently
small neighborhood of a point. Changing the unit of length on the
cylinder scales the whole example, so an absolute bound on apparatus
size alone would not suffice across unknown worlds.

Already in two spatial dimensions the [round sphere with time](COMPACT.md#dimension-with-35-operations)
is locally conformally flat and admits orders excluded by the plane.
The cylinder example shows that in three and more dimensions even the
specific test for conformal curvature can be triggered by topology alone.

## Check

Run `.venv/bin/python -B observation/physical-memory/cylinder_check.py`.
For $d=3$ and $b=1/4$ it uses rational coordinates, including a rational
approximation to $T$ before testing. All 903 unordered pairs have the
required strict sign and time orientation. Of the 144 reaches, 32 would
fail if the same coordinates were used without the identification.

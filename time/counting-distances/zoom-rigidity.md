# When magnification implements the witness update

Let $Fd(x,y)$ be the probability that a random observer has different
distances to $x$ and $y$. The cylinder construction in [witnesses.tex](witnesses.tex)
makes one update equal mass-normalized magnification. Call a piece a
metric module if each outside point has constant distance to it.

## Two consecutive identities force metric modules

Let $d_0,d_1,d_2$ induce the same compact topology on $X$, with a
full-support Borel probability $\mu$ and $d_{t+1}=Fd_t$. Let $i:X\to C$
be a homeomorphism onto a clopen piece of mass $p>0$, carrying $\mu$
to the conditional measure on $C$. Suppose for $t=0,1$ that
$$
d_t(ix,iy)=p\,d_{t+1}(x,y).
$$
Then $C$ is a module for $d_0$.

Inside observers contribute exactly $p(Fd_1)(x,y)$ to
$(Fd_0)(ix,iy)$, by changing variables and canceling the common scale.
The second identity gives that value for the entire population.
Thus for each pair the disagreement set in the open complement
has measure zero. It is open by continuity of the reading difference,
so full support makes it empty. This works for every pair individually.
More generally the residual $d_1(ix,iy)-p\,d_2(x,y)$ equals the
outside-witness mass whenever the first identity holds and $d_2=Fd_1$.

## What an indefinitely repeatable scheme encodes

Use a finite alphabet $I$ with at least two letters, product measure on
$X=I^{\mathbb N}$, and letter masses $p_i>0$. Suppose all metrics induce
the product topology and $d_t(ix,iy)=p_i d_{t+1}(x,y)$ for every
$t\ge0$, where $ix$ is prefixing. Each leading cylinder is a module at
each time. Their cross distances are constants $b_t(i,j)$ by the module
property and symmetry. A transversal shows that $b_t$, with zero
diagonal, is a finite metric. Iterating the scale identity leaves no
latitude in the coding. At the first differing digit $j$,
$$
d_t(x,y)=\left(\prod_{k<j}p_{x_k}\right)b_{t+j}(x_j,y_j).
$$

The quotient has an exact correction equation. For distinct symbols
$i,j$ and arbitrary tails $x,y$, with $Z$ of product law,
$$
\begin{aligned}
b_{t+1}(i,j)={}&
\sum_{k\notin\{i,j\}}p_k\,{\bf1}_{b_t(i,k)\ne b_t(j,k)}\\
&+p_i[1-\Pr(d_{t+1}(x,Z)=b_t(i,j)/p_i)]\\
&+p_j[1-\Pr(d_{t+1}(y,Z)=b_t(i,j)/p_j)].
\end{aligned}
$$
This partitions witnesses according to their first symbol. The ordinary
weighted finite update holds exactly when both equality probabilities
vanish. For example, it suffices that $b_t(i,j)>\max(p_i,p_j)$, because
a probability witness metric has diameter at most one. If this holds
for every pair at the initial tick, it holds at every subsequent
tick: the two target symbols both vote, giving $b_{t+1}(i,j)\ge p_i+p_j$.

Conversely take any quotient metric $b_0$ of diameter at most one with
this strict separation, and iterate the weighted finite witness update.
The prefix formula defines metrics. For triples splitting across three
cylinders the inequality is the quotient triangle inequality. For
triples splitting across two cylinders the two equal cross distances
exceed the remaining internal distance. Cylinder diameters tend to
zero and distinct cylinders at each fixed depth have positive separation,
so these metrics induce the compact product topology. Observers
outside the shared prefix never vote. Inside it, strict separation
makes the vote precisely the quotient comparison. Thus the formula
gives synchronized zoom for every tick. The correction equation is
needed when internal distances can tie cross distances.

There is an exact binary example with such a tie. Take fair letters
and quotient off-diagonal distances $b_0=1/4$, $b_1=3/4$, and
$b_t=1$ for $t\ge2$. The prefix formula is still a metric at time
zero. The largest internal distance in a top cylinder is $3/8$,
less than twice the cross distance $1/4$. The triangle inequalities
at subsequent levels follow from strict separation. At time zero,
targets differing in the first letter tie with observers whose
first difference from the target on their side is at index two.
That event has probability $1/4$; the index-one reading is $3/8$
and deeper readings are at most $1/8$. Thus the actual cross
update is $3/4$, even though the two-point quotient alone would
update to one. The same inside-prefix calculation at every level
proves synchronized zoom. This example shows that the correction
can change the feedback even when the zoom remains exact.

## Uniform Gaussian noise breaks the exact correspondence

Use the Gaussian Hellinger update $T_\sigma$ from [smooth.tex](smooth.tex)
with fixed $\sigma>0$. If $C$ is a module for $d$, then for $u,v\in C$,
$$
(T_\sigma d)(u,v)\le
\frac{\sqrt{\mu(C)}}{\sqrt{8}\sigma}\,d(u,v).
$$
Only observers in $C$ can contribute. Apply $1-e^{-a}\le a$ and the
reverse triangle inequality to their readings.

Suppose the nested images $i^n(X)$ are $d$-modules of mass tending to
zero, and $d'=T_\sigma d$ and a metric $d''$ obey the synchronized
identities
$$
d(i^nx,i^ny)=a_n d'(x,y),\qquad
d'(i^nx,i^ny)=a_n d''(x,y)
$$
for every $n$, with $a_n>0$. For fixed distinct targets $x,y$, the ratio
of the updated to original distance on the prefixed pair is
$d''(x,y)/d'(x,y)>0$, independent of $n$. The bound makes it tend to
zero. Thus fixed positive Gaussian noise cannot preserve the exact
correspondence on the module trees above, even if the zoom scales are
allowed to differ from masses. Noise redrawn in local units is a
different experimental rule.

## What a scale-dependent noise law can preserve

For any module $C$ of mass $p$, suppose $i:X\to C$ transports the
conditional measure and $d(ix,iy)=a\,\widetilde d(x,y)$. The Hellinger
rule has the exact scale transformation
$$
(T_\sigma d)(ix,iy)=\sqrt p\,(T_{\sigma/a}\widetilde d)(x,y).
$$
The outside contribution is zero and the inside affinity depends on
the ratio of reading gap to noise scale. Thus even if the length
zoom cancels the noise change, the Hellinger output scales as the
square root of witness mass. The Gaussian guessing rule from
[smooth.tex](smooth.tex), which averages the excess success probability
directly, has $p$ in place of $\sqrt p$. It matches the mass normalization
of the hard witness rule.

Here is a model where declaring the noise relative to the local
piece gives a nonzero scale-invariant fixed metric. Use fair binary
strings, and let distance be $s\,2^{-j}$ at first difference $j$,
for a constant $s>0$. For each distinct pair with shared prefix
of mass $q=2^{-j}$, use Gaussian guessing at noise $q\sigma$ and
average over the original observer measure. All outsiders have zero
reading gap. Within the shared prefix, an observer is on one of the
two target sides. The distance to the target on its own side is
$q s 2^{-\ell}$ with conditional probability $2^{-\ell}$ for
$\ell=1,2,\ldots$. The distance to the opposite target is $qs$.
The update therefore keeps the binary ultrametric shape and sends
$s$ to
$$
G_\sigma(s)=
\sum_{\ell\ge1}2^{-\ell}
 \left[2\Phi\!\left(\frac{s(1-2^{-\ell})}{2\sigma}\right)-1\right].
$$
Here $\Phi$ is the standard normal cumulative distribution function.
The map is strictly concave for positive $s$, bounded above by one,
and $G_\sigma(0)=0$. Differentiation at zero gives
$G_\sigma'(0)=2/(3\sqrt{2\pi}\sigma)$ using the geometric series.
Hence there is a unique positive fixed scale if
$0<\sigma<2/(3\sqrt{2\pi})$, and none at or above the threshold.
At the positive fixed scale magnification and update both recover
the whole metric. This particular pair-dependent noise prescription
has been shown to preserve metrics on this binary family, where
the formula applies. Metric preservation for arbitrary input or
nonstationary exact zoom does not follow from the calculation.

## Prior constructions

The form of the prefix metrics uses the familiar lexicographic
composition of metric spaces. Modules of distance colorings are
also used to describe ultrametric trees. The converse from two
feedback identities, the witness correction term and the fixed-noise
obstruction use the specific observation rule. Publication priority
for those implications was not established in this check.
[Rodríguez-Velázquez, Lexicographic metric spaces](https://arxiv.org/abs/1806.10908) ·
[Delhommé, Laflamme, Pouzet and Sauer, On homogeneous ultrametric spaces](https://arxiv.org/abs/1509.04346).

Run `python3 -B time/counting-distances/zoom_rigidity_check.py` from the
workspace root for exact finite-prefix checks of the weighted update
and the binary tie, and a numerical check of the local Gaussian model.

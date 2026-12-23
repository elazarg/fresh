# Which observers can pass the curvature test?

[ACCELERATION.md](ACCELERATION.md) gives one program of 171 reads and writes on seven bits.
With parts at rest relative to one another, some placement makes every read return 1 exactly
when the space of delays has a tangent plane of negative curvature. This note says what the
space of delays is for observers in a spacetime, and lists the outcome for the usual cases.

| Observers | Space of delays | Can every read return 1? |
|---|---|---|
| at rest in an inertial frame | Euclidean space | no |
| rigidly accelerated | hyperbolic space | yes |
| hovering outside a static spherical mass | curvature $-m(2r-3m)/r^4$ in planes through the centre, $+m(4r-9m)/r^4$ across the radius | yes, with the triangle in a plane through the centre |
| moving with the expansion of an open, flat or closed universe | hyperbolic space, Euclidean space, sphere | yes, no, no |
| static patch of de Sitter space | hyperbolic space of radius $\ell$ | yes |
| static in anti-de Sitter space | an open half of a sphere of radius $\ell$ | no |

Here $m=GM/c^2$ and $r$ is the usual radial coordinate. The curvature in planes through the
centre is negative everywhere outside the horizon.

## The space of delays

An untimed result depends only on which events can signal which. That relation does not
change when the metric is multiplied by a positive function. Suppose the metric is such a
multiple of $-dt^2+\hat h$, where $\hat h$ is a metric on space that does not depend on
$t$, and every part of the apparatus stays at a fixed point of space. Then a signal from
$p$ first reaches $q$ after a $t$-time equal to the $\hat h$-distance from $p$ to $q$. The
apparatus is rigid in the sense of [MOTION.md](MOTION.md), its delays are equal in both
directions, and they are the distances of $\hat h$. For a static metric $-f\,dt^2+h$ this
is the optical metric $\hat h=h/f$.

- The clocks carried by the parts play no role. They run at different rates at different
  heights, and no operation reads them.
- Parts that move with the expansion of the universe keep fixed delays in conformal time.
  So they count as a rigid apparatus although their proper distances grow.
- The answer belongs to the family of observers and not to the spacetime alone. De Sitter
  space gives "yes" for the observers of its static patch and "no" for the observers that
  move with its flat expansion.
- The "no" rows use the comparison theorem of ACCELERATION.md, which needs a complete space
  of nonnegative curvature. The open half sphere inherits the conclusion from the whole
  sphere, because shortest paths between its points stay inside it.

## Sagnac and Shapiro

With parts at rest in a spacetime whose metric does not depend on time, the delay from $p$
to $q$ is the least value, over paths from $p$ to $q$, of the length of the path in a metric
on space plus the integral of a one-form along it (Fermat's principle). Two classical
effects sit in the two parts, and each has a test.

| Part of the delay | Classical effect | Test |
|---|---|---|
| one-form with nonzero circulation | Sagnac difference between the two senses of a round | [loop test](MOTION.md#the-loop-test), 8 operations |
| curvature of the metric on space | Shapiro delay of signals passing a mass | [curvature test](ACCELERATION.md), 171 operations |

The loop test needs no assumption on the metric part. The curvature test is proved for a
vanishing one-form.

## How small the effect is

For a triangle of size $s$ at distance $r\gg s$ from a mass the smallest side excess is
about

$$
1.95\times10^{-3}\ \frac{2GM}{c^3}\left(\frac{s}{r}\right)^3 ,
$$

and the timing margins of the schedule in ACCELERATION.md are about one sixteenth of it. For the Sun
$2GM/c^3=9.85$ µs, so the excess is 19 ns $\times(s/r)^3$. For the Earth it is 0.06 ps
$\times(s/r)^3$. The parts would have to hover. Rotation is far easier to see: the
round difference for four geostationary satellites is 11.5 µs.

## Checks

```
.venv/bin/python -B observation/physical-memory/optical_check.py     # a few seconds
```

- The curvatures in the table are computed symbolically from the optical metrics.
- For a mass, the checker integrates geodesics of the optical metric in a plane through the
  centre, builds the triangle of ACCELERATION.md at $r=3.2,\,6,\,10,\,30$ (in units of
  $GM/c^2$, three orientations each), and replays the fixed program on the resulting
  distances: 171 operations, 57 reads, all 1.
- The same triangle in the hyperbolic plane passes. On a sphere all three of its sides are
  too short.

## Status

The theorem is ACCELERATION.md's. The optical metrics are classical: negative curvature
outside a mass is in Gibbons and Werner (2008), the hyperbolic static patch of de Sitter
space in Gibbons and Warnick (2008). The table as a list of outcomes of one register
program is new as far as a search shows.

Not settled:

1. Observers at rest in a rotating frame, where the one-form and the curvature are both
   present.
2. Positive curvature has no test of this kind: a flat torus has triangles that are fatter
   than Euclidean ones. The natural candidate is a program that fails exactly in complete,
   simply connected spaces of nonpositive curvature.
3. Whether the expansion of the universe leaves enough conformal time for the schedule is a
   question about the size of the apparatus, not about the sign.

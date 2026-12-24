# Which observers can pass the curvature tests?

Two fixed programs detect the signs of sectional curvature. With
parts at rest and a complete Riemannian space of delays, some
placement makes every read return 1

- in the program of [BEND](BEND.md) (55 operations) or the older
  [ACCELERATION](ACCELERATION.md) test (171 operations) exactly when the
  space of delays has a tangent plane of negative curvature;
- in the program of [POSITIVE.md](POSITIVE.md) (164 operations) exactly when it has a plane
  of positive curvature, if the space is simply connected.

The [17-operation test](MINIMAL.md) gives the same positive-curvature
criterion with different read values. It fails on a bare circle but works
on [every flat torus of dimension at least two](RING.md).

This note says what the space of delays is for observers in a spacetime, and lists the
outcomes for the usual cases.

| Observers | Space of delays | Negative program | Positive program |
|---|---|---|---|
| at rest in an inertial frame | Euclidean space | no | no |
| rigidly accelerated | hyperbolic space | yes | no |
| hovering outside a static spherical mass | curvature $-m(2r-3m)/r^4$ in planes through the centre, $+m(4r-9m)/r^4$ across the radius | yes, in a plane through the centre | yes, across the radius |
| moving with the expansion of an open universe | hyperbolic space | yes | no |
| moving with the expansion of a flat universe | Euclidean space | no | no |
| moving with the expansion of a closed universe | sphere | no | yes |
| static patch of de Sitter space | hyperbolic space of radius $\ell$ | yes | no |
| static in anti-de Sitter space | an open half of a sphere of radius $\ell$ | no | yes |

Here $m=GM/c^2$ and $r$ is the usual radial coordinate. The curvature in planes through the
centre is negative everywhere outside the horizon, and the curvature across the radius is
positive for $r>9m/4$.

- **Both fail only for Euclidean space.** Among observers whose space of delays is complete
  and simply connected, the answers "no, no" characterize the Euclidean
  **optical geometry** ([POSITIVE.md](POSITIVE.md#two-programs-and-euclidean-space)).
  With the 17-operation test simple connectivity can be dropped, except that a circle fails both too
  ([SPACES](SPACES.md#every-complete-space)).
  Many underlying spacetimes can have this optical geometry, for instance
  any smooth positive conformal multiple of Minkowski space with the
  same coordinate observers.
- **Both pass outside a mass.** The three curvatures of the optical metric add up to
  $-3m^2/r^4$, so to first order in the mass they cancel: negative along the radius,
  positive across it. Uniform acceleration shows only the negative sign and a closed
  universe only the positive one.
- A flat universe that closes on itself like a torus passes the positive program around a
  loop, at the scale of the universe.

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
- The "no" entries of the negative program use the comparison theorem of ACCELERATION.md,
  which needs a complete space of nonnegative curvature. The open half sphere inherits the
  conclusion from the whole sphere, because shortest paths between its points stay inside
  it. The "no" entries of the positive program use the quadrilateral inequality, which
  holds in Euclidean and hyperbolic spaces.

## Sagnac and Shapiro

With parts at rest in a spacetime whose metric does not depend on time, the delay from $p$
to $q$ is the least value, over paths from $p$ to $q$, of the length of the path in a metric
on space plus the integral of a one-form along it (Fermat's principle). Two classical
effects sit in the two parts, and each has a test.

| Part of the delay | Classical effect | Test |
|---|---|---|
| one-form with nonzero circulation | Sagnac difference between the two senses of a round | [loop test](MOTION.md#the-loop-test), 8 operations |
| curvature of the metric on space | Shapiro delay of signals passing a mass | [negative](ACCELERATION.md) and [positive](POSITIVE.md) programs, 171 and 164 operations |

The eight-operation test needs two opposite route preferences.
Nonzero circulation somewhere is detected by the [15-operation test](COMPLETE.md#what-follows)
when it makes the arrival delays asymmetric up to offsets. The
curvature programs are proved for a vanishing one-form.

## How small the effect is

For a triangle of size $s$ at distance $r\gg s$ from a mass the smallest side excess of the
negative program is about

$$
1.95\times10^{-3}\ \frac{2GM}{c^3}\left(\frac{s}{r}\right)^3 ,
$$

and the timing margins of the schedule in ACCELERATION.md are about one sixteenth of it. For the Sun
$2GM/c^3=9.85$ µs, so the excess is 19 ns $\times(s/r)^3$. For the Earth it is 0.06 ps
$\times(s/r)^3$. For the rectangle of the positive program, with diagonal $s$, the smaller
shortfall is $\tfrac32Kt^3$ with $K=4m/r^3$ and $t=s/5$, which is
$2.4\times10^{-2}\,(2GM/c^3)(s/r)^3$: 0.24 µs $\times(s/r)^3$ for the Sun. The parts would
have to hover. Rotation is far easier to see: the round difference for four geostationary
satellites is 11.5 µs.

## Checks

```
.venv/bin/python -B observation/physical-memory/optical_check.py     # about 1 minute
```

- The curvatures in the table are computed symbolically from the optical metrics.
- For a mass, the checker integrates geodesics of the optical metric in three dimensions at
  $r=3.2,\,6,\,10,\,30$ (in units of $GM/c^2$, three orientations each). It builds the
  triangle of ACCELERATION.md in a plane through the centre and the rectangle of
  POSITIVE.md across the radius, and replays the two fixed programs on the resulting
  distances: 57 of 57 and 68 of 68 reads return 1.
- In hyperbolic space the negative program passes and the rectangle has every side too
  long. On a sphere the positive program passes and the triangle has every side too short.

## Status

The theorems are those of ACCELERATION.md and POSITIVE.md. The optical metrics are
classical: negative curvature outside a mass is in Gibbons and Werner (2008), the
hyperbolic static patch of de Sitter space in Gibbons and Warnick (2008). The table as a
list of outcomes of two register programs is new as far as a search shows.

Not settled:

1. Observers at rest in a rotating frame, where the one-form and the curvature are both
   present.
2. A program for positive curvature that is not fooled by loops (POSITIVE.md).
3. Whether the expansion of the universe leaves enough conformal time for the schedule is a
   question about the size of the apparatus, not about the sign. [HORIZONS.md](HORIZONS.md)
   gives the rule: every path of bounds must be shorter than the conformal lifetime. The
   loop test needs more than 5¼ times the time light takes around the loop.

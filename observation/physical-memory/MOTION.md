# Steady motion of the apparatus leaves no trace in the results; rotation does

This continues [the ladder](LADDER.md) and [the note on motion](FORWARD.md). The world is
the same: a write lands when its signal reaches the location, and a read returns the last
landing whose signal has reached it. Here the apparatus is **rigid**: the delay from each of
its parts (threads and locations) to each other part does not change with time. The whole
apparatus is then moved, and the question is which motions change the set of possible results.

| What is changed | Effect on the possible results |
|---|---|
| the clock of each part is shifted | none |
| the apparatus moves steadily through the medium, or a steady wind blows | none: the results are those of an apparatus at rest that is longer along the motion |
| the apparatus is made smaller, or confined to a bounded region for a bounded time | none |
| the apparatus turns | an eight-operation result becomes possible, in one handedness only |
| the apparatus accelerates rigidly | [45 operations can rule out stationary Euclidean positions](ACCELERATION.md) |

## What a table of delays can show

Write $\delta(p\to q)$ for the delay from part $p$ to part $q$. It satisfies the triangle
inequality and may differ from $\delta(q\to p)$. A read by thread $B$ sees a write by thread
$A$ to location $x$ when it comes at least $\delta(A\to x)+\delta(x\to B)$ after the write.

Replacing every $\delta(p\to q)$ by $\delta(p\to q)+o_q-o_p$ is the same as shifting the
clock of each part $p$ by $o_p$, and no result depends on it (LADDER.md). Two things survive
every such shift:

- each round trip $\delta(p\to q)+\delta(q\to p)$;
- for each closed round through several parts, the difference between its two senses.

A table can be shifted to one with equal delays in both directions exactly when every closed
round takes the same time in both senses. So the one-way delays themselves never show. This
is the conventionality of simultaneity, and in distributed computing the shifting argument
of Lundelius and Lynch.

## Steady motion

Let the medium move past the apparatus with velocity $v$, with signal speed 1 in the medium
and $\gamma=1/\sqrt{1-|v|^2}$. For parts at $a$ and $b$ with $r=b-a$,

$$
\delta(a\to b)=\gamma\,|Sr|-\gamma^2\,v\cdot r ,
$$

where $S$ stretches the component along $v$ by $\gamma$. The second term is a clock shift
$o(q)=-\gamma^2 v\cdot q$. The first is the delay in a still medium between the points
$\gamma Sa$ and $\gamma Sb$. So an apparatus in a wind gives exactly the results of an
apparatus at rest whose positions are stretched along the wind.

This does not need rigidity. The map
$(t,q)\mapsto(t+\gamma^2 v\cdot q,\ \gamma Sq)$ sends events of the windy world to events
of the still one, it is linear, and it preserves "can signal". So it carries every execution
of one world, with any motion of threads and locations, to an execution of the other. In
the coordinates of the medium the map is a Lorentz boost followed by a change of scale. It
appears here for any signal with a maximal speed, including sound in air.

Consequently no test of any size distinguishes steady motion from rest. If the apparatus
also contracts along its motion by $\gamma$, as matter held together by the same signals
does, even its shape is the same.

## The loop test

| Thread A | Thread B |
|---|---|
| read `y`, get 2 | `x := 2` |
| `y := 1` | `y := 2` |
| read `x`, get 0 | read `x`, get 1 |
| `x := 1` | read `y`, get 2 |

At each location the write of B lands first, so the final state is `x = 1`, `y = 1`.

**Claim.** In a rigid apparatus this result needs the round $A\to x\to B\to y\to A$ to take
less time than the round $A\to y\to B\to x\to A$. With equal delays in both directions the
two rounds are the same sum, so the result never happens, wherever the two locations are.

*Proof.* Let $a_1<a_2<a_3<a_4$ and $b_1<b_2<b_3<b_4$ be the times of the operations.

- A sees B's write of `y`: $a_1\ge b_2+\delta(B\to y)+\delta(y\to A)$.
- B sees A's write of `x`: $b_3\ge a_4+\delta(A\to x)+\delta(x\to B)$.
- A misses B's write of `x`: $a_3<b_1+\delta(B\to x)+\delta(x\to A)$.
- B misses A's write of `y`: $b_4<a_2+\delta(A\to y)+\delta(y\to B)$.

Add the first two and subtract the last two. The times leave
$(a_1-a_3)+(a_2-a_4)+(b_1-b_2)+(b_3-b_4)<0$, so the four delays of the first round sum to
less than the four of the second. The triangle inequality is not used. $\qquad\blacksquare$

The mirror test exchanges `x` and `y` and needs the opposite round to be faster.

**Exact condition and timing tolerance.** In a directed metric write
$\alpha,\beta,\gamma,\delta$ for the respective two-leg times
$AxB,ByA,AyB,BxA$. For a given $h>0$ the loop outcome with at least
$h$ between consecutive operations on each thread is possible exactly when

$$
3h<\min(\delta-\beta,\ \gamma-\alpha).
$$

Pair A's hit with A's miss, and B's hit with B's miss, in the proof above.
Each pair spans at least three local gaps. Conversely take

$$
a_k=\beta+kh,\qquad (b_1,b_2,b_3,b_4)=(0,h,a_4+\alpha,a_4+\alpha+h).
$$

The hits are on time and the misses strict. B's write of `x` lands first
since $B\to x$ is no longer than the route $B\to y\to A\to x$.
B's write of `y` already reached A before A wrote it. This checks forwarding
as well. Thus A and B must prefer opposite routes. The total round
difference alone can hide a failure of one of these two comparisons.
On a symmetric turning square the two differences agree, so the supremum
of the minimum gap is one sixth of the absolute round difference.

Put A, `x`, B, `y` a quarter turn apart on a circle of radius 1 that turns at rate $\Omega$,
with signals at speed 1 in the plane. A signal sent against the rotation meets its target
sooner. The two rounds then differ by $4\cdot\text{area}\cdot\Omega=8\Omega$ to first order,
the Sagnac time difference. The checker computes the delays from the moving positions: for
each sense of rotation exactly one of the two tests happens, down to the smallest rate
tried, and at rest neither does.

So a rigid apparatus that produces this result once is turning, or more exactly has a round
that is faster one way than the other, and the result says which way.
The converse can fail. The [three-site example](COMPLETE.md#what-follows)
has unequal loop times and no placement for these eight operations.
[Nine operations](LOOP.md) work in every space with an unequal loop. With complete
landing orders a different eight suffice. Both sizes are minimal.

The result is allowed by PSO and by the maximal-speed rules of FORWARD.md. TSO, SRA and
release-acquire forbid it. It is not the eight-operation test of FORWARD.md, which no rigid
apparatus produces at all.

**Eight is minimal** for separating rigid directed metrics from symmetric
metrics with arbitrary register placement. A directed metric execution passes
the [moving-world criterion](FORWARD.md#maximal-speed-with-motion).
Every graph path is causal by the directed triangle inequality. A cycle
would require strict progress back to its start, a path from a write issue
to an earlier landing would beat first arrival, and a path from a missed
landing to its read would make it visible. Coherence follows from FIFO.
The [seven-operation reduction and exhaustive replay](FORWARD.md#why-seven-is-the-last-size-with-no-advantage-from-motion)
therefore supply a symmetric metric through seven operations, including
the three-location cases. The lower bound also holds if only values are
observed, since replay preserves the entire history.

Among the 14,228,125 executions of two
threads with four operations each on two locations, exactly two need them up to renaming:
the test above, and the variant in which A does both reads before both writes. The count of eight operations is forced for a result that reads one
round directly: the inequality contains eight different delays, and each comes from a
different operation.

## Three labs that each hold their own value

When every location stays with its only writer, three threads suffice.

| Lab 0 | Lab 1 | Lab 2 |
|---|---|---|
| `a := 1` | `b := 1` | `c := 1` |
| read `c`, get 1 | read `a`, get 1 | read `b`, get 1 |
| read `b`, get 0 | read `c`, get 0 | read `a`, get 0 |

Each lab sees the write of the neighbour on one side and then misses the write of the
neighbour on the other. Adding the six conditions gives
$\delta(2\to0)+\delta(0\to1)+\delta(1\to2)<\delta(1\to0)+\delta(2\to1)+\delta(0\to2)$.
Conversely the result happens when the right side exceeds the left by less than three
times the slack of the tightest triangle inequality (800 random tables agree).

- Symmetric delays never produce it. A turning ring produces it in one sense only; this is
  replayed on the moving labs.
- The assumption matters. If a location may sit away from its writer, a still world
  produces this result: put the value of each lab next to the following lab. The loop
  test has no such escape.
- Release-acquire and SRA allow both senses. So for single-writer worlds there are three
  levels: fixed positions with symmetric delays, fixed positions, and moving threads (which
  is release-acquire). They first separate at exactly nine operations (this test) and exactly
  twelve, by the [search in FORWARD](FORWARD.md#nine-and-twelve-are-minimal).
- Among single-writer programs with thread lengths (2,2,2), (3,2,2), (2,2,2,1), (2,2,1,1)
  and, for one location per thread, (3,3,2) and (4,2,2), no execution separates symmetric
  from asymmetric tables. Among the (3,3,3) programs with one write per thread exactly the
  two senses of this test do.

## On Earth

For light the two senses of a round fixed to the Earth differ by $4A\Omega/c^2$, where $A$
is the area of the round projected on the equatorial plane and $4\Omega/c^2=3.2\times10^{-21}$
s/m², to first order in rotation. Fixed endpoint transmit and receive
latencies cancel in the round difference when they are independent of
the link. They can still change the two separate route comparisons.

| Round | Area | Difference |
|---|---|---|
| four geostationary satellites a quarter turn apart (two threads, two memories) | $3.6\times10^{15}$ m² | 11.5 µs |
| three geostationary satellites a third of a turn apart | $2.3\times10^{15}$ m² | 7.5 µs |
| three ground stations 1000 km apart near a pole | $4.3\times10^{11}$ m² | 1.4 ns |

**Idealized prediction.** In the rigid geostationary square with identical
endpoint delays the westward outcome allows a minimum local gap strictly
below about $11.5/6=1.92$ µs. The mirror outcome is impossible in that
model. Actual link delays and scheduling uncertainty would have to be
checked separately. With the satellites at rest in a non-rotating frame
neither result happens.

A ring-laser gyroscope measures the same difference by interference. The loop test reads its
sign from eight operations and no clock.

## Size and extent

**Any open piece of flat spacetime does everything flat spacetime does.** Take the diamond
$D$ of events that an event $p$ can signal and that can signal a later event $q$. Signals
between events of $D$ stay in $D$. Any finite set of events of flat spacetime is moved into
$D$ by a translation and a change of scale, which preserve "can signal", paths slower than
signals, and first arrivals. So $D$ taken as a world has exactly the executions of the
whole space.

With two or more dimensions of space, $D$ and the whole spacetime are not conformally
equivalent: by Liouville's theorem a conformal map defined on all of flat spacetime is a
similarity, and a similarity is onto. So the collection of all finite untimed experiments
does not determine a spacetime up to conformal equivalence. It determines which finite
patterns of "can signal" occur, and that set has no length scale and no extent. The
theorems of Hawking, King and McCarthy and of Malament recover the conformal class from
"can signal" on all events at once, which is one infinite experiment.
Already [one countable register experiment](DIAMOND.md) in the plane
rules out every bounded diamond of finite dimension, even allowing
finite-time accumulation. Histories with a common past event always fit.

### Flat space is the least world of its dimension

Every finite execution in flat spacetime with $d$ space dimensions
occurs inside any prescribed open set of a smooth strongly causal
spacetime of the same dimension. Here threads and locations may move
freely on timelike paths and signals use the full causal cones.

**Make the comparisons strict.** Move each read a little later along
its thread. Each external source is now strictly in its past and each
miss stays a miss by openness and finiteness. Preserve program order.
These comparisons and the landing order suffice even with forwarding,
by the [forwarding observation](FORWARD.md#eliminate-forwarding-choices).
Interpolate linearly between issues on each thread and between landings
on each location, extending the paths constantly in space at both ends.
The maximum speed $v$ is strictly less than 1. Each original landing
still has the right lightlike separation from its issue (possibly zero)
and is still first by the speed bound.

**A quantitative tolerance.** For each external source and each missed
landing take the absolute value of
$t_{\rm read}-t_{\rm land}-\|x_{\rm read}-x_{\rm land}\|$.
Choose $a>0$ with $2a$ less than every such margin and every gap
between consecutive landings on the same location. Ignore empty lists.
Let $F$ bound the time span of all marked issues and landings. Choose

$$
0<\epsilon<\frac{(1-v)a}{F+a}.
$$

Use coordinates in which speeds at most $1-\epsilon$ are timelike
and all causal speeds are at most $1+\epsilon$. For a write of original
flight time $f$, at $a$ after its nominal landing the target is at
distance at most $f+va<(1-\epsilon)(f+a)$. At $a$ before, either
the write has yet to issue or the distance is at least
$f-va>(1+\epsilon)(f-a)$. Thus the first arrival moves by less than
$a$. The order of landings survives. At each read the time and position
changes of the source together with the cone error cost at most

$$
(1+v)a+\epsilon(F+a)<2a.
$$

Hence all required hits and misses survive. A negative elapsed time
already forbids reachability. The estimates also cover a write issued
at its location.

**Use a small chart.** Choose coordinates orthonormal at an interior
point and shrink to get those cone bounds by continuity. Inside the
chart use a [causally convex, globally hyperbolic neighbourhood](https://arxiv.org/pdf/1308.6675#page=25)
(Minguzzi, Remark 14). Translate and uniformly shrink the construction
into a coordinate box inside it. All the bounds scale together. Straight
segments in the box supply the inner speed bound, and causal convexity
prevents shortcuts outside the chart. Include enough stationary
extension into the past for each location to reach every relevant
read at speed $1-\epsilon$, and extend past all issues and arrival
brackets. Closed causal reachability there gives the first and last
reachable points on these compact path segments. This proves the claim.

Together with [the sup-norm statement](DIMENSION.md#one-family-of-spaces-does-everything)
this orders the worlds: line, plane, space, and so on, then all Euclidean spaces together,
which still miss executions (GEOMETRY.md), then the spaces with the sup norm, which miss
none.

## What is new here and what is not

- Classical: the invariance of results under clock shifts as a statement about synchronization;
  the boost as the map that preserves "can signal" (Alexandrov, Zeeman); the Sagnac
  difference; the theorems quoted in the last section.
- New as far as two searches show: reading these as statements about memory tests, the two
  tests with their proofs, the role of where a value is stored, and the diamond as an answer
  to the question whether finite experiments fix the conformal class. The searches found no
  earlier link between the Sagnac effect and consistency tests. That is weak evidence.

## Further questions

How small is a test for [negative curvature of stationary signal distances](ACCELERATION.md)?
Can [the countable separation](DIAMOND.md) use finitely many readers
per bit and still give each operation only finitely many causal
predecessors along program order and reads-from edges?

## Checks

```
.venv/bin/python -B observation/physical-memory/rotation_check.py            # about 1 minute
.venv/bin/python -B observation/physical-memory/rotation_check.py --search   # about 25 minutes
```

The checker decides each test by linear programming over schedules and, where stated, over
tables. Turning worlds are given by positions on a turning circle, and delays are first
meeting times found by bisection. `--search` adds the seven-operation programs on two
locations and the larger single-writer shapes. The searches at eight and nine operations
quoted above were run once with the same functions.

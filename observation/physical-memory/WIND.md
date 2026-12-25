# All the ways to stand still in flat spacetime

Call people **still** if all signals between them always take the same time on their clocks.
[FLOW](FLOW.md) shows what such people find if no loop is faster one way: flat space or
hyperbolic space. This note drops the condition on loops.

- **There are four kinds.** Flat space that turns, hyperbolic space with a steady wind, and
  two special motions.
- A wind means that the people are carried along a rigid motion of the space, slower than
  signals. The turntable is the first kind.
- In the two special kinds no steady wind over a flat or hyperbolic space explains what they
  find.
- In every case except a space without wind, some loop is faster one way.

The setting is that of [FLOW](FLOW.md#statement): $d\ge2$, clocks that run from $-\infty$ to
$\infty$, constant directed delays, and people whose events are dense in some open region.

## Statement

**Theorem.** Up to the unit of the clocks and a map of spacetime that keeps light cones, the
people move in one of the following ways. All four occur.

| Kind | Where a person is when their clock shows $s$ | What they find |
|---|---|---|
| 1 | $(s,\ e^{sR}x)$, with $R$ a rotation in $d$ dimensions | flat space, turning |
| 2 | $e^{s}\,e^{sM}w$, with $w$ in the hyperboloid and $e^{sM}$ Lorentz transformations | hyperbolic space with a wind |
| 3 | $u=u_0+s,\quad y=y_0+u_0s+\tfrac12s^2,\quad v=v_0+2y_0s+u_0s^2+\tfrac13s^3$ | see below |
| 4 | $u=u_0+s,\quad y=y_0e^{s},\quad v=v_0e^{2s}$ | see below |

Here $u=t-x$ and $v=t+x$ are the two light coordinates and $y$ is a third one. If there
are more dimensions, the others can turn in kind 3, as $e^{sR}z$. In kind 4 all $d-1$
directions other than $u,v$ behave alike, and they can turn while they grow, as
$e^{s}e^{sR}y$.

- Kind 1 fills the region $|Rx|<1$. With $R=0$ the people float in parallel.
- Kind 2 is people who fly apart from one event and are at the same time turned, pushed or
  both. They fill the part of the hyperbolic space where the wind $Mw$ has speed below 1.
  In the plane the wind can be a turn about a point, a push along a line at a rate below 1,
  or a slide around a point at infinity.
- Kind 3 fills $y>u^2/2$ if there are no other dimensions. Each person has constant
  acceleration, and the direction of the acceleration changes at a critical rate. The motion
  is known as the semicubical parabola or cusp.
- Kind 4 fills $v>y^2/2$ if there are no other dimensions.

**Corollary.** All loops take the same time both ways exactly in kinds 1 and 2 without wind.

## Proof

By [FLOW, part 1](FLOW.md#statement) advancing all clocks by $s$ is one map of spacetime.
In the larger space with signature $(2,D)$, $D=d+1$, it is $e^{sK}$ with $K$ skew. An
event has a null vector $Y$ there. Two events of one person are in timelike separation, so

$$
g(s)=Y\cdot e^{sK}Y>0\quad\text{for all }s\ne0 .
$$

This holds for people that are dense in an open region.

**The possible blocks.** A skew map splits the space into orthogonal invariant blocks, and
the list of blocks is classical. We have two negative directions to distribute. The blocks
without a negative direction are lines where $K=0$ and planes that turn. Those with one or
two are as follows. Here $J_k$ is a nilpotent block of size $k$.

| Negative directions | Blocks |
|---|---|
| one | a line with $K=0$; a boost plane; $J_3$ with signature $(1,2)$ |
| two | a plane that turns; $J_3$ with $(2,1)$; $J_5$ with $(2,3)$; two $J_2$ with eigenvalue 0; $J_2$ with eigenvalues $\pm\lambda$; four eigenvalues $\pm\lambda\pm i\omega$; $J_2$ and $J_3$ with $\pm i\omega$ |

**Those that fail.** Write $c$ for the part of $Y$ in the blocks without negative
directions.

- *A negative plane that turns by $\omega$.* The part there has square $-|c|^2$. At
  $s=2\pi/\omega$ it is back, so $g(s)=c\cdot e^{sK}c-|c|^2\le0$.
- *Two $J_2$ with eigenvalue 0.* The terms linear in $s$ cancel and again
  $g(s)=c\cdot e^{sK}c-|c|^2\le0$.
- *$J_2$ or $J_3$ with $\pm i\omega$, and $\pm\lambda\pm i\omega$.* For large $s$ the
  leading term of $g$ is $s\sin\omega s$, $s^2\cos\omega s$ or
  $e^{\lambda s}\cos(\omega s-\varphi)$ times a number that is not zero for almost all
  $Y$. It takes both signs.
- *Two blocks with one negative direction each and no boost.* For a line $K=0$. For $J_3$
  with $(1,2)$ the vector $KY$ is spacelike or null, and the block contributes
  $Y^2-\tfrac12s^2(KY)^2$. So $g\le0$.
- *Two boosts with the same rate.* The squares of the two parts add up to $-|c|^2$, so
  $g(s)=c\cdot e^{sK}c-|c|^2\cosh\lambda s\le0$.

**Those that remain.**

- *$J_3$ with $(2,1)$.* This is the time translation of FLOW. The other directions are
  positive and can only turn. This is kind 1.
- *A boost and another block with one negative direction.* If both are boosts take the
  faster one first. Its plane is the plane $P$ of FLOW. The part of $Y$ in $P$ has
  positive square, since otherwise this part makes $g(s)$ negative for large $s$. So the
  parts of $Y$ are $f\cosh\lambda s+e\sinh\lambda s$ and a vector $w$ with $w^2=-1$ in
  the hyperboloid, after scaling. The rest of $K$ is any Lorentz generator $M$ on
  $P^\perp$. Then $g(s)=\cosh\lambda s-\cosh\operatorname{dist}(w,e^{sM}w)$. This is
  positive for all $s\ne0$ if the wind at $w$ is slower than $\lambda$, and not if it is
  faster. This is kind 2, with $\lambda=1$.
- *$J_5$ with $(2,3)$.* If $c=0$, then $g(s)=-\tfrac12s^2(KY)^2+\tfrac1{24}s^4(K^2Y)^2$. The
  signature makes $(K^2Y)^2\ge0$, and $(KY)^2<0$ on an open set. This is kind 3.
- *$J_2$ with $\pm\lambda$.* If $c=0$, then $g(s)=2\nu s\sinh\lambda s$ with $\nu>0$ on an
  open set. This is kind 4, with $\lambda=1$.

In the last two cases a small $c$ does not matter. A turn $R$ contributes
$c\cdot e^{sR}c-|c|^2\ge-\tfrac12s^2|Rc|^2$. In the last case there is also
$-|c|^2(\cosh\lambda s-1)\ge-\tfrac12|c|^2\lambda s\sinh\lambda s$. Both are smaller than
the terms above for all $s$ if $c$ is small. The motions in the table have these $K$,
as one sees from how they act on $(1,X,X^2/2)$. They stay in ordinary spacetime for all
$s$. That signals between two people always arrive follows from the growth of $g$ for
their two vectors. $\square$

*Corollary.* By [FLOW](FLOW.md#reversal-is-a-reflection) equal loops force $K$ to have
rank two. In the list this happens for a time translation or a boost with nothing else.

*No wind explains kinds 3 and 4.* A static family that the flow carries along would give a
generator $K_0$ of rank two that commutes with $K$ and has a negative vector in its image.
In kind 3 what commutes with $K$ is $aJ_5+bJ_5^3$, turns of the other directions, and maps
that exchange a fixed other direction with the null vector $n$ in the image of $J_5^4$.
For rank two $a=0$. Then the image is spanned by null vectors orthogonal to each other and
by positive directions, and has no negative vector. In kind 4 it is $a+bN$ on the block,
with $N$ its nilpotent part, and turns. Again $a=0$ for rank two, and the image has no
negative vector.

## What it adds to the picture

- **Turning is not the only cause of unequal loops.** People who fly apart and are pushed in
  one direction find them, and so do kinds 3 and 4.
- The list of [STILL](STILL.md#different-people-can-be-called-still) is complete in this
  sense. Accelerated people and people in a diamond are kind 2 without wind, seen through a
  map that keeps light cones.
- Kind 3 lies between kinds 1 and 2. Compare the acceleration of a person with the rate at
  which its direction turns. If it turns faster, the person can be on a turntable. If it
  turns slower, they can be in a hyperbolic space with a slide. Kind 3 is the case of
  equality.
- All of them allow every order of flat space, because they fill an open region. So these
  differences are not visible once parts may move freely.

## What is new and what is not

- Known: the motions in kinds 1 to 3 that keep distances, by Letaw (1981), with [all
  dimensions by Bunney (2023)](https://arxiv.org/abs/2310.04359). The normal forms of skew
  maps. A space with a wind as a picture of a stationary spacetime (Gibbons, Herdeiro,
  Warnick and Werner, 2009). Letaw and this paper are cited from memory.
- Added here: the list with maps that only keep light cones, and its reading as what people
  with clocks can find. In a short search we did not find it. Bunney remarks that the
  signature of the larger group needs new techniques. We saw a summary of that paper.
- No person has read the proof.

## Checks

```
.venv/bin/python -B observation/physical-memory/wind_check.py   # about 15 seconds
```

- For 2, 3 and 4 dimensions of space it builds one flow for each of the 70 combinations of
  blocks and tests $g(s)>0$ for 6,000 random null vectors and 240 times. Exactly the 32
  combinations of the theorem pass for some vector.
- In a plane it follows people of kinds 1 to 4, with each kind of wind, finds the arrival of
  signals by bisection, and compares delays at three times. They are constant. Loops are
  equal only for people in parallel and people who fly apart.

These are floating-point checks of examples.

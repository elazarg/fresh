# Can register reads detect positive curvature?

**Yes, with stationary parts.** There is one program of 164 ordinary reads and writes, run by
four threads on 48 bits that start at 0. For parts at rest in a complete, simply connected
Riemannian manifold, some placement and schedule make every read return 1 **if and only if
some tangent plane has positive sectional curvature**. Near such a plane arbitrarily small
placements work.

Together with [the program for negative curvature](ACCELERATION.md) this singles out
Euclidean space: it is the only complete, simply connected manifold on which neither program
can return all ones.

Simple connectivity is needed. The program also runs on a circle, and so on a flat torus.

A program of [35 operations](COMPACT.md#positive-curvature-with-35-operations) does the same with
three threads and three registers that hold small numbers. The one below uses bits, and its proof
needs no computed identity.

The rules are those of [the ladder](LADDER.md) with all parts fixed and delays equal to
distances. The negative results allow every bit to be stored anywhere.

## The program

Threads $A,B,C,D$ sit at the corners of a quadrilateral with sides $AB,BC,CD,DA$ and
diagonals $AC,BD$. A block for three corners $s,m,e$ with parameters $p,q$ forces

$$
q\,d(s,e)>p\,d(s,m)
$$

and costs $4p+6q$ operations.

1. **Exchanges.** $p$ times in succession, $s$ writes 1 to a fresh bit and $m$ reads 1 from
   it, then $m$ writes 1 to another fresh bit and $s$ reads 1 from it. A fresh bit shows 1
   only after the write has reached it, and the reader sees that only after a further
   delay. By the triangle inequality the read comes at least $d(s,m)$ after the write was
   issued, wherever the bit is. So the $p$ exchanges take at least $2p\,d(s,m)$ of the time
   of $s$.
2. **Links.** $2q$ links between $s$ and $e$ on two more bits, exactly as in
   [ACCELERATION.md](ACCELERATION.md#how-the-bits-measure-a-triangle). Link $h$ has a local
   write of 0 at time $u_h$, a remote write of 1 at time $w_h$ and a local read of 1, and
   forces $u_h-w_h<d(s,e)$. In program order $u_0$ comes after the last exchange, each
   $w_h$ before $u_{h+1}$, and $w_{2q-1}$ before the first exchange.

Telescoping as there,

$$
2p\,d(s,m)\le u_0-w_{2q-1}\le\sum_h(u_h-w_h)<2q\,d(s,e).
$$

The program is four blocks, one after another.

| Block | $s,m,e$ | $p/q$ | Forces | Operations |
|---|---|---|---|---:|
| 1 | $A,B,C$ | $5/3$ | $3\,AC>5\,AB$ | 38 |
| 2 | $C,B,A$ | $5/4$ | $4\,AC>5\,BC$ | 44 |
| 3 | $D,C,B$ | $5/3$ | $3\,BD>5\,CD$ | 38 |
| 4 | $D,A,B$ | $5/4$ | $4\,BD>5\,DA$ | 44 |

Since $(3/5)^2+(4/5)^2=1$, the outcome forces

$$
AB^2+BC^2<AC^2,\qquad CD^2+DA^2<BD^2 .
$$

## Why spaces of nonpositive curvature fail

In a space of nonpositive curvature in the large (a CAT(0) space), a point $y$ and the
midpoint $n$ of two points $x,z$ satisfy
$d(y,n)^2\le\tfrac12d(y,x)^2+\tfrac12d(y,z)^2-\tfrac14d(x,z)^2$.
Apply this to $B$ and to $D$ with $n$ the midpoint of $A$ and $C$, and use
$BD^2\le(Bn+nD)^2\le2\,Bn^2+2\,nD^2$:

$$
AC^2+BD^2\le AB^2+BC^2+CD^2+DA^2 .
$$

The two forced inequalities add up to the opposite. So the outcome is impossible in
Euclidean spaces of every dimension, in hyperbolic spaces, in trees, and by the
Cartan–Hadamard theorem in every complete, simply connected manifold whose sectional
curvatures are all at most zero.

This is the quadrilateral inequality. Berg and Nikolaev showed that it characterizes CAT(0)
spaces among geodesic spaces; only the easy direction is used here.

## Why positive curvature passes

The flat rectangle with sides 3, 4 and diagonals 5 turns all four forced inequalities into
equalities. Let a plane at a point $o$ have curvature $K>0$. Take vectors $a,b$ of length
$5/2$ in it at angle $2\arcsin(3/5)$, and put the corners at $\exp_o(\pm ta)$,
$\exp_o(\pm tb)$. For small $t$ the diagonals are exactly $5t$, and the distance expansion
quoted in ACCELERATION.md gives, with $\|a\wedge b\|=6$,

$$
\text{side}^2=t^2\|a\mp b\|^2-\frac K3\,t^4\,\|a\wedge b\|^2+O(t^5).
$$

So the sides fall short of $3t$ and $4t$ by about $2Kt^3$ and $\tfrac32Kt^3$. Store every
bit at its first writer. For a block with $d=d(s,m)$, $L=d(s,e)$ and
$\delta=L-(p/q)d>0$ put $e=\delta/16$ and use the schedule of ACCELERATION.md with exchange
$k$ at times $kF,\ kF+d+e,\ kF+d+2e,\ kF+2d+3e$ for $F=2d+4e$. The local orders are the same
for all small defects, which defines the one fixed program.

## Loops

Four points evenly spaced on a circle of length 4 have sides 1 and diagonals 2, and all four
forced inequalities hold with room. The same four points lie on a closed geodesic of a flat
torus. So without simple connectivity the outcome does not show curvature. What the program
detects in general is that the space is not CAT(0).

A shorter program with $p/q=3/2$ in all four blocks has 96 operations. It fails in every
CAT(0) space, because it forces each side below $2/3$ of a diagonal, and it runs on a
circle, hence on a great circle of a sphere.

## Two programs and Euclidean space

| Space of delays | Program for negative curvature (171) | Program for positive curvature (164) |
|---|---|---|
| Euclidean space | fails | fails |
| hyperbolic space | runs | fails |
| sphere | fails | runs |
| outside a static mass ([OPTICAL.md](OPTICAL.md)) | runs | runs |
| flat torus | fails | runs, around a loop |

A complete manifold on which the first fails has no negative sectional curvature. A
complete, simply connected manifold on which the second fails has no positive one. A
complete, simply connected flat manifold is Euclidean space. So among complete, simply
connected manifolds the pair of answers "fails, fails" means Euclidean space and nothing
else. With the later program of 17 operations simple connectivity is not needed: among **all**
complete manifolds the pair means Euclidean space or a circle ([SPACES](SPACES.md#every-complete-space)).

Both impossibility proofs go beyond manifolds. The inequality behind the first holds in all
spaces of nonnegative curvature in the sense of Alexandrov (it is the inequality of Lang,
Schroeder and Sturm). The second holds in all CAT(0) spaces.

## Checks

```
.venv/bin/python -B observation/physical-memory/positive_check.py --show   # a few seconds
```

- The checker builds the schedule for 16 combinations of four independent side defects and
  for the excluded flat endpoint, verifies that the local orders never change, and replays
  each schedule exactly: 164 operations, 68 reads, all 1.
- On a sphere the program runs at four scales, with an exact replay at the smallest. On the
  flat rectangle and in 400 random flat or hyperbolic placements it does not. These negative
  trials support the proof and do not replace it.
- Both programs run on a circle.
- [optical_check.py](optical_check.py) replays the program on a rectangle outside a static
  mass.

## Status

The quadrilateral inequality is classical (Berg and Nikolaev 2008, with a short proof by
Sato 2009; it is Enflo's roundness 2). The program, the statement and the corollary about
Euclidean space are new as far as a search shows. That a finite experiment without clocks
can show that *spacetime* is curved is due to Nenashev and Baranovskii (2023). Theirs does
not see the curvature of a static sphere locally ([PRIOR](PRIOR.md)). The impossibility proof above has been
read by two sessions and by no person.

[COMPLETE.md](COMPLETE.md) gives another schedule, for which one program of 164 operations
returns all ones on every four points that satisfy the four inequalities, not only near
the flat rectangle.

Not settled:

1. The shortest program. [COMPACT.md](COMPACT.md) has one of 35 operations and shows that
   ten are too few.
2. Whether some program runs exactly when a sectional curvature is positive, with no
   assumption on loops.
3. The same question for parts at rest in a rotating frame.

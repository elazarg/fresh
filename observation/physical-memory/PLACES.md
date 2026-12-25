# Counting places

How many operations does it take to show that there are at least $n$ different places? All parts are
at rest, and threads and registers can be put anywhere. Ask for **one test that works in every space
with at least $n$ points**, and in no smaller one.

| Different places | 2 | 3 | 4 | 5 | 6 | $n\ge4$ |
|---|---:|---:|---:|---:|---:|---:|
| One test for every space | **4** | **7** | **10** | 13–15 | 19–21 | $\frac{n(n+1)}2-2$ to $\frac{n(n+1)}2$ |
| A test for $n$ points in a row | 4 | 7 | 10 | 13 | 16 | at most $3n-2$ |

The bold numbers are exact. All upper bounds need only the values that reads return. The lower bounds
hold even if one sees the complete landing orders, so [seeing the orders](ORDERS.md) saves at most two
operations here, and none up to four places.

**Why the first row is quadratic.** In a space whose points are all equally far apart, a single
operation can tell only whether its thread and its register are at the same place. Showing that $n$
things are all different with such questions takes one question for each pair. If the distances
differ, they can be compared like numbers, and a chain of $n-1$ comparisons is enough.

## The test

For three and for four places:

```
O  Wx1 Wy1 Wx2              O  Wx1 Wy1 Wz1 Wy2
A  Rx2 Ry0                  A  Ry2 Rx0 Rz0
B  Ry1 Rx0                  B  Rz1 Rx0 Ry0
```

In general let $n\ge3$ and $m=n-1$, with registers $r_1,\dots,r_m$.

* O writes 1 to $r_1,\dots,r_m$ in this order, and then 2 to $r_{m-1}$.
* For $2\le i\le m$ with $i\ne m-1$, thread $T_i$ reads 1 from $r_i$, and then 0 from each of
  $r_1,\dots,r_{i-1}$.
* $T_{m-1}$ reads 2 from $r_{m-1}$, and then 0 from each of $r_1,\dots,r_{m-2}$ and from $r_m$.

These are 7 operations for $n=3$ and $n(n+1)/2$ for $n\ge4$. For $n=2$ take the
[four operations](SPACES.md) `Wx1 Wy1 | Ry1 Rx0`.

**Theorem 1.** At rest, the outcome is possible in a metric space exactly if the space has at least $n$ points.

*It needs $n$ points.* Suppose $T_i$ sees the write to $r_i$ and afterwards still misses $r_j$. O issued
that write to $r_i$ after its first write to $r_j$. So the way through $r_i$ is strictly shorter,

$$
Or_i+r_iT_i<Or_j+r_jT_i .
$$

Hence $r_i\ne r_j$. Also $r_j\ne O$, since otherwise the right side is $OT_i$, and no way
from O to $T_i$ is shorter. Every pair of registers is compared by one of the threads, and every register is missed
by one of them. So $O,r_1,\dots,r_m$ are $n$ different points.

*Any $n$ points are enough.* Call two of them neighbours if none of the others lies between them, where $b$ lies
between $a$ and $c$ if $ab+bc=ac$. Any two points are joined by a chain of neighbours: if they are not
neighbours, go through a point between them. Since $n\ge3$, some point has two neighbours. Put O
there, and $r_{m-1}$ and $r_m$ at two neighbours. Put the other registers at the remaining points
so that $Or_1\ge Or_2\ge\dots\ge Or_{m-2}$, and each $T_i$ at $r_i$. The
inequality above now says that $r_j$ is not between O and $r_i$. For $i\ge m-1$ this holds because $r_i$ is a
neighbour. For $i\le m-2$ it holds because $j<i$, so $r_j$ is at least as far from O as $r_i$. Finally let O issue all its
writes in a short burst, and let each $T_i$ do its reads in a short burst as soon as its first value arrives. $\square$

**Most of the places are held by registers.** One is held by the thread O and $n-1$ by registers. The readers can
stand at registers too. This is the same economy as in the [nine-operation loop test](LOOP.md), where
two corners of the triangle are registers.

## Nothing shorter can work in every space

**Theorem 2.** Suppose an outcome is possible with $n\ge2$ equidistant points and impossible with $n-1$, all at rest.
Then it has at least $n(n-1)/2+n-2=n(n+1)/2-2$ operations, even if it specifies the complete landing orders.

*Proof.* Take a successful placement. It uses all $n$ points.

1. **Every pair of points has an operation of its own**, by a thread at one of them on a register at the other. Otherwise
   merge the two points. No operation changes its distance, so the same schedule works with $n-1$ points.
2. **At least $n-2$ points have a local operation**, by a thread on a register at the same point. Let $U$ be the set of
   the other points. Collect all threads of $U$ at one new point and all its registers at another. A thread and a register of
   $U$ that shared an operation were at different points, and still are. So again no distance changes. Now
   $n-|U|+2$ points are enough, and therefore $|U|\le2$.

These operations are all different. $\square$

A test for every space must in particular separate $n$ equidistant points from $n-1$. This gives the
lower bounds in the first row from $n=5$ on. For $n=3$ and $n=4$ the bound is only 4 and 8, and
a finite search does the rest. It finds that every history through **six** operations that fits
three equidistant points also fits two, and that every history through **nine** that fits four also
fits three. Up to renaming there are 28 exceptions at seven. A run with `places 10 4`, through
993 million histories, lists 107 at ten.

*The search.* [places_search.cpp](places_search.cpp) lists the histories with complete orders, with a
placement that uses every point and has an operation for every pair. If a single operation connects two points, merging
them can only hurt a loop that enters a write from its register and leaves by its thread, or that enters a read from
its thread and leaves by its register. So such a write is not the last operation of its thread nor the first
of its register, and such a read is not the first operation of its thread and misses a later write. This leaves
1.5 million histories at size seven for three points and 5.5 million at size nine for four. Each is tried at all placements on one
point fewer.

**A bound on all programs.** Let $N$ be the number of operations. With $N<n(n+1)/2-2$, everything possible at any number of
equidistant points is possible at fewer than $n$ of them. So programs of this size cannot count equidistant places beyond about $\sqrt{2N}$.

## Unequal distances are cheaper

Let B write the registers in one order, and let A see them arrive in the other.

```
A  Rx1 Ry0 Ry1 Rz0 Rz1 Rw0
B  Ww1 Wz1 Wy1 Wx1
```

With $n$ registers these are $3n-2$ operations. They say exactly that the ways from B through the registers to A
have $n$ different lengths,

$$
Ax+xB<Ay+yB<Az+zB<Aw+wB .
$$

So the registers are at $n$ different places. Such an outcome is possible if some point has $n$ different distances to the points
of the space, counting the distance zero to itself: put A and B there. The end of a row of $n$ points is an
example. Equidistant points have only two distances, and only two different lengths once A and B are fixed. There
the test fails for every $n\ge3$.

In any space, $N$ operations never need more than $N$ places. A thread with one operation can stand at its register, and
a register with one operation at its thread. Each remaining thread or register has at least two operations, so there are
at most $N/2$ of either.

## Is C farther from A than B is?

Now let the places of three threads A, B, C be **given**. They may coincide. Registers and any additional threads are free. Ask for a test
of $AC>AB$ that works in every space.

| Observation | Minimum |
|---|---:|
| Read values | **10** |
| Read values and last values, or complete landing orders | **8** |

The eight is the [price of a comparison](COMPLETE.md#the-price-of-a-comparison) for $p=q=1$. With
reads alone that theorem leaves eight to ten. Ten is attained by the general construction, here

```
A  Wz2 Wx1 Ry1 Ww1 Rw2
B  Rx1 Wy1
C  Ww2 Wz1 Rz2
```

A's middle operations are a round trip to B, which takes at least $2AB$. The writes on $z$ and $w$ show that less than $2AC$
passed meanwhile. For C issued its write to $w$ before its write to $z$. C's write to $z$ landed before A's, so A's
first operation came at most $AC$ before C's write. On $w$ A's write landed first, so it came less than $AC$ after
C's. The last reads of A and C only show these two orders.

**No nine operations do this with reads alone.** The same program lists all outcomes with nine operations up to renaming, 5.1 million with a few repeated, in
which each thread begins with something other than a read of 0 and does not end with an unread write. (Such operations
could be moved far away in time and dropped. If a program writes a value twice, fix which write each read sees.) A test must be possible with A and B at one point and C at another. It must
be impossible whenever $AC\le AB$. Of the outcomes that meet these conditions on two points, each becomes possible with $AC\le AB$
in one of four small tables: three equidistant points, a row of four, a ring of four, and the
six points of the [two layers](COMPLETE.md#the-price-of-a-comparison) with $AB=AC=BC=4$ and $h=1$. The same holds with fewer operations.

For other ratios $p/q$ the gap between $4p+4q$ and $4p+6q$ with reads alone remains open.

## Check

    .venv/bin/python -B observation/physical-memory/places_check.py [--full]

It replays both families of programs for up to eight places in random metric spaces, on rows, on rings and at equidistant
points. It checks that the inequalities above are loops of the programs, and tries all placements in random spaces with one
point too few. It verifies the ten operations with exact linear arithmetic over all metric spaces. It runs the
searches, except for the comparison with nine operations, which needs `--full` and takes about 80 seconds of processor time.
No person has read the proofs.

## Not settled

* **Five places.** Are 13 or 14 operations enough? For four places neither eight nor nine are.
* **Points in a row.** Is $3n-2$ the least for $n\ge4$?

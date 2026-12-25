# Nine operations detect any unequal loop

All parts are at rest. Delays can depend on direction and obey the triangle inequality.
Threads and registers can be placed anywhere. Ask for **one test that works in every
space with an unequal loop**, and nowhere else.

| Observation | Minimum |
|---|---:|
| Read values | **9** |
| Read values and last values | **9** |
| Read values and complete landing orders | **8** |

The same minima hold for separating **one directed triangle from the ordinary line**.
They give a [gap between orders and last values](ORDERS.md) even with free placement.

There is also an exact measurement. Require at least $h>0$ between consecutive operations
on each thread. Either test works precisely when **some triangle has loop times differing
by more than $4h$**. Thus the supremum of the feasible gaps is one quarter of the
supremum of the absolute differences. Take the gap to be zero if the test never succeeds.

## The two programs

Read across each thread. All registers start at 0. First use read values alone.

```
A  Wx1 Wy1 Rx2 Ry1
B  Ry1 Wx2 Wy2
C  Ry2 Rx0
```

A sees B's reply on $x$ while still seeing its own value on $y$. C sees B's second
write while still missing A's first. These reads also force the orders $1,2$ at both
registers. A must see a newer $x$ than its own write, and B sees A's $y$ before overwriting
it.

With complete orders use this program instead. Require $1,2,3$ on $x$ and $1,2$ on $y$.

```
A  Wx2 Wy1 Rx3 Ry1
B  Ry1 Wx3
C  Wy2 Wx1
```

**The triangle is formed by A and the two registers.** B and C can both stand at registers.
The [twelve-operation lower bound](COMPLETE.md#the-price-of-a-comparison) is for comparing
a triangle of three *given threads*, regardless of where the registers sit. That difference
in what is specified accounts for the saving. [Counting places](PLACES.md) uses the same economy.

## The measurement

Write $ij$ for the delay from $i$ to $j$ and $A_k$ for the issue time of A's $k$-th operation.
Use the notation

$$
(a,b,c)=(Ay,yx,xA),\qquad (u,v,w)=(yA,xy,Ax),\qquad
T=a+b+c,\qquad \Delta=u+v+w-T.
$$

**Both programs require $4h<\Delta$.** A's four operations and B's first two
force the same comparisons. A's write to $y$ reaches B, and B's reply through $x$ reaches A. Hence

$$
A_4\ge A_1+3h+Ay+yB+Bx+xA\ge A_1+3h+T.
$$

A's last read misses the later write to $y$. This is where the two proofs differ.

* In the nine, $A_4<B_3+By+yA$. Also $C_1\ge B_3+By+yC$ and
  $C_1+h\le C_2<A_1+Ax+xC$. Eliminate $B_3,C_1,C_2$ and use $xC-yC\le xy$.
* In the eight, $A_4<C_1+Cy+yA$. The order on $x$ gives
  $C_1+h\le C_2<A_1+Ax-Cx$. Use $Cy-Cx\le xy$.

Both give $A_4<A_1+u+v+w-h$. Combining the bounds proves the claim.

**Conversely, fix any A, $y$, $x$ with $4h<\Delta$.** Put B at $y$. Put C at $y$ for
the nine and at $x$ for the eight. Choose $0<e<\Delta-4h$ and set $r=T-u+3h+e$.
The following issue times work even with zero one-way delays.

| Thread | Nine | Eight |
|---|---|---|
| A | $0,h,T+2h,T+3h$ | same |
| B | $a+h,a+2h,r$ | $a+h,a+2h$ |
| C | $r,r+h$ | $r-v,r-v+h$ |

B's reply lands at $a+b+2h>w$ and reaches A at $T+2h$. The second write on $y$
lands at $r$ in both programs. Since $u\le b+c$, it is at least $h$ after B's reply
was issued, and its signal reaches A just after A's last read. Finally $r+h<w+v$.
In the nine this makes C miss A's first write. In the eight it puts C's write on $x$
before A's. This checks the orders and forwarding. A common translation of the times
is harmless. $\square$

With untimed operations the condition is just $\Delta>0$. Exchange $x,y$ if needed.
If every triangle has equal loop times, the differences $ij-ji$ are differences of
potentials, as is seen by fixing one vertex. Thus every loop balances, or equivalently
clock offsets make the delays symmetric. The [earlier eight-operation read test](MOTION.md#the-loop-test)
needs opposite route preferences and can miss an unequal triangle.

## Why the sizes are minimal

Consider just three vertices, with delay one clockwise and two in reverse. The loop
times are three and six. **Every read and last-value outcome through eight operations
on these vertices is possible on the line.** With complete orders this holds through
seven. Here is the finite proof.

1. A smallest history with no symmetric replay, even specifying the full orders, survives
   the [cyclic reductions](SHORT.md#what-needs-enumeration). Deleting an operation on
   no cycle preserves every original cycle constraint. A private register can be restored
   at its thread. Keep separate cyclic components and keep unread final writes.
2. [short_search.cpp](short_search.cpp) in `--symmetric` mode merges the local orders,
   tests the [necessary reachability conditions](MOTION.md#the-loop-test) for directed
   delays and tries a symmetric distance for each used thread-register pair. The integer
   solver checks each successful assignment by shortest paths and by scheduling the
   original edges. Failure only puts the history on a list for further checking.
3. [loop_check.py](loop_check.py) tries every placement of each remaining history on the
   three vertices up to rotation. It multiplies integer delays by $n+1$ for $n$ operations
   and requires a gap of one on every edge. This preserves feasibility since every cycle
   contains a strict edge and every simple cycle has at most $n$ edges.

| Size | Merged histories | Pass reachability after cycle reduction | No symmetric replay found | Of these, fit the three vertices |
|---:|---:|---:|---:|---:|
| 4 | 9 | 6 | 0 | 0 |
| 5 | 60 | 39 | 0 | 0 |
| 6 | 945 | 559 | 0 | 0 |
| 7 | 9,627 | 5,339 | 0 | 0 |
| 8 | 184,661 | 93,265 | 9 | 2 |

The two survivors are the eight above, with B and C exchanged. With fewer than eight
there is no failure, so at eight no operation could have been deleted from a failure.
For the eight, **change the order on $x$ to $2,1,3$**. Put every thread at $x$ and
$y$ one unit away. These issue times preserve every read and both last values.

```
A  0   0.1  2.3  2.4
B  2.1 2.2
C  1   1.1
```

A's last read views $y$ at 1.4, between the landings at 1.1 and 2.
Every other symmetric replay fits the line by the [eight-operation bound](MINIMAL.md#the-search).
The replays preserve read sources and final writers, so repeated values cannot escape
the bound.

## Which spaces need the ninth operation?

Fix any space with an unequal loop. Compare it with the line, or with any symmetric
space containing a segment. With complete orders the minimum is eight. With reads,
even supplemented by last values, the minimum is **eight if two endpoints prefer
opposite routes, nine otherwise**. Opposite preferences mean that via $x$ is strictly
faster than via $y$ going from one endpoint to the other, and strictly slower coming back.

Indeed the same list of nine failures at size eight covers every directed space.
Three fail even with directed delays. Two are the eight in this note, already replayed
on the line after swapping two landings. The other four reduce to these two histories
up to renaming. Keep the same second thread in both.

```
A  Rx1 Wx2 Ry0 Wy2      or      Rx1 Ry0 Wx2 Wy2
B  Wy1 Wx1 Ry2 Rx1
```

The two orders of writes are forced. A sees B's second write before it sees B's first.
B sees A's last write before it sees A's first. These are exactly the opposite preferences.
Conversely the [schedule in MOTION](MOTION.md#the-loop-test) works for the first variant
whenever the preferences hold. All line replays can be rescaled into a segment.

## Check

    .venv/bin/python -B observation/physical-memory/loop_check.py

This runs the lower-bound search, checks the nine failures again by linear arithmetic
and verifies both implications of the timing formula with symbolic real delays.
It also replays both schedules for every directed triangle
with integer delays from zero through four and the designated forward direction faster
(2,110 tables), at two gap sizes. The proof of the measurement holds for arbitrary real delays.

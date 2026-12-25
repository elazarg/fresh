# The middle landing

**Six writes with complete landing orders, seven operations with last values, eight with reads
alone.** All three sizes are exact for the same question. Six is the earliest that knowing a
whole order can help at rest.

Take three threads $A,B,C$ at **given** places in a metric space, as in the
[round-trip comparison](COMPLETE.md#statements). Registers and any extra threads can be
anywhere. All parts are at rest. Ask whether there is a point $y$ such that

$$
By < BA+Ay, \qquad Cy < CA+Ay.
$$

In words, can both B and C reach the same point faster than via A? Here $By$ means the
distance from B to $y$. On a line this asks whether B and C are strictly on the same side of A.
On a circle it asks only that both differ from A. Take $y$ opposite A. This also works on the
four vertices of a square with unit sides and distance two across. That little space suffices
for **all the lower bounds**.

The given places matter. With all three threads free, put B and C together somewhere away
from A. The question then reduces to whether the space has two points. For free placement
the [directed triangle against the line](LOOP.md) gives a different example of the saving.
Whether such a gap occurs between two symmetric spaces remains open.

## One comparison, three observations

For two registers $x,y$ put $D_i=ix-iy$. All three tests below ask for exactly

$$
D_A < \min(D_B,D_C).
$$

By the triangle inequality $ix-Ax\le iA$, with equality for both $i=B,C$ when $x=A$.
So some placement works exactly when the two strict inequalities in the question hold.

**Six with complete orders.** The numbers give the required landing order on each register.

```
A  Wy3 Wx1
B  Wx2 Wy1
C  Wx3 Wy2
```

Write $X_i,Y_i$ for the two landing times of thread $i$. At A, program order says
$X_A-Y_A>D_A$. At B and C it says $X_i-Y_i<D_i$. A lands first on $x$ and last on $y$,
so $X_A-Y_A<X_i-Y_i$ for both. Conversely choose $4h<\min(D_B,D_C)-D_A$ with $h>0$.
In thread order A, B, C take

$$
Y=(0,-2h,-h),\qquad X=(D_A+h,D_A+2h,D_A+3h).
$$

Subtract the write delays to obtain legal issue times.

**Seven with last values.** Add `Rx2` at the end of A and ask for final $x=y=3$.
Seeing B's write after writing to $x$ forces A's write to land before B's, by forwarding
and coherence. The final values give the other comparisons. For the converse let A's view
fall between $X_B$ and $X_C$. That read issues after A's write.

**Eight with reads alone.** Two extra threads each write a bit. The three given threads
report opposite arrival orders.

```
A  Rx1 Ry0
B  Ry1 Rx0
C  Ry1 Rx0
U  Wx1
V  Wy1
```

If the writes land at $X,Y$, A can do its two reads exactly when $X+Ax<Y+Ay$.
B and C need the opposite comparison. Thus $Y-X$ can be any number strictly between
$D_A$ and the smaller of $D_B,D_C$. This argument and the six-write construction work
for any number of other threads. With $n$ others they cost $2n+4$ and $2n+2$ respectively.

## Why a last value loses one operation

Each given thread needs two operations. With only one, changing its position can be
compensated by shifting its issue time to keep its landing or view fixed. On the square,
moving any thread onto a suitable other one can change the answer. Six therefore requires
exactly two operations per thread. This proves the minimum for complete orders, also for
the generalization to $n$ others.

Here is why **every** six-operation solution needs the middle landing. Put A at vertex 0,
B at 1 and C at 3, numbering around the square. Fix any successful history, including all
sources and landing orders. It must fail if either neighbour moves to 0, or if A moves to
either neighbour.

For an operation at distance $d$ from its register let its shift be $s=d$ for a write
and $s=-d$ for a read. Its effective time is its issue time plus $s$. On the effective
times the two operations of a thread need a gap strictly greater than

$$
w=s_{\rm second}-s_{\rm first}.
$$

All register comparisons have weight zero on these times. Use the comparisons of
[FORWARD](FORWARD.md#eliminate-forwarding-choices), so a forwarded read needs no edge from
its own write. By the [cycle criterion](COMPLETE.md#statements), every cycle must have
negative weight. Coherence is already fixed by the history. Each cycle uses a strict thread
step, so this criterion also handles ties in reads.

**Moving one thread.** In any of the four moves each distance in that thread changes by
one. Only its $w$ changes. To destroy the history $w$ must increase, hence by two, with
both operations contributing one. Every cycle weight is even, since ignoring signs modulo
two gives the length of a closed walk on the square. Thus each thread belongs to a simple
cycle of weight $-2$.

**Which cycles can weigh $-2$?** Follow a thread step and then a path of register comparisons
to the next thread's first operation. Charge that register path the shift of the departing
operation minus that of the arriving one. These charges sum to the same cycle weight.
The increases just proved force the following possibilities for the two operations of each
thread. The entries list the vertices where their registers may sit.

| Thread | First if W | First if R | Second if W | Second if R |
|---|---|---|---|---|
| A | 2 | 0 | 0 | 2 |
| B | 0, 3 | 1, 2 | 1, 2 | 0, 3 |
| C | 0, 1 | 2, 3 | 2, 3 | 0, 1 |

Between A and either neighbour the endpoints at a common register have the same kind and
the charge is $-1$. Between B and C it is $2$ or $-2$. A cycle using one thread alone would
violate coherence at one register. A simple cycle visits each thread at most once. Thus
a B,C cycle and a three-thread cycle both weigh a multiple of four. The only way to cover
all three threads with cycles of weight $-2$ is to have **both A,B and A,C cycles**.

A's second operation and both neighbours' first operations must now use the same register
and be of the same kind. Likewise for A's first and both neighbours' second operations.
The two registers must differ by coherence. A group of three reads alone cannot give
a register comparison. So all six operations are writes, A lands first on one register and
last on the other, exactly as above up to the order of B and C.

With only last values, one neighbour supplies neither last write. Move it onto A and
issue both its writes early enough to land before all the others. Both final values
survive, even if some tags coincide. This is a false positive. $\square$

**Why this is the first possible saving at rest.** With at most five operations a difference
can arise only at a register with at least three writes. Tag the writes so a last value
specifies the full order whenever there are at most two. With one register, coherence alone
suffices. A register used once adds no timing constraint. This leaves three writes on one
register and two operations on another. Every alternating simple cycle must then use the
same directed comparison at the second register, and a write comparison back between the
same threads at the first. All have the same weight. Keep just one such four-operation cycle
and use last values for its write comparisons. If there is no cycle the answer is independent
of placement. The only possible ambiguous read is of a sole write equal to the initial
value, which imposes no constraint. Thus no smaller test gains from complete orders.

## Why seven reads and writes cannot suffice with reads alone

One positive case suffices. On the same square put A at 0 and **both** B and C at 1.
The negative cases, up to symmetry, are the triples
$(0,0,0),(0,0,1),(0,1,0),(0,0,2),(0,2,0)$.

Suppose a shortest test separates this one case from the five. Choose one successful
history and give every write a unique tag. Reproducing those read sources would reproduce
the original values, even with a different landing order. At most seven operations leave
only the shapes below, up to renaming. Each register needs a read and a write, since otherwise
its operations can be deleted and reinserted freely. A single register always has a sequential
replay. Every thread-final write must be read. Otherwise delete it and reinsert it after
everything else. These reductions apply to a shortest separator of these cases alone.

[middle_check.py](middle_check.py) lists the registers up to renaming, the kinds and all read
sources. It tries every coherent landing order and every placement of the registers at the
four vertices, using integer cycle sums. A one-operation helper is free to issue at any time,
so its position drops out. For the second row each of the three threads is tried as A.

| Lengths | Tagged outcomes with a coherent order | Positive cases counting choices of A | Also possible in some negative case |
|---|---:|---:|---:|
| 2, 2, 2 | 2,944 | 2,811 | 2,811 |
| 3, 2, 2 | 31,213 | 88,020 | 88,020 |
| 2, 2, 2, 1 | 33,525 | 32,497 | 32,497 |

This proves the lower bound by finite search. The checker also replays the three constructions
for all placements on the square. The square here consists only of its four vertices.

    .venv/bin/python -B observation/physical-memory/middle_check.py

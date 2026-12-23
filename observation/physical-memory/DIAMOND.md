# One countable history detects unbounded extent

All finite flat experiments fit in a [bounded diamond](MOTION.md#size-and-extent).
Here are two results for infinite histories, allowing arbitrarily many
events in finite time. A diamond is the open region chronologically
between two timelike-separated events.

* **A common past event suffices for compression.** This covers any
  finite number of threads with first operations, even if each runs
  forever.
* **A common starting time does not suffice.** One countable binary
  experiment works in a flat spatial plane, with all probes written at
  time zero. It fails inside every bounded flat diamond in **every
  finite dimension**, even with independently moving registers.

Use freely moving timelike threads and registers, first arrival and
the latest visible version with local forwarding. The experiment has
countably many finite threads and fresh bits initially 0, each written
once by a different thread from all its readers. The observations are
just local orders and bits. Simultaneity, positions and time bounds
are properties of the example realization only.

## When compression always works

Write $Q(t,x)=t^2-\|x\|^2$. If there is an event in the causal past
of every issue, translate it to $(1,0)$. On $t-\|x\|\ge1$ use

$$
F(P)=-P/Q(P),\qquad Q(F(P)-F(R))=Q(P-R)/(Q(P)Q(R)).
$$

This preserves causal and timelike separation, including orientation.
Indeed the new time is the average of $-1/(t-\|x\|)$ and
$-1/(t+\|x\|)$, both nondecreasing along a causal path.
The image is bounded since $t/Q(P)\le1$. All write landings are
also in the domain. Apply the map to the relevant thread and register
paths there. It preserves first arrivals, which landings can reach a
read, and forwarding. The part of a register trajectory before entering
the domain cannot receive a write from it. In the image one may extend
that initial part backwards at rest, starting early enough for the
initial state to be visible. This creates no earlier reception since
all issues are in the image of the future cone of $(1,0)$, and its
boundary cannot be reached earlier along a timelike register path.
Use an arbitrary stationary position for unused registers.
Finally translate and shrink into any chosen diamond.

The first issues of finitely many threads always have a common past.
For programs starting all over an unbounded plane, a single clock
time at which they start gives no such event.

On a **spatial line** no starting assumption is needed. Apply
$u\mapsto\arctan u$ to each of the two null coordinates $t-x,t+x$.
The image is a bounded diamond. Coordinatewise comparisons, including
ties, are preserved in both directions. This transports all paths
and first arrivals. The plane is therefore the first dimension in
which a separation is possible.

## A simultaneous layer of probes

Work first in the flat plane. Take infinitely many pairwise
nonparallel unit vectors $v_i$ with rational coordinates and positive
first coordinate, for example

$$
v_i=\frac{(1-u^2,2u)}{1+u^2},\qquad u=1/(i+1),\qquad i=1,2,\ldots .
$$

Use the linear projection $\ell_i(z)=-v_i\cdot z$. Enumerate the
points of $\mathbb Q^2$ and separately the rays $(i,s)$ for all
positive integers $i$ and rational $s$. Any fixed enumerations work.
Place every register at its writer and keep it there. Each stage
below is a separate finite thread ending with one write of 1 to a
fresh bit. Put its reads in the last $g_k=1/(10(k+1)^2)$ time units
before the write, in the indicated order, using enumeration order
within each group.

1. At time zero write a **probe** $P_z$ at each rational point $z$,
   each by its own one-operation thread.
2. On ray $(i,s)$ use integer stages $k\ge 2+|s|$. Stage $k$ writes
   $H_{i,s,k}$ at position $kv_i$ at time $t_k(s)=k+s-1/(k+1)$.
   First read 1 from the preceding stage's bit if present. Also read
   1 from stage $k-1$ of each of the first $k$ rays of the enumeration
   with direction $i$ and offset $s'<s$, whenever that stage exists.
   For each of the first $k$ probes read 1 if
   $\|kv_i-z\|<t_k(s)-g_k$, read 0 if $\|kv_i-z\|>t_k(s)$, and
   omit the read otherwise.
3. At the origin the **collector** at stage $k\ge1$ writes $C_k$ at
   time $4k$. First read 1 from $C_{k-1}$ if present. For each of the
   first $k$ rays with a stage $k$, read 1 from $H_{i,s,k}$ and
   0 from $H_{i,s,5k}$. Also read 1 from each of the first $k$ probes
   with $\|z\|\le k$.

The handoffs on each ray have displacement 1 and time gap greater
than $1+g_k$. The same holds from smaller offsets. The collector's
hits arrive by $3k$ and its misses have yet to be issued. These rules
therefore specify an actual untimed program with the requested answers.
Its key property follows by rationalizing the distance difference,

$$
t_k(s)-\|kv_i-z\|\longrightarrow s-\ell_i(z).
$$

Each ray eventually sees every fixed probe with $\ell_i(z)<s$ and
eventually misses every one with $\ell_i(z)>s$.

## What a bounded realization would force

Suppose the same program runs in a bounded diamond with $d$ space
dimensions. Write $X\preceq Y$ for future causal reachability and
$X\ll Y$ for a timelike separation. Use ambient coordinates since
diamonds are causally convex.

**Limits.** Each sequence of handoff landings forms a timelike
chain. The next stage reads the bit before writing its own, so its
thread supplies strict progress. Bounded increasing time and the
speed limit give limits $R_{i,s}$ on the rays and $U$ on the
collector, possibly on the boundary. All stage reads after the
incoming handoff and before the new write have the same limit by
squeezing. This uses no restriction on where the bits are stored.

The handoffs from smaller offsets and the collector's hits imply

$$
R_{i,s'}\preceq R_{i,s}\preceq U \quad(s'<s).
$$

No $R_{i,s}\ll U$ is possible. For large $k$ the collector would
then see the landing of $H_{i,s,5k}$ at its purported miss, by
openness of timelike separation. Similarly, a repeatedly missed
probe with landing $X_z$ satisfies $X_z\not\ll R_{i,s}$. A seen
probe satisfies $X_z\ll R_{i,s}$ by the subsequent thread progress.
All $X_z\ll U$ thanks to the collector. Every ray misses some probes,
so $R_{i,s}\ne U$.

**Null generators.** Comparable points on the past light cone of
$U$ must lie on the same ray, by equality in the triangle inequality.
Consequently there are unit vectors $w_i$ in the hypothetical
realization with

$$
R_{i,s}=U-\lambda_{i,s}(1,w_i),\qquad \lambda_{i,s}>0.
$$

For $U-X_z=(t,x)$ set

$$
Y_z=(t,x)/Q(t,x),\qquad h_i(z)=(1,-w_i)\cdot Y_z,\qquad
c_{i,s}=1/(2\lambda_{i,s}).
$$

Expanding the square gives $X_z\ll R_{i,s}$ exactly when
$h_i(z)<c_{i,s}$. The time orientation follows from
$Q(t,x)/(2(t-w_i\cdot x))\le(t+\|x\|)/2<t$.
Hence

$$
\ell_i(z)<s\ \Longrightarrow\ h_i(z)<c_{i,s},\qquad
\ell_i(z)>s\ \Longrightarrow\ h_i(z)\ge c_{i,s}.
$$

In particular the thresholds $c_{i,s}$ are strictly increasing in
$s$, by choosing a rational probe between any two offsets.

**The bounded realization would give finite rank.** Put
$f_i(r)=\inf_{s>r} c_{i,s}$ on the rationals. These functions are
positive and strictly increasing. For rational $z$ approach it by
$z_n=z-(1/n,0)$. All the projections approach from above at once.
The two inequalities squeeze $h_i(z_n)$ to $f_i(\ell_i(z))$.
Indeed for $r=\ell_i(z)$ and any rational $s>r$, eventually
$r<\ell_i(z_n)<s$. Inserting a rational offset strictly between
$r$ and $\ell_i(z_n)$ gives $f_i(r)\le h_i(z_n)<c_{i,s}$.
This avoids any continuity assumption about a hypothetical placement.

Take any $d+2$ directions. Their rows $(1,-w_i)$ are linearly
dependent in dimension $d+1$. Taking the same dependence on $Y_{z_n}$
and passing to the limit gives coefficients $a_i$, not all zero, with

$$
\sum_i a_i f_i(\ell_i(z))=0\qquad(z\in\mathbb Q^2).
$$

**Finite differences rule this out.** Choose $i$ with $a_i\ne0$.
For each other $j$ choose a rational vector $b_j$ with
$\ell_j(b_j)=0,\ \ell_i(b_j)=1$. This is possible by nonparallelism.
Apply all $d+1$ commuting differences $G(z+b_j)-G(z)$ to the identity.
Each term except the $i$th vanishes under its own difference.
Consequently $\Delta_1^{d+1} f_i(r)=0$ for every rational $r$.
On the integers this is a polynomial sequence of degree at most $d$,
by repeated summation of constant differences. It is positive and
increasing, hence bounded on the negative integers. Such a polynomial
is constant, contradicting strict increase.

The obstruction uses only a plane of probes even though the attempted
bounded realization may have any finite dimension. Every finite part
of the experiment still fits in a planar diamond.

The last step is a rational version of the finite-difference argument
for [linear combinations of ridge functions](https://pinkus.net.technion.ac.il/files/2021/02/buhpinadvances.pdf#page=4)
by Buhmann and Pinkus. The direct proof here only needs the values on
the integers after taking differences.

## A variant with finitely many readers per bit

Start each ray no earlier than its index in the enumeration, keeping
the original lower bound on $k$ as well. There are now finitely many
stages at each $k$. Replace each probe by bits $P_{z,k}$ at the same
position, written at times $1/k$. Before writing $P_{z,k}$ its thread
reads 1 from $P_{z,k+1}$ halfway between their write times. At stage
$k$ use copy $k$ of each requested probe. Add $1/k$ to its travel time
in the rule selecting ray reads. The collector still has ample slack.
All bits now have finitely many readers.

In a bounded realization these copies form a **decreasing** timelike
chain in $k$, hence have a limit $X_z$. The projection threshold is
unchanged since $1/k\to0$. A hit still puts $X_z$ strictly before
the ray limit, and eventual misses exclude strict precedence by
openness. The same proof applies. The cost of this variant is an
infinite regress of earlier handoffs accumulating at time zero in
the planar realization. The simultaneous version has no such regress.

## Reproduction

    .venv/bin/python -B observation/physical-memory/diamond_check.py

The [finite check](diamond_check.py) exercises handoffs, probe and
collector comparisons, inversion and the difference vectors with
rational arithmetic. The limit and rank proof supplies the infinite
obstruction.

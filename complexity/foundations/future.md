# One more use of the machine

[Theory and scope](README.md) · [Transport](transport.md) · [Finite checks](check_future.py)

[The pair-dial experiment](pair-dials.md#one-fixed-address-changes-the-cost-of-transport)
uses an entire vector of readings. It needs only one preannounced
test address to force linear depth.

The notebook in [ER171](../erasure/one-record.md) gives one answer
about a borrowed strip. Suppose the owner also wants to use the strip
tomorrow, by changing a few bits and asking the same question again.
The original answer may still be right even if the machine has lost
the ability to give the next one.

The owner compares two readings, $R(A+z)$ and $R(A'+z)$, where $A$
and $A'$ are the original and returned strips, and $z$ is the **same**
later intervention on both. This can be tested on a pair of copies
with a known common preparation, or by computing reference readings
in advance. A sealed single bit alone would not suffice. The intervening
circuit can access neither the reference nor $z$. Preparation and
inspection are outside its clock. We charge the intervening nearest-
neighbor reversible computation as in ER171, including the data shift.

## Which state has to come back?

For **any** bank of lamps $R$ on a binary strip with independent
toggle controls let

$$
   K=\{u:R(x+u)=R(x)\ \text{for all }x\}.
$$

This is a subspace. The predictive states of [the control experiment](parts.md)
are the cosets $x+K$. Returning the right answer under every common
future toggle word is exactly $A'+A\in K$. The state is learned from
controls and readings, without choosing an encoding for its cosets.

**Transport rule.** Let $\ell$ be the longest cyclic interval containing
no support of a nonzero vector of $K$. Then returning the predictive
state while moving the data one site has optimal depth $\Theta(1+\ell)$.
This holds both for exact success and if the data and the **entire
predictive state** must be right together with probability at least
$2/3$ on uniform inputs.

Indeed, choose a binary matrix $H$ with kernel $K$. Its columns on
an interval are independent precisely when the interval meets the
definition of $\ell$. Apply [ER173](../erasure/one-record.md#er173--when-a-linear-record-leaves-room-to-move).
The lamps themselves can be arbitrarily nonlinear. In general, the
single current reading need not determine the predictive state.

### A surprisingly short experiment

For any bank of degree-at-most-$r$ Boolean polynomials with $r\ge1$,
agreement under every common toggle word of length at most $r-1$
already suffices. In the variable $z$, the difference
$R(A+z)+R(A'+z)$ has degree at most $r-1$, since the highest-degree
terms cancel. Values at masks of weight at most $r-1$ determine
each coefficient by summing over subsets of its support. The bound
is tight. For a product of $r$ bits compare zero to a singleton.
At least $r-1$ further flips are needed to distinguish them.

For the note consisting of the XOR of majorities of disjoint triples,
one future press therefore suffices, allowing also no press. More
explicitly, set $\delta=A'+A$. The difference after mask $z$ is

$$
 R(A)+R(A')+\sum_p z_p \sum_{q\in C(p)}\delta_q,                 \tag{1}
$$

where $C(p)$ consists of the two partners of $p$. The slopes all
vanish exactly when $\delta$ is constant within each triple.
Complementing one whole triple flips its majority. Hence $K$ consists
of changes complementing an **even** number of triples.

In the three-arc family every triple has an $X_i$ and a $Z_i$
separated by $L=n/3$. Thus $\ell\ge L$ for every middle permutation.
Even on the aligned ring, two layers suffice for the present answer
while **linear depth** is necessary to keep it correct after every
possible single press. This also distinguishes a predictive part
from a part detected by a mixed difference. With $L\ge2$ the finest
control partition of [the smallest predictive machine](parts.md)
has just **one** block, because each pair of whole triples gives
a minimal invisible change linking their six buttons. The mixed
differences nevertheless recover $L$ separate triples.

## A quantitative experiment with random presses

What if the owner makes just one comparison, with a randomly chosen
future? After the circuit has finished, sample $k$ independent positions
uniformly with replacement. At each occurrence toggle that position
with probability $1/2$, independently. Use the same resulting mask
on both strips. The owner tests the data shift and that **one**
comparison. Inputs $D,A$ are independent uniform strings.

On the aligned ring, let $e(d,k)$ be the smallest failure probability
over depth at most $d$, including random mixtures of circuits. For
$8\le d\le n/36$ and $k\ge1$,

$$
                       e(d,k)=\Theta(\min\{1,k/d\}).
$$

More precisely, for *every* permutation of the middle arc and $d\ge1$,
with $t=\lfloor L/(6d)\rfloor$,

$$
 e(d,k)\ \ge\
 \frac12\left[1-\left(\frac{1+\exp(-k/n)}{2}\right)^t\right],    \tag{2}
$$

where $e$ uses that permutation. On the aligned ring $e\le1/2$
for $d\ge2$. Thus when $d=o(n)$ and $k/d\to\infty$, its optimal
error tends to $1/2$, even though the unperturbed answer is easy.

### Lower bound

For each input let $w$ count the nonzero slopes in (1). If a sampled
position hits one of them, its fair toggle randomizes (1) even after
fixing the other coin flips. With a correct shift, failure is therefore
at least $\tfrac12[1-(1-w/n)^k]$.

Pack $t$ disjoint windows of $6d$ sites in $X$. Freeze the inputs
outside all their central $2d$-site bands. All $Z$ outputs are fixed,
even at the seam. In each window test the data shift on the central
$4d$ sites and require $\delta_{X_i}=\delta_{Z_i}$ for the central
$2d$ sites. These events are conditionally independent and each has
probability at most $1/2$.

For clarity, apply the [window label argument](../erasure/one-record.md#one-window).
Vary the $4d$ middle input bits. There are at most $2^{3d-1}$ labels,
each fixing the right outputs in the affected band and the $d-1$
input data bits just left of its center site. For passing choices,
the data shift fixes the remaining middle data from the right outputs.
The prescribed changes $\delta_{Z_i}$ then fix the $d$ right middle
auxiliary inputs from their outputs. At most $2^d$ choices remain
per label. A test involves only its own window's variable inputs.

Let $U$ count failed window tests. Whenever the global data shift
is correct, $w\ge U$, since each failed test gives a distinct
nonzero slope at some $Y_{\pi(i)}$. When the shift fails, the entire
experiment already fails. Thus in either case the conditional failure
over the future is at least $\tfrac12(1-\exp(-kU/n))$. Independence
and the half bound give

$$
 \mathbb E[\exp(-kU/n)\mid\text{frozen inputs}]
 \le ((1+\exp(-k/n))/2)^t.
$$

Average over inputs and circuit choices to get (2). For $d\le n/36$
we have $t\ge n/(36d)$. Using $1-e^{-x}\ge (1-e^{-1})\min(1,x)$
twice gives the stated order of the lower bound.

### Upper bound

In each of the three aligned arcs mark positions
$0,r,2r,\ldots<L$, where $r=d-3$. Cut the ring into blocks
starting at marked sites. Rotate the auxiliary bits on just these
sites by one marked position counterclockwise, leaving all other
auxiliary bits fixed. This permutes the marked triples and preserves
the note. The boundary swaps and block rotations of
[ER173](../erasure/one-record.md#er173--when-a-linear-record-leaves-room-to-move)
implement the data shift and this motion in at most $3+r$ layers.

The constant term of (1) vanishes and nonzero slopes occur only on
marked triples. The failure probability is at most

$$
 \tfrac12\min\left(1,\ k\lceil L/r\rceil/L\right).
$$

For depth two the rotation of the entire strip already gives the
half bound. The factor $1/2$ uses the fresh fair choices of whether
to toggle. Adversarially selected sites, exact preservation for
all sites, and revealing the positions in advance are different
experiments.

## What could refute the interpretation?

A device might preserve just the answer that its owner actually needs.
Testing future presses would then impose an extra requirement. The
separation predicts precisely when that extra requirement changes
the task. Conversely, if a model calls the strip fully returned and
the two-copy experiment gives different answers, the model is
inadequate for an owner with those controls. All these claims assume
repeatable classical preparation. No ability to duplicate arbitrary
physical states is implied.

[Finite checks](check_future.py) compare predictive equivalence to
the short test, and exact random-mask calculations to the slope
formula and block constructions. The bounds are arguments over
general circuits, beyond the sizes exhaustively tested.

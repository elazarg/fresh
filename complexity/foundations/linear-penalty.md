# How much work can a nonlinear message save?

[Foundations](README.md) · [Search experiment](message-shape.md#experiment-and-travel) · [Checks](check_linear_penalty.py)

A controller must visit all still possible targets, one button
press at a time. A reader can shorten the journey by telling
the controller which walk to take. We already saw a majority
beat every parity. Here we can put a sharp price on the
restriction to parities.

* With two bits withheld, **linear feedback costs at most
  $7/6$ of optimal travel**. The factor is sharp in the limit.
* At every budget we get the exact worst **additive** penalty
  as a function of the feedback shortfall and kernel dimension,
  allowing the number of buttons to vary.

One family attains the additive bound at every shortfall.
Its strategy is to walk along an entire block of buttons,
cross to a different block, then reuse the same walk.

## Model and results

As in [FC40](feedback-search.md#fc40--the-cost-to-visit-any-number-of-candidates),
let $H$ be a binary matrix of rank $r$ with $n$ columns and
$r$ rows. Write $K=\ker H$, $k=n-r$ and $m=2^k$. The reader
knows the syndrome $Hz$ of the target $z$. A message selects
one of at most $2^b$ walks in the binary cube, $0\le b\le r$.
Travel counts unit moves, with each walk free to choose its
start. Minimize the longest walk needed for certain coverage.
Let $W$ be this optimum and $W_{\rm lin}$ the optimum when
the reader can send only $b$ parities of $Hz$.

Put $t=r-b$ and $s=2^t$. There are $s$ syndromes per message
on average and $m$ targets per syndrome. No balance is imposed.
A linear message of full rank partitions the syndromes into
translates of one $t$-dimensional space. Its travel is the
cost of visiting every point in one corresponding subspace
upstairs in the cube. By [FC41](feedback-search.md#fc41--what-survives-composition)
that cost is $\sum_i w_i 2^{k+t-i}$ for the sorted weights of
a greedy lightest basis. Any ordered basis gives an upper
bound with the same coefficients, by reflected Gray order.

## FC70 · Exact additive penalty at every shortfall

**Theorem.** For every matrix,

$$
             0\le W_{\rm lin}-W\le(s-1-t)(m-1).
$$

For every $t,k$ there is equality for some matrix. In
particular the two models coincide with zero or one bit
withheld. Since $W\ge sm-1$, a linear message always costs
less than twice the optimum for positive travel.

This optimizes over the rank for fixed $t,k$.
[FC49](message-shape.md#fc49--the-cost-of-insisting-on-one-parity)
instead fixes the number of buttons and **sends** just one bit.

### A tree and a list of returns

Choose any $s$ syndromes $S$ from a largest message class
of an optimal scheme. We need a lower bound on visiting the
$sm$ points above these syndromes. The walk may pass through
any other points in the cube.

Draw a multigraph on $S$. For every $a,b\in S$ and every
nonzero button vector $u$ with $Hu=a+b$, include a move from
$a$ to $b$ costing $|u|$. Allow loops. Record the move by

$$
                       (e_a+e_b,\ u).
$$

These vectors span dimension $s-1+k$. The first entries span
all even subsets of $S$. Given the first entry, $Hu$ is fixed
by linearity, and the loops supply the entire kernel.
Using a separate formal coordinate for each syndrome here
allows arbitrary affine dependencies among the syndromes.

Select independent records greedily in order of increasing
cost, resolving ties in any order. A selected record either
joins components, giving a **tree edge**, or closes a cycle,
giving a **return**. There are $s-1$ tree edges and $k$ returns.
Write $a_e$ for a tree edge's cost and $d_i$ for the cost of
return $i$ in selection order. Let $h_e$ count the returns
selected before edge $e$. Adding the button vectors along the
earlier tree path to the vector of return $i$ gives a kernel
vector $g_i$. The $g_i$ form a basis, by elimination of their
first entries using earlier tree records.

### Lower bound for an arbitrary walk

At threshold $j\ge0$ suppose $f_j$ tree edges and $q_j$
returns have been selected with cost at most $j$. The
syndrome graph at this threshold has $s-f_j$ components.
In the graph of candidates joined at Hamming distance at
most $j$, a component can contain at most $2^{q_j}$ points
above a particular syndrome. Indeed a path between two such
points sums to a short-record combination with first entry
zero. This kernel of the first projection has dimension
$q_j$, since the greedy prefix spans all short records.

Consequently there are at least $(s-f_j)m/2^{q_j}$
candidate components. Record the candidates in order of first
visit. If there are $c$ components, at least $c-1$ consecutive
distances exceed $j$. Sum over
all integer thresholds. Write $m_i=m/2^i$. We obtain

$$
 \begin{aligned}
 W &\ge \sum_{j\ge0}\big((s-f_j)m/2^{q_j}-1\big)\\
   &= \sum_{i=1}^k m_i d_i
      +\sum_e\left(a_e m/2^{h_e}+\sum_{i\le h_e}m_i d_i\right).
 \end{aligned}
$$

In fact the second line is equal to the first. Use $m/2^{q_j}-1=\sum_{i>q_j}m_i$.
Each missing tree edge contributes $m/2^{q_j}$ for $j<a_e$.
In that range it contributes the base $m/2^{h_e}$ and an
extra $m_i$ whenever $i\le h_e$ and $j<d_i$. This also
handles ties.

### Replacing the tree by free button directions

The tree differences $Hu_e$ have rank at least $t$, since
their affine translates must accommodate $s=2^t$ syndromes.
Select $t$ edges with independent differences. Choose one
button from each selected edge's support so that those $t$
columns of $H$ are independent. This is possible by expanding
a nonzero minor of the differences multilinearly in their
constituent columns. In particular the chosen buttons are
distinct. Set $p_e=1$ on these edges and zero elsewhere.

Let the linear message leave precisely the span of the chosen
columns unresolved. In the cube the compatible space has the
$t$ unit buttons first in a basis, followed by $g_1,\ldots,g_k$
with the chosen coordinates cleared by adding those unit
buttons. For return $i$ the new weight is at most

$$
                 d_i+\sum_{e:\,h_e<i}(a_e-p_e).
$$

Indeed its tree path uses only preceding edges. Clearing the
chosen coordinates saves at least the indicated one from
each selected edge on that path, by bounding each summand
separately **after** clearing. The Gray order thus gives

$$
 W_{\rm lin}\le(s-1)m+\sum_i m_i d_i
              +\sum_e(a_e-p_e)(m/2^{h_e}-1).
$$

Subtract the lower bound. For each edge,
$\sum_{i\le h_e}m_i d_i\ge m-m/2^{h_e}$. The result is

$$
 W_{\rm lin}-W
 \ \le\ \sum_e\left((1-p_e)m/2^{h_e}-(a_e-p_e)\right)
 \ \le\ (s-1-t)(m-1).
 \tag{1}
$$

The same argument compares the linear optimum with the
travel of **any** cell of $s$ syndromes. It does not require
that the cell tile the syndrome space.

### Sharp examples

Take $t\ge1$ and put $a=s-1$. Use $k+1$ disjoint blocks
of $a$ buttons. Write $B_i$ for the all-ones vector on block
$i$, numbering from zero. Take as kernel the even sums of
these block vectors, of dimension $k$. A quotient map supplies
$H$. Unused independent buttons can pad the length if necessary.

Let $S$ consist of the syndromes of the $s$ prefixes of block
zero, including the empty and full prefixes. These syndromes
tile by translation. The columns of this block are independent
modulo $K$. So the $s-1$ nonempty prefixes are independent
there too. Map them linearly to all the nonzero $t$-bit
strings and extend to the syndrome space. Each element is a
unique sum of an element of $S$ and a vector in the kernel
of this last map. Send the latter vector in $r-t$ bits.

For the cell $S$, walk the $a$ buttons of block zero in order
from each of the $m$ kernel points. End each traversal at its
start plus $B_0$. Order the starts by Gray order on the basis
$B_0+B_i$ for $1\le i\le k$. Crossing to the next start costs
$a$ presses on block $i$. This covers the whole cell at cost
$a(2m-1)$. Translate the walk for every other cell.

Every linear cell has dimension $k+t$ upstairs. If $k\ge1$,
the first $t+1$ basis vectors have dependent syndromes, so
their weights sum to at least the kernel minimum distance
$2a$. Hence

$$
               W_{\rm lin}\ge(s-1)m+(2a-t)(m-1).
$$

To see the inequality, any excess of the first $t$ weights
above one is charged with coefficients at least $m$ and can
lower the common lower bound on the remaining weights by at
most that excess, with total coefficient $m-1$. The bound
is attained by leaving $t$ buttons of block zero free, then
clearing them from the displayed kernel basis. Thus the gap
is at least $(a-t)(m-1)$. By (1) both costs are exact.
The cases $k=0$ or $t=0$ give zero gap directly.

## FC68 · The linear penalty with two bits withheld

**Theorem.** With $t=2$ we have $W_{\rm lin}\le7W/6$.
The ratio tends to $7/6$ for the preceding family, whose
costs are $7m-4$ and $6m-3$. This is also the sharp limiting
press ratio in the regime $n=o(W)$ by the
[calibration bound](message-shape.md#experiment-and-travel).
We make no ratio claim for press counts when calibration is
comparable to travel.

**Why a single cell suffices.** Every four-element set tiles
by translation. After translating one point to zero, the
other three form either a plane with zero or an independent
triple. In the latter case map them to the three distinct
nonzero two-bit strings as above. Thus the best unrestricted
travel is exactly the least travel of **one** four-syndrome
cell. An optimal partition has a cell of size at least four,
and translates of the best four points give the reverse bound.
If an affine cell is optimal we are done. Otherwise take the
independent case. All six pair differences are distinct.

Apply the tree argument with three edges. Any two of the
three edges have independent differences. We may assume
$m\ge2$. Put $A=\sum_e a_e$.

* If any return is selected before the last tree edge,
  leave that edge unselected for button clearing. By (1)
  the gap is at most $m/2-(A-2)\le m/2-1$. This suffices
  since $W\ge4m-1$.
* Otherwise $W\ge Am+\sum_i m_i d_i$. If $A\ge4$ then
  $d_1\ge2$, so $W\ge6m-2$. If $d_1\ge3$ then $W\ge6m-3$.
  Either way the additive bound $m-1$ suffices.

It remains to consider a unit tree and $d_1\le2$. The
three edges now use distinct buttons. Write $P_i$ for the
subset of these three edges on the tree path of return $i$,
possibly empty. Its kernel vector is the return vector plus
this path. When the first two tree buttons in some ordering
are free, the **extra** cost over $3m+\sum_i m_i d_i$ is
at most the sum of $m_i$ over paths containing the remaining
button. If $P_1$ misses any edge, leave that edge and the
extra cost is at most $m/2-1$. Hence suppose $P_1$ uses all
three.

**First return costs two.** Its two buttons have independent
syndromes. Their sum is nonzero, and if one column were zero
the same return would have a unit representative. A zero
column itself also supplies a unit loop. Leave these two
buttons free. Clearing them turns $g_1$ into a vector of
weight at most three. In later basis vectors we may also
add this cleared $g_1$. This allows either $P_i$ or its
complement on the three tree edges, after clearing. The
extra over $d_i$ is at most one and is zero on the full path.

If the second path is full, the chord choice just described
pays at most one extra on the first return and zero on the
second. If the second path is not full, instead clear two
tree buttons, leaving a button outside that path. The same
bounds hold. Thus for $m\ge4$ the extra cost is at most
$m/2+(m/4-1)$, and $W\ge3m+2(m-1)$. This gives the claimed
ratio. With only one return, the additive bound of one
already suffices.

**First return costs one.** Together with the tree it gives
a four-cycle on four distinct unit buttons. If a second unit
return exists, the graph of unit moves has at least five
buttons. It contains a loop, two parallel edges, or a
triangle. In each case we can break greedy ties to put a
return before tree completion, already settled above. Indeed
the corresponding distinct unit buttons are independent as
records and at most two joins are needed. Otherwise all later
returns cost at least two.

Choose two free buttons among the four-cycle. Every two have
independent syndromes. After clearing, $g_1$ costs two. A
later path can be complemented using $g_1$, leaving at most
one of the two uncleared cycle buttons. If there is a second
return, choose the two uncleared buttons both inside or both
outside its path. This gives zero extra on that return.
Thus the gap is at most $m/2+\max(0,m/4-1)$, while
$W\ge3m+m/2+2(m/2-1)$. For $m\ge4$ these bounds give the
claim. For $m=2$ the gap is at most one and $W\ge7$.

## What about wider messages?

For general $t$ the sharp additive examples have limiting
ratio $3/2-t/(2(2^t-1))$ as $k$ grows. Is this sharp for
every fixed $t$? Bound (1) alone gives a limiting upper
bound of $2-(t+1)/2^t$.

# How large a computation reveals the price?

## DT22 · A sharp general rate

Fix any pair of finite devices. Let $g(r)$ be the supremum
of $R_B(C)-R_A(C)$ over finite clients with $R_A(C)\le r$.
Use [zero-error private coins](private-coins.md). Then

$$
0\ \le\ \Delta_0(A,B)-g(r)\ \le\ O_{A,B}(1/r).
$$

The constant is effective. The clients establishing the
upper bound on the deficit use $O_{A,B}(r)$ external unit
probes in their menus. The constants here can be very large
as functions of the device tables. [DT21](unattained.md)
proves a matching lower bound for one fixed pair. Other
pairs attain their optimum at a finite budget.

### Turning small violations into a cost bound

Write $d=\Delta_0(A,B)$, $m=|Q_A|$, $n=|Q_B|$. Consider all
mixtures of the finite two-root online machines in the
[proof of DT19](private-coins.md#the-two-comparisons), including
ones that sometimes give inconsistent traces. Form a polytope
with two additional real coordinates $e\in[0,n]$ and
$\eta\in[0,1]$. Impose the following linear inequalities
for every B input.

* With the same policy on both sides, the expected excess is
  at most $e$ and the probability of an incompatible trace
  is at most $\eta$.
* For every policy pair and every allowed pair of fees, the
  absolute mean fee is at most $\eta$.

At $\eta=0$ the two comparisons in DT19 give a genuine
simulator of price at most $e$. Thus $e\ge d$ on this face.
Conversely a genuine simulator with an independent fair
choice of root realizes the point $(d,0)$ in projection.
Take

$$
K=\max\left(\{0\}\cup
  \{(d-e)/\eta:\text{a vertex with }\eta>0\}\right).
$$

It is finite and computable by rational arithmetic. At all
vertices, hence everywhere in the polytope, $e+K\eta\ge d$.

### Apply the bound to one finite test

Use the actual DT19 client $C_L$ with $W=4(m+2L)+1$ and
$T=(m+1)W+m+L$. Set $e=R_B(C_L)-T$. In (4) of that proof
the right hand side can be replaced by $e$, since it was
obtained by bounding precisely this quantity. The empty
policy on both sides with zero fees forces $e\ge0$.
Also $e\le d\le n$.

Both fee signs give absolute mean fee at most $(n+m)/L$.
Under zero fees the probability of incompatibility is at
most $3(n+m)/(W-3(m+2L))$. Consequently we can take
$\eta=\min(1,3(n+m)/L)$ in the polytope. This gives

$$
d-\frac{3K(n+m)}{L}
\le e\le R_B(C_L)-R_A(C_L)\le d .
$$

Here $R_A(C_L)\le T$, an affine function of $L$. For all
large $r$ take the largest integer $L$ with $T\le r$.
There are a fixed number of packet addresses for a fixed
source, with $W$ shares per address, and $m+2L$ ordinary
bits. This proves both claims. $\square$

Hence the limiting step in DT19 can be replaced by a finite
calculation with an explicit requested precision. It does
not require a rate of convergence for individual strategies.

## DT23 · Independent prices still add

Even when no worst finite client exists,

$$
\Delta_0(A_1\otimes A_2,B_1\otimes B_2)
 =\Delta_0(A_1,B_1)+\Delta_0(A_2,B_2).
$$

The product has independent inputs, separate probes and
paired answers, as in [DT15](replacement-cost.md#dt15--additivity-and-cancellation).
For the upper bound replace the devices one at a time.
The unchanged component belongs to the external input in
each comparison.

For the lower bound choose clients within $\varepsilon$
of the two suprema and take their product, requiring both
outputs. For any two independent finite tasks their exact
worst expected costs add. Running them in sequence suffices.
For necessity, view each cost as a finite matrix game between
correct deterministic trees and inputs. By finite minimax
there is a distribution forcing at least that expected cost
on every correct tree. Take the product of these two
distributions. In any correct deterministic joint tree, fix
the other input and supply all its replies for free. The
remaining tree is correct on every input to this component.
Independence leaves its hard distribution unchanged. Average
and sum the two lower bounds, then average over the tree's
coins. This proves the claimed direct sum.

Apply the identity on A and on B, subtract and let
$\varepsilon$ tend to zero. Thus adding an unchanged independent
helper still leaves the price invariant. The direct-sum argument
is the product-distribution method also used in
[Jain, Klauck and Santha](https://arxiv.org/abs/1004.0105).
The point here is its application to a difference of optima
and to a supremum that can fail to be a maximum.

## Attainment

[DT24](attainment.md) shows that attainment by some finite
client is decidable from the two tables. The [one-eighth
example](unattained.md) shows why the decision is separate
from computing the rational value. [DT25](attainment-size.md)
gives a running-time bound for the decision procedure.

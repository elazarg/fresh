# Identical timing measurements, quadratic separation

**DT3.** Fix an integer $m\ge3$ and any real $z\ge1$. We give
two finite exact query problems on **the same hidden input**
with the same three possible answers. Only one available binary
question differs. Write $D=m+2$. They agree on

* the standalone deterministic worst case $D$,
* the optimal expected query count for every input prior, and
* the optimum of $\mathbb E w^{\mathrm{time}}$ simultaneously
  for every prior and every $1<w\le z$.

Yet in the [caller model](calls.md) a loop of at most $r$ calls
costs $4(r-1)+D$ with the first menu and $rD$ with the second.
These are exact minima even allowing arbitrary interleaving.
Take $r=m$ for a linear versus quadratic separation.

All measurements require exact answers on the entire domain.
Optimal average costs may use a different algorithm for each
prior and objective. Nothing says that **every** algorithm
has an identical running-time distribution in the two menus.

## The input and the questions

Take $N\ge m(2z^2+2z+1)$ positions. A hidden bit $b$ is printed
on every position except a set $E$ of at most $m$ erased ones.
The input also contains a bit $c$ and two unrestricted bits
$u,v$. All choices of $(b,E,c,u,v)$ are legal, including
adversarial choices of $u,v$. Return

$$
y=\begin{cases}
0 & b=0,\\
1+c & b=1 .
\end{cases}
$$

Both menus have ordinary questions that read $c$ or ask
“Does position $i$ display bit $j$?” for any $i,j$. An erased
position answers no to both questions. Menu $a\in\{0,1\}$
additionally offers three questions with answers

$$
u,\qquad v,\qquad u\oplus v\oplus h_a,\qquad
h_a=\begin{cases} b& c=a,\\ 1& c\ne a.\end{cases}
$$

Call these the three shares. Any two leave all $(b,E,c)$
possible before ordinary probes. This is combinatorial freedom,
not an assumption of uniform or independent masks under a prior.
Equivalently, the menus are ordinary coordinate probes of two
different promise encodings. Their last coordinate differs.

## Why no prior sees the extra questions

We prove a stronger statement. Allow each input $x$ its own
nondecreasing loss $L_x(t)$ on the number of probes. Write
$\Delta L_x(t)=L_x(t+1)-L_x(t)$. Assume

$$
0\le\Delta L_x(t+1)\le z\Delta L_x(t).
\tag{1}
$$

This includes linear cost and every indicated exponential cost.
Arbitrary nonnegative input weights are allowed. For **either**
menu, every exact tree can be replaced by a random mixture
of ordinary-only exact trees with no larger expected loss
on **each input**. Averaging over any prior, some deterministic
ordinary tree does at least as well for that prior.

First consider the ordinary task of finding $b$. Draw positions
in random order. At each try ask about a uniformly chosen bit
first, then the other if necessary. Stop at the first hit. This
is always exact. For fixed input the cost $T$ is stochastically
bounded above by $2G+J$, where $G$ counts failures before a
success with independent failure probability $\delta=m/N$,
and $J$ is independently uniform on $\{1,2\}$. Indeed after
each erased position the remaining erased fraction only falls.

For $z>1$ we have

$$
\mathbb E z^T\le
 \frac{(1-\delta)(z+z^2)}{2(1-\delta z^2)}\le z^2.
$$

For the second inequality use $\delta\le1/(2z^2+2z+1)$
and $2z^3-z-1=(z-1)(2z^2+2z+1)$. At $z=1$ use
$\mathbb E T\le 3/2+2\delta/(1-\delta)\le2$
since $\delta\le1/5$.

For every fixed shift $s$, these estimates imply
$\mathbb E L_x(s+T)\le L_x(s+2)$. Indeed measure loss relative
to $s+2$. At $T=1$ we save $\Delta L_x(s+1)$. For $T>2$ the
increments thereafter are bounded by this same number times
$z,z^2,\ldots$. The corresponding geometric sum is exactly
the change of $z^T$ from $z^2$ in units of $z^2-z$.
For $z=1$ use the linear comparison.

Now stop an arbitrary exact tree where it would ask its
**first** share. The previous ordinary answers restrict
$(b,E)$ and $c$ separately. If $b$ is known, ordinary queries
need at most one more step and zero if $y$ is already determined.
Otherwise every path must take at least two further probes,
since one share alone leaves all ordinary possibilities.
When $c$ is unknown and the actual $b=1$, at least **three**
are required. A second share leaves all possibilities. An
ordinary probe about a position leaves $c$ unknown, and reading
$c$ leaves $b$ unknown.

Instead run the ordinary random search afresh, then read $c$
only if needed. The extra cost is $T$ or $T+1$ in the respective
cases. Apply the shifted comparison including all past probes.
Replacing all first-share subtrees proves the result. The
random experiment has finite support, so fixing a deterministic
tree for a prior is legitimate.

## Worst case and the loop

The ordinary algorithm reads $c$ and probes $m+1$ distinct
positions for bit 1. It costs $D$. On the branch $c\ne a$,
even the three shares together give no information about $b$.
An adversary can force at least $m+1$ position probes on an
input with $b=1$ by returning no to the first $m$ position
probes and erasing the positions they tested for 1. Through
those $m$ probes either bit remains possible by choosing the
erasures appropriately. The answer on this input must also
distinguish $c$ from its opposite. When $b=1$ the shares
agree for both $c$ values, so a direct $c$ probe is necessary.
This proves depth at least $D$ on answer $1+(1-a)$.

On answer $1+a$ a worst case costs at least four. Again set
$b=1$ and force the first three position probes, if made,
to miss. A $c$ probe is necessary. If at most three probes
in total have been used including $c$, at most two shares
have been read. The same transcript is compatible with $b=0$
by changing the erasures and unobserved shares. On the other
hand reading $c$ first and using the three shares when $c=a$
achieves four on this whole branch and at most $D$ elsewhere.

In a loop continue only on answer 1. Report the reached leaf.
Equivalently return the run length of initial ones together
with the first other answer, if any. With $s$ units of work
following answer 1 and no work otherwise, the local values are

$$
F_0(0,s,0)=\max(D,4+s),\qquad
F_1(0,s,0)=D+s .
$$

Iterating these formulas from zero using [DT1](calls.md#dt1--a-finite-description-of-the-time-cost)
gives the stated costs. $\square$

The same example survives a further comparison. Under any product
prior across calls the optimal **mean time for the entire loop**
is identical. Fix all other inputs and consider a reached node.
The probes there must form an exact tree for that local problem,
since the transcript identifies its answer. Its conditional
expected count is at least its standalone optimum by independence.
Sum over reached nodes and charge zero for unreached ones. Running
the optimizing local trees in sequence attains that bound. We
make no claim here about arbitrary correlations between calls.

[How much tail sensitivity suffices?](sensitivity.md) gives a
converse in terms of the number of inputs. [Finite checks](check_calls.py)
verify the decision costs and geometric comparison on small
instances.

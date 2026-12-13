# How many agreeing comparisons fit through one bit?

A machine has two states and fresh private coins. Each block
consists of two symbols in order, a number $x\in\{1,\ldots,N\}$
and a threshold $y\in\{1,\ldots,N-1\}$. Each number arrives
as one symbol. The machine can use any stochastic transition
at each symbol, depending on the public position. Its only
persistent storage is the one bit. All blocks agree on

$$
{\bf1}_{x>y}.
$$

Take $N\ge2$. The pairs can otherwise vary arbitrarily. The input is fixed
independently of the coins. At the end make one decision.

**TM5.** Fix $0<e<1/2$. The least number of blocks needed for
worst-case error at most $e$ is

$$
\boxed{\displaystyle
\Theta_e\left(\frac{1}{N}
\left(\frac{1-e}{e}\right)^N\right).}
$$

At error $1/3$ this is $\Theta(2^N/N)$ comparisons. If the
alphabet has $2^m$ symbols this is doubly exponential in $m$.
The public clock, arbitrarily precise transition probabilities
and the absence of any restrictions on local work are important.

One block already has a positive advantage. After $x$ set the
state to one with probability $x/N$. Given $y$, make the final
probability of one equal to $1/2+(x-y-1/2)/(2N)$ by an affine
stochastic transition. Thus the [weak width](private.md) is
two. The question here is the price in time of amplifying that
advantage **without a single extra state**.

## A growth limit for any one block

A transition on a binary state takes its probability of one
to $f(u)=a+(1-a-b)u$ for $a,b\ge0$ with $a,b\le1$.
Every such map is a contraction in absolute distance.

At each block boundary take the two intervals spanned by
the reachable probabilities for labels zero and one. Let $g$
be their distance, zero if they intersect. Consider one block
that increases the distance to $g'=g+\Delta$, $\Delta>0$.
Take closest incoming probabilities $p,q$, one in each
interval. If they overlap take a common point. By possibly
flipping the incoming state, $q=p+g$. By flipping the output
state, all outgoing probabilities for zero are at most $p'$
and those for one at least $q'=p'+g'$. These inequalities
also hold for convex combinations of pasts extended by the
same legal pair. At the very first block use the common
initial probability.

Write $X_i,Y_i$ for the affine maps on reading $x=i,y=i$
respectively. All $Y_i$ have the same strict orientation
since they must separate $X_1(p)$ from $X_N(q)$ in the same
direction. Flip the intermediate bit if necessary to make
them increasing. Put

$$
u_i=X_i(p)-p,\quad v_i=X_i(q)-q,\quad h=p'-p,
$$
$$
c_i=Y_i^{-1}(p')-p,\qquad d_i=Y_i^{-1}(q')-q .
$$

The inverses use points in the image by the separation.
Comparing $x=i$ and $x=i+1$ at threshold $i$ gives

$$
u_i\le c_i,\qquad d_i\le v_{i+1}.
\tag{1}
$$

We have $u_i-v_i=g(a+b)\ge g|u_i|$ for the first map,
and $d_i-c_i\ge\Delta+g|c_i-h|$ for the second. Indeed with
positive slope $l$ the inverse expands the gap by $1/l$ and
$|Y_i^{-1}(p')-p'|\le(1-l)/l$. Hence

$$
u_{i+1}-u_i
\ge\Delta+g\left(|u_{i+1}|+|c_i-h|\right).
\tag{2}
$$

In particular $\Delta\le1/(N-1)$ and, for $g$ bounded below
by a positive constant, $|h|=O(1/N)$. For the latter, since
$c_i$ lies between $u_i$ and $u_{i+1}$, the parenthesis is
at least $|h|-(u_{i+1}-u_i)$. Sum over the $N-1$ gaps.
Only $O(1)$ terms of the increasing list can lie strictly
between zero and $h$, by the same lower bound on each gap.

## Both ends must expand geometrically

Define
$$
R=\frac{1-p}{1-q},\qquad L=\frac qp,
\qquad R'=\frac{1-p'}{1-q'},\qquad L'=\frac{q'}{p'} .
$$

Consider first probabilities strictly inside $(0,1)$. For
the affine maps we have

$$
v_i\le u_i/R,\qquad v_i\le L u_i .
$$

Both follow by writing $u_i=a(1-p)-bp$ and
$v_i=a(1-q)-bq$. Applying these same formulas to the inverse
shifts, or expanding $Y_i^{-1}(p')-p'$ and $Y_i^{-1}(q')-q'$
directly, gives

$$
d_i-h-\Delta\ge L'(c_i-h),\qquad
c_i-h\le R'(d_i-h-\Delta).
$$

Consequently with $H=\max(0,h)$ and $J=\min(0,h)$,

$$
\begin{aligned}
u_{i+1}-H &\ge RL'(u_i-H)+\Delta &&(u_i\ge H),\\
J-u_i &\ge R'L(J-u_{i+1})+\Delta &&(u_{i+1}\le J).
\end{aligned}
\tag{3}
$$

For example the first follows from
$u_{i+1}\ge R(h+\Delta+L'(u_i-h))$.
Boundary probabilities may be handled by mixing both incoming
probabilities with a fair bit by an arbitrarily small amount,
and widening the outgoing allowed intervals by the maximal
perturbation. This preserves a strict increase for sufficiently
small perturbations. Take limits in the resulting bounds.

If $g$ lies in a fixed compact subinterval of $(0,1)$, both
factors in (3) are at least
$$
\left(\frac{1+g}{1-g}\right)^2\exp(-C/N).
$$
Indeed $RL'\ge(1+g/(1-q))(1+g/p')$. The two denominators
sum to $1-g+h$, and the product at fixed sum is smallest
when they are equal. Use $|h|=O(1/N)$. For $R'L$ use the
sum $1-q'+p=1-g'-h$.

At least one end of the list contains $N/2-O(1)$ terms.
Iterate (3) along that end. Since all displacements are
bounded, this proves the one-block growth limit

$$
\Delta\le C\left(\frac{1-g}{1+g}\right)^N .
\tag{4}
$$

A final randomized readout cannot increase the gap. To reach
$g_*=1-2e$, the running maximum of the gaps must traverse
$[g_*-1/N,g_*]$. By the crude step bound, any block raising
that maximum inside or across this interval starts with
$g\ge g_*-1/N-1/(N-1)$. Equation (4) thus bounds each increase
by $O_e((e/(1-e))^N)$. This gives the claimed lower bound on
the number of blocks.

## Matching the growth limit

Pad the alphabet to an even size $2m$ by adding one unused
symbol if necessary. Suppose the current probabilities are
at most $p$ under zero and at least $1-p$ under one, for
$e\le p\le 1/2$. We start at $p=1/2$. Put

$$
R=(1-p)/p,\quad
\delta=\frac{1}{2\sum_{j=0}^{m-1} R^{2j}},\qquad
a_m=\delta,\qquad a_i=R^2 a_{i+1}+\delta\quad (i<m).
$$

Thus $a_1=1/2$. For $i\le m$, use $X_i(u)=(1-a_i)u$,
and on the upper half reflect both probability and index,
$X_{2m+1-i}(u)=1-X_i(1-u)$. These outputs increase with
the index for every incoming probability.

At threshold $i<m$ use $Y_i(u)=(u+b_i)/(1+b_i)$ where
$b_i$ is the midpoint between $R a_{i+1}$ and $a_i/R$.
At $i=m$ use identity and above it use the reflected rules
$Y_{2m-i}(u)=1-Y_i(1-u)$. Monotonicity leaves just two
neighbors to check. Their improvements are
$$
\begin{aligned}
p-Y_i(X_i(p))&=\frac{(1-p)(a_i/R-b_i)}{1+b_i},\\
Y_i(X_{i+1}(1-p))-(1-p)&=\frac{p(b_i-Ra_{i+1})}{1+b_i}.
\end{aligned}
$$

Both parenthesized differences equal $\delta/(2R)$. The
middle threshold gives improvement $p\delta$ on each side.
Thus the guaranteed error decreases by at least $c_e\delta$.
The schedule can be fixed entirely in advance.

For completeness, to count blocks let $p_0=(e+1/2)/2$.
While the error bound is above $p_0$, use the rules for
$p_0$. All the maps are increasing contractions, so the
same decrement holds at any looser bound. This first stage
takes $O_e(((1-p_0)/p_0)^{2m})$ blocks. On $[e,p_0]$
divide into intervals of length $1/N$, starting from $e$.
In each use the rules for its lower endpoint $p$. The
geometric sum gives $\delta\ge c'_e R^{-2m}$ there, so the
cost is at most $1+C_e R^{2m}/N$ per interval. Since
$\ln((1-p)/p)$ decreases with derivative bounded away from
zero, these upper bounds apart from the ones sum geometrically
from the hardest interval. The total is
$O_e(((1-e)/e)^N/N)$, as required. $\square$

## A further question

Can a third state change this exponential price to a polynomial?
The machine could hold evidence in two states while using a
third to inspect the current pair. It would still have to combine
those roles without losing the accumulated advantage.

[TM6](repetition.md) rules out polynomial time for every fixed
number of states. [TM7](amplifiers.md) gives a subexponential
construction with four states. The three-state exponent is open.

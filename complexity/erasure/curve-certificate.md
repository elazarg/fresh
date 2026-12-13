# A narrow interval at the reversible memory threshold

[Critical curve](scaling.md) · [Betting characterization](wagers.md) · [Verifier](check_curve.py) · [Lower data](curve-lower.json) · [Upper data](curve-upper.json)

**ER59, a partial answer to ER58.** For the reversible register with a
free random program the following inequalities hold.

$$
                 0.914018 < F(1) < 0.915244 .
$$

They improve the [elementary bounds](unit-starts.md). At width
$\lfloor\sqrt n\rfloor$ the best guaranteed probability of
a correct readout is $1/2+(F(1)+o(1))/(2\sqrt n)$.
The interval encloses the rounding boundary $0.915$. It does
not yet determine the nearest hundredth.

The certificates are two surfaces over time and capital.
One charges every legal wager to a potential. The other
checks that **even the cheapest schedule of tick prices**
must pay enough. Both are verified by rational arithmetic.
We compare directly with the discrete games and take limits.
No regularity of an unknown optimal strategy is assumed.

## Finite normalization

Use [ER55](wagers.md) with exactly $n=W^2$ ticks. Write
$h=1/W$, $\tau=h^2$, $x=kh$, $t=j\tau$, starting at $j=0$.
By [ER53](scaling.md), $W b(W^2,W)\to F(1)$.

Each surface $U(t,x)$ is symmetric in $x$ about $1/2$, nonnegative,
nonincreasing in time and concave in space. Write

$$
                    A=-U_{xx}/2,\qquad B=-U_t .
$$

Inside each rectangle of a fixed finite grid the surface is
polynomial. It is continuous with continuous first spatial
derivative. $A$ can jump at space knots, $B$ at time knots.
Inequalities about derivatives apply on each closed rectangle
using that rectangle's derivatives.

## Charging the upper bound

Here $U(t,0)=U(t,1)=0$. Supply a nonnegative piecewise polynomial
tick price $\lambda(t)$ such that throughout each rectangle

$$
          B+r^2 A\ge r\lambda \qquad(r=0,1,2,\ldots). \tag{1}
$$

The supplied surface has $A$ bounded below by a positive constant.
Then

$$
             F(1)\le U_x(0,0)\big/\int_0^1\lambda(t)\,dt .
$$

Indeed take the potential $W^2 U(t,x)$ and use the mean price
on each tick interval. Holding capital fixed gives exactly the
time average of $B$ as the potential drop. The spatial part of
the expected drop, evaluated at the end of the tick, is $r^2$
times the triangular average of $A$ on $[x-rh,x+rh]$. This
follows by integrating twice using continuity of $U_x$.

For all sufficiently large stakes, spatial curvature alone
pays the price since $A$ is bounded below and prices are bounded.
For the remaining bounded positive stakes, the expected drop
is at least the price times the stake minus $o(1)$ uniformly.
To see this, average (1) in space and time. Replacing the spatial
average of $B$ by its value at $x$ costs $o(1)$ by uniform
spatial continuity in each time strip. Replacing the time
average of $A$ by its end value costs $o(1)$ by uniform time
continuity within each space strip. This handles steps crossing
knots, since the two derivatives are averaged in different
directions. Zero stakes always have nonnegative drop.

The expected sum of squared stakes is at most $W-1$ by the
second moment of capital. Thus the total error from active
ticks is $o(W)$. Initial potential is $W U_x(0,0)+O(1)$ and
the terminal potential is nonnegative. The sum of all prices
is $W^2\int\lambda$. This proves the assertion.

## Testing every price schedule from below

For the other surface we allow $U(t,0)>0$. Set $M=\max_x U(0,x)$.
On each rectangle give continuous nonnegative masses $p_r(t,x)$
for a fixed finite list of positive integer stakes, satisfying

$$
       \sum_r p_r\le A,\qquad \sum_r r^2p_r\le B,\qquad
       \int_0^1\sum_r r p_r(t,x)\,dx\ge c . \tag{2}
$$

The integral bound must hold at every time, with either choice
of limits at a time knot. We claim $F(1)\ge c/M$. The masses
serve as multipliers in a proof. We do not need to round them
to a literal betting policy.

Take optimal nonnegative dual prices $\lambda_j$ of sum $W^2$
in the finite game. Let $V_j(k)$ be the exact optimal remaining
weighted score before tick $j$, with $V_n=0$. Each $V_j$ is
symmetric, concave and zero at capital zero and $W$. Put

$$
 D_j(k)=V_j(k)-V_{j+1}(k),\qquad
 G_j(k)=V_j(k)-\tfrac12(V_j(k-1)+V_j(k+1)).
$$

Both are nonnegative, the first by the zero stake. Also
$\sum_{k=1}^{W-1}G_j(k)=V_j(1)\le V_0(1)=W^2 b(W^2,W)\le W$
by symmetry and [ER51](small-width.md).

Pair the surface with this curvature by setting
$J_j=\sum_{k=1}^{W-1}G_j(k)U(j\tau,kh)$.
For brevity let $\bar A_j(k)$ be the triangular spatial average
of $A(j\tau,\cdot)$ of radius $h$ at $kh$, and $\bar B_j(k)$
the time average of $B(\cdot,kh)$ over the tick. Discrete
summation by parts gives

$$
 J_j-J_{j+1}\ \ge\
 h^2\sum_{k=1}^{W-1}
       \big[D_j(k)\bar A_j(k)+G_{j+1}(k)\bar B_j(k)\big]. \tag{3}
$$

The omitted terms are
$(D_j(1)U(j\tau,0)+D_j(W-1)U(j\tau,1))/2\ge0$.
In particular this calculation respects the boundary even
when the lower surface has a positive endpoint value.

For each legal positive stake, backward optimization gives

$$
 \lambda_j r \le D_j(k)+
     \sum_{|i|<r}(r-|i|)G_{j+1}(k+i).
$$

This follows by telescoping second differences on the stake
interval. The coefficients of the triangular sum total $r^2$.

To use these inequalities together, taper all masses continuously
to zero in a fixed narrow neighborhood of each space knot,
including the endpoints. This costs at most $\epsilon$ in the
integrated reward, uniformly in time, by boundedness. The masses
are now uniformly continuous in space over all time strips.
Let $p_{jr}(k)$ denote their **time averages** on the tick.
All nonzero masses bet legally for large $W$. Multiply the
last inequality by $h^2p_{jr}(k)$ and sum over stakes and capital.

* The coefficient of $D_j(k)$ before the $h^2$ factor is at most
  $\bar A_j(k)+o(1)$ by (2) and uniform continuity of $A$ away
  from space knots. It vanishes near each knot.
* The coefficient of $G_{j+1}(k)$ is at most
  $\bar B_j(k)+o(1)$. Moving each mass by at most $rh$ changes
  it by $o(1)$ uniformly, and the triangular weights sum to
  $r^2$. The list of stakes is fixed.
* The reward is at least $h\lambda_j(c-\epsilon-o(1))$
  by uniform Riemann summation. Taking time averages handles
  any crossing of a time knot, even for a very large tick price.

The errors on the first two terms total $o(W)$ over the game.
Indeed $\sum_{j,k}G_{j+1}(k)\le W^3$ and
$\sum_{j,k}D_j(k)=\sum_k V_0(k)\le W^3$ by concavity and
$V_0(1)\le W$. Apply (3), sum over time and use $J_n=0$ to get

$$
       W(c-\epsilon-o(1))\le J_0+o(W)
                      \le M W^2 b(W^2,W)+o(W).
$$

Let $W$ grow, then let $\epsilon$ tend to zero. This proves
the lower certificate.

## What the verifier does

Each JSON file contains integer arrays divided by a common scale.
The knots in `x` cover the left half, reflected to give the
right half. In each time strip use degree-two Bernstein controls,
sharing the last control with the next strip's first. Each control
is a piecewise cubic in space given by its values `f` and slopes
`g` at the knots. The midpoint slopes vanish. At the ends of a
space cell of length $s$ the Hermite data give the four Bernstein
coefficients $f_L,f_L+s g_L/3,f_R-s g_R/3,f_R$.

The [verifier](check_curve.py) differentiates and elevates the
two derivatives to common degree $(2,3)$. It makes small explicit
repairs for rounding. With $P=x(1-x)$, add $d_aP+d_b(1-t)$
on the lower side and $[d_a+d_b(1-t)]P$ on the upper side.
It chooses rational $d_a,d_b\ge0$ sufficient for strictly positive
$A$ and nonnegative $B$ coefficients and accounts for the exact
cost of these repairs. Endpoint values and concavity ensure
nonnegativity. Bernstein basis functions are nonnegative and
sum to one.

For each upper time control take the minimum of $rA+B/r$
over all its spatial coefficients and positive integers $r$.
It suffices to check the two integers around $\sqrt{B/A}$,
clamped to one. This gives the prices in (1).
For each lower coefficient maximize mean stake under its two
budgets, allowing stakes up to 128. If $B\ge128^2 A$, put all
the mass at 128. Otherwise split mass $A$ between the integers
bracketing $\sqrt{B/A}$ to exhaust the second moment, dropping
mass at zero. This gives feasible coefficients in (2).
Integrate the cubics by averaging their four controls, count both
halves and take the least integrated reward over time controls.

The data came from exploratory linear optimization with HiGHS.
No floating-point solver or tolerance is used to certify the
result. From the repository root run
`.venv/bin/python -B complexity/erasure/check_curve.py`.

## A band for every smaller width factor

**ER59.** For every $0<a\le1$ the same two files yield

$$
 \frac{a}{1+0.094328 a^2}\le F(a)\le
 \frac{a}{1+0.092604 a^2}. \tag{4}
$$

Thus every subsequential limit of $(a-F(a))/a^3$ at zero lies
in $[0.092604,0.094328]$. [ER61](terminal.md) proves that this
coefficient exists. The earlier elementary estimates gave
$[1/(4\pi^2),1/6]$.

To prove this, use continuous duration $T=1/a^2$ with the
same spatial scale as above. Then $n\sim TW^2$, so $Wb$ tends
to $a F(a)$. The bounds just proved for $F(1)$ now bound
$a F(a)$ with all time integrals over $[0,T]$. We may use
finitely many downward jumps in a surface. To align the
joins exactly, give a piece of duration $s>0$ a total of
$\lceil s W^2\rceil$ ticks, sampling that piece evenly. The
ratio of the resulting time step to $h^2$ is $1+O_s(h^2)$.
This changes the bounded $B$ term by $o(1)$ in either proof.
At a join the potential or curvature pairing can only drop,
since the surface decreases and $G_j$ is nonnegative. No tick
of an adversarial price schedule has to be skipped.

Write $P=x(1-x)$ and $D=T-1$. For the upper certificate let
$C$ be large enough that $CP$ dominates $U(0,x)$ coefficient
by coefficient in the cubic basis. The verifier takes the
maximum ratio over positive denominator controls and checks
the remaining zeros. Prepend a segment of length $D$ using
$CP$ with constant price $C$. Inequality (1) is then $Cr^2\ge Cr$.
With $J=\int_0^1\lambda$, this gives $aF(a)\le1/(D+J/C)$.

For the lower certificate take the time knot $s$ with index
25, starting at zero. Let $l,u$ bound the coefficients of
$U(s,x)-cP$ below and above. We may increase $u$ to zero if
negative. Increase the entire original prefix through time $s$
by $cD+u-l$. Insert the following segment, with local time $v$,

$$
                      cP+c(D-v)+u,\qquad 0\le v\le D .
$$

Then continue with the original suffix. At entry the prefix
dominates the inserted surface by the lower bound $l$.
At exit the inserted surface dominates the suffix by the upper
bound $u$. On the segment $A=B=c$, so mass $c$ on stake one
gives the required reward at every tick. The new initial cost
is $M+cD+u-l$, giving $aF(a)\ge1/(D+(M+u-l)/c)$.

The verifier minimizes $u-l$ over the supplied time knots and
bounds the two penalties $J/C-1$ and $(M+u-l)/c-1$ with outward
rounding. The offset from a whole period of unit betting stays
nearly constant as the horizon grows.

[ER60](long-horizon.md) extends the same bounds to arbitrarily
long finite games with uniform error as the width grows.

## Extending the plot past one

For $a\ge1$ one also has $F(1)\le F(a)\le aF(1)$. The lower
bound is monotonicity. For the upper bound, insert idle ticks
at random in any shorter betting game, choosing the original
ticks uniformly among all subsets of the longer horizon of
the required size. Every tick receives an original stake with
the same probability. Thus $n b(n,W)$ is nondecreasing in $n$
at fixed $W$. Compare $\lfloor W^2/a^2\rfloor$ with $W^2$ and
take limits. This proves more generally that $F(a)/a$ is
nonincreasing. [The plot](critical-curve.html) combines these
bounds with ER54, ER57 and (4).

## Remaining questions

Can the upper and lower certificates agree on the nearest
hundredth at one? How quickly can the [limiting optimization](terminal.md)
be approximated by finite schedules?

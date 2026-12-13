# When weak evidence arrives at very different strengths

The public seed question [TM4](private.md) has a stronger lower bound
than [TM14–15](seed-fourier.md) for long streams. It also holds with
**unlimited computation and storage between address checkpoints**.
Even reading the entire table at once cannot remove the extra public
bits at linear time.

Take $N=2^m$ and $r$ agreeing address blocks. Allow a weighted public
seed of support $K$ and arbitrary fresh private coins. Only at each
instant **just after an address** must the state fit in $w$ names.
At the next checkpoint the machine can use the previous state, the
entire intervening table and the next address. As before, position
is public and error at most $1/3$ is required on every legal input,
on both sides.

For fixed $w\ge2$ and $K=O(N)$ we obtain the necessary condition

$$
       r\ \ge\ N\exp\!\left(\Omega_w((\ln N)^{1/(2w-3)})\right).
$$

Constants can also depend on the bound on $K/N$. In particular, **no
fixed power of $\ln N$ multiplying $N$ suffices**. At $r=N$ the
support lower bound is still $\Omega_w(N\ln N)$, giving the same
$m+\log_2 m+O(1)$ bit optimum as TM14 for sufficiently large constant
width. These are lower bounds. The one-sided construction in
[TM13](seed-lists.md) still needs exponentially many blocks in $N$
to reach $K=O(N)$ at fixed width.

## TM17 · Distinguishing a sequence of perturbed transitions

Fix a width $w$ and write $d=w-2$. Two computations have the same
initial law and output rule, with corresponding stochastic matrices
$P_i+G_i$ and $P_i-G_i$ at step $i$. Assume
$$
  |G_i|\le u_i P_i\quad\text{entrywise},\qquad
  u_i\le U\le1/2,\qquad \sum_i u_i^2\le B .
$$
For $U>0$ the difference of acceptance probabilities is at most
$$
      C_w U\left(1+\ln(1+B/U^2)\right)^d.             \tag{1}
$$
Thus, when the total squared relative change is bounded, many
positions with very small relative changes have limited effect.

**Changing a subset.** For $n\ge1$ chosen steps with $u_i\le v\le1/2$,
change their signs together and keep the other matrices fixed. The
cost is at most $C_w v(1+\ln n)^d$. For $v=0$ this is immediate.
Interpolate the chosen matrices as $P_i+\theta G_i$ for
$-1\le\theta\le1$. At any fixed $\theta$, give each such step an
independent fair sign $\sigma_i$ and use the matrix
$$
       P_i+\theta G_i+\sigma_i G_i/(2v).
$$
These are stochastic since $G_i$ has row sums zero and
$v+1/2\le1$. The derivative of the interpolated acceptance probability
at $\theta$ is $2v$ times the sum of the singleton Fourier coefficients
of this machine on the signs. Indeed multiplying by $\sigma_i$ before
averaging replaces the $i$-th matrix by $G_i/(2v)$ and all other
chosen matrices by their interpolated values. Sum and apply the
product rule.

By [Steinke, Vadhan and Wan, Theorem 6.1](https://theoryofcomputing.org/articles/v013a012/v013a012.pdf#page=41)
the sum of absolute singleton coefficients is $O_w((1+\ln n)^d)$.
Freeze all additional coins and compose away the fixed steps to
apply their bound to length-$n$ deterministic read-once oblivious
branching programs, then average. Integrating proves the subset bound.

**Sorting by strength.** Rank steps by decreasing $u_i$. This ranks
which steps to change together and preserves chronological execution.
Change the first $J=\max(1,\lceil B/U^2\rceil)$ positions in this
ranking, or all if fewer. In the next groups, of ranks
$2^hJ+1$ through $2^{h+1}J$ for $h\ge0$, the largest $u_i$ is at
most $U2^{-h/2}$ by the square budget. The total cost is at most
$$
 O_w(U)\left((1+\ln J)^d+
       \sum_{h\ge0}2^{-h/2}(1+\ln J+h)^d\right),
$$
which proves (1). In particular replacing $n$ by the full stream
length in the subset bound would lose information about the strengths.

## TM18 · Replaying seeds with long gaps between checkpoints

Set
$$
   L=\max(1,r/N),\quad T=A_w(1+\ln L),\quad
   k=\lceil F_w T^{2w-3}\rceil,\quad
   D=N/(2w^2k),\quad q=(r-1)N+1 .
$$
For sufficiently large constants $A_w,F_w$ depending only on width,
$$
                 K\ge D\log_8\frac{D}{\ln(2q)} .       \tag{2}
$$

### Random tables and rare destinations

For fixed seed $j$ and block $i$, fix also the **next** address $z$
when $i<r$. Call $(i,z)$ a column. The last block has one column
with a dummy $z$ and its destination state is the output, padded to
width $w$. This gives $q$ columns. Each state pair $s,t$ has a
transition probability $f(y)$ as a function of the intervening table.
Define, for uniform $Y$,
$$
  p=\mathbb E f(Y),\qquad h_x=\mathbb E[f(Y)(2Y_x-1)] .
$$
We use zero for ratios with $p=0$, as then $h_x=0$ too. The
transition on a uniform table conditioned on $Y_x=b$ is
$p+(2b-1)h_x$. For every such function, even with unrestricted
table processing,
$$
                    \sum_x (h_x/p)^2\le2\ln(1/p)        \tag{3}
$$
when $p>0$. Indeed under the probability law with density $f/p$,
the normalized linear form
$Z=\sum_x h_x(2Y_x-1)/\|h\|_2$ has mean $\|h\|_2/p$
when $h\ne0$. Jensen and $\mathbb E e^{aZ}\le e^{a^2/2}$ under
uniform bits give $a\|h\|_2/p\le a^2/2+\ln(1/p)$ for all $a>0$.
The moment bound follows from independence and
$\cosh v\le e^{v^2/2}$. Optimizing proves (3).

In each row call destinations with $p<e^{-T}$ rare. Assume
$T\ge1$ and $w e^{-T}\le1/2$. For the current seed and column set
$$
   R_j(x)=\sum_{s,t:\,p_{st}<e^{-T}} h_x^2/p,\qquad
   V_j(x)=\sum_{s,t:\,p_{st}\ge e^{-T}}(h_x/p)^2.
$$
Here $p,h_x$ inside a sum refer to its state pair. By (3) and
monotonicity of $p\ln(1/p)$ for $p\le e^{-1}$,
$$
     \sum_x R_j(x)\le 2w^2Te^{-T},\qquad
     \sum_x V_j(x)\le2w^2T .
$$
Let $\lambda_j$ denote the seed weights. In each column keep the
set $G$ of addresses satisfying both
$$
   \sum_j\lambda_j R_j(x)\le 8w^2Te^{-T}/N,\qquad
   \sum_j\lambda_j V_j(x)\le 8w^2T/N .
$$
At least half the addresses remain by averaging. Give seed $j$ a
list in this column containing the top $k$ addresses by $|h_x|/p$
for each common pair, taking the union. List size is at most $w^2 k$.
Outside that seed's list, every common ratio is at most
$\sqrt{2T/k}$ by (3).

### Select addresses backwards

Suppose a subset $S$ of seeds of mass greater than $3/4$ leaves
some address in $G$ uncovered by its lists in **every** column.
Starting from the last block, choose such an address $x_i$ in the
column for $z=x_{i+1}$, using the dummy column at $r$. This backwards
choice allows arbitrary processing between checkpoints. Fix all
these addresses. In experiment $b$ draw independent tables conditional
on their addressed bits equaling $b$. Both input distributions are
legal and independent of the realized seed and private coins. The
initial law just after the first address is common to both experiments
conditional on each seed.

For each seed in $S$, modify the transition rows $p\pm h$ at the
chosen addresses as follows. Write $P_c$ for total common mass in a
row, so $P_c\ge1/2$. Set $g_t=0$ on rare destinations and
$$
        g_t=h_t-p_t\frac{\sum_{a:\,p_a\ge e^{-T}}h_a}{P_c}
                 \quad\text{on common destinations},
$$
where the index now denotes the destination at the chosen address.
The new matrices have rows $p\pm g$ with sum one. The maximum relative
change $u_{ji}=\max_{s,t}|g_t|/p_t$ over all rows and destinations
satisfies
$$
   u_{ji}\le U=2\sqrt{2T/k},\qquad
   u_{ji}^2\le4 V_j(x_i).
$$
Choose $F_w$ large enough that $U\le1/2$. The matrices are stochastic.

### Cost of modifying the rare transitions

For either sign the row squared Hellinger distance
$H^2=1-\sum_t\sqrt{P(t)Q(t)}$ between the original and modified
rows is at most
$$
  \frac12\sum_{t:p_t>0}\frac{(h_t-g_t)^2}{p_t\pm g_t}
     \le\sum_{t:p_t>0}\frac{(h_t-g_t)^2}{p_t}
     \le 2R_j(x_i).
$$
The first step uses the difference of square roots. The last uses
$\sum_{\text{common}}h_t=-\sum_{\text{rare}}h_t$ and Cauchy–Schwarz, so
the common destinations contribute at most $(1-P_c)/P_c$ times
the rare contribution.

As in [TM14](seed-fourier.md), path $H^2$ is bounded by the sum
of the worst row bounds, since each step loses at most that much
affinity. Total variation is at most $\sqrt{2H^2}$. By Cauchy–Schwarz
and the definition of $G$, the acceptance error from modification
averaged on $S$ with the original weights is at most
$$
       \sqrt{4\sum_{j\in S}\lambda_j\sum_i R_j(x_i)}
           \le\sqrt{32 w^2 L T e^{-T}}\le1/128
$$
per label, taking $A_w$ sufficiently large.

### Apply the strength bound

The remaining relative changes obey
$$
       \sum_{j\in S}\lambda_j\sum_i u_{ji}^2
              \le32w^2 L T .
$$
Discard seeds of total mass at most $1/128$ by excluding those
with $\sum_i u_{ji}^2>B=4096w^2 L T$. For each remaining seed
apply (1). Since $d=w-2$ and $U^2=8T/k$, the bound is
$$
 C_w U\big(1+\ln(1+512w^2 L k)\big)^d
   \le C'_w\,\frac{(1+\ln F_w)^d}{\sqrt{F_w}} .
$$
Indeed $U\le\sqrt{8/F_w}\,T^{-d}$ and the logarithmic factor
before raising to $d$ is $O_w(T(1+\ln F_w))$ for $F_w\ge1$.
Choose $F_w$ to make this at most $1/128$. Including the original
seeds outside $S$, the discarded mass and both modifications, the
acceptance gap is at most $1/4+4/128<1/3$, contradicting correctness.

Thus every set of seed mass above $3/4$ covers all of $G$ in at
least one column. Include each seed independently with probability
$7/8$. With probability at least half this mass threshold is crossed.
The product bound of [TM12](seed-lists.md), as used in TM14, gives
probability at most $\exp(-D\,8^{-K/D})$ of covering a fixed column
because $|G|\ge N/2$ and lists have size at most $w^2k$.
The union bound over $q$ columns gives (2).

### Consequences and limits

When $r=N$, $k$ is constant and (2) yields the claimed support
bound. For $K=O(N)$ first suppose $r\le N^2$. If $k\le\ln N$ then
$\ln(D/\ln(2q))=\Omega(\ln N)$, so (2) forces
$k=\Omega_w(\ln N)$. The same conclusion holds directly when
$k>\ln N$. Substituting its definition proves the stated time bound.
For $r>N^2$ the bound already holds.

A sharp two-sided time law is open. The argument allows the machine
to exploit multiple weak signals from small subsets of a table,
whereas [TM11](seed-lists.md) forces a single exact witness at the
first transition away from all zero histories. Whether the extra
freedom improves the asymptotic time at linear seed support remains
unclear.

[TM20–24](seed-probes.md) study a restricted sign-only interface.
In that setting exact recovery from a list of expectations can
coexist with failure under arbitrarily many repetitions. These
examples do not impose a lower bound on unrestricted table access.

## TM19 · When width and time both grow

Even with unrestricted storage between checkpoints, if $K=O(N)$ then

$$
      \ln\ln N \le (2w-3)\ln(1+\ln L)+O(w\ln(w+1)).
$$

In particular for $r\le N(\ln N)^c$ and any fixed $c\ge0$ we still
need $w=\Omega(\ln\ln N/\ln\ln\ln N)$ states. In this range the
first term on the right is $O_c(w\ln\ln\ln N)$, and we may assume
$w\le\ln\ln N$ as larger widths already give the conclusion.

Here are the constants behind the joint bound. In the subset step
of TM17, the Fourier estimate uses an absolute base $C$ and a
factor at most $C^w(1+\ln n)^{w-2}$. Indeed [Lemmas 6.3 and 6.4
of Steinke, Vadhan and Wan](https://theoryofcomputing.org/articles/v013a012/v013a012.pdf#page=42)
bound the width-two mass by five and each higher width by
$\lceil1+2\log_2 n\rceil$ times one plus the preceding bound.
For the dyadic sum use
$$
 \sum_{h\ge0} 2^{-h/2}(1+h)^d
 \le \left(\sup_{h\ge0}2^{-h/4}(1+h)^d\right)\sum_{h\ge0}2^{-h/4}
 \le (Cw)^w ,
$$
by maximizing the first factor. Enlarging $C$ absorbs the subset
constant and the replacement of $1+\ln J$ in (1). Thus we can
take $C_w=(Cw)^w$ in (1).

Choose $A_w=100(1+\ln w)$, which meets the two requirements on rare
destinations since $T\ge100(1+\ln w+\ln L)$ and $T\le e^{T/2}$.
Set $F_w=(H w)^{10w}$ for a sufficiently large absolute $H$.
Since $k\le2F_w T^{2w-3}$,
$$
  1+\ln(1+512w^2 L k)
      \le C_1(1+\ln H)w^2 T
$$
with an absolute $C_1$, using $\ln L\le T$, $\ln w\le w$ and
$\ln T\le T$. Thus (1) in the last step of TM18 is at most
$$
 \sqrt8\,(Cw)^w (H w)^{-5w}
             \left(C_1(1+\ln H)w^2\right)^{w-2}.
$$
This is below $1/128$ uniformly in $w\ge2$ for large $H$.

For $r\le N^2$, (2) requires $w^2 k=\Omega(\ln N)$ by splitting
at $w^2 k=\ln N$ as in TM18. For $r>N^2$ this inequality already
follows from $T\ge\ln L>\ln N$. Taking logarithms of $w^2 k$
using these choices proves the joint bound.

[Checks](check_seed_repetition.py) · [Complexity map](../../README.md)

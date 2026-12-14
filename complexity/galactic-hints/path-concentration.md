# How much cancellation must land on a small set of inputs?

[RU17–19](expectations.md) · [Check](tests/check_path_concentration.py)

One large path could be negligible in the sum over paths. Here is a
stronger obstruction. For almost every output of a sufficiently fast
circuit, at least two units of absolute path mass have to cancel on
inputs whose total *desired* weight vanishes. The total absolute
path sum then costs at least three units per typical row.
If the average is bounded, sampling a path by absolute weight
also makes its input and output increasingly informative about
one another.

## RU27 · A bound for every selection of outputs

Use exact binary real linear gates with arbitrary fan-out and coefficients
as in RU17. Let $N=2^n$, $n\ge1$. A row $o=(a,b)$ for $a\ne 0$ has
matrix entries $M_{ox}=(1+W_{ox})/N$ for $W_{ox}=(-1)^{a\cdot x+b}$.
Select any $m$ distinct conditional means. The ordinary mean may also
be selected once, with $M_{ox}=1/N$ and $W_{ox}=1$. For each selected
row define
$$
 q_{ox}=\sum_{\pi:x\to o}|\operatorname{prod}(\pi)|,\qquad
 r_o=\sum_x q_{ox},\qquad R=\sum_o r_o .
$$
Include any output scaling. For $B>0$ let
$$
 E_o=\{x:q_{ox}> B/N\},\qquad T_o(B)=\sum_{x\in E_o}q_{ox}.
$$

**Theorem.** Every such circuit of $s$ gates satisfies for all $h,B>0$
$$
 m-\tfrac12\sum_o T_o(B)
 \le \frac{R}{B}+10 R\sqrt{B/h}+\frac{mB}{\sqrt N}
          +\frac{2hs}{n}. \tag{1}
$$
The same result holds for the normalized Walsh transform itself,
$M=W/N$, taking each Walsh row at most once. In both cases
$\sum_x|M_{ox}|=\sum_x W_{ox}M_{ox}=1$, $|M_{ox}|\le2/N$, and
$\|W\|_{2\to2}\le\sqrt{2N}$ by orthogonality of distinct masks and
at most two copies up to sign. These properties and $|W_{ox}|\le1$
are sufficient for the proof.

**Proof.** Send mass backwards through the circuit, carrying signs
separately. Let $d_v$ be the sum of absolute products on all input
paths to $v$, so $d_x=1$ at inputs. Ignore zero edges and nodes
with $d_v=0$. Start $r_o$ at the output node of each selected row
with the sign of any final scaling. At $v=\sum_u c_{vu}u$, split
according to probabilities $|c_{vu}|d_u/d_v$ and multiply signs by
$\operatorname{sign}(c_{vu})$. Telescoping gives unsigned mass
$q_{ox}$ and signed mass $M_{ox}$ at each input from each row.

Process nodes in reverse topological order, including inputs. At
each node receiving at least $h$ mass from all selected rows combined,
stop all arriving mass. Only mass still moving counts towards the
threshold. To evaluate a stopped group, complete its paths using the
original transitions without further stops. The first stops partition
the paths together with those that never stop.

At one such node write $f_o$ for the incoming mass from row $o$,
$t=\sum_o f_o\ge h$, and $g_x$ for the probability of reaching $x$
from the node, so $\sum_x g_x=1$. The group's unsigned contribution
is $f_o g_x$. Its signed contribution is $\alpha_o\beta_x$ with
$|\alpha_o|\le f_o$ and $|\beta_x|\le g_x$, since every incoming
path can take the same set of completions. Also $\sum t\le R$ over
all stopped groups.

Partition the positive $f_o$ into bins $(2^{i-1},2^i]$ and $g_x$
into bins $(2^{j-1},2^j]$. Write $F_i,G_j$ for their bin totals.
If $2^{i+j}>4B/N$ then the entire rectangle has $q_{ox}\ge f_o g_x>B/N$.
Designate all these contributions as heavy. On each remaining
rectangle, the absolute correlation of the signed contribution with
$W$ is at most
$$
 \sqrt{2N}\,\|\alpha_i\|_2\|\beta_j\|_2
 \le\sqrt{2N\,2^{i+j}F_iG_j},
$$
using restrictions to the bins. For fixed $i+j=k$,
$\sum_i\sqrt{F_iG_{k-i}}\le\sqrt t$ by Cauchy–Schwarz. Summing the
geometric series over $2^k\le4B/N$ bounds this group's remaining
absolute correlation by $\sqrt{8Bt}/(1-2^{-1/2})<10\sqrt{Bt}$.
Summing over groups gives at most $10R\sqrt{B/h}$.

Paths that never stop and visit at least $n/2$ gates have total
mass at most $2hs/n$, since each gate through which they pass
sends on less than $h$ mass. For each row the shorter paths reach
at most $\sqrt N$ inputs by binary branching. Designate their
contributions on $E_o$ as heavy too. Elsewhere they carry at most
$mB/\sqrt N$ mass in total.

Let $A$ be the signed contribution designated heavy, supported on
$E=\{(o,x):x\in E_o\}$. Write $\|\cdot\|_1$ for entrywise absolute sum.
The full correlation with $W$ is $m$, so
$$
 \|A\|_1\ge \langle W,A\rangle
 \ge m-10R\sqrt{B/h}-2hs/n-mB/\sqrt N.
$$
On $E$, the target has absolute sum at most $2|E|/N\le2R/B$.
Disjointness of the path groups gives
$$
 \sum_o T_o(B)\ge\|A\|_1+\|M|_E-A\|_1
 \ge2\|A\|_1-2R/B,
$$
proving (1). The second copy comes from having to undo the heavy
contribution where it lands. $\square$

## RU28 · Consequences for fast circuits

Suppose the full transform or all conditional means are computed,
and $g=Nn/s\to\infty$. The outputs require $\Omega(N)$ gates
since they are pairwise nonproportional and use multiple inputs
for $n\ge2$. Hence $g=O(n)$.

* For **any** collection of rows with $R=O(N)$, take $B\to\infty$,
  $B=o(g)$ and $h=\sqrt{Bg}$. Apply (1) to just the rows with
  $T_o(B)<2$. Then $\sum_o(2-T_o(B))_+=o(N)$. Also
  $\sum_o |E_o|/N\le R/B=o(N)$. Thus except for $o(N)$ rows, at
  least $2-o(1)$ absolute path mass lands on $o(N)$ inputs.
  Since the signed target there has vanishing absolute sum, positive
  and negative paths each carry at least $1-o(1)$ on those inputs.
  At least $1-o(1)$ further mass is needed outside them.
* Apply this to all rows with $r_o<3$. The collection automatically
  has $R=O(N)$. Thus **all but $o(N)$ rows have $r_o\ge3-o(1)$**
  with no assumption on the other rows.
* Suppose the average $r_o$ over the full output set is bounded by
  a fixed $K$. For every fixed $\delta>0$,
  $$
    \frac{1}{mN}\sum_{o,x} (N q_{ox})^{1+\delta}
        = \Omega_{K,\delta}(g^\delta).
  $$
  Indeed set $h=g/32$, $B=c_K g$ with $c_K>0$ small enough that
  $10K\sqrt{32 c_K}\le1/8$. Since $m\ge N$, (1) implies
  $\sum_o T_o(B)\ge m$ for large $N$. Each entry on the tail
  contributes at least $B^\delta q_{ox}/m$ to the displayed average.
  In particular, bounding any one such moment uniformly forces
  $\Omega(N\log N)$ gates, since it also bounds the first moment
  by Jensen's inequality.

The argument leaves RU19 open for bounded average absolute path sum
at or above three. It constrains the *distribution over endpoints*
of cancellation even if it is spread over very many paths. It gives
no assertion about numerical error or how a fast circuit is built.

## RU29 · Concentration even with unbounded total mass

The small exceptional sets can be made unconditional too. Let
$L\to\infty$ with $L^3=o(g)$. For every row take $S_o$ consisting
of the $\lceil 2N/L\rceil$ largest $q_{ox}$, breaking ties arbitrarily.
Then for all but $o(N)$ rows
$$
 \sum_{x\in S_o} q_{ox}\ge 2-o(1).
$$
These $o(N)$ inputs carry at least $1-o(1)$ positive and $1-o(1)$
negative mass in total, even if the full circuit
has arbitrarily large average absolute path sum. At least $1-o(1)$
absolute mass remains outside $S_o$.

**Proof.** Select just the rows on which the displayed sum is below
two. Every entry outside their top set is at most $L/N$, so
$R\le m(L+2)$. Apply (1) with
$$
 B=\sqrt{g/L},\qquad h=\sqrt{gL^2 B}.
$$
Here $L=o(B)$ and $L^2B=o(h)$ and $h=o(g)$, making every term on
the right $o(N)$. Since $E_o\subseteq S_o$ on the selected rows,
the sum of deficits below two on the top sets is $o(N)$. Finally,
the absolute target weight of any such set is at most $2|S_o|/N=o(1)$.
This proves the sign and complement assertions. $\square$

One can also give an unconditional rate for the higher moments in
RU28. Write $A=R/m$ for the full set of outputs and $D_\delta$
for the displayed moment there. Then
$$
 D_\delta=\Omega_\delta\left(g^{\delta(1+\delta)/(1+3\delta)}\right).
$$
If $A\ge g^{\delta/(1+3\delta)}$, use Jensen's inequality
$D_\delta\ge A^{1+\delta}$. Otherwise apply (1) with $h=g/32$
and $B=cg/A^2$ for a sufficiently small absolute constant $c>0$.
Then $A/B=A^3/(cg)=o(1)$ and $10 A\sqrt{B/h}\le1/8$, so the same
tail estimate as in RU28 gives $D_\delta\ge B^\delta$, as required.

## RU30 · The two ends of a random path become dependent

When $R/m\le K$ on the full output set, sample a path with
probability proportional to its absolute product. Let $O,X$ be
its two endpoints, with joint law $q_{ox}/R$. Then
$$
 I(O;X)=\Omega_K(\log g).
$$
Thus concentrating all the cancellation on the same few inputs
for every row cannot account for the required pattern.

**Proof.** Retain rows with $r_o\le8K$ and inputs with
$\sum_o q_{ox}\le8R/N$. At most $m/8$ rows and $N/8$ inputs
were discarded. The remaining submatrix has correlation with $W$
at least $m-m/8-2m/8=5m/8$ by the entry bound. Apply the proof
of (1) on the retained rectangle, setting all other inputs to zero.
The retained $q_{ox}$ are unchanged, the restricted $W$ still
has operator norm at most $\sqrt{2N}$, and the proof uses the
actual retained correlation in place of the first $m$ on the left.
The right hand side remains bounded by the expression there with
the original $m,R$. Taking $B=\sqrt g$ and $h=g^{3/4}$ makes it
$o(m)$. Hence the event $D$ of a retained pair with $q_{ox}>B/N$
has joint probability $p\ge m/R\ge1/K$ for large $N$.

Under the product of the original marginals the same event has
probability $u\le(RN/B)(8K/R)(8/N)=64K/B$, by counting pairs and
using the trimming bounds. Grouping the relative entropy defining
mutual information by $D$ and its complement gives
$I(O;X)\ge p\log_2(1/u)-1$ by the log-sum inequality. $\square$

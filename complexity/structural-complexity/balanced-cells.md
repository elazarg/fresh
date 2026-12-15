# When does a score comparison let us replace a computation?

[Protected samples](protected-samples.md) · [Hidden predicates](universal-entropy.md) · [Checks](check_balanced_cells.py)

**DT188.** The two menus need not be nested. For a fixed
coefficient $C$ in the error tolerance, the number of depths
one needs to check is at most two. The largest depth required
grows as $\Theta(\log(2+C))$. The answer depends on which
quantity is fixed first. A larger coefficient can hide growing
cost at any preassigned finite set of depths.

## The comparison

Let $\mathcal A,\mathcal B$ be **arbitrary** finite binary
menus, closed under complements and containing constants. Let $m$
be an integer upper bound on **both** address lengths.
Each input is its own label and the score $H$ is optimal leaf
entropy in bits as in [DT185](protected-samples.md).
For fixed $C>0$ there are constants $h(C),D(C),J(C)$ such that for sufficiently
large $m$, the conditions

$$
 \begin{aligned}
 |H_{\mathcal A}(1,p)-H_{\mathcal B}(1,p)|&\le C/m^2,\\
 H_{\mathcal A}(h(C),p)-H_{\mathcal B}(h(C),p)&\le C/m^2
 \end{aligned}
$$

for every prior supported on at most $J(C)m$ names imply that
**every** $\mathcal A$ probe can be computed by a randomized
$\mathcal B$ tree of worst depth $D(C)$ and worst-input error
at most $1/3$. With absolute error in both comparisons the
conclusion goes both ways.

Taking $B=2+C$, we can use

$$
 h(C)\le\log_2 B+O(1),\quad J(C)=O(B\log^2 B),\quad
 D(C)=O(B\log^5 B).
$$

There is a sharper $D(C)=O(B\log^3 B)$ bound in the nested
case. All constants implicit here are absolute. These are
existence bounds in a finite model with free local computation.

One-sided inequalities alone cannot work without nesting.
Take $\mathcal A$ to have just one nonconstant probe $f$
up to complementation. Its score never grows after depth one.
The depth-one example of [DT172](universal-entropy.md) gives
a menu $\mathcal B$ matching this score from below within
$C/m^2$ for some constant $C$, with growing randomized cost
for $f$. The same one-sided comparison holds at every depth.

### Conditioning on a set the simulator cannot recognize

Fix $f\in\mathcal A$ and suppose [inequality (1) of DT185](protected-samples.md) holds against depth-$d$
$\mathcal B$ trees. We claim that for **any** subset $E$ with
$P_\sigma(E)\ge\rho$ and $Q=P_\sigma(\cdot\mid E)$ there exists
a distribution $\nu$ on the opposite sign with

$$
                 |Q(g)-\nu(g)|\le\xi
                    \quad(g\in\mathcal B).                  \tag{4}
$$

This holds for any prescribed constant $0<\xi<1$ by choosing
$d$ large enough and $\gamma$ small enough in terms of $\rho,\xi$.
Otherwise, by complement closure and finite minimax applied
to the payoffs $Q(g)-g(y)$ for opposite names $y$, a mixture
of $\mathcal B$ probes with mean response $w$ satisfies

$$
                   Q(w)>\max_{y} w(y)+\xi .
$$

Put $v=\max_y w(y)$. A $Q$-fraction of at least $\xi/2$
has $w>v+\xi/2$, since $0\le w\le1$. Average $d$ independent
draws of the mixture at the input and test against $v+\xi/4$.
By Hoeffding, error on the indicated high names and on every
opposite name is at most $\exp(-d\xi^2/8)$. Take this below
$\rho\xi/16$. The test accepts under $P_\sigma$ more often
than under $P_{-\sigma}$ by at least $\rho\xi/4$. The same
is true for some fixed draws, contradicting (1) for
$\gamma<\rho\xi/4$. This proves (4). No recognition of $E$
by a $\mathcal B$ tree was needed.

## A test with a polynomial number of leaves in $B$

Use the minimax reduction of DT185 step 1. Assume for contradiction
that $P_+,P_-$ as in (1) exist. We give the changes to
[DT185–187](protected-samples.md). The negative tree will
distribute its names **almost evenly** among many cells.
The positive tree will keep almost all its probability in
one leaf.

Set $\zeta=2^{-260}$, $\delta=\zeta/4$,
$\eta=\delta^2/10^6$. Take $k=2^h$ the least power of two
at least $a_0 B$, with $a_0$ a sufficiently large absolute
constant, in particular $a_0\ge1/\eta$. Let

$$
 c=\frac{a_1}{\sqrt{B}},\qquad
 L=\lceil\log_2(512/c)\rceil,\qquad
 \rho=2^{-L-1},\qquad \xi=1/(100L).
$$

Here $a_1>0$ is a sufficiently small absolute constant,
chosen before $a_0$, so $h\ge L+1$. Take
$\gamma=a_2\rho\xi$ for a sufficiently small absolute
$a_2>0$ and choose $d\ge L+1$ satisfying the requirement for
(4). We may take $d=O(\log^3 B)$ since
$\log(1/(\rho\xi))=O(\log B)$. Throughout the proof we can
replace any test distribution used in a **one-call** comparison
by an empirical approximation within $\gamma$ on all probes in
both menus, using $O(m/\gamma^2)$ samples by Hoeffding and a
union bound. In a mixture we do so separately for each component
that needs compression, retaining its support restrictions.

### Two uses of the one-call test

Consider a negative cell $E$ with mass at least $\rho$ and
$Q=P_-(\cdot\mid E)$. Use (4) to obtain $\nu$.

* **Balance.** On an equal mixture of the empirical versions
  of $Q,\nu$, the probe $f$ gives a full bit. Some $\mathcal B$
  probe therefore has mass within $O(\sqrt C/m)$ of half on
  that mixture by the curvature of binary entropy. By (4) its
  mass on $Q$ differs from half by at most
  $\xi/2+\gamma+O(\sqrt C/m)$. The reverse score comparison
  on empirical $Q$ now gives an $\mathcal A$ probe within
  $1/(10L)$ of half on $Q$. Indeed the entropy deficit in
  bits at distance $z\le1/4$ from half is between $2z^2$
  and $4z^2$ by the second derivative. Here and below $m$
  is sufficiently large for the fixed $C$.
* **Covering.** For any prescribed list of at most $a=\lfloor cm\rfloor$
  names in the cell, the tilted prior of DT185 step 2 yields
  a $\mathcal B$ probe $g$ covering the list with
  $\nu(g)\le Ac^2+\gamma$, where $A=O(B)$, using empirical
  $\nu$. Hence $Q(g)\le Ac^2+\gamma+\xi$.
  Apply the same tilted comparison in reverse, now with $g$
  as the target split, the same list of names and an empirical
  approximation of $Q$ conditional on $g=0$. This gives an
  $\mathcal A$ probe covering the list with $Q$-mass at most
  $2Ac^2+2\gamma+\xi$. We can ensure this is at most $1/128$
  by taking $a_1$ small. The cutoff $c_0$ in step 2 permits
  this choice since it can be a constant times $1/\sqrt B$.

### Balancing the negative subtree

Use the balanced splits for $L$ levels. Every cell has
mass at least $(1/2-1/(10L))^L\ge\rho$, justifying
all applications above. As in DT187 put $q=\lceil100m/k\rceil$,
$M=kq$. In each final cell draw $a$ independent names
from its conditional law. The covering property and step 3
of DT185 give probability at least $2^{-b}$ of simultaneously
shattering $a/4$ or more positions per cell, for
$b=2^L a\le1024m\le11M$.

For any two-reply path event $D$ of $\mathcal B$ with
$P_-(D)\ge1-\zeta$, the **average** probability of missing
it among the $b$ draws is at most $2\zeta$. Every cell
contributes equally many draws and has mass at least $2^{-L-1}$.
If $V$ counts misses, independence gives

$$
 \mathbb E\,2^{256 V}
 \le \exp((2^{256}-1)2\zeta b)\le 2^b.
$$

The probability that any such event misses at least $M/8$
draws is at most $2^{2m+b-32M}<2^{-b}$. Thus the shattering
and coverage requirements hold together. Keep exactly
$M/2^{L+1}\le a/4$ shattered names per cell and realize
the codes of DT187, $q$ names per leaf. Every such $D$
contains more than $3M/8$ negative names.

### Keeping the positive sample together

On the positive side use the whole distribution $P_+$.
Here (1) already compares it with $P_-$ to within $\gamma$
on each $\mathcal B$ probe. The two tilted comparisons
therefore give covering probes in $\mathcal A$ of mass
at most $e=2A c_+^2+3\gamma$ on $P_+$, for lists up to
$\lfloor c_+ m\rfloor$, with any sufficiently small $c_+>0$.
First choose $a_2$ small enough, then $c_+$ small enough
that $he\le\zeta/4$. This works uniformly for $a_2$ since
$h\rho\xi$ is bounded.

Use DT185 step 3 with no protected names, restricting the
family to these low-mass probes. It shatters at least $k/2$
names for large enough $m$, since $k$ is fixed. Give them
distinct $(h-1)$-bit codes. The union of the selected sets
of these $h-1$ digit probes has mass at most $he$. Thus
$P_+$ puts mass at least $1-\zeta/4$ on the all-zero path.
We can also ensure the name assigned that code has mass
at most $\zeta/4$ by choosing it among more than $4/\zeta$
shattered names, then choosing the other $k/2-1$ names.

Let $S$ be an empirical approximation of $P_+$ conditioned
on that path **excluding this one name**, within $\zeta/8$
on every two-reply path event of $\mathcal B$. This uses
$O(m)$ draws. Use the prior of DT187 with $S$ for its residual
sample. The $\mathcal A$ tree beginning with $f$ has uniform
leaves. The entropy estimate there applies since $C\le\eta k$.
The two-reply event on the special name's path in the optimal
$\mathcal B$ tree has $S$-mass at least $1-\zeta/4$.
Its $P_+$-mass is therefore at least $1-7\zeta/8$,
and its $P_-$-mass at least $1-\zeta$ by (1), choosing
$\gamma\le\zeta/8$. It contains over $3/8$ of the test
prior by negative names alone. Its $k/4$ leaves cannot
hold that mass, as in DT187.

This contradiction gives the simulator. Amplification takes
$O(\gamma^{-2})=O(B\log^2 B)$ repetitions of depth $d$.
When $\mathcal B\subseteq\mathcal A$, use the balanced
$\mathcal B$ splits directly. Their cells are recognized by
$\mathcal B$ trees, so DT185 equation (2) gives (4) with
$d=L+1$ since $2\gamma/\rho\le\xi$. This proves the stated
cost improvement. The support bound follows by counting the
empirical samples and the listed names in each prior separately.

## DT191 · The least sufficient horizon

Let $H(C)$ be the least horizon such that testing every
depth up to it at error $C/m^2$ forces bounded randomized
cost for the additional predicate, for all sufficiently large
$m$ and all priors. As $C$ grows,

$$
 \tfrac12\log_2 C-\log_2\log_2 C-O(1)
 \le H(C)\le \log_2 C+O(1).
$$

The upper bound was just proved. For any fixed $h$, the
construction of [DT173](universal-entropy.md), including
its coordinate probes, uses $m\le O(2^h h r+\log\log N)$
bits per address and has error $O(1/r^2)$ through depth $h$,
with absolute constants. Take $N=2^n$ and $r=n$ as $n$ goes
to infinity with $h$ fixed.
 The discrepancy times $m^2$ is
at most $C_0\,4^h h^2$ for an absolute $C_0$, yet the added
predicate needs order $n$ calls. Choosing $h$ at the lower
end of the displayed interval proves the bound. The same
bounds hold for the symmetric comparison of arbitrary menus.

**DT192.** Is the leading constant $1/2$, $1$, or something
else? In the test above each negative name has mass of order
$1/m$. Moving one into the special leaf costs order $k/m^2$
in entropy. A lower horizon would have to expose a larger
loss, or avoid relying on this single leaf.

For the separate question of replacing many calls together,
[DT195](long-computations.md) shows that even exponentially
close scores at **every depth** can hide an unbounded price.

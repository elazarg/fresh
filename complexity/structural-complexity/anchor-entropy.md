# One unoccupied leaf can expose a missing computation

**DT178–180.** [DT173](universal-entropy.md) hides order $\log N$ probe
cost at inverse-square precision through any fixed range of
Shannon tests. A growing budget changes the answer.

* Comparing with **unrestricted** probes at all budgets already
  requires address length linear in $N$ at that precision. Every
  Boolean function then has bounded randomized cost.
* Comparing with **one additional probe** at just two budgets,
  one and about the logarithm of address length, forces a
  logarithmic-cost randomized implementation.

[Checks](check_anchor_entropy.py) · [DT165](tilted-entropy.md#what-is-still-missing)

There are $N\ge2$ names. Probes are deterministic and binary, closed
under complements with constants available. Each name is its own
label. Let $H_{\mathcal B}(t,p)$ be the maximum Shannon entropy
in bits of the leaf reached under prior $p$, for a tree of depth
at most $t$. Write $m=\lceil\log_2|\mathcal B|\rceil$. Throughout
a simulator is charged only for probes, with free local work.

## DT178 · An all-budget obstruction to looking unrestricted

If the shortfall from the unrestricted optimum is at most
$\epsilon>0$ at every prior and budget, then

$$
                  m=\Omega(\min\{N,1/\epsilon\}).
$$

In particular $\epsilon=O(m^{-2})$ forces $N=O(m)$ as $m$ grows.
The [one-call bound](universal-entropy.md) has a square root
where this obstruction is linear.

**How the test works.** Take $k=2^h$ and a prior putting mass
$1/k$ on each of $k-1$ distinct names, called anchors. Distribute
the last $1/k$ arbitrarily off the anchors. A depth-$h$ tree
within $\epsilon$ of $\log_2 k$ bits must put every anchor in
its own leaf and nearly all the remaining mass in the one
leaf without an anchor, provided $k\epsilon$ is small.

Indeed, for leaf probabilities $p_j$, padding with empty leaves,

$$
       k\ln 2\,(\log_2 k-H)=\sum_j\phi(kp_j),
       \qquad \phi(u)=u\ln u-u+1 .
$$

Every term is nonnegative. For $0<\delta<1$, if $k\epsilon\ln2$
is smaller than both $\phi(1-\delta)$ and $\phi(1+\delta)$,
every scaled probability lies between $1-\delta$ and $1+\delta$.
This implies the claim with at least $1-\delta$ of the residual
distribution in the unoccupied leaf.

Take $\delta=1/128$, require $k\le N/128$, choose the $k-1$
anchors uniformly without replacement and make the residual
distribution uniform over the other names. The unrestricted
optimum is $\log_2 k$. At the first probe the side away from
the residual leaf contains $k/2$ anchors and altogether at most
$N/64$ names. For a fixed such small side the probability of
containing at least $k/2$ anchors is at most

$$
          2^{k-1}(1/64)^{k/2} < 2^{-2k}
$$

by choosing the sample positions in that side. A union bound
over probes forces $m\ge 2k$. Take the largest power of two
up to a sufficiently small multiple of $\min(N,1/\epsilon)$.
Bounded cases use $m\ge1$.

## DT179 · What one-call agreement forces on small sets

Now let $\mathcal A$ consist of $\mathcal B$ plus $f$ and its
complement. Fix $C>0$ and assume

$$
        H_{\mathcal A}(1,p)\le H_{\mathcal B}(1,p)+C/m^2
                       \quad\text{for all }p.
$$

There are constants $A\ge1$ and $c_0>0$ depending only on $C$
with the following property. Given any $a$ distinct names of
one value of $f$, $1\le a\le c_0m$, and **any** distribution
$\nu$ on names of the opposite value, some probe $g$ in
$\mathcal B$ selects all $a$ names and satisfies

$$
                          \nu(g=1)\le A(a/m)^2 .
$$

This uses the [tilted prior of DT166](tilted-entropy.md). Give
the specified names equal shares of $q=1/2+1/(16a)$. Give
mass $1/(8a)$ according to $\nu$ and put the rest on one name
on that side. Orient a maximizing probe to exclude this last
name. Dropping any specified name gives mass at most
$1/2-5/(16a)$ and loses at least a constant times $1/a^2$
against $h_2(q)$ by $-h_2''\ge4/\ln 2$. Take $c_0$ small
enough to rule this out. Selecting all of them gives mass
$q+\nu(g=1)/(8a)$ and hence loss at least a constant times
$\nu(g=1)/a^2$, proving the assertion.

### Consequence for unrestricted tests

If one side of $f$ contains at most $Dm$ names for a fixed $D$,
the one-call hypothesis already gives a bounded-cost randomized
implementation with **one-sided** error. Partition that side
into groups of size at most $\lfloor cm\rfloor$ for a constant
$0<c\le c_0$. For any distribution on the other side, take the
OR of the covering probes from DT179. This accepts every name
on the chosen side and has false-positive mass at most
$(1+2D/c)Ac^2$ for sufficiently large $m$. Make this at most
$1/3$ by taking $c$ small. Finite minimax over these deterministic
covers gives one randomized tree with this error on every name.
Constant functions are immediate.

Together with DT178 this settles the unrestricted comparison.
For each fixed $C$, all-budget shortfall at most $C/m^2$ gives
bounded randomized cost for **every predicate**, for sufficiently
large $m$. In particular the fixed-horizon construction of DT173
cannot be continued uniformly to every budget.

## DT180 · Testing two budgets forces a logarithmic simulator

Let $k=2^h$ be the least power of two at least $100m$. For
each fixed $C>0$ and sufficiently large $m$, suppose that

$$
             H_{\mathcal A}(t,p)
                \le H_{\mathcal B}(t,p)+C/m^2
      \qquad (t\in\{1,h\},\ \text{all priors }p).
$$

Then a randomized $\mathcal B$ tree of worst-case depth
$O_C(\log m)$ computes $f$ with probability at least $2/3$
on **every input**. The proof uses that $\mathcal A$ can
follow $f$ by $\mathcal B$ probes. It also works when comparing
with any menu containing both.

### The distributional target

It suffices to rule out two distributions $P_+,P_-$, supported
on the two opposite values of $f$, that satisfy

$$
           |P_+(D)-P_-(D)|\le\gamma
                    \tag{1}
$$

for every event $D$ decided by a depth-$h$ $\mathcal B$ tree.
Here $\gamma>0$ can be an arbitrarily small **constant** depending
only on $C$. Indeed by finite minimax, failure to achieve success
$1/2+\gamma/8$ simultaneously on all inputs gives a hard prior
against every such deterministic tree. Constants force the
class probabilities to be within $\gamma/8$ of half. Using
the indicator of $D$ and its complement for prediction shows
that the difference of the two joint masses in $D$ is at most
$\gamma/4$ in absolute value. Correcting the class probabilities
to half costs at most another $\gamma/4$, giving (1) after
conditioning. Independent repetitions and majority then amplify
the guaranteed advantage at constant cost depending on $\gamma$.

Assume (1). A $B$-tree cell $E$ is an event given by fixing
a path of replies, where $B$ abbreviates $\mathcal B$. For
$\sigma\in\{+,-\}$, if $P_\sigma(E)\ge b>\gamma$ and $D$
is another event with both $E$ and $E\cap D$ decidable in
depth $h$, then

$$
 |P_\sigma(D\mid E)-P_{-\sigma}(D\mid E)|\le 2\gamma/b .
                  \tag{2}
$$

This follows by subtracting the conditional probabilities,
using (1) on the numerator and denominator. The important
application is to a **union of probes along a whole path**.
There is only one error term in (2).

### Building a full subtree on one class

We give a construction for either sign $\sigma$. Choose a
constant $0<c\le\min(c_0,1)$ and define

$$
 L=\lceil\log_2(128/c)\rceil,\qquad
 \beta=2^{-4/c},\qquad \rho=\beta^L,\qquad
 e=Ac^2+2\gamma/\rho.
$$

Take $c$ small and then $\gamma$ sufficiently small so
$e<1/8$. We work at sufficiently large $m$ that
$h-1>L$ and $\lfloor cm\rfloor\ge cm/2$.

**First $L$ levels.** Recursively split each cell $E$ using
a probe whose selected conditional mass for $P_\sigma$ is
between $\beta$ and $e$. To see existence, draw
$\lfloor cm\rfloor$ names independently from $P_\sigma$ on
the cell. For every outcome DT179 on the distinct names with
$\nu=P_{-\sigma}(\cdot\mid E)$ gives a covering probe of
conditional mass at most $e$ by (2). Probes of conditional
mass below $\beta$ together cover all draws with probability
at most $2^m\beta^{cm/2}<1$. Some probe of the required size
therefore exists. Both children retain at least a $\beta$
fraction of the cell. Inductively every used cell has mass
at least $\rho$ for its own sign.

**Completing each cell.** In each depth-$L$ cell $E$ we want
$r=k/2^{L+1}$ anchor names of sign $\sigma$, each occupying a
distinct leaf of a depth-$\log_2 r$ tree. Here $r\le cm$, since
$k<200m$ and $2^L\ge128/c$.
We generate names sequentially as follows.

1. At a node needing $s>1$ leaves, first generate its left
   subtree recursively with $s/2$ leaves. Apply DT179 to its
   names with $\nu=P_{-\sigma}(\cdot\mid E)$. Use that probe
   to send the selected names left. Generate the right subtree
   recursively with this probe added to its list of exclusions.
2. At a single leaf draw one name from $P_\sigma$ on $E$,
   conditioned on avoiding every probe on its exclusion list.
   Lists are inherited on descent, with a new exclusion only
   when entering a right child.

No probe for an ancestor's left turn needs to be known before
the draw. It is chosen later to cover that entire left subtree.
All names end up distinct, since each pair is separated at
its first differing turn. To justify every draw, the union of
an exclusion list has opposite conditional mass at most

$$
             A\sum_{j\ge1}(r/(2^j m))^2
                         \le Ac^2/3
$$

by the geometric sequence of subtree sizes. Deciding the union
inside $E$ uses at most $L+\log_2 r=h-1$ calls. By (2) it
removes at most $e$ of the desired conditional distribution.
This holds for every previous history of the construction.
In particular the probability of drawing any event $F$ on
each draw, conditional on all earlier draws, is at most

$$
                         \frac{P_\sigma(F)}{\rho(1-e)} .
                        \tag{3}
$$

The result is a complete depth-$(h-1)$ subtree with $k/2$
names. Its path always taking the unselected child keeps
at least $1-(L+1)e$ of $P_\sigma$. The first $L$ turns lose
at most $Le$ and the remaining turns exclude just one list.

### Using different constants for the two classes

First choose $c_-$ small with $Ac_-^2<1/16$, and retain
the resulting $\rho_->0$. Next choose $c_+$ so small that
$(L_++1)Ac_+^2<\rho_-/512$. This is possible because $L_+$
grows only logarithmically in $1/c_+$. Finally take $\gamma$
small enough that $e_\pm<1/8$,
$(L_++1)e_+<\rho_-/256$ and $\gamma<\rho_-/256$.

For the negative tree fix a realization of its $k/2$ draws
such that every depth-two path event $D$ with
$P_-(D)\ge1-\rho_-/32$ contains **more than** $k/4$ of
the drawn names. Indeed, for each such event the conditional
miss probability per draw is at most $1/16$ by (3).
The probability of at least $k/4$ misses is at most

$$
                 2^{k/2}(1/16)^{k/4}=2^{-k/2}.
$$

This uses successive conditioning for any prescribed set
of missed draw positions. There are at most $2^{2m}$ path
events since oriented probes include complements. A union
bound works because $k\ge100m$.

For the positive tree keep the path always taking the
unselected child, an event $R$ with
$P_+(R)>1-\rho_-/256$. Discard the single anchor in that leaf.

### The final test

Use the $k-1$ remaining names as anchors of mass $1/k$ each
and give the residual $1/k$ according to $P_+(\cdot\mid R)$.
The tree asking $f$ and then using the corresponding subtree
attains $\log_2 k$. By the hypothesis a $B$ tree comes within
$C/m^2$. Since $kC/m^2\to0$, DT178's leaf estimate with
$\delta=\rho_-/256$ puts at least $1-\delta$ of the residual
distribution in its unique unanchored leaf. Its first two
replies define an event $D$ with

$$
              P_+(D)\ge(1-\delta)P_+(R)>1-\rho_-/128,
              \qquad P_-(D)>1-\rho_-/32
$$

by (1). This event must contain more than $k/4$ negative
anchors. It has just $k/4$ leaves available and each anchor
needs a distinct leaf. The contradiction proves DT180.

### What remains of DT165?

For nested menus the remaining range is between constant cost
and $O_C(\log m)$. Any example with growing cost needs both
sides of the extra predicate to contain more than every fixed
multiple of $m$ names. The proof needs a whole path of masks to
protect one class of inputs. Can that path be replaced by a
bounded number of calls?

# Protecting a sample through an entire tree

## DT165 · Can all-budget inverse-square agreement hide growing cost?

**No, for the menu adding one predicate.** At this precision the
extra predicate has **bounded randomized cost**. It suffices to
test two depths. DT187 shows that both can be fixed once
the precision constant is known.
[DT188 and DT191](balanced-cells.md) improve the dependence
on that constant and extend the argument beyond nested menus.

[Checks](check_protected_samples.py) · [The earlier logarithmic bound](anchor-entropy.md) · [Fixed horizons](universal-entropy.md)

The key change from [DT180](anchor-entropy.md) is what we keep
in one leaf. Keeping almost an entire distribution there required
control of a long sequence of probes. Instead we keep a finite
sample that answers every question the first two probes can ask
about that distribution. We find many different probes **all**
avoiding the same sample.

## DT185 · A bounded-cost simulator

There are finitely many possible inputs, called names. Each is
its own label. Let $\mathcal B$ be a deterministic binary probe
menu, including constants and closed under complements, and put
$m=\lceil\log_2|\mathcal B|\rceil$. Let $\mathcal A$ contain
$\mathcal B$ and a proposed additional predicate $f$. Write
$H_{\mathcal M}(t,p)$ for the largest Shannon entropy in bits
of the reached leaf under prior $p$ among $\mathcal M$ trees
of depth at most $t$. Put

$$
 h=\lceil\log_2(100m)\rceil,\qquad k=2^h .
$$

For every fixed $C>0$ there are positive constants $b_C,D_C$
such that for sufficiently large $m$, if for every prior $p$

$$
 \begin{aligned}
 H_{\mathcal A}(1,p)&\le H_{\mathcal B}(1,p)+C/m^2,\\
 H_{\mathcal A}(h,p)&\le H_{\mathcal B}(h,p)+b_C/m ,
 \end{aligned}
$$

then a randomized $\mathcal B$ tree of worst depth at most $D_C$
computes $f$ on **every input** with probability at least $2/3$.
All constants are independent of the number of names. Local
computation is free and the bounds on the constants are large.
The inclusion $\mathcal B\subseteq\mathcal A$ is used to follow
$f$ with $\mathcal B$ calls.

In particular the original all-budget hypothesis $C/m^2$
suffices. DT187 below reduces the test
depth further by putting several names in a leaf.

### 1. What failure of simulation would give

Fix a constant depth $d$ and a constant $\gamma>0$ to be
specified independently of $m$. It suffices to rule out two
distributions $P_+,P_-$, each supported on names of the
indicated value of $f$, such that

$$
                  |P_+(D)-P_-(D)|\le\gamma                  \tag{1}
$$

for every event $D$ decided by a depth-$d$ $\mathcal B$ tree.

Indeed, if no mixture of depth-$d$ trees has success at least
$1/2+\gamma/8$ on every input, finite minimax gives a prior
against which every such deterministic tree has success at
most $1/2+\gamma/8$. The two constants force both class
probabilities to be within $\gamma/8$ of half. Predicting
from $D$ in either orientation bounds the absolute difference
of the two joint masses in $D$ by $\gamma/4$. Replacing both
class probabilities by half changes that difference by at
most another $\gamma/4$. Conditioning the prior on the two
classes therefore gives (1). A guaranteed advantage of
$\gamma/8$ amplifies to success $2/3$ by a constant number
of independent repetitions and majority.

Assume (1). For a path cell $E$ fixed by fewer than $d$
replies and either sign $\sigma$, if $P_\sigma(E)\ge\rho>\gamma$,
then any probe $g$ satisfies

$$
 \left|P_\sigma(g=1\mid E)-P_{-\sigma}(g=1\mid E)\right|
                            \le 2\gamma/\rho .             \tag{2}
$$

Apply (1) to $E$ and $E\cap\{g=1\}$ and subtract the conditional
probabilities. Below we identify a probe with its selected set.

### 2. A probe covering any small list

By the first score comparison, for constants $A\ge1,c_0>0$
depending only on $C$, any set of $a\le c_0 m$ names of
sign $\sigma$ can be covered by a probe of mass at most
$A(a/m)^2$ for **any given distribution on the opposite sign**.

Here is the [DT179](anchor-entropy.md) argument. For $a\ge1$
put $q=1/2+1/(16a)$ uniformly on those $a$ names, give
$1/(8a)$ mass according to the specified opposite distribution,
and put the rest on one opposite name. Orient a maximizing
$\mathcal B$ probe to exclude that last name. Dropping a
specified name gives selected mass at most $1/2-5/(16a)$,
losing at least a constant times $1/a^2$ against $f$ since
$-h_2''\ge4/\ln 2$ for binary entropy $h_2$. Take $c_0$ small
enough to exclude this. Covering all the names while selecting
a fraction $u$ of the opposite distribution gives mass
$q+u/(8a)$, hence loss at least a constant times $u/a^2$.
This proves the claim. The empty list uses the empty probe.

In a cell as in (2), put $Q=P_\sigma(\cdot\mid E)$. Use the
opposite distribution $P_{-\sigma}(\cdot\mid E)$ in this
argument. For any $0<c\le c_0$ every list of at most
$a=\lfloor cm\rfloor$ names from the support of $Q$ can
be covered by a probe of $Q$-mass at most

$$
                        e=Ac^2+2\gamma/\rho .              \tag{3}
$$

A repeated name only needs to be covered once.

### 3. Many choices that all avoid one protected sample

Use just the list covering property of (3). Draw independent
lists $T$ and $S$ of $a$ and $s$ names respectively from $Q$,
allowing repetitions. Suppose

$$
                       e(a+s)\le a/128 .
$$

For sufficiently large $a$, with probability at least $2^{-a}$
the probes avoiding **all** of $S$ shatter at least $a/4$
positions of $T$. Shattering means realizing every binary
pattern on those positions. In particular the retained names
are distinct and disjoint from $S$. The list $S$ itself can
still have duplicates.

For each subset $I$ of the $a$ positions, use only the names
at $I$ to choose a covering probe of mass at most $e$. The
conditional chance that this probe avoids the other positions
and all of $S$ is at least $(1-e)^{a+s}$. Consequently the
expected fraction of patterns realized on $T$ by probes
avoiding $S$ is at least

$$
            (1-e)^{a+s}\ge \exp(-2e(a+s))\ge \exp(-a/64).
$$

Without a shattered set of size at least $a/4$, the fraction
is at most $2^{-a}\sum_{j<a/4}\binom aj\le\exp(-a/8)$.
For the first inequality, the number of patterns in a family
is at most the number of position sets it shatters. Induct
on the last position, taking the union and intersection of
the two restriction families. Sets shattered by the union
are shattered without that position, and sets shattered by
the intersection are also shattered with it. Their family
sizes add to the original size. The second inequality is
the fair binomial tail bound. Subtracting $\exp(-a/8)$ from
$\exp(-a/64)$ leaves at least $2^{-a}$ for large $a$, proving
the probability claim.

This argument pays once for protecting $S$. After shattering,
even a long sequence of the resulting probes misses it exactly.

### 4. The first levels of the two subtrees

For either sign choose a constant $c\le\min(c_0,1)$ and put

$$
   L=\lceil\log_2(512/c)\rceil,\qquad
   \beta=2^{-4/c},\qquad \rho=\beta^L,\qquad
   a=\lfloor cm\rfloor,\qquad r=k/2^{L+1}.
$$

We will take $d>L$, $\gamma<\rho$, $e$ as in (3) small, and
$m$ sufficiently large. In particular $a\ge0.9cm$ and
$1\le r\le a/4$ since $100m\le k<200m$.

Make $L$ levels of a $\mathcal B$ tree for this sign.
In each cell $E$ split by a probe of conditional $P_\sigma$
mass between $\beta$ and $e$. To see why this is possible,
draw $a$ independent names from $Q=P_\sigma(\cdot\mid E)$.
The probability that **some** probe of mass below $\beta$
covers all of them is at most $2^m\beta^a<1$. But every
sample is covered by a probe of mass at most $e$ by (3).
Both children retain at least a $\beta$ fraction of the
cell, so the inductive requirement $P_\sigma(E)\ge\rho$
holds throughout.

There are now $2^L$ cells to fill with $r$ leaves each.
Whenever step 3 yields $r$ shattered names in such a cell,
assign them distinct $\log_2 r$-bit strings. One probe per
digit realizes the assignment. This gives depth $h-1$ in
total. If a sample $S$ was protected, every name of $S$
follows the all-zero string. Omitting the corresponding
shattered name leaves exactly this leaf free.

### 5. Constants and the negative subtree

First choose $c_-$ small enough that $2Ac_-^2\le1/128$.
Use the subscript $-$ for its parameters from step 4. Set

$$
               \zeta=2^{-256}\rho_-,\qquad
               K=\lceil100/\zeta^2\rceil .
$$

Choose $c_+$ sufficiently small that

$$
 2Ac_+^2(K+c_+)\le c_+/256,\qquad
                   2L_+Ac_+^2\le\zeta/4 .
$$

This is possible since $L_+=O(\log(1/c_+))$. Finally take
$d=1+\max(L_-,L_+)$ and $\gamma>0$ so small that
$\gamma\le\zeta/4$, $\gamma<\rho_\pm$ and
$e_\pm\le2Ac_\pm^2$. All choices precede the distributions
in (1).

In each negative cell draw $a_-$ names independently from
its conditional distribution. Use step 3 with $s=0$.
The probability that **every** cell shatters enough names
is at least $2^{-b}$, where

$$
                  b=a_-2^{L_-}\le1024m\le11k
$$

is the total number of draws.

We also want every depth-two path event $D$ with
$P_-(D)\ge1-\zeta$ to miss fewer than $k/8$ of these $b$
draws. Each draw misses a given such event with probability
at most $\zeta/\rho_-=2^{-256}$. There are at most $2^{2m}$
path events since probes are oriented. Choosing the missed
positions and using independence bounds the total failure
probability by

$$
                         2^{2m+b-32k}<2^{-b}.
$$

Fix draws satisfying both requirements. Retain $r_-$ shattered
names per cell and realize them in distinct leaves. Thus **more
than $3k/8$** of these $k/2$ negative names belong to every
such $D$. The estimate was made before retaining names, so
no independence after selection is needed.

### 6. The positive subtree and the test prior

In the positive tree the cell $E$ reached by always taking
the unselected side in the first $L_+$ levels has
$P_+(E)\ge1-L_+ e_+\ge1-\zeta/4$. In every other cell,
fill all $r_+$ leaves by step 3 with $s=0$.

Inside $E$ draw the two lists of step 3 with $a=a_+$ and
$s=Km$. The choice of $c_+$ guarantees $e_+(a+s)\le a/128$.
Write $\widehat Q$ for the empirical distribution of $S$,
counting duplicates with multiplicity. Except with probability
at most

$$
                  2^{2m+1}\exp(-s\zeta^2/8)<2^{-a},
$$

it agrees with $P_+(\cdot\mid E)$ to within $\zeta/4$ on
every depth-two path event, by the two-sided Hoeffding bound
and a union bound. Step 3 succeeds with probability at least
$2^{-a}$, so we can require both properties simultaneously.
Use $r_+$ shattered names and omit the one assigned the
all-zero string. All of $S$ reaches that free leaf. None
of its names is among the other retained names.

Give mass $1/k$ to each of the $k-1$ retained names, called
anchors, and the last $1/k$ according to $\widehat Q$.
The $\mathcal A$ tree asking $f$ and then using the two
constructed subtrees attains $\log_2 k$ bits.

### 7. Why two replies now contradict indistinguishability

Let $p_j$ be the leaf masses of an optimal depth-$h$
$\mathcal B$ tree, padded to full depth. By the second
hypothesis,

$$
 \sum_j \phi(kp_j)=k\ln 2\,(\log_2 k-H_{\mathcal B}(h,p))
                   \le 200 b_C\ln 2,\qquad
 \phi(u)=u\ln u-u+1 .
$$

Put $\delta=\zeta/4$. Choose $b_C$ so small that the right
side is strictly below both $\phi(1-\delta)$ and
$\phi(1+\delta)$. Each term is nonnegative, so each $kp_j$
lies within $\delta$ of one. Every anchor needs its own leaf
and the one remaining leaf gets at least $1-\delta$ of
$\widehat Q$.

The first two replies on that leaf's path define $D$ with
$\widehat Q(D)\ge1-\zeta/4$. Thus $P_+(D\mid E)\ge1-\zeta/2$,
so $P_+(D)\ge1-3\zeta/4$ and $P_-(D)\ge1-\zeta$ by (1).
Step 5 puts more than $3k/8$ negative anchors there. Just
$k/4$ leaves are available below two replies. This contradiction
proves DT185.

## DT186 · How many names must the score tests use?

It suffices in DT185 to test priors supported on at most
$O_C(m)$ names. At depth $h$ this is already explicit in
step 6. In step 2 the opposite conditional distribution
might have large support. For each cell separately, replace
it by an empirical distribution that preserves the probabilities
of all $\mathcal B$ probes to within a fixed $\xi>0$.
A sample of size $\lceil 2(m+1)/\xi^2\rceil$ suffices by
Hoeffding and a union bound. Use this empirical opposite
distribution in the tilted prior. The resulting estimate
in (3) becomes $Ac^2+\xi+2\gamma/\rho$. Choose $\xi$ and
$\gamma$ small enough after both $c$'s are fixed so that
the last two terms sum to at most $Ac^2$ for both signs.
All subsequent estimates are unchanged.

No sublinear support bound $u(m)=o(m)$ has the same consequence.
Fix an even integer $J\ge4$, take $N=Js$ and let $\mathcal B$
consist of subsets of size at most $s$ and their complements.
For fixed $J$, $m=\Theta_J(s)$ by counting subsets. Hence for
large enough $s$ we have $u(m)\le s$. On any prior supported
on at most $s$ names, every unrestricted split is available
on that support, so all budgets agree exactly even after
adding any balanced predicate.

On uniform inputs a depth-$t$ tree has a path following the
larger side of each probe on the whole domain that leaves at
least $N-ts$ names together. Predicting a balanced bit succeeds
on at most $N/2+ts$ names, even after randomization by
averaging. Thus success $2/3$ requires $t\ge J/6$. Taking
$J$ arbitrarily large and then $s$ sufficiently large disproves
any bounded-cost conclusion.

## DT187 · A fixed second depth suffices once the precision constant is known

For every fixed $C>0$ there exist $h_0(C)$ and $\eta_C>0$
such that for sufficiently large $m$, **any** $h$ with

$$
                      h\ge h_0(C),\qquad k=2^h\le100m
$$

can replace the second test of DT185, using permitted error
$\eta_C k/m^2$ there. The depth-one error remains $C/m^2$.
The same bounded-cost conclusion holds, again using only
priors on $O_C(m)$ names.

In particular at common error $C/m^2$ it suffices to test
one and a **fixed** depth $h(C)$ independent of $m$. One can take

$$
                 h(C)=O(\sqrt{1+C}\,\log(2+C)).
$$

Thus a family with a common inverse-square constant cannot
keep unbounded cost as the tested horizon grows, however slowly.
[DT173](universal-entropy.md) permits a different constant for
each fixed horizon. The order of the quantifiers matters.

### Fitting many negative names in each leaf

Use DT185's constants and let $h_0(C)=1+\max(L_-,L_+)$.
Put $q=\lceil100m/k\rceil$ and $M=kq$, so $100m\le M<200m$.
We still want $M/2$ distinct negative names for the empirical
test, even though there are only $k/2$ negative leaves.

In each negative cell of step 4 use $M/2^{L_-+1}$ shattered
names, at most $a_-/4$ as before. Assign each of its
$k/2^{L_-+1}$ bit strings to **exactly $q$ names**. The digit
probes can do this by shattering. The probability calculation
in step 5 uses $M$ in place of $k$, so every depth-two path
event of $P_-$-mass at least $1-\zeta$ contains more than
$3M/8$ retained negative names. Give each negative name mass
$1/M$.

Use the same positive construction as in step 6 with
$k/2^{L_++1}$ names per cell. Now **keep** the one assigned
the all-zero string in the protected cell. Give this special
name mass

$$
                    \frac1k-\frac1{2M},
$$

give every other positive anchor mass $1/k$, and give the
remaining $1/(2M)$ according to $\widehat Q$. The protected
sample is disjoint from every retained anchor. All its names reach the
same leaf as the special name in the $\mathcal A$ tree. Each
leaf again has mass $1/k$.

### Why the special name pulls the sample with it

Write $\delta=\zeta/4$ and take $\eta_C=\delta^2/10^6$. In
the optimal $\mathcal B$ tree the left side of the entropy
identity in step 7 is at most

$$
         \eta_C k^2\ln 2/m^2
          <\delta^2/(12q^2),
$$

since $kq<200m$. For $|u|\le1/2$ we have
$\phi(1+u)\ge u^2/3$ by the second derivative. Monotonicity
away from one therefore forces every leaf mass within
$\delta/(2M)$ of $1/k$.

The special name cannot share a leaf with another anchor.
Every other anchor weighs at least $1/M$, twice the space
left by that name at the target mass. Its leaf must therefore
receive at least $1-\delta$ of $\widehat Q$. The same argument
as in step 7 puts more than $3M/8$ negative anchors under its
first two replies. They have mass more than $3/8$, whereas
the $k/4$ leaves there have total mass at most
$(1+\delta/(2q))/4<3/8$. This contradiction proves the claim.

### How the depth depends on the constant

At common error $C/m^2$, take $h(C)$ large enough for
$h(C)\ge h_0(C)$ and $2^{h(C)}\ge C/\eta_C$.
Step 2 permits $A=O(1+C)$ and $c_0$ a sufficiently small
constant times $(1+C)^{-1/2}$. Choose $c_-$ of the same
order. Then $L_-=O(\log(2+C))$ and

$$
               \log(1/\zeta)
                  =O(\sqrt{1+C}\,\log(2+C)).
$$

Take $c_+$ a sufficiently small constant times
$1/(A(K+1))$. The two inequalities of step 5 hold since
$K=\lceil100/\zeta^2\rceil$ and $L_+=O(\log(1/c_+))$.
For the second one, $L_+c_+$ is bounded and
$Ac_+=O(\zeta^2)$ with an arbitrarily small constant.
Hence $L_+$ and $\log(C/\eta_C)$ are bounded above by the
claimed order. This estimates the **test depth** only.
The simulator's amplification factor also depends on $\gamma$.

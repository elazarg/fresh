# How many probes make a menu look unrestricted?

**DT171–173.** For **any fixed finite range of budgets**, a menu
can attain essentially the best possible Shannon score for every
prior while a specified bit still takes order $\log N$ calls.
This holds even with only polylogarithmically many probes.
DT171 gives the exact order of address length at depth one.
DT173 quantifies what happens as the tested horizon grows.

[Checks](check_universal_entropy.py) · [DT166–169](tilted-entropy.md)

Use the finite deterministic binary menus of [DT84](entropy-menus.md).
There are $N\ge4$ input names. A probe is a subset of them, with
constants and complements included. At prior $p$ the depth-one
score is the largest $h_2(p(g))$ over available probes $g$, where
$h_2$ denotes binary entropy in bits. Let $\Delta(\mathcal B)$ denote
the largest shortfall from the unrestricted depth-one score over
all priors.

## DT171 · The address length for universal one-call scores

For $0<\epsilon\le1/2$, the minimum address length
$\lceil\log_2 |\mathcal B|\rceil$ achieving $\Delta(\mathcal B)\le\epsilon$
has order

$$
          \log\log N+\min\{N,\epsilon^{-1/2}\}.
$$

As a consequence, DT172 below takes $N=2^n$ and gives a menu with
$m=\Theta(\log n)$ address bits and $\Delta=\Theta(m^{-2})$
in which some Boolean function costs $\Omega(n)$ probes even
for randomized success $2/3$ under uniform inputs. The function
costs one call on the unrestricted menu.

**Lower bound.** Every pair of names must be separated, by testing
the uniform prior on that pair. Thus $|\mathcal B|\ge\log_2 N$.
By [DT167](tilted-entropy.md), either
$\epsilon\log^2|\mathcal B|$ exceeds a positive absolute constant,
or every Boolean function can be simulated by a randomized probe
with worst-input error at most $1/4$. In the latter case, averaging
over uniform inputs gives a deterministic probe within Hamming
distance $N/4$ of each function. A uniform truth table lies in a
specified such ball with probability at most $e^{-N/8}$ by the
binomial tail bound, so at least $e^{N/8}$ probes are needed.

The upper bound needs two steps. First a single random probe
has a useful chance against any given prior. Then a sample of
probes succeeds simultaneously on all priors.

### A law of random probes

For an integer $r\ge100$, first choose $U$ uniformly in $[0,1]$,
then include each name independently with probability $U$. We
claim that for **each** prior the chance of losing at most
$C/r^2$ bits against its unrestricted optimum is at least
$e^{-cr}$, with absolute constants independent of $N$.
Varying the bias matters. Give one name mass $3/4$ and spread
the rest equally. A fair split places at least a quarter of the
other names with that dominant name except with probability
$e^{-\Omega(N)}$. This loses at least the constant
$h_2(3/4)-h_2(13/16)$ compared with isolating it.

Orient an optimum split toward the heavier side $A$ and put
$q=p(A)=(1+D)/2$. Ignore zero-mass names.

**Near half, $D\le1/r$.** It suffices to get within $O(1/r)$
of half, by the quadratic entropy loss there. Call atoms of
weight at most $1/r$ small, with total mass $T$. If $T\le32/r$,
condition on $U\in[1/4,3/4]$ and prescribe the optimum on the
at most $r$ other names. These prescriptions have conditional
probability at least $4^{-r}$ and suffice regardless of the
small names.

Now $T>32/r$. Of the other names call those heavier than $T/8$
large and the rest medium. Prescribe the optimum on the large
names. The mass still wanted is $y\in[0,M+T]$, with $M$ the
total medium mass. If $y\le T/4$, select no medium names. If
$y\ge M+3T/4$, select them all. Otherwise one can choose a medium
prefix leaving a desired small mass $w\in[T/4,3T/4]$. Stop
on reaching medium mass $y-3T/4$ if positive, using the fact
that each increment is at most $T/8$.

Generate independent uniform tags for the names and select tags
at most $U$. We require the prescriptions on non-small names
to hold throughout an interval $[\alpha,\beta]$.

* For central $w$, use $[1/32,31/32]$. Prescriptions hold with
  probability at least $32^{-r}$. Writing $W(u)$ for the selected
  small mass at threshold $u$, we have $W(\alpha)\le T/4$ and
  $W(\beta)\ge3T/4$ except with probability at most $1/4$
  by Markov applied at the two ends.
* If $y\le T/4$, use $[1/(16rT),1/2]$, with $w=y$.
  The at most $8/T$ large names alone can require inclusion.
  Thus the probability of all prescriptions is at least
  $2^{-r}(16rT)^{-8/T}\ge e^{-O(r)}$, since
  $\ln(16x)/x$ is bounded for $x\ge32$.
  The events $W(\alpha)>1/r$ and $W(\beta)<T/4$ have
  probabilities at most $1/16$ and $2/3$, using Markov on
  $W(\alpha)$ and $T-W(\beta)$. The opposite extreme follows
  by complementing the proposed split, which preserves entropy.

These endpoint events use only small tags, independently of the
prescriptions. When the endpoints work, some threshold in the
interval gives $|W(u)-w|\le1/r$ since each jump is at most $1/r$.
To allow a random threshold, put $\eta=r^{-4}$. Except with
probability at most $r^2\eta$, **every** tag interval of length
$\eta$ contains at most $2/r$ small mass. Indeed, the expected
sum of products of weights over unordered small pairs within tag
distance $\eta$ is at most $\eta$. A violating interval of mass
$z>2/r$ contributes at least $(z^2-z/r)/2>1/r^2$. Thus with
constant probability over the small tags, an entire interval of
length $\eta$ inside $[\alpha,\beta]$ works to within $3/r$.
The independent uniform threshold hits it with probability
at least $\eta$. This gives the claimed exponential lower bound.

**Away from half, $D>1/r$.** Every atom of $A$ weighs at least
$D$, since otherwise deleting it improves the split. Let $b$
be the smallest weight in $A$. Call weights at most $D/2$
small. Their total $T$ satisfies $T\le b-D$. Otherwise exchange
one atom of weight $b$ for the first small prefix of mass
strictly above $b-D$. Its mass is less than $b$, improving
the split. Thus a large bias forces control of the diffuse tail.

For $D\le1/2$ put $v=1/(16r^2 b^2)$ and take $U\in[v,2v]$.
Prescribe $A$ on the non-small names. At most $1/b$ names
require inclusion and at most $2/D$ require exclusion, so
conditional probability is at least
$v^{1/b}(1-2v)^{2/D}\ge e^{-O(r)}$ by boundedness of
$\ln(16x^2)/x$ for $x\ge1$. Conditional on any such $U$,
the expected added mass is at most $2vT\le1/(8r^2 b)$.
With probability at least half it is $z\le1/(4r^2 b)$.
On this range the entropy loss is $O((D+z)z)=O(r^{-2})$.
The threshold interval itself has length at least $1/(16r^2)$.

For $D>1/2$, $A$ contains a single name. Use
$U\in[r^{-4},2r^{-4}]$ and require that name selected.
The added mass is at most $r^{-3}$ with probability at least
half, so the loss is at most $h_2(r^{-3})=O(r^{-2})$ by
concavity. This completes the claim.

### One finite menu for every prior

Set $L=\ln(2N)$ and take $K=\lceil e^{Ar}L^2\rceil$ independent
probes from this law, with sufficiently large absolute $A$.
Write $s=\lceil2r^6\ln(4K)\rceil$. For each empirical prior on
$s$ samples the failure probability is at most
$\exp(-K e^{-cr})$. There are at most $N^s$ such priors and
$K e^{-cr}>s\ln N$ for sufficiently large $A$, since
$\ln L\le L$. Fix a menu successful on all of them and include
complements and constants.

For any actual prior, draw $s$ samples. By the two-sided Hoeffding
bound and a union bound there exists an empirical prior preserving
to within $r^{-3}$ the masses of the $K$ probes **and** an actual
unrestricted optimum. Each binary entropy changes by at most
$h_2(r^{-3})=O(r^{-2})$. Comparing with that particular optimum
on the empirical prior proves $\Delta(\mathcal B)=O(r^{-2})$.
Take $r$ of order $\epsilon^{-1/2}$ with large enough constant,
or use the full menu when cheaper.

## DT172 · A hidden bit at the inverse-square threshold

For $N=2^n$ take any integer $\log_2 n\le r\le 2^{n/3}$ for
large $n$. Apply DT171 with $\epsilon=1/r^2$, then add the
$n$ coordinate probes so every predicate costs at most $n$
calls. The resulting address length is $m=\Theta(r)$, by
both bounds in DT171.

A complete depth-$t$ Boolean decision tree is described with
$O((m+1)2^t)$ bits. With $t=\lfloor n/2\rfloor$ this is $o(N)$.
A random truth table agrees with any fixed tree on at least
$2/3$ of names with probability at most $e^{-N/18}$. A union
bound gives a predicate for which every such tree fails,
including randomized trees by averaging. The same discrepancy
order $\Theta(m^{-2})$ holds even comparing with the menu adding
**only this bit**. The upper bound follows from comparison with
the full menu, and the lower bound follows from DT167 since the
bit cannot be simulated to error $1/3$ in one call.

At $r=\lceil\log_2 n\rceil$ the number of probes is only
polynomial in $n$. At $r\ge n$ one can include every spatial
threshold before choosing the hard function without changing
the address order. Then even the entire guessing and list
curves agree at every budget by [DT83](entropy-menus.md).

This is an existence theorem for finite menus with free local
work. All probability arguments can be implemented using finite
random choices for the probes. The tag law is equivalent to a
uniform random permutation and a uniform prefix length from zero
to $N$. No efficient construction or membership algorithm is claimed.

## DT173 · Every fixed finite range of budgets can be fooled together

Let $t\ge1$, $k=2^t$ and $r\ge100$ an integer. A single menu
with address length

$$
                   O(kr\log k+\log\log N)
$$

attains within $O(1/r^2)$ bits of unrestricted optimum for
**every prior and every depth at most $t$**. The constants here
are absolute. Thus DT172 extends to every fixed finite horizon.
Any positive answer asserting bounded simulation cost from the
inverse-square test in DT165 would have to exploit growing budgets.

### A random assignment to many bins

At depth $t$ an unrestricted tree realizes every assignment to
$k$ bins. Draw a random probability vector uniformly on the
$k$-simplex (meaning $k$ nonnegative coordinates summing to one),
then independently assign each name using these probabilities.
For every prior we prove that the probability of entropy loss
$O(1/r^2)$ or less is at least

$$
                       \exp(-O(kr\ln k)).
$$

Equivalently, use $k-1$ sorted independent uniform cuts in the
unit interval, assigning independent uniform name tags to the
resulting intervals. This law uses only their relative order.

Fix an optimal assignment and write its bin masses as
$a_i=\mu+d_i$, where $\mu=\min_i a_i$. If $\mu=0$, every
occupied bin has only one positive atom, since moving an atom
to an empty bin would otherwise improve entropy. A permutation
putting one of the $k-1$ cuts between each successive pair of
positive atoms suffices, with probability at least $1/(2k)!$.
Assume henceforth $\mu>0$ and ignore zero-mass names.

Put $\tau=\mu/r$. Call atoms of weight at most $\tau$ small,
with total mass $T$. Call a bin high when $d_i>2\tau$ and low
otherwise. Two consequences of optimality are decisive.

* Each atom in bin $i$ weighs at least $d_i$. Moving a smaller
  atom to a minimum bin improves entropy by strict concavity.
  In particular every small atom is in a bin with $d_i\le\tau$.
* For a high bin $i$ let $b_i$ be its smallest atom and put
  $\beta_i=\min(\mu,b_i)$. Then $T\le2k\beta_i$. Indeed, from
  each small-containing bin $j$ one could exchange a small prefix
  of mass strictly between $b_i-(d_i-d_j)$ and $b_i$ for the
  atom $b_i$, improving entropy. Since $d_i-d_j>\tau$, such
  a prefix exists if the total small mass there exceeds the
  lower endpoint. Hence each such bin holds small mass at most
  $b_i$, and of course at most $\mu+\tau$.

### Controlling the high bins

Place the high bins first. Require each corresponding probability
$p_i$ in the random vector to lie in $[v_i,2v_i]$, where

$$
                     v_i=\frac{\tau^2}{256k^2\beta_i^2}.
$$

Their sum is less than $1/2$, since $\beta_i\ge2\tau$. The
event has probability at least $2^{-k}\prod_i v_i$ over high
indices. Indeed, with $\ell$ low bins the marginal density
on the high probabilities is
$(k-1)!(1-\sum p_i)^{\ell-1}/(\ell-1)!$, by simplex volume.
Conditional on these probabilities the normalized low lengths
remain uniform on their simplex.

Expose only the small tags, and let $z_i$ be their mass falling
in high bin $i$. Since $\mathbb E z_i\le 2v_i T$, we have
$\mathbb E\sum_i\beta_i z_i\le\tau^2/64$. With probability
at least $15/16$,

$$
             \sum_i\beta_i z_i\le\tau^2/4,\qquad
             Z=\sum_i z_i\le\tau/8.
$$

The remaining small tags, conditional on their identities, are
uniform in the remaining interval, now rescaled to unit length.
Keep all original high-bin names assigned to their bins. We
will charge the probability of such prescriptions at the end.

### Fitting the low bins

If $T\le32\tau$, prescribe all non-small names as in the optimum.
Requiring every normalized low length to be at least $1/(2\ell)$
costs a factor $2^{\ell-1}$ by simplex scaling. Every low mass
is within $32\tau$ of its target regardless of the small tags.

Otherwise keep the original assignments of non-small low-bin
atoms heavier than $T/(32k)$, calling these large. Call the
other non-small low-bin atoms medium. Assign the medium atoms
one by one to the low bins, to leave a residual requirement of
at least $T/(2k)$ in any bin receiving one. This is always
possible. Before each placement the residual requirements sum
to at least $T$, so one bin has at least $T/k$ left and the
atom weighs at most $T/(32k)$. Write $w_j$ for the final
nonnegative requirements, summing to $T$.

Choose normalized cut positions in the low interval so the
cumulative small masses agree with the cumulative $w_j$ to
within $\tau$. Use the first tag reaching each target and
clip to the endpoint if needed, since only $Z\le\tau/8$ mass
is missing. The following two properties hold simultaneously
with probability at least $1/2$ over the remaining small tags.

1. Every interval of length $\lambda=(\tau/T)^2/64$ has small
   mass at most $2\tau$.
2. If there are medium atoms, every interval of length
   $1/(1024k^2)$ has small mass less than $T/(4k)$.

Indeed for intervals of length $h$ the expected sum of
small weight products over unordered pairs within distance $h$
is at most $hT^2$. An interval of mass $z$ contributes at
least $(z^2-\tau z)/2$. This bounds the first failure probability
by $1/64$ and the second by $1/16$, using $T>32k\tau$ if
medium atoms exist.

There is room to randomize the chosen cuts. Move internal cut
$j$ from $c_j$ to
$(1-\lambda/2)c_j+(\lambda/2)j/\ell$ and allow it to vary by
$\lambda/(8\ell)$ either way. All normalized lengths are at
least $\lambda/(4\ell)$, and each cut moves at most $\lambda$.
Independent uniform cuts realize this box with probability at
least $(\lambda/(4\ell))^{\ell-1}$. By property 1 each new
cumulative error is at most $3\tau$, so each low-bin error
is at most $6\tau$. Any bin receiving a medium atom therefore
gets small mass at least $T/(2k)-6\tau>T/(4k)$. By property 2
its normalized length exceeds $1/(1024k^2)$.

### The cost of prescriptions

The probability bounds on the simplex events so far cost
$O(k\ln(kr))$ in negative log probability, since
$\beta_i\le\mu$ and $T\le2k\mu$. All non-small tags are
still independent. Charge each prescribed name the negative
log of its actual bin probability.

* High bin $i$ has at most $a_i/b_i\le1+\mu/\beta_i$ names.
  Each costs $O(\ln(k\beta_i/\tau))$. This totals $O(r\ln k)$
  per bin, since $2\le\beta_i/\tau\le r$ and $\ln x/x$ is bounded.
* There are at most $k(r+2)$ non-small names in low bins.
  In the case $T\le32\tau$ each costs $O(\ln k)$, and this
  same price holds for every medium name in the other case.
  For the large names put $x=T/\tau$. Each costs
  $O(\ln(kx))$ by the length floor and there are at most
  $k(r+2)\min(1,32k/x)$ of them. This also totals
  $O(kr\ln k)$, splitting at $x=32k$.

This gives the claimed probability. The order of conditioning
matters. Only small tags are used to choose acceptable cut
positions. The prescribed tags remain independent of this choice.

### Entropy and the common menu

In natural units the entropy loss is the increase in
$\sum_i\phi(a_i)$ for $\phi(y)=y\ln(y/\mu)-y+\mu$. Every low
mass before and after lies within $34\tau$ of $\mu$, so the
total low-bin increase is $O(k\tau^2/\mu)=O(1/r^2)$ by Taylor's
theorem and $k\mu\le1$. For high bins with $a_i\le2\mu$ the
derivative during the increase by $z_i$ is at most
$(d_i+z_i)/\mu\le2\beta_i/\mu$. Their total increase is
$O(\tau^2/\mu)$. A bin with $a_i>2\mu$ contains a single atom,
since each weighs at least $a_i-\mu>a_i/2$. Thus $\beta_i=\mu$
there, and these bins together cost at most
$\ln(1/\mu)\tau^2/(4\mu)=O(1/r^2)$. Conversion to bits changes
only a constant.

As in DT171 take
$K=\lceil\exp(Ckr\ln k)\ln^2(2N)\rceil$ independent assignments.
Use empirical priors of size
$s=\lceil2(kr)^6\ln(4Kk)\rceil$. The same union bound works
since the single-assignment success probability is at least
$\exp(-c kr\ln k)$, taking $C$ sufficiently large. For each
actual prior preserve every bin mass of all assignments and of
one unrestricted optimum to within $\delta=(kr)^{-3}$. The
two-sided Hoeffding bound and a union bound ensure such a sample.
Each entropy changes by at most $O(k\delta\ln(1/\delta))$
by continuity of $-x\ln x$, hence by $O(1/r^2)$.

Include the $t$ binary digits of every retained assignment as
probes. Reading these digits realizes the assignment. Repeat
for each smaller positive depth and join the menus, which
preserves the asserted address bound.

For $N=2^n$ and fixed $t$ take $\log_2 n\le r\le2^{n/3}$.
Adding coordinate probes and using the counting argument of
DT172 again gives a bit requiring $\Omega(n)$ calls. The address
length $m$ is $\Theta_t(r)$ and the maximum discrepancy over
depths through $t$ is $\Theta_t(m^{-2})$, even against adding
just that bit. The lower bound already follows at depth one.

### What remains in DT165?

The price of checking through depth $t$ in this construction is
a factor $O(t^2 4^t)$ in the discrepancy bound expressed in
address bits. [DT165](tilted-entropy.md#what-is-still-missing)
asks whether an absolute inverse-square bound can hide growing
cost when every budget is checked. The fixed-depth theorem
excludes arguments using any fixed initial range alone.

[DT178–180](anchor-entropy.md) show why the unrestricted
construction cannot extend uniformly. At all budgets every
predicate then has bounded randomized cost. For one additional
probe, tests at one and at a logarithmically growing depth
already limit its randomized cost to $O(\log m)$ for $m$-bit
addresses and a fixed inverse-square constant.

# How much time buys back one state?

In the [cosine measurement problem](menu-entropy.md), keep only
$w$ states between blocks, with public position and a read-only menu.
The observer has access to $q$ angles per run, sees one fresh sign
per block and has to predict the common addressed bit. For **each
fixed** $w\ge2$ and every number $r$ of blocks the best worst-case
advantage is
$$
        \Theta_w\!\left(\frac{\min\{q,(\ln(2r))^{w-2}\}}{N}\right).
$$
Thus three states reach order $q/N$ in $\exp(\Theta(q))$ blocks
and four states in $\exp(\Theta(\sqrt q))$ blocks as $q$ grows.
Two states never improve the order of a single observation.

There is a trap in trying to use an ordinary coin amplifier.
Conditional on the menu, the signs can be biased **against** the
answer, and the biases can change on every block. Unconditionally
they have the right mean but are dependent. We use the linear
part of the amplifier before averaging and control all the other
terms with just two moments and a uniform bound.

## TM34 · A tree for changing biases

Let $k\ge1$, $L\ge2$. For independent sign inputs with respective
means $z_j$, use a tree of $k+1$ levels of NOR gates on disjoint
consecutive groups, with a positive sign meaning one. Set the
reference probabilities and fan-ins at levels $i=0,\ldots,k$ by
$$
 p_0=1/2,\quad m_i=\lceil L/p_i\rceil\ (i<k),\quad
 m_k=\lceil 1/p_k\rceil,\quad p_{i+1}=(1-p_i)^{m_i}.
$$
The last level has one gate. For $1\le i\le k$,
$e^{-2(L+1)}\le p_i\le e^{-L}$, by
$-2p\le\ln(1-p)\le-p$ on $[0,1/2]$. The final $p_{k+1}$ is
at least $e^{-3}$. The leaf count is at most $\exp(C(k+1)L)$
for an absolute constant $C$.

Width $k+2$ suffices. The innermost gate reads sign inputs
directly and needs two states. Each enclosing gate needs just
one extra state to skip the rest of its children upon seeing a
one. At public boundaries the transition ending a child also
updates its ancestors and starts the next active child. This
is the [TM7 implementation](amplifiers.md) with direct sign inputs.

Let $P$ be the probability the root is one. Define
$$
 a_i=m_i p_i/(1-p_i),\qquad G_0=1,\qquad G_{i+1}=a_iG_i,\qquad
 G=G_{k+1}.
$$
Here $L\le a_i\le 2L+1$ for $i<k$, and $1\le a_k\le3$.
The polynomial $P-p_{k+1}$ in the leaf means has equal linear
coefficients of sign $(-1)^{k+1}$ whose absolute values sum to
$p_{k+1}G$. If $C_d$ is the sum of absolute coefficients of
degree $d$, then for an absolute $c>0$
$$
                     \sum_{d\ge1} C_d(c/G)^d\le1.             \tag{1}
$$

To see both claims normalize each subtree probability as
$p_i(1+F_i)$, with $F_0=z_j$. The next normalized deviation is
$$
 F_{i+1}=\prod_{\rm children}(1-p_i F_i/(1-p_i))-1 .
$$
The linear rule follows immediately. At radius $x=c/G$ let $H_i$
be the sum of absolute coefficients of $F_i$ weighted by $x$
to their degree. Then $H_0=x$ and
$H_{i+1}\le\exp(a_iH_i)-1$. Write $u_i=xG_i$. Since
$\sum_{j=1}^{k+1} u_j\le3c$ by geometric growth up to the last
gate, taking $c=1/8$ gives inductively
$$
             H_i\le\frac{u_i}{1-\sum_{j=1}^i u_j}.
$$
Indeed $e^v-1\le v/(1-v)$ for $0\le v<1$. This proves (1)
with a constant independent of depth.

## TM35 · Fixed memory at every horizon

Use the random residue menu of [TM29](menu-entropy.md) with
$s$ slots, the largest power of two at most $q$. For every
legal stream, the conditional means $\mu_j$ satisfy
$$
 \mathbb E\mu_j=b/(2N),\quad \mathbb E\mu_j^2\le1/(Ns),
 \qquad |\mu_j|\le 3/s .
$$
The last inequality uses that only modes divisible by $s$ survive,
so the magnitude is at most $(1+2N/s)/(2N)$ and $s\le4N$.

Dilute each observed sign independently with a fresh fair sign,
retaining the observation with probability
$\eta=\epsilon\min(1,s/G)$ for a small absolute $\epsilon>0$.
Feed the resulting signs to TM34. Output a random sign of mean
$(-1)^{k+1}(\mathbf1_{\rm root=1}-p_{k+1})$ given the root.
This final randomization fits the last transition. Conditional
on the residue the leaf means are $z_j=\eta\mu_j$ and the
leaves are independent. Averaging over residues and multiplying
by $b$, the linear contribution is $p_{k+1}\eta G/(2N)$.

Every monomial uses distinct leaves. Bound two factors by
Cauchy–Schwarz in expectation and the others pointwise. If
$3\epsilon\le c$, all higher terms together cost at most
$$
 \frac{\eta^2}{Ns}\sum_{d\ge2} C_d(3\eta/s)^{d-2}
 \le \frac{\eta^2 G^2}{c^2 Ns}
 \le \frac{\epsilon}{c^2}\frac{\eta G}{N}.
$$
Choose $\epsilon$ small enough to retain half the linear term.
The advantage is $\Omega(\min(G,s)/N)$ uniformly in depth.

For fixed $w\ge3$ take $k=w-2$ and $L$ a sufficiently small
constant depending on $w$ times $\ln(2r)$. Whenever $L\ge2$
the tree fits and $G\ge L^k$. For smaller horizons or $w=2$,
one observation on a uniformly random probe already gives
advantage $1/(4N)$. Unused blocks may be ignored.

For the upper bound [TM27](cosine-menus.md) gives $O(q/N)$.
On the fair unaddressed tables of TM29 the observations are
independent coin tosses with probabilities $1/2\pm1/(4N)$,
even for adaptive choices of probes. Fix the observer's menu
and coins. Both probability ratios are at least $1-1/N$.
[Steinberger, Theorem 1](https://doi.org/10.1109/CCC.2013.33)
in the [form used in TM6](repetition.md#external-ingredient)
bounds distinguishing advantage by $O((2\log_2 r)^{w-2}/N)$
for sufficiently large $r$ at fixed width. Average over the
fixed choices. For bounded horizons use the TM29 time bound.
This proves the stated order.

**Growing width.** For $L=2$ and $k=\max(1,\lceil\log_2 q\rceil)$
the same proof achieves order $q/N$ in polynomially many blocks
in $q$ with $O(\log q)$ states. Conversely, for $r$ polynomial
in $q$, Steinberger requires $\Omega(\log q/\log\log q)$ states
to achieve that order. Indeed $r=\Omega(q^2)$ by TM29,
and below that width scale the theorem applies and gives
$q^{o(1)}/N$. Thus polynomial time costs
$(1+o(1))\log_2\log_2 q$ bits. At the shortest time scale
$r=\Theta(q^2)$, [TM33](menu-entropy.md#tm33--memory-at-the-turning-point)
requires $\log_2 q+O(1)$ bits.

**TM32 remains open between these regimes.** For instance, for
$r=q^3$ what width suffices? The polynomial-time construction
above does not control the degree that tightly.

[Checks](check_menu_memory.py) · [Resource comparison](../../RESOURCES.md)

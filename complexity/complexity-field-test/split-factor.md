# A cheap transcript must hide expensive local tests

[Square-root bound](group-powers.md) · [Finite checks](check_split_factor.py) · [Research priorities](../FRONTIERS.md)

In the three-party identity problem on $G=H^n$, where $H$ is
finite and nonabelian, local computation is completely free.
Each party sees its entire input from the start and communication
can be interactive. [TM55](group-powers.md) gives an
$\Omega(\sqrt n)$ lower bound and [TM56](group-powers.md) shows
a limitation of the approximation argument. Can we use the fact
that the accepting events have to come from one protocol?

Here is a necessary condition for any sublinear protocol. Draw a
uniform triple with product one, and sample the public program.
With probability at least $1/5$ for large $n$, the run accepts and
**all three** local predicates at that same leaf have exponential
nonnegative rank when the corresponding group element is presented
as two factors. Even a different choice of a simple party for every
leaf would prevent sublinear communication.

For the order-eight example, this proves a linear bound when **one**
party is restricted to adaptive parity questions about its bits.
The other two can do anything locally. The unrestricted linear
lower bound is still open here.

## TM58 · The local test and the transcript bound

Use worst-case error $1/3$ and at most $C$ communicated bits.
Fix two noncommuting elements $p,q\in H$. For binary vectors
$a,b$ of length $n$, put $P(a)_i=p^{a_i},Q(b)_i=q^{b_i}$.
For a local set $B\subseteq G$ define
$$
 R(B)=\max_{s,t\in G}\operatorname{rank}_+
      \left([s Q(b)P(a)^{-1} t^{-1}\in B]\right)_{a,b}.
$$
Nonnegative rank is the minimum number of outer products of
nonnegative vectors summing to the matrix. This test restricts
the full matrix $([uv\in B])_{u,v\in G}$ up to transpose.

For each fixed program, the accepting inputs at a leaf are a
box $A\times B\times D$. Absorb a local final decision into its
party's set. Use the actual transcript predicates on the whole
input domain. Let $\mu$ be uniform on product-one triples and
let $L$ denote the reached leaf, including the program. There is
an absolute $\gamma>0$ such that for all sufficiently large $n$
and $K\ge1$,
$$
 \Pr_{\mu,\mathrm{coins}}[
     \mathrm{accept},\ \min_{S\in\{A_L,B_L,D_L\}} R(S)\le K]
    \ \le\ \frac49+2^C K\,2^{-\gamma n}.                        \tag{1}
$$
Taking $K=2^{\gamma n/2}$ and $C=o(n)$ proves the opening claim,
since $2/3-4/9=2/9$. The bound actually holds for all
$C\le\gamma n/4$ with that choice. For the unrestricted split
matrix an exponential nonnegative rank implies linear cost for
exact deterministic communication by counting rectangles.
It need not imply that much bounded-error communication.

### How to choose the split after seeing the leaf

Let $\nu_0,\nu_1$ be distributions on equal-sized sets $(a,b)$,
viewed as indicator vectors. Under $\nu_0$ they are disjoint.
Under $\nu_1$ they meet in one position. We will arrange that
for any rectangle $T$,
$$
            \nu_0(T)\le \tfrac43\nu_1(T)+2^{-\gamma n}.          \tag{2}
$$
The same inequality holds for expectations of a nonnegative
rank-one function bounded by one, by decomposing its factors
as integrals of threshold indicators after rescaling each maximum
to at most one.

Suppose the middle party is cheapest at a given accepting leaf.
For independent uniform $r,s,t\in G$ give the three players
$$
  rP(a)s^{-1},\qquad sQ(b)P(a)^{-1}t^{-1},\qquad tQ(b)^{-1}r^{-1}.
$$
The product is conjugate to the commutator
$P(a)Q(b)P(a)^{-1}Q(b)^{-1}$. On disjoint inputs the triple is
uniform under $\mu$. On a single intersection at $i$, it is
uniform on triples whose product belongs to the conjugacy class
of the element with $pqp^{-1}q^{-1}$ at $i$ and identity elsewhere.
Indeed conditional on $r$ the first and third entries are independent
uniform by $s,t$, and the product determines the remaining entry.
The same two distributions result if we cyclically rotate the
roles, since rotation conjugates the product and preserves uniform
measure on each such set of triples. Write $\lambda$ for the
common no distribution after averaging over $i$.

Fix the three translating elements. The outer predicates restrict
$a$ and $b$ separately. The middle predicate has a nonnegative
decomposition into at most $K$ terms. Each term is at most one
because the matrix is Boolean. Apply (2) to each term with the
outer predicates included and average over the translations.
The leaf has $\mu$-mass at most $4/3$ times its $\lambda$-mass
plus $K2^{-\gamma n}$. Rotate the roles separately at each leaf
to use its cheapest side. **The no distribution stays the same.**
This is what allows a sum over the common partition. For each
program the boxes are disjoint and number at most $2^C$.
Average over programs and use the error bound under $\lambda$.
This proves (1).

### A tolerant version

For a leaf's chosen side one can also use a matrix of nonnegative
rank at most $K$, entries between zero and one, approximating
each translated test. It suffices that the mean absolute errors
under $\nu_0,\nu_1$, also averaged over the translating elements,
are at most $\delta_0,\delta_1$. Multiply by the outer indicators
as before. The right side of (1) increases by at most
$2^C(\delta_0+\tfrac43\delta_1)$ for the event admitting such
approximations. In particular, a uniform pointwise error
$2^{-C}/200$ still gives a positive constant probability of
simultaneous hardness. Constant-error approximation at each leaf
would need a different argument.

## TM59 · The parity obstruction on eight elements

Take $H$ to consist of triples of bits with product
$$
          (u,v,w)(a,b,c)=(u+a,v+b,w+c+va).
$$
The cross term is bilinear, which gives associativity. The identity
is zero and the inverse adds $uv$ to the third bit. Choose
$p=(0,1,0)$ and $q=(1,0,0)$. They do not commute, but
$q^b p^{-a}=(b,a,0)$ on one coordinate. Left and right
translations by fixed elements are affine maps of the three bits.

Consequently each local parity query on $sQ(b)P(a)^{-1}t^{-1}$
has the form of a parity on $a$ plus a parity on $b$ plus a
constant. If membership in $B$ is decided by a depth-$k$ parity
decision tree, the two holders of $a,b$ can simulate the tree with
at most $2k$ communicated bits. This gives $R(B)\le 2^{2k}$.
A union of paths in such a tree is handled by the same protocol.

For a party whose replies are affine functions of its input
conditional on the transcript, the leaf predicate is a conjunction
of at most $C$ parity tests, plus at most one if it makes the
final decision by a parity. This includes arbitrary adaptive
selection of the next parity. Even if **at each accepting leaf**
a different party has a test of depth at most $k$, (1) implies
$$
                         C+2k\ge\gamma n-O(1).
$$
In particular one affine-reply party already forces $C=\Omega(n)$,
counting its final answer if applicable. The elementary upper bound
is linear by sending inputs. Affine restrictions on the local
computation are essential to this corollary. The rank theorem
itself makes no such assumption.

## TM60 · The rectangle estimate used above

Here are details to make the constants and the loss per term
explicit. This is the standard entropy proof of the high-error
[Razborov bound as sharpened by Braun et al.](https://www.dsteurer.org/paper/approxlp/).
Take $m=\lfloor(n+1)/4\rfloor$, use $4m-1$ coordinates and pad
the rest with zeros. Choose a uniform ordered partition into
$U,V,\{i\}$ of sizes $2m-1,2m-1,1$. Independently choose a
uniform $m$-subset of $U+i$ and one of $V+i$, conditioning on
both excluding $i$ for $\nu_0$ or both including it for $\nu_1$.

For a rectangle with sides $\mathcal A,\mathcal B$, let $a_0,a_1$
be the conditional densities on the first side for exclusion and
inclusion of $i$, and $b_0,b_1$ analogously. Thus
$\nu_j(T)=\mathbb E a_j b_j$. Fix $W=U+i$ so $b_0$ is fixed
and $i$ is uniform in $W$. Write $\alpha=(a_0+a_1)/2$ for the
density in all $m$-subsets of $W$. It is fixed and
$\mathbb E_i a_0=\alpha$. For positive density let $\pi_i$
be the inclusion probability of $i$ in a uniform member of the
restricted first family. Then $a_1=2\alpha\pi_i$ and
$a_0=2\alpha(1-\pi_i)$.

Call the first side bad if $a_1<0.9a_0$. Then $\pi_i<9/19$.
If $\alpha\ge2^{-\eta m}$, entropy subadditivity and the central
binomial lower bound give
$$
 \sum_{i\in W}(1-H_2(\pi_i))
       \le 2m-\log_2\left(\alpha\binom{2m}{m}\right)
       \le \eta m+\log_2(2m+1).
$$
Each bad index contributes at least $1-H_2(9/19)>0$.
Choose a sufficiently small constant $\eta>0$ and take $m$
large enough that at most $1/100$ of the indices are bad.
Since $a_0\le2\alpha$, their expected contribution to $a_0b_0$
is at most $0.02\alpha b_0$. For density below threshold charge
the entire conditional mean to $2^{-\eta m}$. Repeat on the
second side. On good partitions $a_1b_1\ge0.81a_0b_0$.
Thus
$$
 \nu_1(T)\ge0.81(0.96\nu_0(T)-2\cdot2^{-\eta m}).
$$
Since $0.81\cdot0.96>3/4$, this gives (2) for some absolute
$\gamma>0$. The construction, entropy estimate and rotation
use exactly the same distributions for every leaf.

[Checks](check_split_factor.py) · [Open question TM57](group-powers.md#tm57--what-is-missing-from-a-box-decomposition)

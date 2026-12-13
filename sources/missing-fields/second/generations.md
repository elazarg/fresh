# Prescribing all possible numbers of generations

Start with one ancestor. Each individual independently has a positive
bounded number of children. The offspring law is common within a generation
and may change between generations. If $P$ and $Q$ are successive offspring
probability generating polynomials, conditioning on the first family gives
$P(Q(z))$ for the final population. We observe just that final law.

Discard the identity $z$. A law is **atomic** if it cannot be split into
two nonidentity laws. A history is an ordered factorization into atomic
laws. The question is how much ambiguity survives this irreducibility
requirement.

**BR2 · Realization theorem.** Prescribe any finite nonempty **multiset**
of integers at least two. There is a rational final law whose complete
list of history lengths is precisely that multiset. Every stage of every
history, and the final law itself, assigns positive probability to **every**
size from one to its degree. Competitors may have arbitrary real
probabilities and missing sizes.

For example we can require exactly one two-generation explanation, two
different three-generation explanations, one five-generation explanation
and no others. The use of a multiset counts different ordered lists of
laws. The restriction on lengths is necessary for a nonidentity law with
multiple histories, since a length-one history means the law itself is atomic.
Degrees multiply, bounding every length by $\log_2\deg P$.

[Realization problems](https://www.sciencedirect.com/science/article/pii/S0022314X09000237)
are familiar in factorization theory. [Ritt's first theorem](https://doi.org/10.1112/S0024610700001046)
gives equal complete lengths for ordinary complex polynomial composition.
Here a signed intermediate polynomial can be absorbed in several different
ways. We encode exactly which absorptions are allowed.

## 1. Turn an ordering into signs of coefficients

Choose distinct heights $h_0,\ldots,h_m$ that permute $0,\ldots,m$,
with $h_0=0$ and $h_m=m$. Let $a=1/3$. For $1\le i\le m$ take

$$
q_i=\delta a^{i+1}(h_i-h_{i-1}),\qquad
F_i(z)=az+q_i z^2+(a-q_i)z^3+az^4
$$

with sufficiently small rational $\delta>0$. These **signed** polynomials
all fix zero and one. Write $P_{ij}=F_{i+1}\circ\cdots\circ F_j$ for
$0\le i<j\le m$.

**Claim.** $P_{ij}$ is an offspring law exactly when $h_i<h_j$.

For a polynomial $U$ fixing zero with positive linear coefficient put
$r(U)=[z^2]U/[z]U$. Direct expansion gives

$$
r(U\circ V)=r(V)+V'(0)r(U),\qquad
r(P_{ij})=\sum_{k=i+1}^j a^{j-k}q_k/a
        =\delta a^j(h_j-h_i).
$$

Every other positive degree has strictly positive coefficient for
sufficiently small $\delta$. At zero all factors equal
$W=(z+z^3+z^4)/3$. Its iterates of degree $D$ have support
$\{1\}\cup[3,D]$ in integer degrees. Indeed if $Q$ has this support,
$Q^s$ has support $\{s\}\cup[s+2,sD]$ by adding $s$ copies of
$\{0\}\cup[2,D-1]$ and shifting by $s$. The intervals from different
positive numbers of nonzero summands meet or touch since $D\ge4$.
Now take the union for $s=1,3,4$. Continuity applies simultaneously to
the finitely many coefficients of all intervals. This proves the claim
including full support.

## 2. Prove there are no other cuts

Each $F_i$ is indecomposable over the complex numbers for small $\delta$.
For $W/a=z^4+z^3+z$, a decomposition would have to be $R^2+bR$ with
$R=z^2+cz$ after normalizing the inner quadratic. Matching the cubic
and quadratic gives $c=1/2$, $b=-1/4$, contradicting the linear term.
The forced coefficients depend continuously on the quartic, so the
contradiction persists. All smallness conditions in this proof are
effective. Halve $\delta$ from one until the interval signs and quartic
comparisons pass.

Here is why even a competitor with different degrees must respect those
quartics. Normalize a polynomial right factor of degree $d$ of $P=P_{0m}$
to be monic with constant zero. With $N=\deg P$, its value $R$ is
determined by the expansion at infinity

$$
(P/\operatorname{lc}P)^{d/N}=R+\text{constant}+O(1/R).
$$

Take the branch with leading coefficient one and keep just the positive
powers of $z$. The formula follows by expanding in $R$ since $P$ is
a polynomial in $R$. If right factors of degrees $d_1\mid d_2$ exist,
the larger is a polynomial in the smaller. Expand the series for $d_2$
in the smaller factor, starting with the integral power $d_2/d_1$.
Discarding nonpositive powers of $z$ leaves a polynomial in that factor.

All right-factor degrees divide $4^m$. A degree strictly between two
successive powers of four would therefore refine the two corresponding
suffixes, by the divisibility argument. Cancelling their common inner
suffix gives a quadratic decomposition of the intervening quartic,
already excluded. For each remaining degree the unique right factor
normalized to fix zero and one is the displayed suffix. Indeed monic
normalization left only a scaling to fix. Thus all stages in any
history are intervals $P_{ij}$ by cancellation. This argument does
not require the factors of a competing history to be rational.

## 3. Prescribe the histories

Use the partial order $i\prec j$ when $i<j$ and $h_i<h_j$. A legal
factorization is precisely a chain from $0$ to $m$. A step is atomic
exactly when no intermediate index can be inserted. Thus the histories
are in bijection with maximal chains, with length counted in edges.

For each requested length $\ell$ make a run of $\ell-1$ interior indices.
Give each run increasing consecutive heights, with all heights of each
run larger than all heights in subsequent runs. Add the two endpoints,
so $m=1+\sum(\ell-1)$. Different runs are incomparable. A maximal
chain traverses exactly one whole run. This proves the theorem.

For lengths $2,3,5$ use heights

$$
0,\quad 7,\quad 5,6,\quad 1,2,3,4,\quad 8 .
$$

The construction has degree $4^8$. The [exact check](check.py) also
gives a degree-2048 example with these lengths using two signed octics.
The [first construction](gaps.md) is more economical for two lengths.

## BR3 · How much offspring support is necessary?

**Update.** The [divisor construction](cost.md) solves the two-stage
cost question below. A [separate extension](extension.md) adds compulsory
generations without changing the multiplicities.

Let $D(L)$ be the least possible maximum final population for a rational
full-support law with history multiset $L$, requiring full support in
all histories. We have $2^{\max L}\le D(L)\le4^{1+\sum_{\ell\in L}(\ell-1)}$.
For $L=\{2,n+2\}$ the [smaller construction](gaps.md) is within a
factor eight of the lower bound. For $r$ histories all of length two,
is exponential growth in $r$ necessary? For degrees restricted to powers
of two it is, since a right factor is unique at each degree. Without that
restriction the divisor count still has to be at least $r+2$, but a degree
with many distinct prime factors has many more divisors available.

[Survey](README.md)

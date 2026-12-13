# How many hidden directions can be freely rearranged?

[Snapshot model](local-marginals.md) · [Checks](check_exchangeable.py)

In [ER76](local-marginals.md#er76--one-operation-per-tick-suffices-for-the-order)
the register can swap consecutive parity directions. With more
hidden coordinates there are far more legal directions. Could we
lay these out on a much longer path and use the same algorithm?

Consider $w$ physical bits with **every** set of $w-r$ bits uniform
at each fixed prefix and program. A legal state law has density
$1+f$ relative to uniform measure, where $f$ is a balanced sign
on the cube. As in ER74 it has the form $f=F_0 g$ with $F_0$ the
full parity and $g$ a sign of Fourier degree at most $r-1$.

Choose a family $f_1,\ldots,f_d$ of legal directions, distinct
even up to sign. Suppose for every permutation $\pi$ of the
indices, a permutation of the **physical states** implements
$f_i\mapsto s_i f_{\pi(i)}$ simultaneously, for some signs
$s_i$ depending on the implementation. Call this family
exchangeable up to signs. Implementing each adjacent swap up to
signs suffices by composition. It is fine if some of the
implementations never occur on a particular run.

* For each fixed $r$, necessarily $d=O_r(w)$.
* For three hidden coordinates $d\le w+\tfrac12\log_2 w+O(1)$.
* For programs starting on a direction and acting by signed
  permutations on such a fixed family, the best guaranteed
  prediction bias with three hidden coordinates is asymptotic
  to $w/n$ when $w\to\infty$ and $w^3=o(n)$.

The restriction is significant. A program might change the
family over time or use a much smaller group of permutations.
This argument limits the scope of the swap construction.

## ER81 · Orbit size from a snapshot

All off-diagonal correlations have common absolute value
$\rho$. If $\rho=0$, multiply the $f_i$ by any chosen signs.
For $\rho>0$ and $d\ge3$, the product of the signs of the
three correlations in a triangle is invariant under changing
representatives, hence common to every triangle. Choose signs
so that the correlations incident to vertex one all have this
common sign. So do all the others by the triangle rule.
Write $\gamma=\pm\rho$ for the resulting signed correlation.
A negative value requires $1+(d-1)\gamma\ge0$ by the squared
norm of the sum.

For nonzero correlation every implementation now has all its
signs equal, by preserving pairwise inner products. Adjoin the
negative of every evaluation vector $(f_i(x))_i$. The resulting
set is invariant under ordinary index permutations and contains
at most $2^{w+1}$ vectors.

There is a subtlety when $\rho=0$. Signs can then differ across
indices. If the kernel of the signed action on indices contains
a nonconstant sign change, conjugate it by the permutation
exchanging a positive and a negative index and multiply the
two changes. This gives a flip of just two signs, hence every
even sign change. Its orbit alone gives $w\ge d-1$.
Otherwise the kernel consists only of global signs, possibly
just the identity. In an implementation of a transposition,
the signs at all untouched indices are equal for $d\ge5$.
Indeed conjugating by any permutation fixing the swapped pair
changes the signs on the untouched indices only by permuting
them, and the result differs from the original by a global
sign. Exchange just two untouched indices, leaving a third
untouched, to see that the signs are equal. The two swapped
signs also agree by squaring the transposition. In the action
enlarged by global negation choose each adjacent swap with its
untouched signs positive. Reorient the $f_i$ successively along
the path so the two signs at each adjacent swap are positive
as well. Thus again the enlarged evaluation set is invariant
under ordinary index permutations. Smaller $d$ costs only a
constant.

For every two indices the probability of disagreement is at
least $2^{1-r}$. Indeed $g_i-g_j$ is a nonzero polynomial of
degree at most $r-1$. Fix a highest-degree monomial and assign
all variables outside it arbitrarily. Its coefficient survives,
so at least one assignment inside gives a nonzero value.
Let $h$ be the number of negative coordinates of an evaluation
vector. Some vector has

$$
 h(d-h)\ge \binom d2 2^{1-r}
$$

by averaging over states. Put $k=\min(h,d-h)$. Then
$k\ge(d-1)2^{-r}$, and its orbit has size
$\binom dk\ge(d/k)^k\ge2^k$. In particular
$d\le 1+2^r(w+1)$, also covering the small cases.

## ER82 · Three hidden coordinates

A quadratic sign on the cube has either a single Walsh
coefficient of magnitude one or four of magnitude $1/2$.
A mixed second difference divided by four gives each degree-two
coefficient as a multiple of $1/2$. First differences divided by
two then give the same for linear coefficients, and evaluation at
all ones gives it for the constant term. Apply Parseval. In the
four-term case the four frequency sets have empty symmetric
difference. Indeed in the square, the cross term from any two
must cancel against another pair with the same symmetric
difference, which has to use the remaining two. Thus the
support is a translate of a binary plane of dimension two.

Assume $d$ large. Any negative common correlation is impossible,
since it has magnitude at least $1/4$. Every two directions
disagree with probability at least $1/4$ by ER81. Thus the
possibilities for $\gamma$ are $0,1/4,1/2$.

**Zero correlation.** The expected square of the coordinate
sum is $d$. There is an evaluation with $|d-2h|\le\sqrt d$.
By Stirling's formula its permutation orbit has at least
$c 2^d/\sqrt d$ elements for an absolute $c>0$. Compare with
$2^{w+1}$ from ER81, using its linear bound on $d$ to obtain
the claimed estimate. The even-sign kernel case already has
$w\ge d-1$.

**Correlation one half.** At most one direction has a single
Walsh frequency after removing $F_0$. Among the remaining
four-term supports, equal supports cannot give correlation
one half. That would require one differing coefficient sign,
whereas the product of the four signs is always negative by
the cancellation in the square. Two different planes intersect
in at most two points, so each pair shares exactly two frequencies,
with identical signs there.

Choose one support. Among its six frequency pairs some pair is
shared with at least four other supports for large $d$. These
supports are disjoint outside that pair. Any other support must
also contain the pair or it could not meet each of the four in
two points. On exactly half the cube the two common terms
cancel. On this half each direction is a single signed character
times $F_0$, because the remaining two terms must agree. These
characters are pairwise orthogonal on this half. The two
remaining frequencies in each support differ by the same vector
as the common pair, so distinct remaining pairs give distinct
characters even after imposing the cancellation equation.
Averaging on this half gives a vector whose coordinate sum
has magnitude at most $\sqrt d+1$, allowing the exceptional
singleton. Apply the same orbit estimate.

**Correlation one quarter.** We show this case has $d<w$
for sufficiently large $d$. All supports have size four and
any pair meets in one point with the same sign. There is a
common frequency $A$ for large $d$. Fix one support and find
five others meeting it at the same frequency. Outside that
frequency these five are disjoint, so every four-term support
has to contain it.

Factor out the common signed character and $F_0$. The resulting
signs $h_i$ all have constant coefficient $1/2$ and support a
linear plane $V_i$ over the binary field. The planes intersect
pairwise only at zero. Every vector of a plane has weight at
most four, since it is the difference between two frequency
sets of size at most two. Moreover **at least two** nonzero
vectors in each plane have weight at most two. Otherwise two
other frequencies $B,C$ would both differ from $A$ in at least
three positions. They are then disjoint from $A$. If $|A|=2$,
$A\mathbin\triangle B\mathbin\triangle C$ has size at least
three. For $|A|=1$ both $B,C$ are pairs, with the same conclusion.
Either contradicts the fourth frequency being of size at most
two.

Take two such vectors per plane. Regard each as an edge on
$w+1$ vertices, adjoining a dummy vertex for singleton sets.
All $2d$ edges are distinct. If $d\ge w$ the graph contains a
cycle of length at most $L=2\lceil\log_2(w+1)\rceil+1$.
Indeed iteratively remove vertices of degree at most two.
Emptying the graph would remove at most $2(w+1)-3$ edges.
In the remaining graph minimum degree three forces a short cycle
by breadth-first expansion, since a cycle-free ball grows at
least by doubling new vertices at each distance.

The cycle sums to zero over the binary field. Group edges in
the same plane, noting that two distinct edges still have nonzero
sum. Take a minimal dependent collection of at most $L$ planes,
where dependence means choosing a nonzero vector from each with
sum zero. For $t$ planes in this collection expand
$\mathbb E\prod h_i$. The all-zero choice contributes $2^{-t}$.
The other zero-sum choices number $2^b-1$ for some $b\ge1$,
being the nonzero kernel of the sum map from the direct product
of the planes. Each contributes $\pm2^{-t}$. Their sum cannot
vanish.

If $t$ is odd, adjoin a plane disjoint from the span of these
planes to obtain an even product with the same discrepancy
scaled by $1/2$. Also choose an independent collection of
that same even size from scratch. Such choices exist by a
greedy count. After at most $L$ planes their span uses at most
$4L$ coordinates, by taking the two light basis vectors per
plane. A new plane meeting the span nontrivially must supply a
nonzero vector of weight at most four on those coordinates.
These vectors cannot recur among planes, so only $O(L^4)$
planes are excluded and $d\ge w$ eventually exceeds this count.
The independent collection gives expectation exactly $2^{-t'}$
for its size $t'$. Two even products of the same size now have
different expectations. This contradicts exchangeability,
since the common signed character and all global sign changes
cancel in even products.

## ER83 · A cost bound for arbitrary schedules on the family

Start with density $1\pm f_i$. Every physical update must
permute the chosen family up to signs. As in ER74 on fair inputs
we can represent the mean density deviation by coefficients $p$
of norm $\|p\|_1\le1$, initially a signed unit vector. At a tick
the two signed permutation images $a,b$ average to the new vector.
The optimal mean signed score is
$G=\tfrac12\mathbb E|\sum_i(a_i-b_i)f_i|$.

For $\gamma=0$ the [ER75 rank argument](local-marginals.md#er75--a-bound-independent-of-the-number-of-physical-bits)
uses only pairwise orthogonality and sign-valuedness. Taking
$L=d$ gives total bias at most $d$. More generally the same
rank drop pays $\|a-b\|_1/4$ for any signed permutations. In
the level calculation each of the $c$ cancellations contributes
$1/2$ and each of the $h$ support exchanges contributes $1/2$,
both covered by formula (2) there.

For nonzero correlation the two signed permutations have one
global sign each. Thus $\sum a_i=\sum b_i$ except possibly at
one tick. At the first disagreement of signs the mean coefficient
sum becomes zero and stays zero. Whenever the sums agree, pair
positive and negative mass in $a-b$. Each unit moved from
index $i$ to $j$ contributes at most
$\tfrac12\mathbb E|f_i-f_j|=(1-\gamma)/2$. Hence

$$
 G\le (1-\gamma)\|a-b\|_1/4 .
$$

The exceptional tick costs at most one. Telescoping and then
averaging over the program gives an upper bound of
$(1-\gamma)d+1$ on $n$ times the guaranteed bias.
For $d=1$ the two-state bound applies directly.

Together these arguments give $O_r(w/n)$ for every fixed $r$.
At $r=3$ the bound is $(w+\tfrac12\log_2 w+O(1))/n$.
[ER76](local-marginals.md#er76--one-operation-per-tick-suffices-for-the-order)
uses $w$ independent directions admitting arbitrary signed
permutations, attaining $(1-o(1))w/n$ for $w^3=o(n)$.
In particular a superlinear improvement in total gain at
fixed $r$ would require a different use of the legal families.

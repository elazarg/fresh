# How expensive is it to decide whether the bound is attained?

**DT25.** For explicit finite unit-probe tables of combined bit
length $N$, [DT24](attainment.md) can be decided in deterministic
time $2^{\mathrm{poly}(N)}$. In the affirmative case there exists
an attaining client with at most $2^{2^{\mathrm{poly}(N)}}$
external unit probes. The second bound counts probes, not the
size of an explicit truth table over all external inputs.
Both are upper bounds. The direct SMT implementation makes
no running-time guarantee.

## Avoiding a search through supports

An apparent obstacle is that one might have to guess a subset of
the already exponentially many terminal histories, and then guess
which inequalities are tight. Here is the useful structure of
this particular problem.

Start with a rational polyhedron and a finite list of additional
conditions

$$
a_i(x)=0\ \Longrightarrow\ b_i(x)\ge0,
\qquad a_i(x)\ge0\ \text{on the polyhedron},
$$

where the functions are affine. Check feasibility of the
polyhedron. If it is empty reject. Otherwise find the guards
$a_i$ identically zero on it. Impose their conclusions, remove
these implications and repeat. If none are forced, accept.
Indeed for each remaining guard take a point making it positive.
Their average makes them all positive simultaneously. With no
guards any feasible point works.

This uses polynomially many ordinary rational linear programs
in the expanded description. Positivity can be checked by
maximizing $u$ with $0\le u\le1$ and $u\le a_i(x)$. The
[polynomial bit complexity of rational linear programming](https://www2.isye.gatech.edu/~nemirovs/OPTITR2024.pdf#page=464)
gives a polynomial time bound and witnesses with polynomial
bit length. Each imposed constraint comes from the original
list. Averaging polynomially many rational witnesses preserves
a polynomial bit bound.

## Applying the elimination

Use the [history recursion](attainment.md#executable-version).
There are at most $(1+ma)^{m+1}$ histories for $m$ probes of
maximum arity $a$, and at most $2^{|X_B|}$ possible target sets.
For each pair of history and set we need a bounded number of
variables per next probe, reply or verification sign. The
[price LP](private-coins.md#computing-the-price-without-listing-all-simulators)
likewise has at most singly exponential size. This gives the
rational value $d$ with singly exponential bit length.

Use the following translations for the attainment recursion.

* A stop mass of zero forces its fee mass to be zero.
* To impose $(x,x')\le_{\rm lex}(y,y')$, impose $y-x\ge0$
  and require $y'-x'\ge0$ when $y-x=0$.
* To impose that comparison only if an impossible-input mass
  $b$ vanishes, replace $y$ by $y+u$ with fresh $u\ge0$ and
  require $u=0$ when $b=0$. When $b>0$ choose $u$ large enough
  for strict inequality. The guard $b$ is the sum of incoming
  masses on the remaining inputs inconsistent with the replies.

Each is of the required form. Therefore the entire expanded
system can be solved in polynomial time in its size. In
particular the apparent second exponential for guessing sets
of zero probabilities is unnecessary.

## From a rational point to a finite menu

Put $S=2^{\mathrm{poly}(N)}$, increasing the polynomial
whenever needed. There are at most $S$ flow entries, each
of at most $S$ bits. Their common denominator has at most
$S$ bits by taking a product. In [equation (5)](attainment.md#decision-rule)
each pure strategy score is a sum over at most $S$ pairs
of a row and a history. Its coefficients and the threshold
ratios for choosing $L$ have at most $S$ bits uniformly, even
if the number of strategies is much larger. Thus $L$ and
the masses of both signs also have descriptions of at most
$S$ bits.

Divide the flows by each positive root mass and clear a
common denominator $D$ across all these conditional flows.
It too has at most $S$ bits. For each such root input use
$D$ policy labels. At each history partition its incoming
labels into the two stopping signs and the outgoing
questions, in the indicated integer counts. Give **the same**
labels of a question to every reply child. Each label
therefore describes a deterministic policy on every path it
can reach. This constructs the lists in DT24 without taking
a denominator per possible pure policy.

For the hard distribution in that proof it suffices to use
a uniform cyclic shift of a list. Any root chosen before
seeing its contents has a uniform index. Put the tags at
zero and use one independent fair routing bit per depth,
shared by all nodes at that depth. The full legal domain
still allows arbitrary permutations, tags and routing bits.
Only the hard distribution is being reduced. At the first
jump over a depth, its routing bit is still unseen and fair.
Following a single path reveals no information about another
policy. The least positive atom of this distribution is at
least the smallest positive prior mass divided by $D2^m$.
The packet price $W$ required in DT24 can consequently be
chosen with at most $S$ bits.

Each root needs at most singly exponentially many packet
addresses, each implemented by $W$ shares. The ordinary string
has length $m+2L$. Thus the total external menu has size at
most $2^S$ as claimed. $\square$

## How much of the blowup is necessary?

[DT26](accessibility.md) gives devices with $O(n)$ probes
and $O(n)$ rows for which every attaining client has expected
cost exponential in $n$. The lower bound is superpolynomial
in the dense table bit length. [DT27](forced-law.md)
narrows the minimum budget to an interval of length $35/8$.
[DT28](accessibility.md#what-grows-exponentially) asks
whether exponential growth in the full dense bit length is
possible.

# Flat space without mentioning flat space

[FLAT](FLAT.md#a-positive-characterization-at-rest) recognizes flat $d$-space at rest by
Halve, and by comparing all histories on at most $d+2$ chains with those of flat space. That
is an infinite list, and it is taken from the answer. Here it is replaced by one more law
and two finite tests.

**With everything at rest, flat space with three dimensions is where**

1. **any two experiments can share two places** (Share),
2. **there is always a place half way** (Halve),
3. **four places can be nearly equally far apart, and five cannot.**

For $d$ dimensions the numbers are $d+1$ and $d+2$. Without Halve there is a short list of
other worlds. Share says at once that no place, no direction and no size is special. It is
what Helmholtz asked of rigid bodies in 1868, asked here of experiments. No body, ruler or
clock is needed to state it.

**Follow-ups.** The distinction between places and events leads to two answers.

- [Any time](ANYTIME.md) cannot replace rest even with every signal arriving.
  [Any time plus Spread](SPREAD.md#statements) can. This gives a recognition
  theorem stated entirely in terms of finite histories.
- For free motion on a line, [three tests of which pairs a listener can
  hear](LINE.md) suffice with the six laws, Share events and Regroup.

## The law

Histories, chains and worlds are those of [LAWS](LAWS.md#setting). Two chains are **seen
apart** in a history if some event of one and some event of the other miss each other in
both directions. At rest they are then at different places.

**Share.** Let $P$ and $Q$ be histories of $\mathcal H$. Choose in each an ordered pair
of chains that are seen apart. Then some history of $\mathcal H$ holds both $P$ and $Q$
such that the chosen pairs are **the same two chains**. The events of $P$ and $Q$ on
them may be mixed in any way.

In words: two people who did one experiment together could also have done the other. In flat
space this is true, since one placement can be moved, turned and scaled until its two chosen
places are those of the other. Times are scaled with it, and one experiment starts at a time
that avoids ties.

- Two is the most. If three places could be shared, one experiment could need a triangle
  that is nearly equilateral and the other a flat one.
- It fails on a sphere and in hyperbolic space, where experiments can see size, and in a
  plane with another norm, where they can see direction.

**Crowd.** Let $N\ge2$ and let $c=p/q>1$. The list $E_N(c)$ has the finitely many histories
on $N$ chains that show, by [comparing walks](FLAT.md#zoom-at-rest), that $q$ round
trips between any two of the places take less time than $p$ round trips between any other
two. The length of the walks is fixed by $p$ and $q$. The list contains a history for
every way in which the marks of the walks can be sorted. So some history of the list occurs
exactly when some $N$ places have all their round trips within the factor $c$ of each
other. For $N=2$ take two chains that are seen apart.

## Statements

Worlds have constant finite delays, possibly directed, which obey the relay inequality.

**Theorem 1.** For each $d\ge1$ there is $c>1$ such that the histories of a world are those
of stationary flat $d$-space exactly when it obeys Share and Halve, some history of
$E_{d+1}(c)$ occurs, and none of $E_{d+2}(c)$ does.

For $d=1$ any $c<2$ will do, and for $d=2$ any $c<\sqrt2$, because four points of a plane
always have an angle of at least 90 degrees among them. In three dimensions
take **$c=5/4$**. The exact threshold for five sites is $\sqrt{12/7}$ by the
[Schütte bound in ANYTIME](ANYTIME.md#what-the-crowd-sees). The comparison
checker also exercises $4/3$, which would already admit five Euclidean sites.

**Theorem 2 (without Halve).** Let a world obey Share, and let some $E_N(c)$ be entirely
absent. Then, up to clock settings and scale, its histories are those of one of the
following.

| World | Delays |
|---|---|
| one place | |
| $n\ge2$ places | all equal |
| nested clusters | each cluster has $n\ge2$ parts, the next size is always $b>1$ times larger, without a smallest or a largest |
| $\mathbb R^n$ | $\lvert x-y\rvert^{\alpha}$ with $0<\alpha\le1$ |

All of these obey Share.

**Corollary 3.** Such a world has no loop that is faster one way. Directed delays differ
from symmetric ones only by the setting of the clocks.

**Each condition is needed.** This is for three dimensions. In every row the other conditions
hold.

| Left out | Another world |
|---|---|
| Share | space with a norm close to the usual one |
| Halve | delays $\lvert x-y\rvert^{\alpha}$ with $\alpha$ slightly below 1 |
| five places cannot | flat space with more dimensions, and stranger ones |
| four places can | flat space with fewer dimensions |

The stranger ones have infinitely many dimensions. The function space $L_p[0,1]$ obeys Halve
as every normed space does. It obeys Share because [its isometries take any unit vector as
close as we like to any other](https://arxiv.org/abs/math/0110202). For $p\ne2$ it is not
Euclidean. So the bound on the crowd does more than count dimensions. It rules out these
spaces.

## Proofs

Write $\rho_{ij}$ for half the round trip between $i$ and $j$, and $\beta_{ijk}$ for
half the difference between the two directions around a triangle. Up to clock settings they
determine the delays. By the relay inequality $\rho$ is a metric, apart from distinct lines
at distance zero, and

$$
|\beta_{ijk}|\le \rho_{ij}+\rho_{jk}-\rho_{ik}\quad\text{and its permutations, so}\quad
|\beta_{ijk}|\le 2\rho_{ij}.
$$

Let $\mathcal T$ be the set of all finite tables $(\rho,\beta)$ of the world, with positive
rescalings and limits. As in FLAT, a history can pin all entries of a table within any
error, relative to one positive distance. For $\beta$, compare a walk around
the triangle with its reverse, adding round trips on the reference pair to
one side and repeating the triangle as required. Use the same connecting
walks on both sides.

**Lemma 4 (gluing).** Let $S,T\in\mathcal T$ have the same positive distance between a
chosen pair of sites. Then a table of $\mathcal T$ contains both, with the chosen pairs
identified.

*Proof.* Take histories that pin $S$ and $T$ within $1/k$, relative to the chosen pair,
and that show the pair apart. Share gives a history with both. Its placement gives a table
that contains nearly $S$ and nearly $T$, with a common pair. All its distances are
bounded by the triangle inequality. Let $k$ grow and pass to a convergent subsequence.
$\square$

**A space made of all tables.** If all distances are zero there is one place. Otherwise
start with two points and glue on, one after the other, a dense set of the tables of
$\mathcal T$ at every pair of points obtained, each scaled to that pair. Under Halve also
add [midpoints](FLAT.md#a-positive-characterization-at-rest); that argument uses only round
trips. Let $M$ be the completion. Every finite part of $M$ is a table of $\mathcal T$.
Indeed, changing $x$ to $x'$ changes $\beta(x,y,z)$ by at most $4\rho(x,x')$ by the four-point
identity below and the bound on $\beta$. Thus the extra data extend to the
completion as well.

*Closed balls of $M$ are compact.* Otherwise there are infinitely many points with
distances between two positive bounds. Divide this range into finitely many intervals of
ratio less than $c$. By Ramsey's theorem infinitely many of the points have all distances
in one interval. Then $E_N(c)$ occurs for every $N$.

*All pairs look alike.* Let $x\ne y$ and $x'\ne y'$ be points of $M$, and let
$\lambda=\rho(x',y')/\rho(x,y)$. Every finite part of $M$ containing $x,y$ is a table. So
it has a copy at $x',y'$, scaled by $\lambda$, by the construction and compactness. By
compactness again there is one map $\varphi:M\to M$ with $x\mapsto x'$ and $y\mapsto y'$
that multiplies all $\rho$ and $\beta$ by $\lambda$. There is also such a map back. Their
composition embeds each closed ball around $x$ in itself without changing distances. The
ball is compact, so this is onto, and hence $\varphi$ is onto.

*The list.* So $M$ is a metric space in which any pair of points can be moved to any other
by a dilation, and it has a compact set with interior points. [Niemiec
(2025)](https://arxiv.org/abs/2501.03382) lists these spaces: they are those of Theorem 2.
His proof uses the classifications of Tits and Wang from the 1950s. The spaces with three
different points on a shortest path are exactly the $\mathbb R^n$ with $\alpha=1$. Halve
provides such points.

*No direction.* Take a map $g$ with $\lambda=1$ that exchanges $x$ and $y$. Let $B_R$
be the union of the balls of radius $R$ around $x$ and around $y$. It is mapped to
itself. The uniform measure of $M$ is preserved too. As $\beta(y,x,z)=-\beta(x,y,z)$, the
average of $\beta(x,y,z)$ over $z\in B_R$ equals its own negative. So it is zero. Now

$$
\beta(x,y,w)=\beta(x,y,z)+\beta(y,w,z)+\beta(w,x,z)\quad\text{for all }z.
$$

Average over $z$ in $B_R$. The first term gives zero. For the others the right set is a
different one, with $w$ in place of $x$ or $y$. But the sets differ by a part that
tends to zero relative to their size as $R$ grows, and the terms are bounded. So
$\beta=0$. In the finite and the nested worlds large sets are even equal.

*Conclusion.* Every history of the world occurs on a table of $\mathcal T$, hence in $M$.
Conversely each history in $M$ is strict, so it occurs on all tables near one of
$\mathcal T$. This proves Theorem 2 and Corollary 3. The converse part of Theorem 2 holds
because all pairs look alike in each world of the list.

*Theorem 1.* By compactness some $c>1$ is smaller than the ratio of the largest to the
smallest distance for any $d+2$ points of $\mathbb R^d$, and for any $d+1$ points of
$\mathbb R^{d-1}$. The world is $\mathbb R^n$ or one place. Equidistant points show that
$E_{n+1}(c)$ occurs. So $n\le d$ since $E_{d+2}(c)$ is absent, and $n\ge d$ since
$E_{d+1}(c)$ occurs. The other direction is clear. $\square$

## In motion: share two events

With free motion Share holds for a dull reason: the same people do one experiment after the
other. The law that says something is about events.

**Share events.** Let $P$ and $Q$ be histories with one event per chain. Choose two
events in each, so that both pairs are related or both are unrelated. Then some history
holds both with these events identified.

**Proposition 5.**

1. It holds in flat spacetime of every dimension.
2. It holds for the orders of dimension at most two, which are those of a line. For $k\ge3$
   it fails for the orders of dimension at most $k$.

*Proof.* *1.* Shifts, turns, Lorentz transformations and scaling carry any pair where one
event reaches the other to any other such pair, and any two unrelated events to any other
two. *2.* An order of dimension two is the intersection of two linear orders. Exchange them
in $Q$ if needed, and merge the first two and the last two. Now let $k\ge3$. Take
$a_1,\dots,a_k$ and $b_1,\dots,b_k$, where $a_i<b_j$ for $i\ne j$ and nothing else is
related. If it is the intersection of $k$ linear orders, each of them puts at most one
$a_i$ above its $b_i$, so $a_1$ is above $b_1$ in **exactly one**. Share $(a_1,b_1)$ with
$(b_1,a_1)$ in a copy. In the copy $a_1$ would be above $b_1$ in exactly $k-1$. $\square$

The orders of dimension at most $k$ are those of a space with $k-1$ dimensions in which
news spreads in the shape of a simplex. So the law tells such a space from flat space, where
it spreads in the shape of a ball. Whether it does so for every other convex shape is open
here.

By [FLAT](FLAT.md#putting-a-traveller-back-together), free motion in flat space is given by
its orders and Regroup. That leaves this question.

> Are the orders of flat spacetime those that obey the six laws, Share events, and a bound on dimension?

[LINE](LINE.md) answers this for one spatial dimension. Require one pair
graph (a path of two edges) and forbid two (a triangle and a branch with
three leaves), taking all partitions into chains. The two lists of a line
can then be reconstructed from listeners. The higher-dimensional question
in this form remains open. [COUNT](COUNT.md) characterizes the orders
in every dimension using a different law. It asks for extensions with
specified relations between the numbers of events in intervals.

At rest the matching statement is Theorem 1. The proof there needs that balls are compact.
For orders the symmetries that keep two related events in place form a compact group in flat
spacetime, but those that keep two unrelated events do not.

## What is new and what is not

- Known: geometry from free movement (Helmholtz 1868, Lie), the classification of spaces in
  which all pairs look alike (Wang 1952, Tits 1955), and its version with dilations
  ([Niemiec 2025](https://arxiv.org/abs/2501.03382)). All geometry in the proof is theirs.
  We have read the statements and part of the proof in Niemiec's paper, not all of it.
- Halve and the count of chains are from [FLAT](FLAT.md).
- Robb derived the geometry of flat spacetime in 1914 from axioms about "after" for all
  events. Here finite histories are given and the axioms are ways to extend them.
- Not found, after a brief search: Theorems 1 and 2 for finite histories, and Proposition 5.
- No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/share_check.py   # a few seconds
```

- The comparisons in $E_N(c)$ are possible for equal distances and impossible when the ratio
  reaches $c$, for $N=3,4,5$ and factors $5/4,4/3$, by solving the constraints exactly.
- Two experiments in the plane are made to share two places by an exact dilation, for 300
  random pairs, with all relations kept.
- On 4 and 5 equidistant places with all pairs alike, the only invariant table $\beta$ is
  zero. With just the places alike there are others.
- For $k=3$ all triples of linear orders that give the order in Proposition 5 put $a_1$
  above $b_1$ exactly once. All pairs of orders of dimension at most two on four events can
  share two events.

The checks do not touch the classification or the compactness arguments.

## Not settled

1. The question above for motion in two or more spatial dimensions.
2. Whether Share, Halve and the two crowd tests already rule out changes
   of table between meetings under [Spread](SPREAD.md#what-spread-alone-says),
   without also requiring Any time.
3. Which infinite-dimensional worlds obey Share and Halve. For exact symmetry of a separable
   normed space this is [Mazur's rotation problem](https://arxiv.org/abs/2012.08344), open
   since 1932.

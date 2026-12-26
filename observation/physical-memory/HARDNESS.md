# How hard is it to tell what is possible?

Given a program and an outcome, can some placement and motion of the parts produce it? On a
line this is NP-complete. In a plane or in space it is as hard as asking whether a system
of polynomial equations and inequalities has a real solution. So there is no short list of
patterns to check, and some possible outcomes need positions with exponentially many digits.

| Where the parts are | Is this outcome possible? | Source |
|---|---|---|
| at rest on a line | NP-complete | [two readers per triple](#two-readers-per-triple) |
| at rest in $\mathbb R^k$, $k\ge2$ | complete for the reals | [COMPLETE](COMPLETE.md#statements), from Peters |
| moving freely on a line | NP-complete. For a fully specified finite order, polynomial time | [two readers per triple](#two-readers-per-triple) |
| moving freely in a plane | complete for the reals | below, from Cardinal |
| moving freely in $\mathbb R^d$, $d\ge3$ | complete for the reals | below, new |
| moving on straight lines, $d\ge2$ | complete for the reals | the same proofs |

"Complete for the reals" means complete for the existential theory of the reals. This class
contains NP and lies inside polynomial space.

## Two readers per triple

**Theorem.** On a spatial line, deciding whether a program can return
specified values is NP-complete both at rest and with free motion.
Hardness holds with one write per bit, each writer doing just one write,
and each reader doing four reads. It still holds if each bit must stay
with its writer.

Reduce from [Betweenness, Opatrný 1979](https://doi.org/10.1137/0208008).
Given triples $(a,b,c)$ of distinct labels, find a single total order
in which $b$ is strictly between $a$ and $c$ for every triple.
Each label has its own bit, initially zero, and its own thread writing
one. For each triple add two new threads with these requested reads.

| Reader | First | Second | Third | Fourth |
|---|---|---|---|---|
| Left | $a=1$ | $b=0$ | $b=1$ | $c=0$ |
| Right | $c=1$ | $b=0$ | $b=1$ | $a=0$ |

The names do not prescribe where the readers are. There are $n+8m$
operations for $n$ labels and $m$ triples.

**From a run to an order.** Look at the three write **landings**.
The first reader hears of them in the order $a,b,c$, the second in
the order $c,b,a$. More precisely, for each pair one reader has seen
the first while still missing the second and the other has seen the
second while still missing the first. A landing causally before another
would be visible wherever the other was visible. Thus the three
landings are pairwise spacelike. This reasoning uses the order of
reads on each path and works for moving bits and readers.

In the two coordinates $t-x,t+x$ these three events are sorted in
opposite orders. A reader has heard exactly the landings below it in
both coordinates, hence an interval of the three in spatial order.
At the third read one reader has heard $a,b$ but not $c$, and the
other $c,b$ but not $a$. Both pairs must be consecutive, so $b$ is
in the middle. Sort **all** labels by the spatial positions of their
landings, breaking ties arbitrarily. A tie cannot occur within any
triple, so this one order works for all of them.

**From an order to a run.** Space the labels four units apart in that
order. Place each bit at its writer and write at time zero. Keep the
first reader at $a$. With $D=|a-b|$ in spatial distance, read at
$1,2,D+1,D+2$. The signal from $c$ takes at least $D+4$. Use the same
recipe from $c$ for the other reader. Everything stays at rest.

**Membership in NP.** At rest guess the spatial order of parts and
the sources and landing orders of writes. The remaining feasibility
test is linear, as in [COMPLETE](COMPLETE.md#what-follows). For free
motion use the polynomial-size pattern of a guessed execution
([PATTERNS, Lemma 7](PATTERNS.md#proofs)). Guess the two linear orders
of its events in the null coordinates. Check that their intersection
contains every required reach and chain order and no required miss.
Ranks in the two orders give a realization by interpolation. $\square$

This also gives NP-completeness for **partially specified** patterns
with one event per chain, even at two levels of constraints. Use one
signal per label and four listeners per triple. Among the three
signals require them to hear exactly $\{a\},\{a,b\},\{c\},\{c,b\}$,
respectively. All other pairs are left open. The same proof works.
With a *fully specified* order on a line the problem is instead
recognition of order dimension at most two. The choices about
unobserved pairs are where the difficulty enters.

## Finite orders

By [PATTERNS](PATTERNS.md#statements) an outcome is possible for free parts exactly when one
of finitely many finite orders occurs in flat spacetime. Conversely every finite order has a
program of polynomial size that returns all ones exactly where the order occurs. It gives
every element its own thread, and a thread that acts once need not move. So the central
question is: does this finite order occur among the events of flat spacetime with $d$ space
dimensions? Mathematicians call such orders $d$-sphere orders, because they are the orders of
balls in $\mathbb R^d$ under inclusion.

- $d=1$: these are the orders of dimension at most two, which can be recognized in polynomial
  time.
- $d=2$: circle orders. Cardinal (2024) proved that recognizing them is complete for the
  reals, even for orders with two layers.
- $d\ge3$: we found no statement.

**Theorem 1.** For every fixed $d\ge3$, deciding whether a finite order with two layers occurs
in flat spacetime with $d$ space dimensions is complete for the existential theory of the
reals.

The question is in the class, because it asks for real coordinates with polynomial inequalities.

## The reduction

**Start.** Let $S$ be a set of lists of $n$ signs. Are there $n$ half-spaces $H_1,\dots,H_n$
of $\mathbb R^{d-1}$ and a point $w_s$ for each $s\in S$ such that $w_s$ lies inside $H_i$
when $s_i=+$ and outside its closure when $s_i=-$? For every fixed dimension $d-1\ge2$ this is
complete for the reals (Tanenbaum, Goodrich and Scheinerman 1995; Kang and Müller 2012).

**The order.** Add to every list $s$ a last sign $s_{n+1}=+$. The early layer has two elements
$a,b$ and two elements $x_i^+,x_i^-$ for each $i\le n+1$. The late layer has four elements
$q_s^{uv}$ for each $s\in S$ and four elements $c^{uv}$, where $u,v$ are signs. The relations
are

* $a<q_s^{uv}$ and $a<c^{uv}$ when $u=+$, and $b<q_s^{uv}$ and $b<c^{uv}$ when $v=+$,
* $x_i^\pm<q_s^{uv}$ when $s_i=+$,
* $x_i^+<c^{uv}$ always, and $x_i^-<c^{uv}$ never.

**From the order to half-spaces.** Use the vectors in $\mathbb R^{d+3}$ and
[halving](TIDES.md#halving). For each $s$ a positive combination $Q_s$ of the four $q_s^{uv}$
is orthogonal to $A$ and $B$. The same holds for a combination $C$ of the $c^{uv}$. Both lie
in a space $L$ of dimension $d+1$. A positive combination $X_i$ of $x_i^+,x_i^-$ is orthogonal
to $C$. The sign of $X_i\cdot Q_s$ is still $s_i$. So $X_1,\dots,X_{n+1}$ give linear
functions on $L/\langle C\rangle$, which has dimension $d$. The function of $X_{n+1}$ is
positive on all $Q_s$. Scale the $Q_s$ so that its value is 1. They become points of a space
of dimension $d-1$, and $X_1,\dots,X_n$ become half-spaces there with the signs required. A
function that is constant there can be changed slightly first.

**From half-spaces to the order.** Let half-spaces and points in $\mathbb R^{d-1}$ be given.
Choose one more half-space that contains all the points. Choose a very large ball on one side
that contains none of the points and lies inside none of the half-spaces. Move and scale it to
the unit ball. Each half-space is now $\{w: n\cdot w>k\}$ with $|n|=1$ and $k>-1$, and every
point has $|w|>1$. Put

$$
a,b=(0,\pm1,0),\qquad c=(1,0,0),\qquad x=\Bigl(1-\tfrac1{1+k},\,0,\,\tfrac n{1+k}\Bigr),\qquad
q=\frac{(|w|^2+1,\ 0,\ 2w)}{|w|^2-1}
$$

in $\mathbb R\times\mathbb R\times\mathbb R^{d-1}$. A calculation shows:

* $a$ and $b$ have $c$ and every $q$ on their light cones,
* every $x$ has $c$ on its light cone, and $x$ is before $q$ when $n\cdot w>k$ and unrelated
  to it when $n\cdot w<k$,
* all other pairs in one layer are unrelated.

Replace $c$ and each $q$ by four events near it, on all sides of the cones of $a$ and $b$.
Replace each $x$ by two events near it, on both sides of the cone of $c$, at a distance that
is small and still large compared with the spread of the copies of $c$. The copies can be
taken in spacelike directions. This is the order. $\square$

The proof needs $d-1\ge2$, since on a line half-spaces are easy. So it does not cover
Cardinal's case.

**Digits.** Realizing $n$ half-spaces can require coordinates with a number of digits
exponential in $n$ (Kang and Müller). The first direction above is ordinary arithmetic, so
some orders with polynomially many events have the same property.

## What this says about laws

The [laws of flat space](AXIOMS.md) must be hard to apply, whatever their form. If P differs
from NP, no polynomial-time test tells whether a finite history is possible in a plane or in
space. The laws of [all worlds together](LAWS.md) are easy: a finite history is possible in
some world exactly when it has no contradiction in its order, which is quick to check. The
difficulty is the geometry of flat space.

## Checks

```
.venv/bin/python -B observation/physical-memory/hardness_check.py   # about 1 second
.venv/bin/python -B observation/physical-memory/between_check.py
```

For 60 random arrangements of 6 points and 5 half-spaces in $\mathbb R^2$, $\mathbb R^3$ and
$\mathbb R^4$ the events are computed. All relations are as stated, and halving brings back
the signs of the arrangement from the events.

The line checker uses exact linear real arithmetic for moving readers
and arbitrary landing events. It rules out every wrong middle and all
causal pairs in a single triple. On four labels, all 4,096 sets of
constraints agree with direct enumeration of orders and stationary
replay. Exactly 127 are possible.

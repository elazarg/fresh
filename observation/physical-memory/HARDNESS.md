# How hard is it to tell what is possible?

Given a program and an outcome, can some placement and motion of the parts produce it? On a
line this is a finite puzzle. In a plane or in space it is as hard as asking whether a system
of polynomial equations and inequalities has a real solution. So there is no short list of
patterns to check, and some possible outcomes need positions with exponentially many digits.

| Where the parts are | Is this outcome possible? | Source |
|---|---|---|
| at rest on a line | in NP. Hardness is not known | [COMPLETE](COMPLETE.md#statements) |
| at rest in $\mathbb R^k$, $k\ge2$ | complete for the reals | [COMPLETE](COMPLETE.md#statements), from Peters |
| moving freely on a line | in NP. For a given finite order, polynomial time | known, below |
| moving freely in a plane | complete for the reals | below, from Cardinal |
| moving freely in $\mathbb R^d$, $d\ge3$ | complete for the reals | below, new |
| moving on straight lines, $d\ge2$ | complete for the reals | the same proofs |

"Complete for the reals" means complete for the existential theory of the reals. This class
contains NP and lies inside polynomial space.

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
```

For 60 random arrangements of 6 points and 5 half-spaces in $\mathbb R^2$, $\mathbb R^3$ and
$\mathbb R^4$ the events are computed. All relations are as stated, and halving brings back
the signs of the arrangement from the events.

## Not settled

Whether possibility on a line is hard for NP, at rest or in motion.

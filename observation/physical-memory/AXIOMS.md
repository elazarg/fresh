# What may a law say?

[COUNT](COUNT.md) describes free motion in flat space without calling anyone still. Its law
counts events in larger experiments. This note asks how much that proves, and whether the
counting can go.

- **It can go.** For each dimension there is one sentence about "before" that holds in flat
  space, and every world where it holds allows exactly the experiments of flat space. It
  counts nothing and names nobody. The price is that it speaks about all events of the world
  at once, and no finite experiment sees that. The core is Robb's, from 1914.
- **A law that may count can describe almost anything.** Take any world whose experiments a
  program can list. It has a law of the same form as Count. So the existence of such a law
  says nothing special about flat space. What is special in COUNT is that the numbers mean
  something: they are volumes, and so elapsed times.
- **A law that may use new words can describe almost anything too.** "Still" in
  [STILL](STILL.md) is such a word.
- What is left is a question about short laws in plain words. It is stated at the end.

An **order** is a history with one mark on each chain, as in [STILL](STILL.md). It is finite
unless we say otherwise. With [Regroup](FLAT.md#putting-a-traveller-back-together) the
orders of a family determine its histories.

| A law may | Free motion in flat space |
|---|---|
| forbid finitely many patterns, next to the six laws and Zoom | [impossible](FLAT.md#sparse-obstructions) in every dimension |
| also use Share events and Regroup | [yes on a line](LINE.md), open in more dimensions |
| speak about all events of a world | yes, Theorem 1 |
| count events in larger experiments | [yes](COUNT.md), like every listable world |
| use new words, such as "still" | [yes](STILL.md), like every decidable world |

## One sentence about before and after

A **sentence** here is built from $x\ll y$ ("$x$ is before $y$"), "and", "or", "not",
"for all events" and "there is an event". It does not speak about sets of events or about
numbers.

**Theorem 1.** For each $d\ge1$ there is a sentence $\sigma_d$ such that

1. it holds for the events of flat spacetime with $d$ dimensions of space,
2. if it holds for some set of events with a relation $\ll$, the finite orders found there
   are exactly those of flat $d$-space.

*Proof for $d\ge2$.* We find the usual coordinates from $\ll$ alone. Everything below is
meant in flat spacetime.

*Light contact.* Write $x\to y$ if $x\ne y$, $x$ is not before $y$, and everything after
$y$ is after $x$. This says that a light signal from $x$ just makes it to $y$. Two
events are in contact if $x\to y$ or $y\to x$.

*Light rays.* If $x,y$ are in contact, the line through them consists of $x$, $y$ and
the events in contact with both. For if three null vectors add up to zero they are parallel.

*Null hyperplanes.* Take a light ray $\ell$ and an event $z$ outside. Let $p$ be on
$\ell$ and let $k$ be its direction. The events $p+sk$ in contact with $z$ solve
$(z-p)^2=2s\,k\cdot(z-p)$. If $k\cdot(z-p)\ne0$ there is one. Otherwise there is none,
because then $z-p$ is not null. So the null hyperplane that contains $\ell$ is $\ell$ with
the events that have no contact with it.

*Spacelike lines.* Let $x,y$ be unrelated and not in contact. **The line through them is the
intersection of all null hyperplanes that contain both.** The null vectors orthogonal to
$v=y-x$ span $v^\perp$, because $v^\perp$ is itself a Minkowski space and has at least two
dimensions. This is the only place where $d\ge2$ is needed.

*Planes and other lines.* Take three events, pairwise unrelated and not in contact, that are
not on a line. Their plane consists of the events on spacelike lines that meet two of the
sides, continued, in different events. For any event of a plane with a timelike direction
there are many such lines, because the spacelike directions in the plane form an open set.
Every plane of this sort is found in this way. Every line is the intersection of two such
planes, as spacetime has at least three dimensions.

*Numbers.* Now "on a line" can be expressed. Choose an event as origin and $d+1$ others as
unit points. Classical constructions with parallels define addition and multiplication on
the first axis, and the $d+1$ coordinates of every event.

The sentence $\sigma_d$ says that there are an origin and unit points such that, with these
definitions,

- the first axis is an ordered field, where $\ll$ is the order,
- every list of $d+1$ numbers belongs to exactly one event,
- $x\ll y$ exactly when $\Delta t>0$ and $\Delta t^2>\Delta x_1^2+\dots+\Delta x_d^2$.

It holds in flat spacetime. If it holds for some set of events, these are the points of
$F^{d+1}$ for an ordered field $F$, with the usual order. Let a finite order occur there.
That its points exist is a statement about finitely many polynomial inequalities. It stays
true in the real closure of $F$, and by Tarski's theorem it is true for real numbers.
Conversely, a finite order in flat space also occurs without contacts between unrelated
events, since we can shorten all times by a tiny factor. Then it occurs with rational
coordinates, and these are in $F$.

*Proof for $d=1$.* Now every event outside a light ray has contact with exactly one event of
it. The sentence says that there are two light rays $\ell,m$ through one event with the
following properties. Each is linearly ordered by $\to$, without gaps and without ends.
Every event outside $\ell$ has one contact with $\ell$. Call it the event's place on $\ell$,
and let events of $\ell$ be their own places. The same for $m$. Each pair of places
belongs to exactly one event. And $x\ll y$ holds exactly when both places of $x$ come
before those of $y$. So a model is a product of two dense linear orders, and its finite
orders are the intersections of two linear orders. These are the orders of a line. $\square$

So a family of histories is that of free motion in flat $d$-space exactly when it obeys
Regroup and its orders are those of some world with $\sigma_d$.

**What the sentence speaks about cannot be seen.** Light contact is a claim about all later
events. "On a line" is worse.

**Proposition 2.** Let $S$ be a finite set of events in flat spacetime with $d\ge1$. Three
distinct events on a non-null line can be moved off any line, together with the others, so that every
"before" and every light contact in $S$ stays as it is.

*Proof.* Use the map $X\mapsto(X+bX^2)/s(X)$ with $s(X)=1+2b\cdot X+b^2X^2$. It satisfies
$(X'-Y')^2=(X-Y)^2/(s(X)s(Y))$. For small $b$ the factor $s$ is positive on a ball
around $S$ and the map is close to the identity there, so it keeps the direction of time.
Translate one of the three events to zero first and write the others as
$tv$ and $uv$. The two image numerators are $t(v+tbv^2)$ and
$u(v+ubv^2)$. They are independent whenever $v^2\ne0$ and $b$ is
independent of $v$. $\square$

So no finite experiment certifies that three events lie on a timelike or
spacelike line, even with exact light contacts. Null lines are the exception.
Three distinct events in pairwise light contact necessarily lie on one light ray.

## A law that may count

**Proposition 3.** Let $\mathcal H$ be a nonempty family that obeys the [six
laws](LAWS.md#the-laws), and suppose that a program lists its orders. There is a program
$V$ that always answers yes or no, such that a nonempty family has exactly the orders of
$\mathcal H$ if and only if it obeys Order, Forget and

> for each allowed order $P$ and each $k$ there is an allowed order $Q$ containing $P$ such
> that $V$ accepts $P$, $Q$ and $k$.

*Proof.* Let $V$ accept if $Q$ contains the first $k$ orders of the list, and $P$ is
among the first $n$, where $n$ is the number of events of $Q$ outside $P$.

If a family obeys this law, every $P$ in it is on the list, so it is in $\mathcal H$. And
it contains every order of the list by Forget, starting from any $P$ and a large $k$.

Now let $P$ be in $\mathcal H$. By Together some order of $\mathcal H$ contains $P$ and
the first $k$ of the list. By Company we can double events until there are enough of them
outside $P$. $\square$

The extra events do not measure anything here. They only provide a number that is large
enough to check membership. Flat space with any number of dimensions, the static sphere and
hyperbolic space all have such lists. One can go through placements at computable points and
compare the times with growing precision, since the comparisons are strict.

So Count should be judged by what it counts, not by its existence. It counts the events
between two events. That is meaningful. For events spread evenly it estimates the elapsed
time in a small part of any spacetime. Proposition 3 also shows that the qualification "uses
arithmetic" is not needed for the weakness. The unlimited number of extra events is enough:
in flat space their order can encode the computation as well.

## A law that may use new words

Now let the events of an experiment carry **labels**: finitely many new relations, of any
number of events, for example "$x$ and $y$ are in contact" or "$x,y,z$ are on a line". A
**short rule** either forbids a labelled pattern or says that some events with given labels
always allow a fixed number of further events with given relations to them.

**Proposition 4.** Let $\mathcal H$ be a family with the six laws, and suppose that a
program decides which orders belong to it. Then there are finitely many labels and finitely
many short rules such that a family has the orders of $\mathcal H$ exactly when they are the
unlabelled orders of some nonempty labelled family that obeys Forget and the rules.

*Proof.* Consider the theory that says for every finite order whether it occurs. It is given
by a program, and its models are infinite. By a theorem of Kleene, and of Craig and Vaught,
a single sentence with additional relations has the same consequences in the old language.
Give a name to each of its subformulas. Then it becomes finitely many statements "for all
$\bar x$ there are $\bar y$", which are short rules. The labelled finite parts of a model
obey them. Conversely let a labelled family obey them. Starting from any member apply the
rules one after the other, treating every case at some stage. The union is a model, and all
its finite parts are in the family. So the unlabelled orders are those of $\mathcal H$,
whichever member we began with. $\square$

For flat space Theorem 1 gives good labels directly, such as "in contact", "on a line" and
"has these coordinates". So one can do with finitely many short rules if words like these
are allowed. By Proposition 2 the events do not show which label is right.

## The question that is left

**Do finitely many short rules without labels suffice?** That is, finitely many forbidden
patterns, and finitely many rules that add a bounded number of events, all in terms of
"before". One may also grant Share events and Regroup.

- The six laws with forbidden patterns do not suffice, and Zoom does not help
  ([FLAT](FLAT.md#sparse-obstructions)).
- On a line the answer is yes with Share events ([LINE](LINE.md)).
- If the candidate worlds are already known to be ordinary time over
  complete connected Riemannian manifolds, [STATIC](STATIC.md#why-only-a-few-orders-are-required)
  gives at most three forbidden orders per dimension $d\ge2$.
- Propositions 3 and 4 do not apply, as nothing can be counted or named.

## What is new and what is not

- Known: Robb (1914) derived the geometry of flat spacetime from "after". Alexandrov and
  Zeeman showed that the maps that keep "before" are the expected ones. There are several
  first-order axiom systems, by Goldblatt and others, for instance [Cocco and
  Babic](https://arxiv.org/abs/2007.12983), who use other basic words. Tarski's theorem, and
  the theorem of Kleene, Craig and Vaught ([a recent
  account](https://arxiv.org/abs/1712.01713)). We read summaries of these two papers and not
  the original of 1958.
- Added here: that one such sentence fixes the results of all finite experiments, and
  Propositions 3 and 4 as a measure for laws like Count. They are short, and the logic in
  them is standard. We found no statement of them in a short search.
- No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/axioms_check.py   # a few seconds
```

It checks the steps of Theorem 1 on examples: light contact from the later events, one
contact or none beside a light ray, and null hyperplanes that separate an event from a
spacelike line. It also bends lines by a rational map and compares 4,800 pairs before and
after, for Proposition 2. The first two and the last are exact. The third uses floating
point.

# Can the cheapest memories at successive times coexist?

[Erasure](README.md) · [The loss account](correlated-streams.md) · [A single dependency](one-dependency.md) · [Checks](check_compatible_cuts.py)

A machine receives a stream, displays each current bit, and
ends blank. At each step we charge the uncertainty left about
its previous state to someone who sees its new state, the
current letter and $h$ more letters. The machine itself never
sees ahead. How much memory suffices to keep the total charge
at the entropy of the stream?

With one extra letter, the best sizes at **every** time are
simultaneously possible. With two, the best size now may
force the machine to use the **square** of the best size
one tick later. The source is finite and binary. The display
is always correct, including on strings of probability zero.

## ER180 · Which histories may share a state?

Use [ER176](correlated-streams.md#er176--loss-depends-on-who-checks-the-erased-state).
Give the source a finite alphabet, with constants padding the
stream past the end. At each tick $t$ group positive-probability
prefixes by the displayed letter. Within each group declare two
prefixes **incompatible** if there exists a block of $h$ next
letters possible from both for which their conditional laws of
the entire suffix **after that block** differ.

Let $q_{t,x}$ be the chromatic number of this graph for display
$x$, or one if that display never occurs on the source. A color
is a set with no incompatible pair. We need one state even for a
missing symbol because the machine displays arbitrary inputs.
Time is public, so we count states separately at each tick.

**Theorem.** A machine attains $E_h=H(X_{1:n})$ exactly when
each of its state classes consists of compatible prefixes
on the source. At any one tick the minimum possible state
count is $\sum_x q_{t,x}$. For $h=0,1$ one machine attains
all these minima simultaneously. With full support this last
conclusion holds for all $h$.

### Equality in the entropy bound

Rearrange (1) of ER176 using the backward chain rule as in
ER177. With $t=(j-h-1)_+$ and $S_0$ constant, the excess is

$$
 E_h-H(X_{1:n})
  =\sum_{j=1}^n I(X_j;X_{1:t}\mid S_t,X_{t+1:j-1}).
$$

Each summand vanishes precisely when the conditional law of
the next letter after the block is the same for every prefix
sharing a state and admitting that block. If all vanish,
take any two such prefixes. Condition on the same next
letter of positive probability after their common block.
Advance the machine one step by feeding the **first** letter
of the extended block. Both new states agree and the remaining
$h$ letters are again a common block. Iteration gives equality
of the entire suffix laws. The converse follows by restriction
to one letter.

At a specified tick this forces at least the stated number of
states. To attain it keep full prefixes until that tick, color
optimally, then remember the color and all subsequently received
letters. Successors of compatible prefixes on the same letter
remain compatible. Indeed condition on any common subsequent
$h$ letters, use compatibility on the first $h$ letters of the
combined word and condition once more on the last letter. This
also works for $h=0$. On impossible transitions send the
machine to any state displaying the incoming symbol. Such
choices cannot affect an on-source run.

### Why one extra letter causes no conflict

When $h=0$, use the current display and the conditional law
of the rest of the stream. They update by conditioning on
the incoming symbol. This is the finite time-dependent version
of [causal states in computational mechanics](https://arxiv.org/abs/cond-mat/9907176)
with an obligatory display.

For $h=1$, fix optimal colorings at each tick. Prefixes with
the same display and identical full future laws can be given
the same color, since they have the same conflicts. Now take
a current color and an incoming symbol. All members admitting
that symbol induce **identical full future laws** after it,
by the definition of compatibility. They therefore agree on
the next color. This implements all the chosen sizes together.

For full support, each prefix supplies a complete table of
suffix laws indexed by the $h$ letters. Compatibility is
equality of tables and passes to successors, so the table
and display again suffice. Partial support makes the tables
partial, and agreement where both are defined need not be
transitive.

## ER181 · The exact price of minimizing one tick too soon

Consider a binary source and $h\ge1$. Fix any compatible
partition already used at tick $t$. For a fixed next display
$x$ put $q=q_{t+1,x}$ and $a=2^{h-1}$. Continuing from this
partition, at most

$$
                              q^a
$$

states displaying $x$ are needed at the next tick. There
are binary sources attaining the bound even when the
only earlier constraint is to use a minimum number of
states at tick $t$. This is a one-step bound and may also
be applied successively.

For comparison, [TM1](../complexity-field-test/promise/timing.md)
has arbitrary patterns of feasible checkpoints on promised
inputs. Here the display is correct on every input. The
restriction is the loss incurred under a specified source.

**Upper bound.** Fix an optimal coloring for display $x$ at
$t+1$. For each old state and each possible string $y$ of
$h-1$ bits, take a representative prefix from that state
admitting $xy$ and record the color of its successor after
$x$. Use an arbitrary default color if none exists. The
vector of these colors is the new state within display $x$.

To verify this, suppose two old states give the same vector
and actual successor prefixes admit a common block $yz$,
where $z$ is a bit. Within either old state all prefixes
admitting $xy$ agree on the joint law of $z$ and the rest
given $xy$. In particular each representative admits $z$
too. Their matching colors give identical residual laws
after $yz$. This proves compatibility of the new class.
Missing displays and impossible transitions are handled
as above. For an alphabet of size $l$ the same argument
gives exponent $l^{h-1}$.

**Sharp example.** Take any $q\ge2$. Let $Y$ range over
all $a$ binary words of length $h-1$. Begin with a fixed-length
binary encoding of a pair $(f,y)$ with full support on the
pairs, where $f$ is an arbitrary function from those words
to $[q]$ and $y$ is one such word. Append a constant zero
to make the display at tick $t$ the same for all pairs.
Next comes a fresh fair bit $X$, then the word $Y$, then
individual bits $Z,W$. Choose distinct probabilities
$\theta_1,\ldots,\theta_q$ and another distinct family
$\eta_f$ indexed by the functions. All can be dyadic
strictly between zero and one. Use the following law.

| $X$ | $Y$ | $Z$ | $W$ |
|---|---|---|---|
| 0 | $y$ | 0 | Bernoulli with parameter $\theta_{f(y)}$ |
| 1 | all zeros | Bernoulli with parameter $\eta_f$ | 0 |

At $t$ different functions conflict by the branch $X=1$.
Within a function the branch $X=0$ has disjoint blocks for
different $y$. Thus the unique minimum grouping on the
support uses one class per function, $q^a$ classes with
display zero. There is one additional off-source display.

At $t+1$ the free block is now $YZ$. With display one, a
single class works because $W=0$. With display zero the
individual minimum is $q$, attained by keeping $f(y)$.
For a lower bound fix $y$ and vary its value under $f$.
But if the previous minimum was used, receiving zero
leaves the machine with just $f$. Any two different functions
differ at some common argument $y$, so they must have
distinct successor states. The bound is attained.

### The entire tradeoff at two extra bits

For $h=2$, use $q^2+s$ states for the live display at $t$,
$0\le s\le q^2$. The exact minimum for display zero at $t+1$ is

$$
                          \max\{q,q^2-s\}.
$$

Each function is now a pair $(i,j)$. Splitting its two
prefixes costs one additional state. At least $q^2-s$ pairs
are unsplit and these require distinct successors. Conversely,
keep $q^2-s$ pairs unsplit, including as many diagonal pairs
as possible. Give every unsplit pair its own color. Add any
missing diagonal colors. Send each split prefix to the
diagonal color for its own value $f(y)$. These classes
are compatible. All other ticks can use unrestricted memory.

For example at $q=3$ the two individual minima on the live
zero displays are nine and three. The affordable pairs of
counts start at $(9,9),(10,8),\ldots,(15,3)$. Here **which
distinctions survived** changes what a transition can do, even
though all choices attain precisely the same total loss.

## ER182 · A gap with full support and a fixed error allowance

The exact example used impossible continuations and arbitrarily
small probability differences. Can a conflict survive positive
probability on **every string**, and a small fixed loss allowance?

**Theorem.** Take $h=2$ and allow excess $E_2-H(X_{1:n})$
of at most $\epsilon=10^{-4}$ bits over the entire run.
For each power of two $r\ge2$ there is a full-support binary
source with the following properties.

* Separately, $r^3+1$ states suffice at $t$ and $2r^2$ at $t+1$.
* Any machine respecting the first bound needs at least
  $r^3/2$ states at $t+1$.

In particular this applies to a machine minimizing width at
$t$ under the tolerance. The ratio to the separate optimum
at $t+1$ is unbounded. The proof also works for smaller
positive allowances by adjusting the source.

### A prediction inequality at every cut

Write $P$ for the prefix, $S$ for the state after it, $B$
for the next $h$ letters and $F$ for everything following
them. For any machine and any source,

$$
                  I(P;F\mid S,B)\le E_h-H(X_{1:n}).
$$

Indeed expand the left by the chain rule over letters of
$F$. Given $S,B$ and the preceding letters in $F$, we can
compute the later state and buffer used for that letter
in the excess formula of ER180. Conditioning on more can
only reduce its uncertainty. The subtracted entropies given
the full earlier prefix agree term by term. This inequality
does not add the charges at different cuts.

### A source with two different requests

First take independent uniform $G_0,G_1,V\in[r]$ and a
fair bit $J$. Display their binary encodings, then zero
at time $t$. Write $G=(G_0,G_1)$. Display an independent
fair bit $X$, then bits $Y,Z$, then a fixed-length binary
encoding of an answer $W$ in $[r]^2$.

| $X$ | $Y$ | $Z$ | $W$ |
|---|---|---|---|
| 0 | $J$ | 0 | $(G_J,V)$ |
| 1 | 0 | 0 | $G$ |

The separate bounds even work at zero excess. At $t$ keep
$G,V$ with a spare state displaying one. At $t+1$ in a
different implementation keep $X,W$. Apply ER180 with
unrestricted storage everywhere else.

For the converse allow excess $\delta\le 2\cdot10^{-4}$.
Write $S$ for the state at $t$, and $R$ for the state
resulting from feeding zero to $S$. The two cut inequalities
give

$$
 H(G\mid S)+H(G_J,V\mid S,J)\le 2\delta,\qquad
 H(G_J,V\mid R,J)\le2\delta.
$$

For the first, the free block is $XY$ and the suffix
contains the deterministic answer. For the second use
$YZ$ and just the branch $X=0$, of probability one half.
Since one state must display one at $t$, we have
$H(S)\le 3\log_2 r$. Also

$$
 H(S\mid J)\ge I(S;G,V\mid J)\ge 3\log_2 r-2\delta .
$$

Thus $I(S;J)\le 2\delta$. In particular the two conditional
laws of $S$ given $J=0,1$ differ in variation by at most
$2\sqrt{\delta\ln 2}$ by Pinsker's inequality against the
common mixture.

From $S$ guess $G$ with error at most $2\delta$. From
$R$ and each supplied $j$ guess $(G_j,V)$ with error at
most $4\delta$ conditional on $J=j$. These follow by taking
the most likely answer, since entropy in bits dominates
one minus the largest atom. Now work on $J=0$. We already
know how to guess $G_0,V$. To recover $G_1$ as well, run
the second decoder with $j=1$ on the **same** $R$. On
$J=1$ its first output disagrees with the corresponding
component of the guess from $S$ with probability at most
$8\delta$. Disagreement is a function of $S$ alone, so
moving to $J=0$ costs at most $2\sqrt{\delta\ln 2}$ more.
The guess from $S$ itself has conditional error at most
$4\delta$. Thus from $R$ alone we can guess the uniform
triple $(G_0,G_1,V)$ on $J=0$ with error at most
$16\delta+2\sqrt{\delta\ln 2}<1/2$. This requires at least
$r^3/2$ states, by counting possible guesses.

### Giving all words positive probability

With probability $\eta$ replace the entire stream by
independent fair bits. For any fixed implementation,
conditioning also on the mixture flag can reduce a single
conditional entropy by at most $h_2(\eta)$, the binary
entropy. Thus the excess for the mixture lies between
the weighted average excess minus $h_2(\eta)$ and that
average plus $(n+1)h_2(\eta)$. Both component excesses
lie between zero and $n$ by ER176. Choose a positive dyadic
$\eta$ so small that $\eta n+(n+1)h_2(\eta)<\epsilon/2$.
The two witnesses still pass the tolerance and any passing
machine has original excess at most $2\epsilon$. In fact
each original separate minimum is attained within a constant
factor by the displayed budgets, by the same decoding
bounds. The contamination can shrink with length. There
is no uniform lower bound on transition probabilities here.

### How large is the robust conflict?

[ER184](spending-loss.md) gives an unbounded answer even for
two states at the later tick in isolation. It spends almost
the entire tolerance on one prediction. The argument of
ER182 instead allows slack. A machine passing both bounds
at up to $1.5\epsilon$ still gives original excess at most
$2\epsilon$ with the perturbation chosen above. Any fixed
larger factor can be treated by first decreasing the
individual tolerance.

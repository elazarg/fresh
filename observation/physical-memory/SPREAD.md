# Rest as a law of histories

**Can an experiment be repeated in small steps until a signal gets back?**
This supplies the missing condition in [SHARE](SHARE.md). [Any time alone
fails](ANYTIME.md) even with Share, Halve, the right crowd sizes and every
signal arriving.

| Rule | What each history can be part of, without introducing any forbidden history |
|---|---|
| Spread | A finite sequence of stationary arrangements separated by meetings of all participants |
| Spread and Any time | One stationary arrangement |
| Both, plus Share, Halve and the crowd tests | The family is exactly that of stationary flat space of the specified dimension |

Fix a nonempty family of histories obeying the [six laws](LAWS.md#the-laws).
The observations are strict. The world that generates them may move and may
initially have horizons. All the conditions below are about finite histories.

## The rule

**Spread.** Every history admits the following enlargement on the same chains
for *some* positive integer $N$, chosen after seeing the history.

1. Make copies numbered $0,\ldots,N$. Every mark $e$ moves forward along its
   own chain, $e_0<e_1<\cdots<e_N$.
2. Between two successive copies, **every old comparison survives either
   choice of copy at its ends**. For an old reach $e\to f$ require
   $e_{i+1}\to f_i$. For an old miss require $e_i$ to miss $f_{i+1}$.
   For an old same-chain order $e<f$ require $e_{i+1}<f_i$.
3. Between $e_0$ and $e_N$ fit a round trip through each other chain.
   That is, for each such chain there is a mark $g$ there with
   $e_0<g<e_N$. Add marks as needed.

There is no clock or common step size in the rule. The copies can be very
uneven. The last clause asks them to cover a physically meaningful interval.

At rest with finite delays, take a small common time shift that preserves
all the finitely many strict comparisons even after shifting just one end.
Repeat until the total shift exceeds every round trip. Use the remaining
slack to avoid ties. This proves Spread.

**The number of steps really is unbounded.** Take two stationary sites
at positive round-trip distance $R$. Between the same two marks require
$k$ round trips of reaches and $k+1$ of misses, possible with any span
strictly between $kR$ and $(k+1)R$. These walks form a cycle of $4k+2$
strict lower bounds by reversing the miss edges. The bound weights
sum to $-R$ in any stationary placement, forcing $R>0$. For each step
of Spread, sum the bounds from the later copy of each source to the
earlier copy of each target. The sum of the forward shifts of all cycle
marks is less than $R$. But each mark must advance by more than $R$
overall. Hence $N>4k+2$, even in flat space on a line.

## Statements

**Theorem 1.** The following are equivalent.

- The family obeys [Any time](LAWS.md#what-rest-adds) and Spread.
- It is a union of families of histories of stationary tables with finite
  directed delays obeying the relay inequality.

Equivalently each history can be realized on a stationary table **all of
whose histories belong to the family**. The condition on all histories matters.
Finding some stationary explanation of each positive observation can admit
other results the original world forbids.

**Corollary 2.** A family has the histories of stationary flat $d$-space,
$d\ge1$, exactly when it obeys the six laws and

- Any time and Spread,
- [Share](SHARE.md#the-law) on chains and [Halve](FLAT.md#a-positive-characterization-at-rest),
- some $E_{d+1}(c)$ and no $E_{d+2}(c)$, with $1<c<c_d$ rational as
  [computed here](ANYTIME.md#what-the-crowd-sees).

For three dimensions take $c=5/4$. The conclusion is equality of observable
histories, hence equality of all program outcomes with free placement.
There is **no physical rest assumption** in this criterion. There is also
no need to assume separately that signals arrive. Spread already gives that
extension property, using copy zero for the send and copy $N$ for the return.

The rules quantify over histories of unbounded size. This is compatible with
the [impossibility of a finite list of forbidden histories](FLAT.md#sparse-obstructions).

## What Spread alone says

A **sequence of tables** uses the same finite list of lines at every
stage, but the finite directed delays can change from one stage to the
next. Assign each chain to one line throughout. Within a stage use its
stationary table. Every earlier stage precedes every later one, with all
signals from the earlier marks received. Stages may be empty.

This is itself a world. Put the successive tables on successive open time
intervals by increasing reparametrizations of their whole clocks. At a
boundary let all lines meet, with every arrival map fixing that moment.
The maps are increasing bijections by continuity at the boundaries, and
the relay inequality holds. A finite strict history can move its marks
away from the boundaries. It then has precisely the description above.

**Theorem 3.** Under the six laws, Spread alone holds exactly for unions
of families of histories of **finite sequences of stationary tables**.
Adding Any time reduces the sequences to single tables, giving Theorem 1.

For the simplest difference, take three lines $A,B,C$. In the first
interval put them at positions $0,1,2$ and in the second at $0,2,1$.
Spread holds by translating the pieces of a finite experiment separately
inside their intervals, using the same number of copies. But $A$ can send
two successive flashes whose echoes come back first from $B$ on the
first flash and first from $C$ on the second. Use the [four marks per
flash](FLAT.md#zoom-in-motion). Any time would put a copy of the first
flash between the second flash and its later return marker on $A$. In
any placement this would force two switches in the echo order. Each
interval has fixed delays and the common boundary has tied echoes, so
at most one switch is possible. Thus Any time fails.

## Proof of Theorems 1 and 3

Necessity of the rules for the respective descriptions follows by the
translations just given. Each rule starts with one history and so passes
to unions. Here is the converse.

### Make one world in which the extensions work on the chosen lines

Build the countable history and complete its clocks as in [LAWS,
Theorem 1](LAWS.md#proofs). At each finite stage apply Spread to the
whole current history, retaining it as copy zero. Then apply Spread
again, retaining the current history as the last copy. Thus every finite
set of marks in the union has both forward and backward enlargements
**on its own lines**. Both full-arrival demands hold. Every mark can
reach some mark on each other line and can be reached by one. The
completed arrival maps are bijections of whole clocks.

If Any time is assumed, also meet its demands for all current marks
and gaps at each stage, using a subgap when other marks have since
been added. The finite parts of the resulting countable history lie
in the given family by Forget, and all its members occur by Together.
The completion adds no new finite histories by [LAWS](LAWS.md#proofs).
These choices concern a representative of the family. The original
physical world need not realize extensions at fixed placements.

### Between meetings a strict comparison holds everywhere or nowhere

Fix finitely many lines. Use one of them as line 0 and set the other
clocks so signals from 0 arrive at equal readings. Use ordinary map
composition, with the rightmost map applied first. Write $g_{ij}$ for
the normalized arrival maps, $1$ for the identity. Then

$$
g_{0i}=1,\qquad 1\le g_{ij}\le g_{i0},\qquad g_{ik}\le g_{jk}g_{ij}.
$$

These follow by relaying through $i$ or through 0. The echoes $g_{i0}$
from 0 are enough to detect a common meeting. Where they all fix the
input, all the maps do. The common fixed set is closed. On each open
interval $I$ of its complement every map preserves $I$, and at every
$t\in I$ some echo advances time strictly.

Take any word $w$ in the maps and their inverses. Suppose $w(t)<t$
for some $t\in I$. At any dense mark $s$ on 0 with this same inequality
we can witness it by a cycle of strict bounds based at $s$. Indeed,
for a letter $g_{ij}$ go from 0 to $i$, from $i$ to $j$, and back to 0
using the **inverse** of $g_{0j}$. The two connector maps are identities.
For an inverse letter reverse this route, inverting each step. A strict
lower bound along an inverse step is exactly a miss with the arrow
reversed. Omit self-steps on one line, keeping identity connectors
between different lines. The strict slack at the end
lets us insert intermediate dense marks just above the successive
images, avoiding ties. This is the walk construction of [PATTERNS,
Proposition 5](PATTERNS.md#statements).

Take a forward Spread enlargement containing this witness and marks on
all the chosen lines. Between two successive copies of the base mark the
inequality **still holds at every real input**. Each directed bound of
the cycle, written $g(x)<y$, holds from the later copy of its source
to the earlier copy of its target. Monotonicity therefore keeps it true
anywhere between the two copies at either end. In particular we may vary
the base mark continuously and use the earlier copies of intermediate
marks. Clause 3 makes the final copy later than $g_{i0}(s)$ for every $i$.
The backward enlargement similarly extends the comparison back past
$g_{i0}^{-1}(s)$.

Now take a component of the open set $\{t\in I:w(t)<t\}$. If it had
a right endpoint $b$ inside $I$, some $g_{i0}(b)>b$. A dense mark just
to the left of $b$ would carry the comparison across $b$, a contradiction.
Use the inverse echo at a left endpoint. So the set is all of $I$.
Applying the argument to $w^{-1}$ gives the analogous assertion for
$w(t)>t$.

Thus on $I$ each word is the identity or moves **every** point strictly
in one direction. This is the crucial effect of Spread. In particular,
applying it to $h^{-1}g$ compares $g$ and $h$ throughout the interval.

### Extract an ordinary real delay table on the interval

Restrict the group to $I$ and order its elements pointwise. This is a
total order invariant under multiplication on both sides. It is
Archimedean. If $g>1$, iteration from any point tends to the right
endpoint of $I$, since an interior limit would be fixed. Thus some power
of $g$ exceeds any given $h$ at one point, hence throughout $I$.

Here is the short ordered-group argument for obtaining a real scale.
Fix $F>1$ and define $m(g)$ by $F^{m(g)}\le g<F^{m(g)+1}$. Then

$$
m(g)+m(h)\le m(gh)\le m(g)+m(h)+1.
$$

Thus $\ell(g)=\lim_n m(g^n)/n$ exists. The sequence of numerators
is superadditive and bounded above linearly. Equivalently, divide $n$
into blocks of any fixed length and a remainder and take the supremum
of the block averages. Either $gh\le hg$ or the reverse. By swapping
adjacent letters, $(gh)^n$ lies between $g^nh^n$ and $h^ng^n$. Both
endpoints have the same limiting average, proving additivity. If $g>1$,
some $g^k>F$, so $\ell(g)\ge1/k>0$. Thus the scale preserves strict
order too. This is the argument behind Hölder's theorem.

Put $d_{ij}=\ell(g_{ij})$. These nonnegative real delays obey the
relay inequality. To see that the two models have the same histories
even on specified lines, write their constraints as $g(x)<y$. A
reach uses the direct map, a miss uses the inverse on the reversed
edge, and local order uses the identity. The necessary and sufficient
condition is that the product on every directed cycle be strictly
below the identity. Eliminate one mark at a time, composing each
incoming bound with each outgoing one. A self-loop below the identity
can be discarded since it holds everywhere on $I$. When inserting a
mark back, the resulting lower bounds lie strictly below the upper
ones and the interval has no endpoints. This proves sufficiency.
The scale turns exactly this cycle condition into strict negativity of
all cycle sums for the stationary table.

### Put the intervals back together

Take a history to explain and the finitely many lines used by it. Use
one stationary stage for each open component it visits, in chronological
order. For each common fixed time used, insert a separate all-zero stage.
Every mark earlier than a common fixed time reaches every mark later
than or at that time, and a mark at the time reaches every later one.

The resulting sequence realizes the given history and introduces no
new histories. Indeed we can replay each stage on its original lines.
For an all-zero stage, its finite total order can be placed arbitrarily
close to the common fixed time. In a small neighborhood choose the marks
successively, each later than all earlier arrivals. Continuity at the
fixed time gives room for any finite number, with all comparisons to
other stages preserved by strictness. This proves Theorem 3.

Finally suppose Any time holds. If a word moves an input strictly
backwards on one component, take its witness and an open gap between
dense marks inside any other component. Any time puts a copy with its
base in that gap. Hence every strict word comparison holds on every
component. All their stationary tables give the same verdicts on the
specified lines by the cycle criterion. We can use just one of them,
putting the finitely many pieces one after another by time translation.
Total orders from meeting times fit too. If there are no open components,
the zero table suffices. Conversely every history of the one selected
table is possible inside its original component. This proves Theorem 1.
$\square$

## Why the stationary recognition proof applies

The proof in [SHARE](SHARE.md#proofs) uses the closed set of rescaled
finite tables. Take the tables from **all** stationary witnesses of
Theorem 1, closing under restriction, repetitions, scale and limits.
The resulting histories are unchanged by strictness. When Share or
Halve is applied to an experiment pinning a table, the enlarged history
has its own stationary witness by Theorem 1. This is exactly what the
gluing and midpoint arguments need. Everything after that uses the
closed tables alone, including the application of
[Niemiec, Theorem 1.2](https://arxiv.org/pdf/2501.03382#page=2).
This gives Corollary 2. $\square$

The new step here is extracting a scale that preserves a specified
history and introduces no extra histories. The geometric classification
is the one used in SHARE. These are proofs on paper. The finite checks
in [anytime_check.py](anytime_check.py) exercise the shift rule, the
two-stage switch, and the failure to span a round trip in the
noncommuting example.

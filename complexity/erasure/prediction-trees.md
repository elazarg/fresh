# Which mistakes change the cost of computation?

[Stability question](continuation-cuts.md#er146--what-decides-stability) · [Exact calculator](check_prediction_trees.py) · [Two runs in arbitrary order](mistake-refresh.md)

Consider two monitors with the same number of stages and possible
paths. Each needs $\Theta(n^6)$ states for exact reversible operation.
For each there is a rule that predicts the path with at most two
mistakes, and no rule guarantees one. At 55% reliability one monitor
needs $\Theta(n^2)$ states and the other needs $\Theta(n^3)$.
The difference is **which groups of paths can be predicted together**.

## ER151 · A finite game for reversible memory

Fix a nonempty set $H\subseteq\{0,1\}^g$, $g\ge1$. A path is revealed
in order. A deterministic rule predicts each next bit from preceding
bits. For a subset $S$ of paths let $d(S)$ be the smallest achievable
worst number of mistakes on $S$. This is the Strahler number of its
prefix tree, with leaves numbered zero. Ignore unary nodes. At a
branch with child values $a,b$, predict the higher child. This gives
$\max(a,b)$ for unequal values and $a+1$ for equal values. Switching
the prediction cannot improve either result. Set $d(\varnothing)=-1$.

For a budget $r\ge0$ and a list length $b\ge1$, compute
$$
 C_{r,b}(H)=\max_{\mu}\min_{x_1,\ldots,x_b\in H}
     \Pr_{S\sim\mu}[\{x_1,\ldots,x_b\}\subseteq S],
     \qquad \mu\text{ supported on }d(S)\le r .
$$
It is a rational finite linear program. Equivalently, randomize a
prediction rule and ask for at most $r$ mistakes on **each** of the
$b$ paths. Every rule covers a set of rank at most $r$, and every
such set has a witnessing rule. For one path this is the reciprocal
of a fractional covering number. Repetitions are allowed.

### A regular language for every tree

Read $g$ successive stages. Ignore blanks. In each stage repeat a
pair consisting of an opener ($d$ for 0 or $e$ for 1) and a close
$a$. All openers in one stage must agree. As soon as a stage starts,
the bits chosen so far must extend to a path in $H$. A separator
$\#$ can end a stage only after at least one complete pair and
while closed. After the last separator allow only blanks. A violation
or the letter $!$ causes permanent rejection. Otherwise answer yes
except while waiting to close an $e$. No promise restricts the input.

Use the [reversible model](random-classes.md). The same random
program is started afresh on each of $b$ words, with no run index.
For every fixed list of words of length at most $n$, all answers at
all ticks on all words must be correct together with probability
at least $\alpha$. Write $W_b(n,\alpha)$ for minimum width per run.

**Theorem.** For fixed $H,b,r$, $0<\alpha\le1$,

* if $\alpha<C_{r,b}$ then $W_b(n,\alpha)=O(n^{r+1})$,
* if $\alpha>C_{r,b}$ then $W_b(n,\alpha)=\Omega(n^{r+2})$.

Thus $C_{r,b}$ is the supremum of attainable constant successes
at width $O(n^{r+1})$, with zero meaning no positive constant.
Equality at an interior boundary is left open. At every positive
success the width is at least linear.

### From machines to rules

Fix the coins and a common schedule. Give each stage $m$ two-tick
slots, then its separator. Choose one launch slot in each stage,
using blanks before it and repeating the chosen pair thereafter.
End with $m$ ticks of blanks switching to $!$ at a chosen tick.
There are $m^{g+1}$ schedules, where $m=\Theta_g(n)$ fits the horizon.

At each launch predict the bit by inverting the preceding tick as
if it were a close and reading the preceding answer. Predict zero
at the first slot. The state there depends only on earlier bits
and the schedule, so this is a deterministic prediction rule on $H$.

For each fixed path, at most $O_g(W m^{g-r-1})$ schedules have all
answers correct with more than $r$ mistakes, for $r<g$. Supply the
final state, mistake positions and launch slots at correct predictions.
Recover the failure tick by undoing the common tail. At the later
switch the earlier word already rejects and the later one still
accepts just before the switch. Undo stages backwards, including
their separators. A mistaken launch is the earliest possible good
launch compatible with that stage's end state and bit. Otherwise,
after undoing the common tail, the earlier launch would have just
closed that very bit at the later slot, making the prediction correct.
This is [ER126](all-jumps.md#er126--a-prediction-determined-by-the-machine-state).

Draw a uniform schedule and the program. Together they give a
distribution on covered sets. Take a worst list for this distribution
before drawing either. The per-list guarantee and a union bound give
$$
             \alpha\le C_{r,b}+O_{g,b}(W/m^{r+2}).
$$
For $r\ge g$ the lower implication is vacuous. Varying only the
final switch on one fixed path gives $W\ge\alpha m$.

### From rules to machines

Draw a rule from an optimal mixture. Keep the prefix of completed
bits and the opening parity. For each stage keep either a sum
modulo $h$ (initially zero) or a positive exception count up to $n$.
Retain all completed registers. At most $r$ exceptions fit.

* For a predicted opener add a fresh uniform increment to that
  stage's sum. Forbid this on an exception.
* For the other opener increment its exception count, creating it
  only from a zero sum and only if there is room.
* Check every proposed bit for extendability. On a separator require
  a closed nonempty stage, testing presence by a positive count or
  nonzero sum. Append the corresponding bit to the completed prefix.
  A pending opener's type follows from the prediction and exception
  status, even if a sum happens to vanish.

Enforce all structural rules. On each letter the allowed map is
injective. Sums translate, a new count one decodes to a zero sum,
and on a separator one pops the completed bit with its register
still present. Complete each partial injection to a permutation,
adding one modulo $n+1$ to a separate failure register on disallowed
source states. Invert the permutation first to undo this increment.
Reject whenever the register is nonzero. Width is $O_{g,h}(n^{r+1})$.

Extend each longest valid prefix to any fixed path. If all these
paths are covered, every valid prefix fits. On each ideal trajectory
we need accurate presence tests only at separators and at the first
violation (including a possible change of type). An erroneous zero
for a nonempty sum costs at most $1/h$ per test. Thus success is
at least $C_{r,b}-b(g+1)/h$. Choose $h$ a sufficiently large
constant. All choices are finite and independent of the input.

## ER152 · Deciding stability on these languages

Two baseline costs help interpret the test.

* **Exact width is $\Theta(n^{g+1})$.** Store the type and count
  in every stage, deleting a type on inversion when its count
  drops to zero. Include the failure register above. Conversely
  fix one path and use all schedules above. Different failure
  ticks separate. Otherwise undo to the last differing launch,
  just before the later slot. The earlier word has completed a
  pair and the later stage is empty. Feeding a separator there
  distinguishes the prefixes. Exactness requires every state to
  support this alternative continuation, so all schedules separate.
* **One requested answer takes bounded width** at every fixed
  positive error. Keep a pointer modulo $g+1$ advanced on each
  separator, with position $g$ terminal. Keep opening parity per
  stage by toggling on each local opener or close, and separate
  random sums for the two kinds of openers in each stage. Add fresh
  uniform increments to an error sum on $!$, parity violations
  (including separating while pending), or any nonblank in terminal
  position. These are reversible translations conditioned on the
  pointer and parities before their reversible update. Any wrap of
  the pointer entails such an error. Without structural errors,
  inspect the sums at the requested time to detect missing completed
  stages, conflicting types and incompatible prefixes, and read the
  pending type. A union bound on $2g+1$ sums suffices.

Put $d=d(H)$. For $d>0$ we have $C_{d-1,1}<1$ since no single
rank-$(d-1)$ set covers all paths. Also $C_{d,1}=1$.
Hence the width order for one run is constant throughout
$1/2<\alpha<1$ **iff**
$$
                    d=0\quad\text{or}\quad C_{d-1,1}\le1/2 .
$$
Indeed the high-success order is $\Theta(n^{d+1})$. A strictly
larger covering probability than half gives an open interval of
successes above half with width $O(n^d)$. For $d=0$ use the linear
lower bound. By [ER145](continuation-cuts.md) this also decides
stability under any constant number of replays. No equality-case
analysis is necessary.

Even the presentation can be recovered on this alphabet. On the
regular slice $((d|e)a\#)^*$ the longest accepted string has
$g$ blocks. Decode the accepted strings of that length to get $H$.
One may stop exploring any branch at the first rejected block,
since all earlier complete stages must accept in this family. A
surviving path of length at least the DFA state count in blocks
would repeat a state and pump, ruling out finite depth. Reject
empty or zero-depth candidates, and check
language equivalence with the reconstructed monitor. This recognizes
the subclass from a DFA. The decision question outside it remains open.

## ER153 · Equal worst mistake counts give different classes

Take five stages, ten leaves and rank two in each example.

* **Unstable.** Allow either first bit, then at most one 1 in the
  remaining four positions. Each side has five leaves and rank one.
  A rank-one set must take at most one leaf on at least one side.
  It covers at most six leaves. Taking a uniform side in full and
  one uniform leaf opposite attains $C_{1,1}=3/5$. For two replays
  there are 25 cross pairs, of which such a set covers at most
  five. The same mixture attains $C_{1,2}=1/5$, since same-side
  pairs are covered at least half the time.
* **Stable.** Use the paths below. Predict zero except at prefixes
  $011$ and $11$, where the next bit is forced to be one. This
  gives rank at most two and all four two-bit prefixes occur.
  A rule with at most one mistake on the first four bits identifies
  at most five paths, one per possible mistake pattern, by sequential
  decoding. Thus $C_{1,1}\le1/2$.

  ```text
  00000 00010 00100 01000 01010 01110 10000 10010 10100 11100
  ```

  To attain half, split into six left leaves (starting with 0)
  and four right leaves. With probability $1/3$ take the whole
  rank-one right side and one uniform left leaf. Otherwise take
  one uniform right leaf and four left leaves. For those four,
  choose one of the two three-leaf subtrees $00,01$ uniformly,
  include it in full, and take one uniform leaf from the other.
  Every resulting set has rank one. Each right leaf is covered
  with probability $1/3+(2/3)/4=1/2$. Each left leaf is covered
  with probability $(1/3)/6+(2/3)(4/6)=1/2$.

  **No two deterministic rules cover all ten paths** at
  this budget. Each would need exactly five leaves. A rank-one
  five-leaf set takes either one or four left leaves. Indeed one
  side must have at most one leaf, and the left side alone can fit
  at most four by the same argument on its two three-leaf subtrees.
  Two such counts cannot sum to six. The distinction
  between a fractional cover and an ordinary cover matters at
  precisely the boundary of stability.

The [general classifier](regular_classes.py) gives **identical**
outputs, including 34 minimal states, delay height one, group and
annotated heights three, and simultaneous degree bounds $[2,3]$.
In both examples $C_{0,1}=1/10$. ER151 now gives the two different
orders at 55% claimed above. The [calculator](check_prediction_trees.py)
uses exact rational arithmetic and checks both sides of the finite
optimization.

## ER154 · Stability fails under intersection

There are even **two stable binary regular languages whose
intersection is unstable**. Give two copies of [ER117](forks.md)
separate addressed letters, a common idle and a common failure
letter. Each task ignores the other address. Its width is quadratic
at every fixed success strictly between half and one, by restriction
to its own letters and the exact two-counter upper bound.

Take the conjunction of the reports. This changes the parity rule
of [ER119](fork-products.md), but its upper bound already maintains
all pending types. Its lower bound uses words with at most one
pending opener at a time, where the answers coincide. Hence the
intersection costs $\Theta(n^2)$ at success $2/3$ and
$\Theta(n^3)$ at $4/5$. Use the same [binary pointer](no-horizon.md#er132--two-input-letters-suffice)
for both languages. This encoding commutes with intersection and
preserves each width order. Individual answers still take bounded
space. Complementing the readout gives the corresponding failure
of closure under union.

## From a prescribed order to arbitrary interleaving

For $H=\{0,1\}^g$, ER151 gives the finite value of asking for the
bits in a prescribed order, at any integer memory budget. In the
[freely interleaved task](mistake-refresh.md), restricting to the
same fixed order gives the same upper bound on success by the
launch argument, omitting separators. For two runs this bound is
sharp. Opposite first bits and independent suffixes bound the game
by $J_g(r)$, and ER149 attains it in every order.

For [three runs](three-runs.md), can independent changes of order force a strict loss
relative to $C_{r,3}(\{0,1\}^g)$? Even a finite prediction rule
may be expensive to implement if it needs the order of **correct**
predictions. Try separating the finite games first, then ask what
part of an optimal history a reversible monitor must retain.

[Research priorities](../FRONTIERS.md)

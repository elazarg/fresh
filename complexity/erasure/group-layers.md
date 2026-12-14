# Keeping a finite group between changes of level

[Delays and ranks](delays.md) · [Run the classifier](../GENERAL.md#run-the-classifier)

A bit can change on every tick without spending a single counter.
Parity does this by a permutation. A natural next class consists of
tasks which look like a permutation computation for a while, then
change to another one. The key issue is whether the machine can
switch at the right time **reversibly**.

Use [ER111's setting](delays.md) and assume both collision tests
pass. Thus individual bounded error costs constant memory and
the progress sketch is available.

## ER113 · Group separation within levels

Give the live states levels in $\{0,\ldots,h\}$, nondecreasing
along all edges. For each start state $q$ inside each level, consider
two languages of suffixes. Both must stay in that level from $q$.
One ends in acceptance, the other in rejection. Require that a
finite group computation separate them. That is, there is a morphism
to a finite group sending the two languages to disjoint subsets.
Different starts may use different groups.

**Any such assignment gives simultaneous width $O((n+1)^h)$.**
Use the [ER112](delays.md#er112--bounded-answer-changes) counters
for these levels. At startup and whenever a new level is entered,
the progress sketch supplies the exact DFA state on the good event.
Copy that state into a separate finite register for the new level
by XOR with its code. A level is entered at most once. While staying
in a level, multiply a group register by the next letter's image
for that level and stored entry state. A crossing letter is accounted
for in the entry state of the new level. Start each group register
at its identity and leave old registers intact.

The level counters and sketch determine which operation to invert,
independently of the entry and group registers. Off the good event
use fixed default actions for invalid codes and continue to use
permutations. The startup prefix takes constant storage. On the good
event group separation gives the correct readout at every tick.

### Computing the best level assignment

Here is the external input used in this argument. The criterion of
[Place and Zeitoun, Theorem 8](https://arxiv.org/pdf/2205.01632#page=5)
decides group separation in polynomial time for two regular languages.
Apply it to the automaton induced by a level, allowing partial
transitions. Add formally inverse edges to the edges internal to
components. Add epsilon edges for paths of the enlarged automaton
whose labels reduce to the empty word by adjacent inverse cancellations.
Separation fails exactly when two paths from the same specified start
can read the same enlarged word, with independent epsilon moves,
and finish with different colors. This is the two-language case of
their covering theorem. The group itself, if desired, can also be
found by exhaustive enumeration of finite groups and letter maps
with regular-language inclusion tests.

For the optimization count levels **backwards**, with a nonincreasing
height. Reversing the numbering recovers nondecreasing levels.
Visit components in reverse topological order. For a component $C$
take the largest height $h_0$ among strict descendants or zero if
there are none. Test $C$ together with the descendants at height
$h_0$. If the test passes assign $h_0$, otherwise assign $h_0+1$.
In the latter case $C$ alone always works. Its internal letters
are partial injections and extend to permutations on $C$.

This gives the pointwise minimum height. In any valid assignment
the descendants have at least their computed heights, inductively.
If $C$ receives $h_0$, all tested descendants at that height are
forced to stay there. The same failure therefore persists. Conversely
previously processed components cannot reach $C$, so their tests
are unaffected. Tied incomparable components need no joint test
since all comparisons use a common start.

The [implementation](group_layers.py) computes this minimum and the
delay lower bound independently. The separation computation is
polynomial in the DFA size. The separate backward collision test can
still build an exponential subset automaton.

## ER114 · Central idempotents

Suppose the transition monoid on live states belongs to
$\mathbf{ZE}$, meaning that each idempotent commutes with every
element. This established class includes commutative monoids and
all finite groups. See [Amarilli and Paperman](https://lmcs.episciences.org/12431/pdf#page=2)
for terminology. Its idempotents generate a commutative band, hence
a $\mathcal J$-trivial monoid. Indeed mutual divisibility in such a
band forces equality by multiplying. The two collision tests thus pass
by [ER102](random-classes.md#which-classes-are-these).

**The simultaneous width is $\Theta((n+1)^j)$ with $j$ the delay
height of ER111.** In fact one can compute $j$ with just the jumps
$q\to qe$ that change color for idempotents $e$, interspersed with
ordinary steps of weight zero. For a delay $w$ from $q$ to $p$
use an idempotent power $e$ of $w$. Then $qe=p$ and $pe=p$.
At the distinguishing prefix $z$ one has $(qz)e=pz$ by centrality.
Follow $z$, make this idempotent jump and then follow the rest of
$w$ to $p$. Conversely every color-changing idempotent jump is a
delay with empty distinguishing prefix.

Use the increasing ranks of ER111 as the proposed levels. We show
that they pass ER113. Take a common integer $N\ge2$ such that every
transformation $a$ satisfies $a^N=a^{2N}$.

**An internal inverse can be read as a positive word.** If $qa=p$
inside a component, take a return word $v$ and put $e=(av)^N$.
Then $qe=q$. In the finite monoid $eMe$ with identity $e$, the
element $ea$ is a unit. Indeed $(ea)(ev)=eav$ has $N$-th power $e$
by centrality, so $ea$ has a right inverse and is invertible by
finiteness. Its idempotent power gives $ea^N=e$, whence $qa^N=q$.
Thus the formal inverse edge from $p$ to $q$ acts by $a^{N-1}$.
This reasoning applies to every internal edge with the same letter.

**Epsilon paths act by central idempotents.** Interpret every
inverse label by that positive power. Each adjacent inverse pair
then evaluates to $a^N$, a central idempotent. Slide it to the end
and continue along a free reduction. Any word reducing to the empty
word evaluates to a product of central idempotents, again one.

**No separation failure is possible.** Suppose two enlarged paths
from $q$ read the same visible word. Let $x$ be its positive
interpretation. Moving the epsilon factors to the end writes their
endpoints as $qxe$ and $qxf$ for central idempotents $e,f$. The
intermediate $qx$ is reached by a genuine positive-alphabet word,
possibly empty. Its rank is between that of $q$ and its two endpoints,
so all these ranks agree. Neither of the two idempotent jumps can
change color. Hence the two endpoints agree, proving separation.
ER113 gives the upper bound and ER111 the lower.

### A simpler construction for commuting letters

Choose a common period $N$ as above. After entering a rank at $q$,
keep each letter count modulo $N$ until the next rank. If $x$ is
the intervening word, commutativity writes its action as $y e$,
where $y$ uses only the residues and $e$ is the product of the
idempotent powers for letters with at least one complete period.
Then $qy$ has the same rank as $q$ and $qx$. Read its color.
The unknown $e$ cannot change that color. The same reversible
snapshot rule handles rank changes.

For instance take blanks and $m$ event types. For each type keep
its count capped at two and output the parity of the number of
types that have occurred **exactly once**. A separate parity of
another letter may be XORed into the answer. The latter makes
answer variation unbounded. Setting one count from one to two
is an idempotent jump (use two copies of the letter), and each
positive jump must saturate at least one new count. Thus the
exponent is $m$ in either case. The count grid is minimal since
different counts can be distinguished by continuing on one type
until their parity contributions differ or cease differing. This
example also follows from the exact upper bound. For a separation, require that **all** $m$ types have
occurred, XORed with the parity of an independent letter. The subset
grid times the parity bit is minimal. Different parities separate by
supplying all types, different subsets at equal parity by completing
just one. Exact degree is $m$ because each insertion competes with
an internal loop. Idempotents preserve parity, and completion happens
only once. Hence the simultaneous exponent is one even though the
answer can change on every tick.

## ER115 · Use what the sketch actually reports

The group test can take advantage of the sketch even **between**
changes of level. For each letter $a$, give the group computer a
symbol from the following alphabet.

* Its generic symbol means that no crossing was announced.
* Its symbol labeled by $u,v$ means the two successive estimates
  were $u,v$, with $ua=v$, in different components and in the
  current level. Use this symbol whenever those conditions hold,
  even if the announcement might be false.

These rules concern a step within a level. As in ER113, crossing a
level initializes a fresh register. The estimates used here are
available on inversion, so computing the symbol does not use a log.

Write $u\preceq q$ here if some idempotent word sends $u$ to $q$.
This is equivalent to the existence of a word sending both $u,q$
to $q$, by taking an idempotent power. It need not be treated as a
transitive order. The same square search as in ER111 computes the
relation without requiring a color difference.

Build a partial automaton for each level.

1. Give all internal transitions their generic letter.
2. Give each transition $u\xrightarrow{a}v$ between components its
   own symbol $(a,u,v)$. Also put this symbol on every internal
   transition $q\xrightarrow{a}p$ with $u\preceq q$ and $v\preceq p$.

On the event of ER112 the true path reads these symbols. A real
crossing is always announced exactly. On a spurious announcement
the two idempotent conditions hold. The controller does not need
to decide which case occurred. If the resulting automaton passes
the ER113 separation test at every level, the same group proof
gives width $O((n+1)^h)$. The test is sufficient. It permits
symbol sequences that an actual sketch may never produce.

The greedy height computation still works. Adding states retains
every old edge and announcement up to renaming. Symbols originating
at crossings unreachable from a tested start can be ignored there,
since they have only internal uses and can be mapped back to the
generic letter. Ignoring all annotations recovers the ordinary test.
The refined test also covers ER112 directly. Within a delay rank,
assign mask zero to generic symbols and $f(u)\mathbin{\rm XOR}f(v)$
to announcements. The colors at each end of any compatible internal
edge match those of the announced edge, by the same-rank idempotent
rule. For constant component colors this mask therefore tracks the
answer in the two-element group.

**Example with infinitely many possible flips.** Take the
[pulse example](delays.md#what-makes-an-intermediate-difference-count)
and XOR its output with the parity of a fresh letter, which otherwise
acts as an idle. The ordinary group height is two and the annotated
height is one. To see why the ordinary height cannot be one, Pulse
must sit strictly above Dead in remaining height, by the delay lower
bound restricted to those states (or a power of a repeated nonblank).
Thus Start, Pending and Pulse must share a level. In any finite group
choose a positive $m$ sending $b^m$ to the identity. The two legal
words $c$ and $b^m c$ have the same image but different outputs.
For the annotated test, inside that upper level only the crossing
into Pulse flips the pulse bit, and it cannot be announced on any
internal edge there. Indeed neither Start nor Pending is an
idempotent image of Pulse. XOR this flip with parity updates.
The full transition tables are in the replay.

## ER116 · Does the delay bound suffice for every block group?

When internal transitions can change color, is there always a group
separator on the annotated delay levels, or a different strategy
attaining the delay bound? A counterexample to separation alone
would leave the memory question open. Search for incompatible
answers that persist even when one forbids sequences of false
announcements that the same sketch could never generate.

[Checks](check_layers.py) · [General results](../GENERAL.md)

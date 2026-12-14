# Can an unreliable memory certify permanent progress?

[Two collision tests](random-classes.md) · [Exact degree](regular-classes.md) · [Run the classifier](../GENERAL.md#run-the-classifier)

Consider a stream of $a,b$ and blanks. Accept if some $a$ precedes
a $b$, **or** if an $a$ has appeared and no $b$ precedes any $a$.
Here “precedes” permits gaps. Once true, the answer stays true.

Ignoring blanks the minimal automaton has these transitions.

| State | On $a$ | On $b$ | Answer |
|---|---|---|---|
| Start | Done | B | no |
| B | BA | B | no |
| BA | BA | Done | no |
| Done | Done | Done | yes |

Three state changes can occur. The answer can change only once.
Along **insertions** the answer can change three times, on
$\varepsilon,a,ba,bab$. Thus even three nested upward-closed tests
could be needed to describe a single change online. Specifically
a parity of $r$ nested subsequence thresholds can change at most
$r$ times along insertions. The [ordered proof](random-classes.md#er106--counting-visible-changes-instead-of-transitions)
fails because Start reaches B but Done cannot reach BA.

The exact width is $\Theta(n^3)$. The simultaneous bounded-error
width is **$\Theta(n)$**. Here is a direct upper bound. Keep two
field sums with fresh uniform increments, one per symbol. Before
updating the sums, increment a counter modulo $n+1$ if the letter is
$a$ and the $b$ sum is zero, or if the letter is $b$ and the $a$
sum is nonzero. Answer yes iff the counter is positive. The only
possible early alarm occurs in the initial $b^+a^+$ phase, when
the $b$ sum is frozen. At the first subsequent $b$ the $a$ sum
must detect the preceding run. These are at most two chances of
failure, each of probability $1/p$ over a field of size $p$. Blanks
change nothing. The counter and sums can be undone in reverse order.

Is there a reason this works beyond the particular tests?

## ER108 · A sketch that never gets ahead

Use the one-pass, free-clock, free-random-program model of
[ER102](random-classes.md#er102--two-tests-determine-the-individual-error-class).
Suppose a regular language admits **bounded memory for an individual
answer**. After storing a fixed prefix literally, let $q_t$ be the
true residual DFA state. There is a constant-width reversible sketch
returning a guess $\hat q_t$ or an abstention, with both properties
on a single event of probability at least $1-\epsilon$ per fixed word.

1. At **every** tick with a guess, $\hat q_t$ can reach $q_t$ by a
   possibly empty word.
2. At the **first** tick of every new strongly connected component
   of the residual run, the guess is present and exact. We can also
   demand exactness on any fixed constant number of input-determined
   ticks, independent of the coins.

States are ordered here by the existence of a continuation. The
guarantee can hold over arbitrarily long runs even when the sketch
repeatedly loses track of the full answer.

### Support and a return path

By ER102 and [ER104](random-classes.md#er104--a-reversible-sketch-for-every-block-group)
the monoid on live states is a quotient of a subsemigroup of nonempty
subsets of a finite group $G$. Use the same fixed lifts $A_a$, including
a default $b_a\in A_a$. Include $\{1\}$ as identity, mapping it to
the identity. If it already belongs to the domain it must have that
image by surjectivity.

After the literal prefix of length equal to the DFA size, track the
true set product $S_t$ of subsequent letters using the truncated
group-algebra sketch of ER104. Here $S_t$ is the mathematical target,
not an extra register. The observed support $T_t$ is always contained
in $S_t$. Abstain if $T_t$ is empty or outside the quotient domain,
otherwise apply its image to the residual at the literal prefix.
At any one specified tick the support is exact except with probability
at most $|G|^2/p$, where $p$ is the field size.

Consider the finite automaton of reachable set products, with
transitions $S\mapsto SA_a$. Require exact support on entry to every
component of **this** automaton as well as the specified ticks in
the statement. There are at most $2^{|G|}$ component entries and
at most the DFA size in residual entries. A union bound with a fixed
sufficiently large field suffices. Everything below is deterministic
on this event.

Take any tick within a component. Write $S$ for the set at entry,
$X$ for the intervening set product and $x\in X$ for its product
of defaults. A return word has product $Y$ with $SXY=S$.
Choose a positive power $m$ so that
$$
 H=(XY)^m,\qquad H^2=H,\qquad Z=Y(XY)^{m-1}.
$$
Then $H=XZ$ is a subgroup. Any nonempty finite subset of a group
closed under multiplication contains the identity and inverses.
Also $SH=S$. We have $X\subseteq Hx$, since for any $u\in X$
and $z\in Z$, both $uz$ and $xz$ belong to $H$. Therefore $SX=Sx$.

### Why cancellations cannot spoil the order

Split the sketch at entry into its restrictions to the cosets $cH$
in $S$. Each restriction is nonzero by exactness there. Through the
intervening word every such part stays nonzero by invertibility of the
linear sketch updates. Its final support lies inside $cHX=cHx$.
These translated parts are disjoint, so no two of them can cancel.
Thus $T_t$ meets every $cHx$ and is contained in their union.

For any $z\in Z$ we have $xz\in H$. Multiplying one surviving element
of $cHx$ by $zH$ recovers $cH$. It follows that
$$
                      T_t Z H X = S X .
$$
The right multiplier is a word product, since $Z,H,X$ all are.
Whenever the guess is valid it can therefore be advanced to the true
state. No union bound over all ticks was used.

## ER109 · Visible changes price simultaneous answers

Keep the individual bounded-memory hypothesis. Let $h$ be the maximum
number of answer changes on any path starting in the live graph.
Suppose $h$ is finite, equivalently the answer is constant within each
live component. Then simultaneous width is
$$
                 O_L((n+1)^{\min(h,d)})
$$
for fixed tolerance, with $d$ the [exact degree](regular-classes.md).
In particular **every right ideal in this class needs at most one
logarithm**, including languages outside the ordered setting. A right
ideal is a language closed under appending any word.

For each possible live starting state after the literal prefix,
precompute the largest number of changes on paths from there to
each reachable state. This rank increases weakly along every path,
and its parity determines the answer relative to the starting answer.
For each threshold from one to $h$ use a counter modulo $n+1$.
Increment it whenever the guessed rank reaches or exceeds that
threshold. Ignore abstentions and unreachable guesses. Undo the
increments before reversing the sketch.

On the event of ER108 no counter ever starts early. The true rank
can increase only on a component entry, when the sketch is exact.
Thus each counter starts on time, even when the rank jumps. Read
the number of positive counters and use its parity. ER99 supplies
the alternative upper bound using $d$.

### When is the answer-change bound exact?

A lower bound works even without the sketch hypothesis. On a path
mark any answer-changing transitions $q\xrightarrow{a}p$ with
$q$ on a cycle and $pa=p$. For $j$ marked transitions the simultaneous
width is $\Omega(n^j)$. For each mark choose a loop word $C$ at $q$
and replace the transition with $k$ equal-length blocks. Use zero to
$k-1$ copies of $C$, followed by copies of $a^{|C|}$ to fill the phase.
The endpoint is always $p$. At the last differing phase of two words,
just before the later switch, the outputs differ and the suffixes
agree. The [ER105 argument](random-classes.md#er105--requiring-all-answers-on-one-run)
forces $(1-\epsilon)k^j$ states, with $k$ proportional to $n$.
One may prepend any fixed word reaching the path.

Thus the exponent is **exactly $h$** if every live letter action
is idempotent. Indeed each live state has a live predecessor and
therefore a loop on that incoming letter. Every transition fixes its
destination. This drops the order-preservation and idle assumptions
of ER106 under the two collision tests. More generally the upper and
lower path calculations can agree even when many letters fail these
conditions. The [classifier](regular_classes.py) computes both.

### What remains of ER107

[ER111–112](delays.md) now determine the exponent for the whole
bounded-change case with bounded individual space. For recurring
changes see [ER113–116](group-layers.md). The [counterexample](forks.md)
and [success curve](fork-products.md) show that a general classification
must take the permitted simultaneous error into account.

The four-state example separates prefix changes from insertion
alternations. The upper bound can also overcount. With blanks, report
whether the number of $a$'s is exactly one. Two answer changes are
possible but the exact degree is one, since only the second advance
lands at a self-loop on $a$. To go further, distinguish levels whose
upper bound is already reduced by $d$ from cases where both $h$ and
$d$ exceed the marked path count. Another obstruction arises when
individual answers already need logarithmic memory. The support
argument then has no constant-size group sketch to start from.

## ER110 · One counter can serve many marked observations

Let $K_1,\ldots,K_m$ be fixed regular tasks over an alphabet
$\Sigma$ admitting bounded reversible memory for individual error.
Add a marker outside the alphabet. The answer starts at zero. At
marker $i\le m$ publish $K_i$ of the word so far with markers erased,
and hold that answer up to the next marker. After more than $m$
markers always output zero. This task has **simultaneous reversible
width $O(n+1)$** even if the exact degrees of the $K_i$ are large.

Keep the exact marker count modulo $n+1$. The individual monitors
may use a clock even if they cannot tolerate arbitrary pauses.
The external tick minus the number
of markers gives the current tick of the erased stream. Run monitor
$i$ on each ordinary letter while the count is below $i$, then
freeze it. At marker $i$ copy its current readout into a fresh
one-bit register by XOR. This is invertible even when readout depends
on the erased-stream tick. To undo a marker, decrement the counter
before undoing the copy, recovering the required tick. On ordinary
letters the count is unchanged and determines which updates to undo.
The counter and $m$ fixed monitors and output bits suffice.
For each input the observation times are fixed independently of the
coins, so individual error $\epsilon/m$ gives simultaneous error
$\epsilon$ by a union bound. No idle-extension assumption is needed
with this conversion.

**A gap in the path estimates.** Take one marker and let $K_1$ say
that a $b$ has appeared. With blanks, the resulting language says
there has been exactly one marker and a $b$ before it. Its minimal
states are Start, Seen, Yes and Dead. An early marker goes to Dead,
a marker from Seen goes to Yes, and another goes to Dead. Ordinary
letters fix Yes and Dead. Both answer changes and exact degree are
two. Only the switch from Yes to Dead is marked in ER109, since
a marker does not fix Yes. Thus those two path bounds leave a gap.
ER110 gives exponent one, with the matching delayed switch from Yes.

More generally take $K_1$ to be an alternating subsequence test of
length $r\ge1$, with blanks. The greedy progress states all remain
distinct by appending a distinguishing completion and a marker.
They can all still reach Yes, unlike Dead. Every progress step has
weight one, and the last transition from Yes to Dead adds one.
The entry into Yes has weight zero. Exiting early to Dead cannot
do better. Thus exact degree is $r+1$ while the simultaneous exponent
remains one. This is a composition argument. The [updated classifier](regular_classes.py)
also recovers exponent one directly via ER112.

[Replay the support calculations](check_progress.py) · [Research priorities](../FRONTIERS.md)

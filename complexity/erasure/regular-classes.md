# Which regular languages need a history?

[Erasure](README.md) · [What randomization changes](random-classes.md) · [General results](../GENERAL.md)

An ordinary finite automaton can overwrite its state. Take away just
that ability. For which yes/no tasks does a finite memory still suffice?
When does a counter suffice? When must even the best implementation
reserve space proportional to the entire input?

Fix a regular language $L$ over a finite nonempty alphabet. One pass,
known horizon $n$, free clock and program, fixed initial state. We may
stop after **any** prefix and ask whether it belongs to $L$. Readout
uses only the state and tick. Each update must be invertible **given
the tick and incoming letter**. Partial injections on reachable states
extend to permutations by padding each layer to peak width. Count every
state, including garbage. Write $W_L(n)$ for minimum peak width and
$\lceil\log_2 W_L(n)\rceil$ for bits. We impose no gate budget.

## ER99 · A degree computed from the task

Use the reachable minimal complete DFA with $m$ states, start $o$.
A component means a strongly connected component. Mark a state **live**
if arbitrarily long prefixes can reach it, equivalently if some cycle
can reach it. Every state at tick $m$ is live and live states stay live.
A singleton without a loop is not itself a cycle.

1. Look for two distinct states in a component taken by the same
   letter to the same state **in that component**. If found, set
   $d=\infty$.
2. Otherwise keep the live graph. Give an edge $p\xrightarrow{a}q$
   between different components weight one if some $r$ in the
   **destination** component also satisfies $ra=q$. Give it weight
   zero otherwise. Internal edges have weight zero.
3. Take $d$ to be the maximum path weight. This is a longest path
   calculation on a DAG, retaining the different ways to enter.

Then
$$
 W_L(n)=
 \begin{cases}
 \Theta_L((n+1)^d)&d<\infty,\\
 2^{\Theta_L(n)}&d=\infty.
 \end{cases}
$$
In particular **every finite degree costs exactly $d\log_2 n+O_L(1)$
bits**. Degree zero means that after a bounded prefix all reachable
states belong to closed components acting by permutations. Indeed, in
the absence of internal collisions a closed component acts by permutations,
so every entry into one has weight one. Any exit from a live component
can be continued to such an entry.

### Why minimization and the clock both matter

Let $T(v)_q=\max_a\sum_{p:pa=q}v_p$ and $v_t=T^t{\bf e}_o$.
Tracking the full DFA state requires exactly $v_t(q)$ copies at each
$q$ in an optimal construction. For a fixed letter the predecessor
copies need different images. Different letters can use the same slots.
This is [ER1](README.md#counting-copies). Total width never decreases.

For membership alone, distinct DFA states cannot share memory through
tick $n-m$. Partition refinement distinguishes any two by some suffix
of length at most $m$, including the empty suffix. Consequently
$$
  \|v_{n-m}\|_1\le W_L(n)\le\|v_n\|_1\qquad(n\ge m).
$$
This uses the right to stop. It need not hold for one fixed final time.

For the growth calculation use $u_t=T^t{\bf1}_D$ with $D$ the live
set. These vectors vanish outside $D$ and increase weakly coordinatewise,
since every live state has a live predecessor. They give the same
bounds up to constants and bounded shifts. Indeed $v_m\le C{\bf1}_D$
for some fixed $C$, while reachability gives
$\mathbf{1}_D\le\sum_{i=0}^{m-1} v_i$. Apply $T^t$ using monotonicity,
homogeneity and subadditivity to get
$$
 v_{t+m}\le C u_t,\qquad
 \|u_t\|_1\le m\|v_{t+m-1}\|_1.
$$
Hence no common arrival phase at different vertices is assumed.

### Where a logarithm comes from

Across any edge the next coordinate dominates the previous source.
Inside a component this propagates any lower bound everywhere in at
most $m$ ticks, using monotonicity to wait. An internal collision
therefore doubles the component minimum every $m+1$ ticks or sooner.
Remembering the literal input gives the exponential upper bound.

Otherwise assign each live component $C$ the maximum weight $j$ of a
path ending there. By induction in topological order every coordinate
in it has order $(t+1)^j$. For the upper bound take the maximum $M_t$
in $C$. A letter with no internal predecessor contributes at most
$O((t+1)^j)$ by the induction hypothesis. A letter with an internal
predecessor contributes at most $M_t+O((t+1)^{j-1})$, since every
external summand then crosses a weight-one edge. At $j=0$ that extra
term is zero. Iterating the maximum of these two bounds proves the claim.

For the lower bound start with one everywhere. Zero-weight edges pass
orders along. On a weight-one edge from a component of degree $j-1$,
follow a path of length $h$ from $q$ to its internal predecessor $r$.
Then
$$
 u_{t+h+1}(q)\ge u_t(q)+u_{t+h}(p).
$$
Summing along this progression raises the degree by one. Propagation
finishes the induction.

## ER100 · A second meaning for the degree

Allow ordinary irreversible updates, with **constant** width independent
of $n$. At each tick nominate a guess for the old state given the new
state, tick and arriving letter. Count mistakes on a run. Minimize the
worst case over all exact implementations and guesses.

**The least uniform mistake bound is $d$.** At infinite degree every
fixed width that can solve the task incurs $\Omega_L(n)$ mistakes in
the worst case, with the constant also depending on width.

For the lower bound, simulate a width-$s$ machine reversibly, logging
the tick and true predecessor only on a mistake. The last timestamp
says whether to pop or to use the guess. With at most $k$ mistakes this
takes at most
$$
 s\sum_{i=0}^k {n\choose i}s^i
$$
states. Compare with ER99. For $k=o(n)$ this is subexponential by the
binomial entropy bound, also on any such subsequence of horizons.

Conversely store the literal first $m$ letters, assigning distinct
copies at tick $m$ to the words reaching each live state. Give all
states in a live component the same constant number of copies.
Choose the numbers in topological order, large enough for startup
and for every $(q,a)$ with no internal predecessor to fit **all**
incoming copies separately. When an internal predecessor exists, send
its copies to matching indices and guess it on reversal. Send all
external copies there to arbitrary indices. The only possible mistakes
cross weight-one edges. The clock separates startup from normal updates.

### Removing the clock

For one fixed DFA and one fixed guess rule without a clock, the answer
is the same path formula on **all** states, denoted $d_*$.
The copy construction works immediately from the start. For necessity,
add an idle letter acting by identity on that implementation, guessed
perfectly. The new minimal DFA is the old minimal DFA with identity
loops, since ignoring idles preserves all old distinctions. Every state
is now live, so the clocked lower bound gives $d_*$.

For finite degree, $d\le d_*\le d+1$. The first positive edge already
lands on a cycle. An idle symbol can thus cost a whole logarithm.
The first bit needs constant memory. The first bit after arbitrary
leading blanks has degree one.

## ER101 · A strict hierarchy and composition rules

Define $\mathcal C_j$ by $W_L(n)=O_L((n+1)^j)$ among regular languages,
for integers $j\ge0$. Membership is decidable by ER99. On a binary
alphabet, asking whether an alternating pattern of length $j$ occurs
as a **subsequence** has degree $j$. The greedy automaton records how
many symbols have matched, capped at $j$. Remaining shortest accepting
lengths distinguish the states. Each progress letter loops at its
destination, making every advance cost one. In contrast, a fixed
positive threshold on the number of ones always has degree one.
Only the final increment competes with an internal predecessor.

* Complement preserves degree. Any Boolean combination of two tasks
  has degree at most the sum, by running a product. Intersection attains
  the sum for two alternating patterns on disjoint alphabets, each
  ignoring the other's letters. The greedy grid is reachable. To
  distinguish two cells complete the other coordinate from both and
  supply just enough for the more advanced differing coordinate.
  Every progress edge still has weight one.
* Left and right quotients by fixed words do not increase degree.
  Precompute the initial state after a fixed prefix or simulate a fixed
  suffix in readout, increasing the horizon by a constant.
* An inverse homomorphism with nonempty letter images cannot increase
  $d$. Store the first $m$ input symbols literally, then the expanded
  word has already reached the live graph. Use the time-independent
  copy construction there. For a whole expansion guess backwards
  through its letters. A wrong composite guess requires at least one
  wrong microstep. With erasing allowed the same proof on the full
  graph bounds the result by $d_*$, sharp by idle insertion. The
  clock-free degree $d_*$ itself is monotone under all such substitutions.

### Recognizing an established class

The union of these levels is exactly the regular languages with
syntactic monoid in $\mathbf{ER}$. This algebraic identification of
componentwise injectivity is known, see
[Barloy, Fact 6.42](https://www.barloy.name/pdfs/these.pdf#page=150).
Here is the argument, also useful for [the reverse test](random-classes.md).

Use word transformations in reading order. In $\mathbf{ER}$ the
submonoid generated by idempotents is $\mathcal R$-trivial, meaning
different elements have different principal right ideals within that
submonoid. Without an internal collision every idempotent fixes each
point it sends within the same component. Otherwise the word merges
that point with its fixed image inside the component. Thus multiplying
on the right by idempotents only moves images downstream or leaves them
unchanged. Mutual reachability forces equality.

Conversely let $pa=p'a=q$ be an internal collision and take return
paths $b,c$ from $q$ to $p,p'$. Positive idempotent powers of $ab,ac$
reset the pair to $p,p'$ respectively. Such powers exist by eventual
periodicity. Alternating the two idempotents keeps changing the image
of $p$ forever, impossible along a descending chain of right ideals
in a finite $\mathcal R$-trivial monoid.

[Run the classifier](../GENERAL.md#run-the-classifier) · [Finite checks](check_regular_classes.py) · [Bounded error and two directions of reading](random-classes.md)

# A path formula for the cost of testing a computation

[Reuse model and lower bound](reuse.md) · [Classifier](regular_classes.py) · [Checks](check_reuse.py)

## ER137 · Two prices for progress

Use the [ER106 class](random-classes.md#er106--counting-visible-changes-instead-of-transitions).
The reachable minimal DFA has an idle letter, reachability is a
partial order, and each letter acts by an order-preserving idempotent.
These are finite tests. They include every commutative idempotent
action with an idle, as well as noncommuting examples.

We want one sampled reversible program to get up to $a$ reports
on each of $b$ runs right together, with error at most $\epsilon$
per list. Runs restart and the program sees neither the observations
nor a run index. For $0<\epsilon\le1/2$ put
$$
                    T=\min(n,ab/\epsilon),\qquad B=\min(n,b/\epsilon).
$$
On a path $P$ of strict transitions let $v(P)$ count changes of
answer and $s(P)$ count the other strict transitions. Uniformly
over the parameters, the minimum width is
$$
     \boxed{\displaystyle W(n;a,b,\epsilon)=
                 \Theta_L\left(\max_P T^{v(P)} B^{s(P)}\right).}
$$
The maximum is taken **after** pricing the transitions. The path
attaining it can change with the observation contract.

Every strict transition is a crossing in ER136 because the letter
fixes its destination. If the answer changes, the letter itself is
a delay with the empty distinguishing prefix. This proves the
lower bound. For the upper bound we give a randomized simulation
of the whole DFA.

### How to keep an estimate useful after arbitrarily many loops

Let $D$ be the number of states. Take a large integer $C$ depending
only on $D$. Give each state $p$ a number $N_p$ of copies by taking
the largest product along a path to $p$, using $\lceil CT\rceil$
for a visible step and $\lceil CB\rceil$ for a silent one. The
total is within a language-dependent factor of the formula. Let the
machine report the color of its current copy's DFA label.

Some useful inequalities for $u<p$ are
$$
 N_u\le N_p/(CB),\qquad
 N_u\le N_p/(CT)\ \text{if the colors differ}.
$$
If they agree but a path between them visits the opposite color,
$N_u\le N_p/(CT)^2$. These follow by concatenating paths.

For a letter $x$ divide the states into fibers
$A_y=\{u:ux=y\}$. Idempotence puts $y$ in its own fiber.
Every member is at most $y$ in reachability order. If the
machine's estimate was at most the truth, moving anywhere within
its own fiber preserves that invariant, by monotonicity of $x$.
Start at the true initial state.

First suppose $T<n$. At each tick choose a fresh uniform permutation
of all the copies in each fiber. For a fixed input consider a segment
where the truth is constant at $p$. At entry from an exact estimate
of the previous truth, the new estimate is uniform in a fiber
containing the $N_p$ copies of $p$. Hence each copy has mass at most
$1/N_p$. The same bound holds at startup since $N_{\rm start}=1$.
Throughout the segment injections cannot increase the maximum
point mass. This is the reason repeated loops cause no cumulative
loss in the estimate **at a specified time**.

Require an exact estimate just before every strict step of the true
run. There are fewer than $D$ such checkpoints. At the end of each
segment the chance of a wrong label is at most $D/(CB)$, summing
the masses of labels below the truth. At any requested tick the
chance of a wrong color is at most $D/(CT)$. Apply the segment
argument conditional on exactness at earlier checkpoints. Use
a union bound for the first failed checkpoint and for requested
errors with all preceding checkpoints correct. Do not condition
on the requested reports inside a segment. Per run the total is
at most $D^2/(CB)+aD/(CT)$, which fits $\epsilon/b$ for large $C$.

### When a report is requested at nearly every tick

If $B=n$, use the exact construction of ER99. Suppose $B<n$ and
$T=n$. The preceding argument could charge order $1/n$ at each
of $n$ observations, leaving a constant error. To make the whole
segment safe use slightly growing capacities
$$
                  N_p(t)=N_p+\lfloor t N_p/n\rfloor,\qquad 0\le t\le n.
$$
Map the old copies of each fiber by a fresh uniform injection into
the new copies of **only its members of the same color as $y$**.
This fits. If any opposite-color members occur, the increase in
copies of $y$ alone is at least $\lfloor N_y/n\rfloor$, enough to
absorb them all since each has at most $2N_y/(Cn)$ old copies.
Otherwise capacities have only increased. Disjoint fibers give a
global injection. Pad every tick to peak size to obtain permutations.

Again at segment entry from the correct preceding label each new
copy has mass at most $1/N_p$. The estimate stays below or equal
to the truth and the checkpoint error bound becomes $2D/(CB)$.
The entry report is correct. Consider the **first** wrong color
during a loop on $x$ at true state $p$. Immediately before it the
estimate $u$ had the color of $p$. Its new color must equal the
color of $ux$, which differs from that of $p$. Therefore
$$
                           u<ux<p.
$$
The first inequality uses the color difference, the second uses
$ux\le px=p$ and the other color difference. The path has changed
color twice, so $N_u/N_p\le 1/(Cn)^2$. Before any one tick the
total mass on all such labels is at most $2D/(Cn)^2$. Summing
over the entire run costs at most $2D/(C^2n)$, which fits because
$B=b/\epsilon<n$. Including checkpoints, take for instance
$C=16(D+1)^2$. Finally union bound over the $b$ restarted runs,
without assuming independence. This completes the proof.

## ER138 · One path can replace another as the expensive one

With the same number $n$ of requested reports and constant error,
one word with $n$ observations costs $\Theta(n)$ for the occurrence
of all five event types. Asking at the end of each of $n$ words
costs $\Theta(n^5)$. The subset automaton has five strict advances
and the answer changes only on the last. The idle permits arbitrary
spacing. Both cases count peak states per run.

Here is an example with two competing paths. Use two disjoint
alphabets, each consisting of two alternating symbols, plus an idle.
From Start, the first symbol of either prescribed pattern enters its
branch. Other symbols loop at Start. On a branch, greedily advance
on its next expected symbol, ignore the other symbol of that branch,
and go to a common terminal state on **any** symbol of the other
branch. Finishing either pattern also goes to the terminal state.

* The long branch has length five. Report no until completion.
* The short branch has length three. Flip the answer on each advance
  along this pattern, starting at no. The terminal state reports yes.

These rules are idempotent and order preserving on the two chains
with common endpoints. The [finite check](check_reuse.py) verifies
minimality. Early exits have no greater cost than completing their
own branch. The width is therefore
$$
               \Theta(\max\{TB^4,T^3\}).
$$
At full observation and fixed error the two terms exchange order
at $b\asymp\sqrt n$. Taking the maximum number of color changes
and then filling out the longest path with silent steps would
incorrectly predict $T^3 B^2$.

### Composition on independent alphabets

Take two such tasks over disjoint event alphabets, the other
task staying idle at each letter. Include a shared idle. Report
the XOR of their answers. The combined width is the product of
the two widths up to constants, at the **same** $(n,a,b,\epsilon)$.
Indeed the reachable graph is the grid, and each edge keeps its
type. Paths maximizing the two factors can be concatenated.

To see that minimization preserves the grid, a differing first
coordinate admits a suffix distinguishing the two first states
and a suffix equalizing them. For the latter, drive both to the
top of the order. Such a top exists since every two states have
a common upper bound by concatenating their access words and using
monotonicity. A word taking Start to the top takes every state
there. Choose the suffix that makes the XOR differ, since the
other coordinate stays frozen. The other case is symmetric.

[Classifier](regular_classes.py) · [Research overview](../GENERAL.md)

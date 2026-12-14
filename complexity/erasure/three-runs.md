# How should three possible futures diverge?

[Finite prediction game](prediction-trees.md) · [Two runs](mistake-refresh.md) · [Exact check](check_three_runs.py)

## ER155 · Three paths in a full tree

Use [ER151](prediction-trees.md) with all $2^g$ paths, in a common
coordinate order. Write $F_g(r)$ for the fair binomial CDF and
$J_g(r)=F_{g-1}(r)F_{g-1}(r-1)$. For $g\ge2$,
$$
 C_{r,3}(\{0,1\}^g)=T_g(r)=
 \frac{F_{g-1}(r)J_{g-1}(r-1)+F_{g-1}(r-1)J_{g-1}(r)}{2}.
$$
A worst list splits one path from the other two immediately,
then splits the pair at the next question.

**Why an ordinary fair coin at each node is optimal.** Choose
independent fair bits at all internal nodes of the tree. Equivalently
take any deterministic rule and apply a uniform tree automorphism
to both paths and predictions. Indeed the group acts transitively
on the rules, by swapping children to match at the root and then
recursing on each subtree. Thus a uniform random image of a worst
list against fair predictions has the same average payoff against
*every* deterministic rule. This proves optimality for any list
size. It also gives a finite calculation without linear programming.
At each possible split, average the products of the two child
successes at budgets $(r,r-1)$ and $(r-1,r)$. Empty lists always
succeed. Keep the vector over all budgets for each shape since the
same children must realize both products.

A single path gives $F_g$. Two give $J_g$ by
[ER149](mistake-refresh.md) and opposite first bits. For three paths
a $1+2$ split gives the displayed minimum among those splits, since
the pair can minimize both budgets simultaneously. For $g=2$ the
three distinct paths attain the minimum (a rule misses one of four
paths at budget one, uniformly). For $g\ge3$ a $0+3$ split costs at
least $(T_{g-1}(r)+T_{g-1}(r-1))/2$ by induction. To verify that
this is at least $T_g(r)$, put
$(a,b,c,d)=(F_{g-3}(r-i))_{i=0}^3$ and
$(p,q,s)=(a-b,b-c,c-d)$. By binomial recursion, 32 times the
difference is
$$
 p(3q^2+10qs+8qd+4s^2+4sd)
 +q(2q^2+9qs+4qd+8s^2+8sd)\ge0 .
$$
This proves the formula, including budgets outside the interior.

## ER156 · Four copies in arbitrary order

In the [freely interleaved language](fork-products.md) with four
copies and three replays the supremal joint success at cubic width
is $T_4(2)=69/256$. Exactly that success costs $\Theta(n^{11/3})$.
The upper construction uses a **finite exhaustive lemma** below.

**Obstruction.** In each experiment of ER126 take three words
on one schedule. Give the singleton a uniform first bit and the
pair its opposite. Split the pair uniformly at the next bit. Use
independent fair bits everywhere else. For any deterministic
program one branch wins each split and the remaining labels are
independent fair strings. Thus all three words have at most two
mistakes with probability $T_4(2)$. More generally this gives
$T_g(r)$ for $g\ge2$. The count of high-mistake successes in
[ER148](mistake-refresh.md) applies to each marginal, proving the
upper bound on the supremum.

At equality, condition on any singleton word with at most two
mistakes. The pair still has probability at least
$J_3(1)=3/16$ of staying within budget. Thus each failed
low-mistake word costs at least $(3/16)2^{-4}$ in the comparison
with $T_4(2)$, and each successful high-mistake word can contribute
at most $3\cdot 2^{-4}$. This gives the same loss bound in every
test as ER148. To get the preliminary cubic lower bound use the list bound
at budget one, since $T_4(1)=3/256<T_4(2)$. A single word would
give too little here, as $T_4(2)<F_4(1)$.
Applying [ER127](all-jumps.md) with $r=k=2$ gives $W=\Omega(n^{11/3})$.

**Finite lemma.** Run [ER149](mistake-refresh.md) on any three
lists of four distinct coordinates with arbitrary types. The
probability of at most two mistakes on each is at least $69/256$.
The [executable proof](check_three_runs.py) renames and flips
coordinates to fix the first list in order with all bits zero.
There are $4!2^4=384$ choices per remaining list. Interchanging
the last two makes 73,920 cases including repetitions. For each
initial guess vector group the lists by identical first refresh
records. Lists with no mistake already succeed. Recurse independently
on the suffixes within each distinct group, decreasing the budget
by one. This enumerates all possibilities because record sequences
that diverge never access the same fresh table. At most nine fresh
bits are read after the four initial bits. The minimum numerator
over denominator 8192 is 2208, attained in 576 cases.

**Attainment.** Extend the first-appearance lists to full lists
for analysis. ER150 implements the rule with $r=2$ and sum errors
$O(1/h)$ also for three words. This gives cubic width strictly
below $T_4(2)$. At equality use its sampled third exception with
$h=\lceil n^{1/3}\rceil$ and $\lceil K n/h\rceil$ marks.

If all first pairs agree, conditioning on guessing that pair right
already gives joint probability at least
$\tfrac12(1-3/8)=5/16>T_4(2)$ unconditionally, by a union bound
on the three suffixes. Otherwise some first pair is unique. Force
that list to miss on its first three coordinates and hit on the
last. Its first mistake is immediate, so its subsequent tables are
private. For the other lists, prescribe any compatible initial vector
that misses the selected first pair. They may each make one initial
mistake. If their refresh records differ, prescribe all subsequent
guesses right. If they coincide, prescribe the shared vector to
match one suffix completely. The other suffix can miss once more
and use its private refresh to finish. Thus an event of probability
bounded below by a positive constant gives **exactly** one list
requiring three exceptions, with no ordinary coordinate seen before
the third. This event is disjoint from the full-list baseline.

A mark at the third launch suffices. If the actual list stops
before that launch it already fits, which only improves this bound.
The gain pays for sum errors for sufficiently large fixed $K$, as
in ER150. The width is $O(n^{11/3})$.

## ER157 · Can order alone spoil the optimum?

Is $T_g(r)$ attainable as a supremum at width $O(n^{r+1})$
for three replays in all orders? Does the refresh rule itself
always achieve this in the finite game? For two runs a diagonal
term pays for each shared refresh. With three runs a third path
can condition on the same guess that created a shared refresh
for a pair. Accounting for this dependence is the remaining step.
A failure of one rule would still leave open the optimum over rules.

[Research priorities](../FRONTIERS.md)

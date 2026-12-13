# Five ordinary states never settle

**ER49.** In the [ER9 review](ER9-review.md), six ordinary states
reach their limiting fraction of reversible states after nine bits.
Seven reach theirs after six. **Five never reach theirs.** Even the
best lower bound obtained by keeping four leaders is strictly below
the limit at every finite depth.

There is a trap in extrapolating this example. In exact arithmetic
the best normalized four-leader sum stays unchanged from depth 45
through depth 97. It increases at 98, 99 and 100. We can prove there
are infinitely many increases and give a uniform bound on the
uncertainty, even during a long plateau.

## Bounds that converge effectively

Use the backward weights of ER9. Let $S_j$ be the sum of the largest
$j$ weights, with maximum $a=S_1$. Take maxima over all attainable
vectors at depth $n$ with cap five, starting at $(1,1)$ at depth
zero. Put

$$
 U_n=\frac{\max a}{2^n},\qquad
 L_n=\frac{\max S_4}{4\cdot2^n}.
$$

The first sequence decreases weakly by the doubling bound and the
second increases weakly by retaining all cross pairs in a two against
two split. Start at $n=1$, when four slots are available. By ER9
$U_n=F_5(n)/2^n$. For each vector the forest inequalities of ER9 give

$$
 a'''\le S_2''\le a'+S_3'\le 4a+S_4 .
$$

So $U_{n+3}\le (U_n+L_n)/2$. The interval width at least halves
every three steps. This part works for every cap of at least four.
At five, [integer computation](check_five.py) gives the common limit
$\lambda$ in the strict interval

$$
 \frac{3347747778030095686803344036928}{2^{102}}
 <\lambda<
 \frac{3347747778030095703539925909504}{2^{102}} .
$$

This fixes the first 17 digits after the decimal point,
$0.66022683565711304\ldots$.

## An unequal quartet can always improve

Suppose the current five weights are $a\ge b\ge c\ge d\ge e>0$
with $a>d$. Split $(a,d)$ against $(b,c,e)$ and retain just

$$
       a+b,\quad a+c,\quad d+b,\quad d+c,\quad a+e .
$$

These are distinct **pairs**, even when values tie. The first four
are in decreasing order and sum to twice the old top four sum.
If $a+e>d+c$, the normalized sum improves. Otherwise define
$g=d-e$, $X=a-d$ and $Y=b-c$. Sorting these five values gives

$$
 g'=g-(a-c),\qquad (X',Y')=(X+Y,X-Y).
$$

In particular $a'-c'=X$. Every two steps without improvement
double $X$ and subtract at least the old $X$ from $g$. This
cannot persist since $X>0$ and $g$ must stay nonnegative.
Using only the indicated pairs is legal. Greedy selection could
only improve the continuation.

## Why ties cannot end the search

It remains possible in principle that the best sum is reached by
four equal leaders, after which no leading weight can more than
double. We must inspect **how the tie was created**.

At depth two we can restrict to $(3,3,2,2,1)$ by the prefix-sum
bounds and witness in ER9. For all later steps take the greedy top
five pairs. With one label alone all entries are at most $a$.
With a one against four split the five entries are the four cross
sums and one largest singleton $a$. Centering the split at $a$
dominates centering it at any other weight, since the sum of the
two possible centers is shared and the other three sums increase
weakly. Thus keep only the centered star and two against three
splits. All weights remain positive.

In this restricted search **a unique leader with four equal
runners-up never occurs**. In a centered star the smallest entry
$a$ is strictly below all four cross sums. For a two against three
split write the sides as $p\ge q$ and $r\ge s\ge t$. A unique
maximum requires $p>q$ and $r>s$. The runner-up is
$\max(p+s,q+r)$, strictly above all singletons. It can occur
only at $p+s,p+t,q+r$, at most three times. This proves the
claim including ties among the smaller weights.

Follow any such maximizing path. At the **first** occurrence
of four equal leaders, a star would require four equal smaller
weights in the parent, which we just excluded (the parent
cannot already be all equal). A two against three split needs
both row maxima and at least two column maxima tied. Its four
equal sums therefore use a rectangle. Their sum is twice the
sum of the four incident weights, at most twice the parent's
top four sum. The normalized sum of the tied leaders can never
grow thereafter by the doubling bound.

Consequently if a maximizing path at depth $n$ has ever tied,
its best final normalized sum is at most the normalized sum at
an earlier **unequal** quartet. If it never tied, the quartet
at $n$ itself is unequal. In either case the preceding construction
eventually beats $L_n$. Depth one is smaller than depth two directly.
Thus $L_n<\lambda$, and the three-step inequality forces
$U_n>\lambda$ as well. $\square$

## Independent check of ER9

I found no gap in the backward recurrence, pruning, four-state
induction or the cap-independent bound. In particular the pruning
compares the best **remaining objectives**. It would be insufficient
to assume coordinatewise domination of each corresponding next
vector. The affine check in the review tests both coefficients
of every required comparison over the whole parameter ray.

As a separate calculation [the checker](check_five.py) propagates
masses **from the root**. Its only use of the backward implementation
is after the forward results are computed, to compare answers and
bound the five-state limit at depth 100.

Here is the reduction used to keep the forward calculation small.
Fill each layer with distinct residual slots up to the cap, except
for four slots at the penultimate layer, two at the output and one
at the root. Spare slots can have zero mass. Each step places the
current masses in distinct cells of a square array indexed by the
two next-state choices. For each destination keep its row sum or
its column sum. The maximum over these choices gives the ordinary
forward copy calculation, since later costs are monotone.

Fix any linear continuation by fixing all later choices. Its
nonnegative coefficients weight the active rows and columns.
Order each side by decreasing coefficient with inactive positions
last. A cell's score is the sum of its two coefficients. By
rearrangement the largest masses can occupy the highest scores
in order, with ties respecting the order along rows and columns.
The checker grows every such placement one cell at a time, always
requiring any neighbor above or to the left to be present. It
tries every split of the destinations between active rows and
active columns. Independent ordering of the two sides is legal
because the active destinations are disjoint. Discarded sums
correspond to inactive positions, which still exist as cell
indices. The retained placements are feasible and include an
optimum for every continuation. Prefix pruning is valid by the
same symmetry of linear continuations as in ER9.

This reproduces all 40 finite maxima for caps four through seven
and lengths one through ten, including $652,678,686,688$ at ten.
The forward search grows quickly. The depth-100 bound uses the
backward recurrence alone.

## What is left?

**ER50.** Is $\lambda$ rational? Neither strict enclosure at
every finite depth nor a long interval of unchanged lower bounds
settles this. One concrete intermediate target is to bound the
spacing between strict increases in $L_n$ along optimizing paths.

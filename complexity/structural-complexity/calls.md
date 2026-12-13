# What must a caller know about a running time?

Two implementations solve the same three-answer problem. They
differ in one yes/no question. They have the same optimal mean
query count for **every distribution on the full inputs**, and
the same worst-case count. Even optimizing the expectation of
$2^{\text{time}}$ under every distribution cannot tell them apart.

Put one implementation at every step of a loop. Continue only
on answer 1. Report the answers up to and including the first
other answer, with at most $r$ calls. The two optimal worst-case
query counts can be

$$
4(r-1)+(r+2)\qquad\text{and}\qquad r(r+2)
$$

for every $r\ge3$. The algorithm may probe future calls before
deciding whether it needs them.

[The construction](masked.md) gives these costs. First we
identify exactly the information needed by such a caller.

## DT1 · A finite description of the time cost

A problem has a finite nonempty input set $X$, a finite menu
of unit-cost deterministic questions and a required answer
$f(x)\in Y$. Assume $Y=f(X)$ and some exact decision tree exists.
A prior affects only how the cost is measured. Correctness is
required on every input, even ones of probability zero. All
worst-case costs below are deterministic.

For an exact tree $T$ put
$d_T(y)=\max_{x:f(x)=y}\mathrm{depth}_T(x)$.
Keep the coordinatewise minimal vectors $d_T$, a finite set
$\mathcal P$ because each question need only be asked once on a
path. For nonnegative integer continuation costs $c_y$ write

$$
F(c)=\min_{d\in\mathcal P}\max_{y\in Y}(d_y+c_y).
\tag{1}
$$

One can compute this set without listing callers. At each input
restriction $U$, use coordinates in $f(U)$ only. At constant
restrictions return the zero vector. For each splitting question,
pick a minimal vector for each reply, take the coordinatewise
maximum over replies where that answer is possible, then add
one. Pool all choices and discard dominated vectors. This
recursion follows by cutting a tree at the first question.
It is finite and can be expensive.

### Callers and the right to speculate

A caller is a finite rooted tree. Each internal node uses a
fresh problem instance and branches on its answer. The required
result is the reached leaf, so it specifies the entire path.
The inputs at **all** nodes range over their Cartesian product.
There is no probabilistic assumption. An optimizing algorithm
can ask any question of any instance at any time, even in a
branch that may never be needed. A single question concerns one
instance. There is no mandatory call boundary.

**Theorem.** The exact optimal worst-case count is obtained
by assigning leaves cost zero and evaluating (1) from the
bottom up. In particular, speculative or interleaved queries
cannot improve this count.

**Proof.** For the upper bound finish each reached instance
using the optimizing tree in (1) and then follow the answer.

For the converse keep the current nonempty input restriction at
every node, initially the whole set. After any observed history
the joint restriction remains a product. Recompute the proposed
value using the restricted problems. Ignore unavailable answers.
For a constant restricted problem this just selects its required
child. The value of each node is monotone and 1-Lipschitz in
the maximum norm of its child costs, by (1).

A query at one node admits a reply for which that node's
value drops by at most one. Otherwise asking this query first
and using the optimal restricted strategies would contradict
its current value. Child costs at that node have not changed.
All its ancestors pass on a drop of at most one, by monotonicity
and the Lipschitz bound. This includes a node off the feasible
path, whose cost is then irrelevant. An adversary chooses such
a reply at each step. Every finite sequence so obtained has
a compatible global input. At termination the leaf is forced,
hence every answer along its path is forced and the recomputed
value is zero. At least the initial value in queries was required.
$\square$

The fresh-instance condition is used here. If the same input
were shared across branches, different occurrences could require
opposite adversarial replies to the same query.

### Necessity and bounded overhead

Every nonnegative integer continuation vector is implementable.
After answer $y$ demand $c_y$ independent unknown bits by
ordinary binary questions. The theorem makes this an exact
measurement of $F(c)$. Conversely a proposed vector of deadlines
$b\ge0$ is feasible exactly when, for $M=\max b_y$,

$$
F(M{\bf1}-b)\le M.
$$

Thus these experiments recover all the minimal vectors. In
particular $\mathcal P_A=\mathcal P_B$ is necessary and
sufficient for interchangeability in every such caller.
It suffices to try deadlines bounded by the larger menu size.

For one substituted instance the largest possible increase on
using $B$ in place of $A$ is the positive part of

$$
\max_{a\in\mathcal P_A}\min_{b\in\mathcal P_B}
                 \max_y(b_y-a_y).
\tag{2}
$$

Indeed replace an optimal local vector by its best match and
apply the Lipschitz bound up the tree. For a maximizing $a$
use the continuation $M{\bf1}-a$. Minimality gives $F_A=M$,
and the other value is exactly $M$ plus the displayed expression.
A zero increase is available by omitting the instance.

With **unboundedly many fresh uses**, equality of the sets is
also necessary for an additive overhead bounded independently
of the caller in both directions. Chain a separating experiment
$k$ times by attaching a fresh copy to every leaf. Costs add
by $F(c+t{\bf1})=F(c)+t$, so any strict difference grows
linearly. In one direction, replacing A by B costs at most a
bounded additive amount across arbitrary repetitions exactly
when every vector of A has a coordinatewise no-larger match
in B.

## DT2 · Why the third answer matters

For two possible answers, every reduced exact tree has both
answers at maximum depth. The parent of a deepest leaf has
only leaf children, and they cannot all agree after pruning.
Thus the entire minimal set is the one vector $(D,D)$, where
$D$ is the ordinary worst-case complexity. A single answer is
trivial. [DT3](masked.md) shows that three answers already permit
an unbounded failure of this scalar rule.

The binary side is related to a stronger existing result.
[Montanaro's composition theorem](https://people.maths.bris.ac.uk/~csxam/papers/composition.pdf)
allows arbitrary outer relations with Boolean-valued inner
relations in its model. See also [Jain, Klauck and Santha on
direct sums](https://arxiv.org/abs/1004.0105). Our observation
here is the full returned path of a caller with fresh inputs.
Requiring only a function of that path may admit shortcuts.
[Experiments beyond a full return](partial-return.md) explore
that boundary. [A preview of future costs](returning.md) then
separates two devices even the partial-return tests cannot
distinguish.

## DT5 · When all priors really do suffice

There is another positive case. Suppose every question is
binary and the answer identifies the entire input. Then
optimal expected time under all strictly positive priors
determines $\mathcal P$ exactly.

Prune non-splitting questions. Each remaining tree has exactly
one leaf per input and Kraft equality $\sum_x2^{-d_x}=1$.
For any such depth vector $d$ choose prior $p_x=2^{-d_x}$.
For any competitor $e$, writing $q_x=2^{-e_x}$, its excess
expected cost over $d$ in bits is

$$
\sum_x p_x(e_x-d_x)=\sum_x p_x\log_2(p_x/q_x)\ge0,
$$

with equality only for $q=p$. So the measured optimum equals
the entropy of $p$ exactly when that depth vector is attainable.
This is the usual binary coding calculation applied in reverse.
For background on restricted identification questions see
[Filmus and colleagues on Twenty Questions](https://www.cs.toronto.edu/~yuvalf/frugal2.pdf).

For a coarser answer several leaves can share a label and give
different running times even on inputs with that same answer.
[The seven-input example](deadlines.md) isolates the failure for
individual input deadlines even with a Boolean result.

[Finite checks](check_calls.py) compare the recursion with
unrestricted global search, including speculative queries.

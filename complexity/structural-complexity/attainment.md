# Can any finite computation pay the full replacement price?

**DT24. Yes, attainment is decidable.** Work with finite tables,
zero error, private coins, worst fixed-input expected probe count
and arbitrary finite search clients with independent external
inputs, as in [DT19](private-coins.md). Given A and B, one can
decide whether some finite client $C$ satisfies

$$
R_B(C)-R_A(C)=d,\qquad d=\Delta_0(A,B).
$$

The decision is a finite Boolean combination of rational linear
conditions with existentially quantified real variables. A yes
answer gives a way to construct a finite client. Neither the
decision procedure nor the client size is claimed to be efficient.

[DT21](unattained.md) shows why this is a separate problem from
computing $d$. The difficulty is that a rare event can carry a
large charge. A finite test cannot charge an event of probability
zero. There is a second subtlety. **Learning the final charge can
help the algorithm decide how to verify its answer.** We keep
that information explicitly.

## A game with two possible bills

Fix $m=|Q_A|$. A history $h$ lists distinct A questions and
their replies. Keep only histories consistent with some A row.
Let $U_h$ be those rows and $Y_h=f_A(U_h)$ their possible
answers. Every history admits STOP. At other moves the question
may be any still unused probe. Replies must keep $U_h$ nonempty.

Nature draws a hidden B input $v$ and supplies requests until
STOP, then reveals a sign $\sigma\in\{-1,1\}$. It may correlate
all its choices with $v$. The algorithm sees the requests as
they arrive, buys B probes, and commits to each reply before
seeing the next request. It can also probe B after seeing the
sign. Its score, which it minimizes, is

$$
\#\text{B probes}-|h|+L\sigma .
\tag{1}
$$

Here $L$ is a positive integer. Cache probe replies. A strategy
must finish with a **certificate** on every play of positive
probability. If $V$ is the set of *all* B inputs consistent with
its B observations, the requirement is

$$
f_B(V)\subseteq Y_h .
\tag{2}
$$

In particular even a zero-probability input in $V$ matters.
A strategy may abandon a transcript on a play of probability
zero. In an actual client that will mean solving the problem
afresh, at finite cost. Prematurely imposing (2) after each
reply could exclude strategies that verify later.

Represent Nature by unnormalized masses for each $v$.

* At the root $w_\varnothing(v)\ge0$ and $\sum_v w_\varnothing(v)=1$.
* At $h$, split $w_h(v)$ into stop mass $s_h(v)$ and request
  masses $p_{hq}(v)$, all nonnegative. For **each** legal
  reply $r$ put $w_{hqr}(v)=p_{hq}(v)$. A reply is a choice
  of the algorithm. Its alternatives are not a probability split.
* Write $g_h(v)$ for the signed fee mass at STOP. The two
  possible sign masses are
  $$
  \tfrac12\left(s_h(v)\pm g_h(v)/L\right).
  \tag{3}
  $$
  Require $g_h(v)=0$ if $s_h(v)=0$. We will choose $L$ large
  enough for both signs to have positive mass at every
  positive stop.

These flows describe a distribution over deterministic policies
with terminal signs. For each $v$ of positive mass, sample the
action at every reached history using its proportions, filling
unvisited branches arbitrarily. This gives a distribution on
finite trees. Conversely a mixture of such trees gives these
flows. Correlations between unvisited branches never affect a
play.

The balancing constraints are

$$
\boxed{\quad \sum_{h:\ x\in U_h}g_h(v)\le0
       \qquad\text{for every }v\text{ and every A row }x.\quad}
\tag{4}
$$

The sum is the expected fee, times the prior mass of $v$, if
the algorithm always answers as $x$ would. Crucially $x$ ranges
over **all** rows, including those of a different answer from
$v$. An external input must be legal with every source row.

## Decision rule

Seek flows as above such that every pure strategy meeting (2)
on the support has mean score at least $d$ for all sufficiently
large $L$, with the **same** $w,p,s,g$.

This is a finite linear decision problem. A pure strategy
can be specified using just the two sign labels and no
numerical value of $L$. The finite list covers every choice
a solver could make for any given $L$. A strategy record
includes its B questions and replies. For each fixed $v$ and
terminal history $h$ that it reaches on the corresponding
request sequence, let $k_+,k_-$ be its B costs for the two
signs. Include the following contribution once per such pair.

$$
\underbrace{g_h(v)+s_h(v)((k_++k_-)/2-|h|)}_{\alpha_{vh}}
 +\frac1L\underbrace{g_h(v)(k_+-k_-)/2}_{\beta_{vh}} .
\tag{5}
$$

There is no product of unknowns. Costs of a fixed strategy
are integers. The reached histories can be listed by branching
on requests and using the strategy's replies at input $v$.
For zero stop mass both terms vanish. The strategy is admissible
if at every reached pair with positive stop mass both signs
end with (2). Put $\alpha=\sum\alpha_{vh}$ and
$\beta=\sum\beta_{vh}$. Require for each strategy

$$
\text{inadmissible}\quad\text{or}\quad
\alpha>d\quad\text{or}\quad(\alpha=d\ \land\ \beta\ge0).
\tag{6}
$$

This compares the constant and $1/L$ coefficients in order.
Strict inequalities and zero tests are intentional. A feasible
system has a rational point, by splitting into finitely many
rational linear systems and using rational elimination.
At that point choose an integer $L$ above all ratios
$|g_h(v)|/s_h(v)$ on positive stops and above
$-\beta/(\alpha-d)$ for admissible strategies with $\alpha>d$.
The finite game now guarantees at least $d$.

## Why any attaining client passes

Take an optimal A algorithm and a hard distribution on
$(v,z)$ for B, where $z$ is the external input. Finite
minimax provides both, with rational weights. Let $R=R_A(C)$.
Every correct B algorithm costs at least $R+d$ in expectation
under the hard distribution. The distribution may correlate
the two inputs even though the legal domain is a product.

Draw $(v,z)$ and a pure A tree from the optimal mixture.
Answer its external probes from $z$. What remains is a policy
on A. At each possible STOP record the fee
$$
b=|h|+\#\text{external probes}-R .
$$
Use cached distinct probes. Each permitted history is a real
run of that tree on some A row with the same $z$. Thus the
fees are bounded. For any integer $L>\max|b|$, draw the sign
at that leaf with conditional mean $b/L$. The resulting $g$
is the original fee mass, independent of $L$. Optimality on
every $(x,z)$ gives (4).

Take any admissible strategy in this game. B can run the
chosen A tree, forwarding external queries and using that
strategy for replies. At the end it knows $b$, can sample
the sign and run the strategy's final verification. If (2)
holds it returns the tree's output. This is correct since the
actual answer has a compatible row and the external input is
unchanged. If verification fails, B solves the original task
from scratch. This branch has zero probability under the hard
distribution, and ensures correctness on the whole domain.

The expected cost minus $R$ is exactly the mean score (1).
Indeed $L\sigma$ has conditional mean $b$, even though the
verification cost may depend on the sign. The strategy sees
only the queries and the sign, so the flows give its actual
play probabilities. It follows that every admissible strategy
scores at least $d$ for every sufficiently large $L$. This
proves necessity of (6). The random sign is the reason we
can dispense with an unbounded terminal alphabet.

## Why a passing game gives a finite client

Fix a rational solution and a sufficiently large integer $L$.
For each positive-prior $v$, take a list of equally weighted
policies with signs realizing its conditional flows, using a
common list length $D$ by clearing denominators. The external
input may use any such list and any permutation of it. It has
$D$ roots. A root contains one policy. The index $v$ used to
design the list is not a restriction on the actual device input.

Use the [packet construction of DT19](private-coins.md#the-client)
with $D$ roots. Pad to $m$ requests with blanks. A path has
$m+1$ packets, one at each depth, ending with the sign.
Each packet carries a free tag, and each nonterminal packet
has a fresh routing bit in the next address along with the
reply. The full address includes the root and all previous
address choices. Include dummy entries off the policy paths.
All tags and routing bits are unrestricted. The client asks
for one full path with reported packets and replies compatible
with the actual answer, and the first $m-|h|+L(1+\sigma)$
bits of an independent ordinary string. Each packet costs
$W$ through independent additive shares. Put

$$
T=(m+1)W+m+L .
$$

A picks a uniform root and answers honestly. By (4), its
worst expected cost is at most $T$.

For the lower bound sample $v$ from the prior, use its list in
uniform random order, draw fair independent tags and routes,
and use zeros for the ordinary bits. First work with whole
packets at price $W$. The resulting distribution on logical
inputs has a least positive atom $\rho>0$, **independent of
$W$**. Choose $W$ with $\rho W>m+2L+d$.

Consider any correct deterministic weighted solver. Tags
force all reported packets to be read. If the solver ever
reads an extra packet on the support, its expected cost
already exceeds $T+d$ by the choice of $W$. Otherwise it
always follows one path in order on the support. A jump
over a depth can be made wrong by changing the unseen routing
bit in the skipped parent, still on the support. A conflicting
read at a visited depth forces an extra packet outright.
A first child address therefore commits the preceding reply
before any further information arrives.

Before reading its first root the solver may probe B. Whichever
root it picks, its policy has the conditional law for $v$
because the permutation is hidden and uniform. On the support
the solver gets only that policy's successive requests, the
terminal sign and independent noise. This realizes a mixture
of strategies in the finite game. B work before a request
may be performed just after receiving it while ignoring it.
Work during padding can be performed at STOP. The ordinary
bits supplied in this simulation are zeros.

At output, every B input compatible with the B observations
can be substituted with the **same** external input. Correctness
therefore forces (2), even if the substituted pair has zero
probability. The strategies are admissible. Each ordinary
bit reported is mandatory by varying it, so the expected
cost is at least $T$ plus the mean game score, hence at
least $T+d$.

For unit probes take uniform compatible sharings conditional
on each logical input. Simulating partial reads with fresh
uniform shares and buying the packet at the last share
preserves the transcript law and only saves cost, exactly
as in DT19. Fixing those simulation coins gives correct
weighted solvers. The lower bound thus holds also for mixtures
of unit-query algorithms. We have $R_B(C)\ge T+d$ and
$R_A(C)\le T$. Equality of the gap follows from the definition
of $d$. $\square$

## Executable version

[attainment.py](attainment.py) uses [the rational value
solver](expected_cost.py) and Z3 over linear rational arithmetic.
It avoids listing all strategies by minimizing (5) from the
leaves. Write costs as pairs in lexicographic order.

* At a history and a remaining B set $V$, an incompatible
  $v\in V$ with positive incoming mass makes the branch
  impossible. Otherwise a finite strategy exists by reading
  all remaining B probes. At STOP one can verify by computing
  membership of $f_B(v)$ in $Y_h$. All negative leaves have
  zero mass. Any successful verification can be extended to
  decide membership by completing the zero-mass branches.
* For each sign minimize verification costs by the usual
  decision-tree recursion with weights $(s/2,\pm g/2)$.
  Sum them and add $(\sum_{v\in V}g_h(v),0)$.
* Each possible next request contributes a separate minimum.
  Deduct the request mass once for the A probe. A pending
  request can be answered by choosing a reply child or by
  buying a splitting B probe and summing over its restrictions.
  Charge the request mass in $V$ for that purchase. The masses
  are already unconditional, so no further weighting is needed.

Linear upper bounds on auxiliary minima suffice since all
uses are monotone and the root needs a lower bound. The fast
rejection test imposes immediate compatibility even off the
support. It checks fewer competing strategies, so failure is
conclusive and success requires the full check.

For a source closed under column permutations we can average
a passing experiment over permutations. A strategy admissible
on the union of supports must work on each component, so the
averaged experiment still passes. Condition (4) is preserved
by the row symmetry. By invariance the next fresh column is
uniform given the reply history and continuation, and its
label conveys no further information. The solver uses a
canonical order and averages (4) over the distinct words in
each permutation orbit. Conversely assigning a uniform random
column order to that compressed experiment restores the full
constraints. The column labels can be generated by independent
private randomness, so they cannot improve the minimum score.

The implementation is for tables small enough to enumerate
histories and B restrictions. It returns the price and a
decision. [DT25](attainment-size.md) gives theoretical bounds
for the decision procedure and witness size.

From this directory with Z3 installed, try

```python
from attainment import attainment, erasure, minority

print(attainment(minority(8), erasure(2, 1), symmetric=True))
# (Fraction(1, 8), False)
```

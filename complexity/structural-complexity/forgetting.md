# Which budgets survive forgetting branch times?

**DT42.** Suppose a caller knows each component's worst-case time
and loses everything else about its timing. How much more work
can that force? In the [full-path model](calls.md) the exact
answer, given optimal cost $T$, is a new total of at most

$$
                       T(T+1)/2.
$$

Every integer bound is attained, using just three answers and
binary unit probes. This gives a precise sense in which the
polynomials are the smallest ordinary family of budgets stable
under this loss. It says nothing about whether all practically
feasible computations should take polynomial time.

## The optimal guarantee from one number per component

Use a finite call tree. Each node gets a fresh independent input,
probes address single inputs, all results on the reached path must
be returned, and local work is free. Worst-case cost is minimized
over deterministic exact trees, including those reading ahead.
Remove constant nodes and unreachable branches. Let $D_v$ be the
standalone optimum at node $v$, and $W$ the largest sum of $D_v$
along a path. Completing each call at its worst-case allowance gives
$T\le W$. This is the best general bound using just the $D_v$ and
tree shape. For example a device can hide its answer as the sum
modulo the answer alphabet size of $D_v$ arbitrary symbols,
all but the last giving no worst-case progress toward any answer.

At a node with optimal subtree cost $t$, the [DT1 recurrence](calls.md)
implies $D_v\le t$ and **every** child costs at most $t-1$.
Every exact tree at a nonconstant node pays for a first probe.
Thus the successive charges on any path are bounded by
$T,T-1,\ldots,1$. This proves the bound. The same proof applies
if we physically replace every node by any device of the same
standalone cost and answer set.

For sharpness, chain nodes indexed $j=T,T-1,\ldots,2$, then ask
for one bit at $j=1$. At each $j\ge2$ read a flag. On zero
return **continue** immediately. On one stop with the parity of
$j-1$ independent data bits as one of two stopping answers.
The standalone optimum is $j$. The call tree costs exactly $T$,
by induction. The scalar sum is $T(T+1)/2$.

The loss can be forced with **the same hidden inputs and
answer maps**, changing one binary probe per menu. At node $j$
take $j$ independent bits $x_1,\ldots,x_j$ and define
the answer to be continue for even parity, and the first bit
as stopping answer for odd parity. The replacement reads the
$x_i$ individually. No answer can be given with an unread bit.
The fast menu reads the parity as a single probe, plus the
$j-1$ bits $x_2,\ldots,x_j$. Given odd parity, recovering the
first bit requires them all. In both menus the standalone
optimum is $j$ and the answer map is identical. The replacement
pays the whole sum on the path of continuing answers. With only
two answers per node there is no loss at all by DT2.

### Even one repeated component suffices

For a single fixed nonconstant device of cost $D$ repeated on
a tree of maximum call depth $r$, $T\ge D+r-1$ by following
a longest path to its last call. Hence

$$
 W=rD\le\left\lfloor (T+1)^2/4\right\rfloor .
$$

Repeat the same fast example of size $D\ge2$, cutting off after
$r$ calls. It costs $D+r-1$. The slow version costs $rD$.
Balanced integer choices attain the bound, with a single
binary probe covering $T=1$. The [masked family](masked.md)
shows quadratic loss even if all optimal prior means are public.

## A minimal closure statement

Let a budget class contain the linear bound $n$, be downward
closed under eventual domination up to a constant factor, and
preserve membership when a family of full-path callers loses
its branch timings, meaning $T(n)$ in the class implies $W(n)$
in the class. Take integer bounds. Uniformly over all such
families the last requirement is equivalent to

$$
             f\text{ allowed}\quad\Longrightarrow\quad f^2\text{ allowed}.
$$

Sufficiency follows from the bound. For necessity apply the
sharp chain with $T(n)=f(n)$, using the empty chain at zero.
Even the repeated-component bound suffices. Iteration from $n$
and downward closure give **every polynomial bound**, and those
bounds are stable. We iterate the rule a fixed finite number
of times when deriving each polynomial.

This concerns budgets and substitution in a probe model. There
is no claim that query bounds control program construction or
ordinary machine time. The distinction between asking for the
whole path and accepting partial information is essential.
[DT45–46](exclusion.md) and [DT47](commitment.md) examine that change.

## DT43 · What if we can afford a constant factor?

Consider two nonconstant devices A and B on the same $q$ answers.
Let $\mathcal P_A,\mathcal P_B$ be their sets of minimal feasible
vectors of simultaneous answer deadlines. The worst ratio over
full-path callers using arbitrarily many fresh copies is exactly

$$
 \sup_C\frac{D_B(C)}{D_A(C)}
  =\max_{a\in\mathcal P_A}\min_{b\in\mathcal P_B}
                         \max_y\frac{b_y}{a_y} = \gamma .
$$

Here each internal node uses the specified device, and we omit
empty callers. Allowing other unchanged nodes as well gives
$\max(1,\gamma)$.

For the upper bound replace each selected vector by a matching
one and sum along each path. For the lower bound fix a maximizing
$a$ and set $M=\max_y a_y$. Start with integer credit $L\ge M$.
While credit is at least $M$, call a fresh device and subtract
$a_y$ on return $y$. Report the path. A costs at most $L$.
For any B vector at that node there is an answer charging at
least $\gamma a_y$. In the DT1 recurrence follow such an answer
at every step. The total charge is at least
$\gamma(L-M+1)$. Letting $L$ grow proves equality. This is why
a multiplicative difference on a single deadline can matter
even when the corresponding answer is much cheaper than the
worst case.

## DT44 · How many bits must an approximate summary keep?

Fix $q\ge2$ and an error factor $K>1$. For devices with public standalone
cost cap $D$, the optimal worst-case number of **bits** to
describe a device so as to estimate every full-path cost from
above within factor $K$ is

$$
               (q-1)\log_2\log_2 D+O_{q,K}(1)
               \qquad (D\longrightarrow\infty).
$$

The decoder receives the caller and a summary per device. The
bound applies with heterogeneous devices and arbitrarily deep
finite call trees. It counts the description of times. It does
not supply the decision trees attaining those times.

**Upper bound.** Write $m_y$ for the best possible deadline for
answer $y$ alone among exact trees. Each lies in $[1,D]$.
For every $y$ one can successively run the trees optimizing
the other answers $z$ for at most $m_z$ steps each, finishing
if any returns, otherwise eliminating each $z$ and returning
$y$. Consequently

$$
                  \max_y m_y\le \sum_{z\ne y_*}m_z
                  \quad(y_*\text{ a largest coordinate}).
$$

So after sorting, the largest and second largest are within a
factor $q-1$. Their order takes constant space for fixed $q$.

Choose a rational $s>1$ with $s^2\le K$ and an integer $l$
with $1+q/l\le s$. Any feasible vector $a$ can be replaced
by a feasible vector $d$ satisfying both

$$
             d_y\le s a_y,\qquad d_y\le(l+q)m_y .
$$

Run the tree for $a$ in batches of $l$ probes. After each full
batch give one probe to each of the $q$ individual optimizers.
Stop on the first answer, caching repeats. Before main probe
$i$ at most $q\lfloor(i-1)/l\rfloor$ probes have been added,
and optimizer $y$ has its $m_y$ turns by time $(l+q)m_y$ if
the run lasts that long. Thus both inequalities hold, including
for very short paths.

Store the upward-rounded powers of $s$ for all $m_y$. Each
exponent takes $\log_2\log_2 D+O_s(1)$ bits given the cap,
and the last exponent needs just a bounded offset from the
penultimate one. For **all** feasible vectors within the cap
$d_y\le(l+q)m_y$, record which rounded vectors occur. Their
exponents differ from the corresponding stored exponents by
between zero and $\lceil\log_s(l+q)\rceil$. A bitmap has size
bounded solely in terms of $q,K$. This is a finite construction
by enumeration of exact reduced trees, since redundant probes
can be removed. Use the rounded deadlines in the DT1 recurrence.
They upper-bound true costs and can match any optimal choice
within $s^2$ per coordinate. Along a path these charges **add**,
so the factor never compounds with depth.

**Lower bound.** Use answers $1,\ldots,q$ with $q$ a default.
For each $i<q$ provide a block of $c_i$ bits with parity
$[y=i]$. Allow all compatible sharings. Knowing $y=i$ as
opposed to $y=q$ requires the complete block in the worst
case, and testing that block first gives $m_i=c_i$. The
standalone cost is $\sum_i c_i$ by the default input.
Choose each $c_i$ independently among powers of an integer
larger than $K$ up to $D/(q-1)$. Distinct choices differ by
more than $K$ in one direction on some individual deadline,
hence by DT43 in some caller. They must receive different
descriptions. There are $\Theta_{q,K}((\log D)^{q-1})$ such
choices. $\square$

[Exact checks](check_forgetting.py) compare the accounting bounds,
profile ratios and the schedule on finite devices.

## Why the fixed alphabet matters

Even at **constant standalone cost** there is no polynomial bound
in $q$ on these summary bits at a fixed factor $K>1$.
Put $h=\lfloor K\rfloor$. On $q$ labels take a family of
$2^{\Omega_K(q)}$ sets such that each set has at least two
elements outside the union of any $h$ others. To see existence,
choose $M$ random sets by independent fair inclusion. For a
specified set and $h$ others the private count is binomial with
parameters $q$ and $p=2^{-h-1}$. The probability of fewer than
two private elements is $(1-p)^q+qp(1-p)^{q-1}$. Multiplying
by $M^{h+1}$ still gives less than one for
$M=\lfloor2^{c q}\rfloor$ with sufficiently small fixed $c>0$
and large $q$. Exhaustive search can find such a family.

Make one device per subfamily. For each selected set give a
unit probe returning the actual label if in that set and a
blank otherwise. Also allow full recovery by $h+1$ additive
shares of the label, with all sharings legal. If a set is
present, one strategy returns every label in it within one
probe and falls back to shares otherwise. If absent, no
strategy can always return those labels within $h$ probes.
Answer blank to set questions and zero to shares. At least
two labels of that set remain possible. DT43 now separates
any two subfamilies by a factor at least $h+1>K$ in some
caller. There are $2^M$ devices, so at least $M$ bits are
necessary in the worst case. This uses large probe menus and
allows replies naming labels.

## DT51 · Growing the alphabet and the cost together

Let $B_K(q,D)$ be the worst-case bit length in DT44, with $q\ge2$
and the integer cap $D$ public. Write $P=(q-1)\log_2(1+\log_2 D)$.
For fixed $K>1$, when $D>K$,

$$
 P-O_K(q\log(q+1))\ \le\ B_K(q,D)\
 \le P+2^{O_K(q)}.
$$

In addition $B_K(q,D)\ge 2^{\Omega_K(q)}$ for all sufficiently
large $q$, uniformly in this range of $D$, by the preceding
construction. Thus the extra term beyond $P$ can be bounded
by a **single exponential** in the number of answers, and
exponential dependence is necessary already at the first
nontrivial cap. The exponential rate remains open. For $D\le K$
zero bits suffice. Charge $D$ per nonconstant call on the longest
path, since each costs at least one.

### One reference tree

Take the exact reduced tree whose vector $b$ of worst deadlines
per answer minimizes $\prod_y b_y$. For **every** feasible vector
$a$, alternate one probe of each tree until one returns. The
result has deadlines at most $2\min(a_y,b_y)$, so minimality gives

$$
 \prod_y b_y \le 2^q \prod_y\min(a_y,b_y),
 \qquad
 \sum_y \max\{0,\log_2(b_y/a_y)\}\le q.
$$

Reduction can only shorten the resulting tree. In particular
$b_y\le 2^q D$ by comparing with a standalone optimal tree.
A competitor can be much faster on one answer, but the total
logarithmic improvement across all faster answers is bounded.

Choose a fixed rational $s>1$ with $s^2\le K$, and a fixed
positive integer $l$ with $1+1/l\le s$. Run $l$ probes of
the tree for $a$, then one of the reference tree, repeatedly.
As in DT44, stop when either answers. After reduction we have
a feasible $d$ with

$$
 d_y\le s a_y,\qquad d_y\le(l+1)b_y .
$$

### Counting the descriptions

Write $e(x)=\lceil\log_s x\rceil$. In a reduced tree at least
two answers realize its maximum depth. The parent of a deepest
leaf still permits two answers and all its children are leaves.
Name a tied pair and store $q-1$ reference exponents, omitting
one of the pair. Each lies between zero and
$\lceil\log_s(2^qD)\rceil$, so this costs at most
$P+O_K(q\log(q+1))$ bits including the indices.

For every feasible reduced vector $d$ under the second cap above,
form offsets $v_y=e(d_y)-e(b_y)$. Each is at most
$C=\lceil\log_s(l+1)\rceil$. By the product bound applied to $d$,

$$
 \sum_y\max(0,-v_y)\le q(1+\log_s 2).
$$

Thus $C-v_y$ are nonnegative integers summing to at most
$R=\lceil q(C+1+\log_s 2)\rceil$. There are at most
$\binom{R+q}{q}\le 2^{R+q}$ candidate vectors by counting weak
compositions with a slack coordinate. Both sides can enumerate
them in a fixed order. Store one presence bit per candidate.

Use all marked rounded vectors in the full-path recurrence.
They dominate actual feasible deadlines, and for every $a$ the
batch schedule supplies one at most $s^2 a$ coordinatewise.
The price factor again holds at every depth. This describes
costs only. Finding the reference or implementing a tree from
its deadlines can require information outside the summary.

For the lower bound in $P$, use the independent powers in DT44.
When $D\ge(q-1)^2$, the range up to $D/(q-1)$ gives at least
$c_K(1+\log_2 D)$ choices per coordinate for a constant $c_K>0$.
Otherwise $P=O(q\log(q+1))$ already. This gives the claimed
inequalities without assuming fixed $q$.

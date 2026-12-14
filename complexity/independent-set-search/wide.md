# When does the decoder gain nothing from perfect recall?

[Model](feedback.md) · [Fixed instruction width](stages.md) · [Transcript checks](check_wide.py)

At adaptive depth 10,000 give the controller 14 instruction bits.
Delay their arrival by 10,000 test slots. The worst-case optimum is
**29,719 tests**. Deliver just the first bit immediately and it drops
to **29,655**. In both experiments an archive of the entire first
transcript saves **zero** tests. The value of that early bit grows
as $(\sqrt{12}-\sqrt{8})\sqrt d+O(1)$ when the delay equals $d$.

The key resource here is how many distinct final instructions can
still follow a prefix. With enough choices, each large part can have
its own final batch. An early test is then useful for two different
reasons. It can start a particularly long identification before the
final instruction arrives. Or it can handle a part that never needed
a first test. These uses compete for slots on the default path.

[IS11–13](pairing.md) sharpen IS10 to an integer threshold for
a common proportional delay below depth. They also exhibit a
family where the last archived bit saves exactly one test.

## Setup

Use the [IS6 experiment](stages.md) with $W=2^k$ final instructions,
$\ell_j$ second-batch slots with $j<k$ instruction bits visible,
and $p$ private slots after all bits arrive. The cost is
$q+\ell+p$ including the $q$ first tests and all waits. One batch
remains available. Write

$$
 \ell=\sum_j\ell_j,\qquad E=\sum_j 2^j\ell_j,\qquad
 D(n)=n(n+1)/2,\qquad J(x)=\max\{n\ge0:D(n)\le x\}
$$

with integer $n$. A prefix of length $j$ is a node with $\ell_j$
slots, shared by all leaves below it. Thus $E$ counts all early
slots in the tree. Let $M$ be the largest $2^j$ with $\ell_j>0$,
or one when there are no early slots.

As in [the graph reduction](NOTES.md), the maximum over graphs of
adaptive depth at most $d\ge1$ is attained on the complete multipartite
graph with parts of sizes $2^m$ for $m=0,0,1,\ldots,d-1$.
Each test can name any subset of one part. The cost of one batch
on these parts is $D(d)$. More generally the one-batch cost on a
nonempty collection $U$ is $H(U)=\sum_{i\in U}m_i+|U|-1$.
At most one part gets the zero signature. Every other part needs
one more coordinate than its exponent.

## IS8 · An exact formula when the instruction arrives all at once

Suppose $W\ge d+1$ and $\ell_0=\ell$. For **every** decoder archive
size, the answer is the following minimum, denoted by $P(d,\ell,E)$
with $E=\ell$. We also define it for $E\ge\ell$ for later use.

Take the smaller of $D(d)$ and

$$
 \min_{n,g} \{d-n+\ell+p\},\qquad p=d-1-g ,
$$

where $0\le n\le d$ and $0\le g\le d-1$ are integers satisfying

$$
 \begin{aligned}
 D(g)&\le E,\\
 D(n)&\le \ell+p,\\
 D(g)-D((n-1-p)_+)+D(n)&\le E+p .
 \end{aligned} \tag{1}
$$

The optimizer leaves the smallest $n+1$ parts untouched, including
the extra singleton. Each other part gets one whole-part test in the
first batch and its own final instruction. The default instruction
on a first miss must handle $D(n)$ tests. A touched part of exponent
$m$ needs $(m-p)_+$ early slots for the bits that will not fit
privately. Summing this over touched parts gives the first two terms
on the last line of (1). When all early slots are common, (1)
therefore suffices. The proof of necessity follows below.

## IS9 · Eliminating the archive under staged arrivals

For arbitrary stages suppose

$$
 W\ge d+1,\qquad W/M\ge 1+\min(d-1,J(E)). \tag{2}
$$

Up to the one-batch option, an optimal strategy can use **one
whole-part test per touched part, a different instruction for each,
and no archive**. In particular the value of recall is exactly zero.
This holds for any fixed bound on $M$ and $\ell=O(d)$ once $d$ is
large enough and $W\ge d+1$. Condition (2) is sufficient. We leave
its sharp threshold open.

### From any strategy to an allocation of early slots

Grant the decoder full recall. If $p=0$ the same argument below
works, including for several stages. Write $x_i$ for the number
of first tests in part $i$, discarding empty first tests. Let
$U=\{i:x_i=0\}$ and $r=\sum_i(x_i-1)_+$. Assume first that $U$
is nonempty. Replace the $r$ extra first tests by $r$ private
slots on every instruction, making $p'=p+r$ at the same cost.

For each touched part $i$ we want $(m_i-p')_+$ early slots
along a single path. If the demand is positive and no realized
first outcome of that part sees so many early tests in it, the
number of its vertices is at most

$$
 2^{x_i}\,2^{m_i-p'-1+p}\le 2^{m_i}.
$$

Indeed there are at most $2^{x_i}$ first patterns. Within one
pattern only tests of that part can distinguish its vertices.
Equality throughout is compulsory. Every pattern, including
all zero, occurs. Each fills every second-answer signature on
its coordinates, using all $p$ private slots. In particular this
part owns the zero second signature on the default path. At most
one such exceptional part exists, even when $p=0$.

For ordinary touched parts select the required early slots on a
witnessing path. They are disjoint since tests belong to one part.
On the default path the untouched parts still have enough slots
for $H(U)$ tests, counting the private slots. In the exceptional
case they actually use at least $H(U)+1$ **early** slots, since
the exceptional part occupies every private slot and the zero
signature. Give one of those early slots to the exceptional part
on that same path. This completes its demand and leaves $H(U)$
slots for the untouched parts.

If $U$ was empty, make one singleton untouched and take
$p'=p+r+1$. The displayed inequality would now be strict,
so every positive demand has a witnessing path. The untouched
singleton needs no tests.

### Routing the allocation

The total demand over **all** parts is
$D((d-1-p')_+)\le E$. Indeed each untouched part with exponent
$m$ also needs at least $(m-p')_+$ early slots on the default
path, by the one-batch bound there (or by summing the individual
requirements). There are at most $\min(d-1,J(E))$ parts with
positive demand. Reserve the default leaf. By (2) assign each
positive touched demand a fresh leaf extending the deepest early
prefix of its witnessing path. Give the remaining touched parts
any distinct free leaves. One whole-part first test per touched
part now selects the assigned leaf or the default. On its own leaf
each touched part receives $m$ binary coordinates using the reserved
early slots and private slots. The untouched parts share the default
path using their one-batch code. This proves IS9.

### Lower bound for every width

Even without (2), the allocation before routing proves
$P(d,\ell,E)$ is a lower bound. To see this put $n=|U|-1$.
Replacing $U$ by the smallest $n+1$ parts decreases or preserves
both $H(U)$ and

$$
 H(U)+\sum_{i\notin U}(m_i-p')_+
 =n+\sum_i(m_i-p')_+ +\sum_{i\in U}\min(m_i,p').
$$

These quantities are at most $\ell+p'$ and $E+p'$ respectively.
Together with the all-parts demand bound these are (1) for
$p'\le d-1$. Any excess private time above $d-1$ can be removed
one slot at a time in these inequalities, reducing $n$ by one
whenever positive. Each reduction saves at least one default slot
and costs at most one first test. This proves the lower bound and
completes IS8, since (2) then holds with $M=1$.

## IS10 · The first correction when width grows

Let $W\ge d+1$, $M$ bounded and $\ell\le Cd$. Uniformly in the
archive size, the answer is

$$
 2d+\ell-\max_{0\le y\le E}
 \left(\sqrt{2y}+\sqrt{2(d+\min(\ell,E-y))}\right)+O_{M,C}(1).
 \tag{3}
$$

Use $y$ for the work started early on large parts. At most $\ell$
of the remaining slots can help on the default path. The maximizing
$y$ is $(d+E)/2$ clipped to $[E-\ell,E]$, by monotonicity below
that interval and concavity inside it.

**Integer gap.** For sufficiently large $d$ the true cost lies
between $P(d,\ell,E)$ and $P(d,\ell,E)+O_M(1)$. With $M\le2$
the lower bound is exact. With $g\ge 2(2M-1)^2$ at a pooled optimum
the gap is at most one. To see this, every candidate in (1) has
$n,g=O_{M,C}(\sqrt d)$, so $n\le p+1$. The touched demands are
exactly $1,\ldots,g$. Reserve $(D(n)-p)_+$ early slots anywhere
along the default path. The remaining early nodes have total
capacity at least $D(g)$.

For $M=2$ these nodes consist of a root and two children, possibly
of zero capacity. Divide the $D(g)$ units between the two subtrees
by first distributing root capacity arbitrarily between them and
choosing integer loads within the augmented capacities. Every
integer from zero through $D(g)$ is a subset sum of $1,\ldots,g$,
by induction. Thus each demand can use a single path. Route as
in IS9. The case $M=1$ is IS8.

For general bounded $M$ there are at most $b=2M-1$ nodes. Place
demands in descending order into any node that fits. With $s$
items remaining, some node has at least $D(s)/b\ge s$ free slots
when $s\ge 2b-1$. If $g$ is large, increase $p$ by one before
placing, leaving demands $1,\ldots,g-1$ and at least $g$ extra
slots. For $g\ge 2b^2$ this covers every smaller step as well.
For smaller $g$ simply increase $p$ by $g$, making all demands
zero. In either case route the remaining demands as in IS9.
This explains why a bounded number of early prefixes matters.
If $M$ is large, many scattered slots can count toward $E$ while
very few are usable together on a single path.

**Asymptotics.** The pooled objective is $2d+\ell-1-(g+n)$.
For $y=D(g)$, (1) gives $g+n$ at most the expression in (3).
Conversely for any $y$ in the range take
$g=J(\lfloor y\rfloor)$ and
$n=J(p+\min(\ell,E-\lfloor y\rfloor))$. These satisfy (1) and
reach that expression to bounded error since
$J(x)=\sqrt{2x}+O(1)$ and $p=d-O_{M,C}(\sqrt d)$.
This proves (3). For $\ell=d$, the choices $E=d,2d$ give the
two values of the early bit in the opening example by subtraction.
At the stated finite depth $n\le p+1$ follows immediately from
$n\le J(2d)$ and $p\ge d-1-J(2d)$, and (2) holds.

### How many final instructions are actually necessary?

For a single common delay $\ell=\lfloor\lambda d\rfloor$ with
$0<\lambda<1$ fixed, allow an arbitrary number of instructions as
in [IS1](feedback.md). Let $W_*$ be the **least** width attaining
the IS8 optimum. For every archive size,

$$
 W_* = \frac d2+\sqrt{\ell/2}+O_\lambda(d^{1/4}). \tag{4}
$$

This is a threshold for attaining the best cost at **any** width.
The first width where an archive ceases to save tests could differ.

For the upper bound, use an optimizer of (1). Exponents below $p$
can pair $m$ with $p-1-m$. The pair fits on one instruction using
$m$ coordinates for one part and $p-m$ for the other, giving only
the first part a zero signature. A self-pair or a missing partner
leaves one part. The extra singleton is untouched. Hence
$1+\lceil p/2\rceil+d-p$ instructions suffice, including the
default. Since $D(g)\le\ell$ this gives the claimed upper bound
even without an archive.

For necessity take any strategy achieving that optimum. For large
$d$ it beats a single batch. Use the **original** private length
$p$ and write $u_i$ for the number of common slots devoted to
part $i$. Keep $r$ and $U$ as in IS9, set $n=|U|-1$ (possibly
$-1$), and put $g=d-1-p$ (possibly negative). From (3) and the
exact cost $2d+\ell-1-(g+n-r)$,

$$
 g+n-r=\sqrt{2\ell}+\sqrt{2d}+O_\lambda(1). \tag{5}
$$

Each part satisfies $m_i\le x_i+u_i+p$ by counting first patterns
and the signatures within a pattern. Thus
$D((g-1)_+)\le\ell+r$ after allowing one first test per part.
Since the cost is $O(d)$, $g\le O(\sqrt d)$. Also
$n\le J(p+\ell)=O(\sqrt d)$ by the untouched parts. By (5)
we now have $|g|+r=O(\sqrt d)$ and hence $g\le\sqrt{2\ell}+O(1)$.
Equation (5) then gives $n>0$. It also forces $g>0$, since
$n\le\sqrt{2(d+\ell)}+O(1)$.

The untouched parts consume $H(U)$ slots on the default path.
Every touched part charges $(m_i-p-1)_+$ to its common slots
and extra first tests. Minimizing their combined charge takes
the smallest parts for $U$, just as in IS9. Since $n<p$ for
large $d$,

$$
 D(n)+D(g-1)\le p+\ell+r.
$$

Consequently $g+n-r\le f(g)-r+O(1)$ where
$f(x)=x+\sqrt{2(d+\ell)-x^2}$. The square root stays of order
$\sqrt d$ over the range in use. On $[0,\sqrt{2\ell}]$ the slope
is at least $1-\sqrt\lambda>0$. By (5) the strategy is within a
bounded error of $f(\sqrt{2\ell})$. It follows that
$g=\sqrt{2\ell}+O_\lambda(1)$ and $r=O_\lambda(1)$.

Only $O_\lambda(\sqrt d)$ common slots can now exceed the
individual demands $a_i=(m_i-p)_+$. Indeed

$$
 \sum_i (u_i-a_i)_+\le \ell-D(g)+g+r
$$

because the deficits on the $g$ large parts sum to at most their
first tests. Set $z=\lceil d^{1/4}\rceil$. Apart from
$O_\lambda(d^{1/4})$ parts we have $u_i\le a_i+z$ and $x_i\le1$.
For each such part with $m_i>p/2+z+1$, some realized first
pattern must have at least $m_i-x_i-u_i>p/2$ private tests in
that part. Two such parts cannot use the same instruction.
Counting these exponents gives
$W\ge d-p/2-O_\lambda(d^{1/4})$, proving (4).

## Checks and remaining question

Run `python3 check_wide.py` here. The checker computes the integer
minimum for the opening example and compares two independent
strategy spaces for 160 small schedules with up to two early
prefixes. One uses whole first tests with distinct final leaves.
The other grants full recall and allows arbitrary first subsets.
With $x$ first tests in one part, each of the $2^x-1$ nonzero
patterns may reuse the entire second-answer code on its best
path, while the zero pattern must share the default path. The
dynamic program tracks the default zero owner and slot counts.
There are enough leaves under either prefix for a distinct
private batch per part. The small checks also verify the pooled
lower bound and equality with it for a single common delay.

Can the error in (4) be reduced? Spare early slots might support
additional pairs just above the halfway mark. The amount left over
after fitting consecutive demands varies with the rounding of the
square root.

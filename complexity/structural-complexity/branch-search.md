# The same search costs, different loops

**DT79.** Two binary devices agree on the exact worst-case cost
of **every standalone search relation** on their four labels.
One can meet deadlines for individual outputs that the other
misses by an arbitrarily large factor. A loop of independent
devices realizes costs $T$ and $T(T+1)/2$ even with lookahead.

This strengthens the information kept in the example of
[DT42](forgetting.md). The price is a loop with multiple legal
outputs. [DT78](many-devices.md) asks how much the timing of
such partial answers can matter to a caller with a unique result.

## The tables

Choose integers $n\ge1$ and $N>n+1$. The label is in
$Y=\{0,1,2,3\}$. A flag $q$ costs one probe. A bit $r$ costs
$n$. Each cell lists **all** labels possible there.

| $q$ | $r$ | A | B |
|---|---|---|---|
| 0 | either | 023 | 023 |
| 1 | 0 | 12 | 12 |
| 1 | 1 | 3 | 23 |

Here 023 means the set $\{0,2,3\}$. Additionally every Boolean
predicate of the label costs $N$. All these weighted probes are
exactly realizable by binary unit probes. Use a separate arbitrary
word of the indicated length with the required parity. A logical
probe reads its word in full. Conversely, simulate a bit algorithm
by giving zeros for all but the last distinct position of each
word, then purchasing the logical reply and making the last bit
correct. Partial words can always be completed. This preserves
worst-case upper bounds and deadlines, including across devices.

## Every standalone cost

For a search relation let $k(U)$ be the fewest output acceptance
sets covering $U$. In particular $k(U)=1$ means one output serves
the entire set. Write $S=023$ and $D=123$. Apply the first
matching row of the table.

| Condition | Cost on both |
|---|---:|
| $k(Y)=1$ | $0$ |
| $k(S)=k(D)=1$ | $1$ |
| $k(S)=k(12)=1$ | $n+1$ |
| $k(Y)\le2$ | $N$ |
| $k(S),k(D)\le2$ | $N+1$ |
| $k(S)=2,\ k(D)=3$ | $N+n+1$ |
| $k(S)=3$ | $2N$ |

Below $N$ only $q,r$ matter. The reply $r=0$ alone permits all
labels. With both probes the cell 23 on B is already covered
whenever 023 is. This proves the first three rows. One arbitrary
predicate can pick between two covering outputs. If three outputs
are necessary, cost $N$ cannot suffice since using a predicate
at that budget leaves no other probe on its path. After $q$,
one predicate for each possible branch suffices if each side
has a two-output cover.

If $k(S)=3$, fix $q=r=0$. Three mutually incompatible labels
need two predicates in the worst case. Two always identify the
label. In the remaining case $k(S)=2,\ k(D)=3$, use one predicate
after $q=0$ and read $r$ then one predicate after $q=1$.
For the lower bound restrict attention to the three labels in
$D$. Against a budget below $N+n+1$ answer $q=1$ and $r=0$
when asked. Either probe **alone** retains all of $D$ (for
$r=0$ label 3 can have $q=0$). If both are asked without a
predicate, 1 and 2 survive. If a predicate is asked, retain a
side with at least two of the three labels. At most one of $q,r$
can then occur on that path, counting earlier probes as well.
In each case two incompatible labels survive.

## A deadline that reveals the difference

Allow three outputs. Continue on $S$, stop left on 12, stop
right on 3. An output is legal precisely on its indicated set.
Give continue deadline 1 and both stops deadline $n+1$.
A reads $q$, continuing on zero and otherwise using $r$ to
choose a stop.

On B the cell $q=r=1$ permits both 2 and 3. Until a predicate
is bought only continue works on both. To certify continue on
that cell one needs at least $r$, since $q=1$ alone permits 1.
Thus a common deadline multiplier must be at least
$\min(n,N/(n+1))$. Taking $N>n(n+1)$ makes this unbounded.

## Exact loop costs

For $j=T,T-1,\ldots,2$ use a fresh copy with $n=j-1$ and
$N>T(T+1)$, continuing only on the specified output. If every
copy continues, report one final independent bit. Return the
full reached path. For $T=1$ just return that bit.

A pays one per continuation and $j$ on a stop. Its worst case
is exactly $T$. At the first device $q=1,r=0$ forces the left
stop before any predicate can be afforded. Neither $q$ nor $r$
alone certifies that stop. B can spend $j$ per reached device
by using both probes and continuing on the enlarged last cell.

For the matching B lower bound a *fixed* hard cell would be a
mistake. The high reply $r=1$ already certifies continue without
$q$. Instead decide independently on each device at its first
logical probe.

* If $q$ comes first, use $q=r=1$. The first reply retains $D$.
  The final cell 23 forces continue.
* If $r$ comes first, use $q=r=0$. The first reply retains $Y$.
  The final cell 023 forces continue.

Neither first reply alone certifies any output. Every device
therefore costs $j$, even with early probes to future devices.
No predicate is affordable and the final bit is required.
Independence makes all these choices jointly realizable. The
sum is exactly $T(T+1)/2$.

This example uses only four labels. [DT45](exclusion.md) already
guarantees polynomial transfer with that restriction. The
[finite check](check_many.py) enumerates all undominated search
relations and solves small loop games with unrestricted read-ahead.

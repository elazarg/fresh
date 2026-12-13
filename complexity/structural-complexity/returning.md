# One bit about the price of future questions

**DT9.** [DT7](partial-return.md#dt7--a-finite-test-for-using-partial-information)
characterizes the device in every computation that first probes
it, then moves on to other inputs for good. Can we reuse that
description if the caller may return to the device?

No. Here two devices have exactly the same partial-tree
description. For **every** cost of the remaining work as a
function of the possible answers, they give the same optimal
time. They even have the same exact standalone time on each
input. But in a computation with just one other independent
input, a single extra bit reduces the optimal number of probes
from $4h$ to $3h+1$, for every integer $h\ge2$.

The client asks for a single-valued function. Each question
has at most four replies, independent of $h$.

## A device with two ways of retrieving data

The required answer is two arbitrary bits $y=(y_1,y_2)$.
There is also a hidden index $i\in\{1,2\}$ independent in the
sense that every combination of $y$ and $i$ is possible. One
of the two bits will be expensive to retrieve. Both devices
have the following questions with the indicated costs.

| Question | Reply | Cost |
|---|---|---:|
| Full | $(y_1,y_2)$ | $2h$ |
| Partial | $(i,y_{3-i})$ | $h$ |

Device A alone can also read $i$ in one probe. Device B lacks
this preview. The preview says nothing about the two data bits.

### Unit probes suffice

For a question of cost $s$ with a two-bit reply, give $s$
readable two-bit coordinates whose XOR is that reply. Include
**all** sharings in the input domain, independently for each
question given the underlying input. For single-bit questions
use the same construction on bits.

Any proper subset of a block of shares is compatible with
every reply. To convert a unit-probe algorithm to a weighted
one, answer its first $s-1$ distinct queries to each block by
zeros. At the last, pay $s$ to obtain the reply and give the
unique completing share. Repeated reads are answered consistently.
Every resulting transcript has a compatible input and every
underlying input consistent with its completed replies can still
be realized. Cost only falls, even for a tree that stops with
partial information. Conversely one can pay for a weighted
query by reading its entire block. This argument concerns
worst-case costs. It does not assume random shares.

## Why the preview cannot help in a single phase

Consider any possibly unfinished tree on A in the weighted
model. We can match or improve all its
[partial deadlines](partial-return.md#dt7--a-finite-test-for-using-partial-information)
on B. Trim redundant queries. If the first probe is full,
we are done. If the first probe is partial, that reply supplies
the preview already. A tree stopping immediately is trivial.
It remains to consider trees starting with the preview.

* If either branch stops there, that leaf still allows all
  four values of $y$. B can stop at the root.
* If either branch next asks the full question, then for
  **each** value of $y$ some path in A costs at least $1+2h$.
  B can read the full answer directly in $2h$. All its leaves
  are singletons, so it meets every deadline of A.
* In all remaining cases both branches next ask the partial
  question. B asks it directly and knows which branch to follow.

This covers all monotone continuation penalties, including
infinite ones. B's strategies are available on A as well.
Both have minimum time $2h$ on every input for full return,
since leaving the full block incomplete leaves $y_i$ free.

## A caller with a reason to come back

An independent device holds $j\in\{1,2,3\}$. One may ask any
equality question about $j$ at cost $h$. As above these are
separate blocks of unit probes. Require the pair

$$
(j,y_j),\qquad y_3=0.
$$

The device holding $y$ and the device holding $j$ use disjoint
inputs and disjoint questions.

On A, read the preview and ask first whether $j=i$.
If yes, read the full pair. If no, one further equality test
settles $j$, and at most a partial read is needed. Both costs
are at most $3h+1$. On B, identify $j$ in two tests and use a
full read if needed, at cost at most $4h$.

To see B's lower bound, ignore redundant queries. Until the
partial question is asked, keep $i$ free. If it is still free on the first
equality test answer no, leaving two possibilities for $j$,
at least one of them in $\{1,2\}$.

* If the partial question is asked before two equality tests
  have been made, choose $i=j$ from the still possible indices
  1 and 2. The transcript must include a full read to learn
  $y_i$, and at least one equality test to identify $j$.
  The total is at least $h+2h+h$. The choice is compatible
  even with a full read made earlier.
* If two equality tests come first, retain a $j$ in $\{1,2\}$
  consistent with the first no, and set $i=j$. The full read
  is necessary, giving at least $2h+2h$.

Either argument applies if the full read occurred first.
For A follow this adversary until a preview. If none is made
the bound is already $4h$. If the preview is made while $i$
is free, choose $i=j\in\{1,2\}$ consistently. If $i$ has
already been fixed the adversary has arranged the same equality.
Every such path must pay for the preview, a full read and at
least one test of $j$. This proves both exact costs. $\square$

In fact if either device must be finished before the other
is touched, the worst-case cost is $4h$ on both. Starting with
the data requires both bits since every address remains possible.
Starting with the address requires identifying it. There is a
depth-two address among 1 and 2, and one can then choose
$i=j$ in the independent device.

**What did the extra bit buy?** It lets the caller choose
which address gets a short path in the second device, while
deferring the decision of how much data to retrieve from the
first. The possibilities for $y$ alone have not changed.
The future *cost of refining* those possibilities has changed.

[The finite check](check_calls.py) optimizes over all orders
of the weighted probes. Can one compute a finite invariant of
these refinement costs that is both sufficient and necessary
for all interleaved clients?

[DT10](online.md) answers this question. The least initial
credit needed to simulate every sequence of requests measures
the full cost of substitution.

## DT12 · A case where even unlimited returns are easy

Suppose every question of A has a reply determined entirely by
the required answer $y$. Write it as a function $q(y)$, and
allow fixed positive integer question costs $c_q$. Device B
can have extra hidden inputs. The following are equivalent.

1. Replacing A by B never increases optimal worst-case cost for
   any interleaved client on $y$ and independent external data.
   The client may require a relation.
2. On B alone each function $q(y)$ is exactly computable for
   worst-case cost at most $c_q$.

Indeed each question is a client in its own right. Conversely
replace every probe of A by the corresponding algorithm on B.
The returned replies are jointly consistent automatically,
since the required answer fixes every one. This works for
arbitrary revisits. With unit prices and this property on
both devices the test just compares partitions. Each
nonconstant question of one must be refined by some question
of the other, in both directions.

The same sufficiency proof works whenever A admits a choice
of one representative hidden input per $y$ such that every
probe on those representatives can be implemented on B at
its original cost. The caller then sees one coherent run of A.
The [general simulation](online.md) keeps the set of all
compatible inputs because local choices of suitable replies
can cease to be consistent later. The preview example concerns
exactly the part of an input left unspecified by its answer.

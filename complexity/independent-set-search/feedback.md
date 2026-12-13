# What is an answer worth after it has served its purpose?

A hidden vertex in a known graph is to be identified exactly.
A test names any independent set and asks whether it contains
the vertex. Use two batches of tests. After seeing all first
answers, a controller sends one of $W$ messages to choose
the second batch. It may also leave one of $B$ labels for the
final decoder. **The second batch cannot use that label.**
The decoder sees the message, the label and the second answers.
All choices are deterministic. Test cost is the worst total
along any path. Messages and labels may be arbitrary functions
of the first answers.

Thus $B=1$ forgets everything except the instruction for what
to do next. Unbounded $B$ keeps the first transcript. Increasing
$W$ changes which experiments can be run. Increasing $B$ only
changes which distinctions can be recovered at the end.

## IS1 · The cost of separating feedback from recall

Maximize the optimal test cost over graphs searchable in $d$
fully adaptive tests. Write $T=d(d+1)/2$, $R=d-\sqrt{2T/W}$.
For every fixed $W\ge2$, uniformly in $B\ge1$, the answer is

$$
\boxed{\frac{T}{W}+R-\frac{\min(R,(W-1)B)}{W}+O_W(1).}
$$

For $W=1$ the exact cost is $T$. All maxima are attained by
the same [complete multipartite graph](NOTES.md#why-the-same-graph-is-always-worst)
$T_d$ with part sizes $1,2,\ldots,2^{d-1}$ in powers of two
and an extra singleton. Indeed the all-no path of an adaptive
strategy partitions any admissible graph into independent sets
within these capacities. Restrict a strategy for $T_d$ to that
embedding. For $W=1$ concatenate both fixed batches and use the
one-batch bound.

With **one bit of feedback** the leading cost falls from $T$
to $T/2$ even with no archive. The extra cost saved by an
unlimited archive over no archive is

$$
\tfrac12(1-1/\sqrt2)d+O(1).
$$

Writing just $b$ archive bits ($B=2^b$) can save only
$2^{b-1}+O(1)$ tests until the saving saturates. A constant
fraction of the available linear saving requires
$\log_2 d-O(1)$ bits. These bits are useful even though none
can affect a single remaining test.

[The exact one-bit theorem](one-bit.md) includes a 16-vertex example
where an archive bit brings the cost down from seven to six.

## Lower bound

Work on $T_d$. Index the ordinary parts by weights $i=1,\ldots,d$,
so part $i$ has $2^{i-1}$ vertices. Every nonempty test belongs
to a single part. In one batch a part needs $i$ tests for
distinct nonzero signatures or $i-1$ if allowed one zero.
At most one vertex overall can have the zero signature. This
gives the one-batch cost $T$ using the extra singleton for zero.

Let $q$ be the first cost and $t$ the maximum second cost.
Concatenating the first batch with **all** second batches
distinguishes all vertices, since the first answers determine
both instruction and label. Thus

$$
q+Wt\ge T .
\tag{1}
$$

Call the instruction on a zero first transcript the default.
If zero never occurs, specify it arbitrarily. Write $q_i$ for
the first tests in part $i$ and $s_i$ for its total second
tests summed over all instructions. Set aside the parts with
$q_i\le1$ whose vertices all receive the default instruction.
Call their count $h$. They have at most two first transcripts
apiece. In the default second batch part $i$ therefore needs
at least $i-2$ tests by counting its possible vertices.
Consequently $t\ge h(h+1)/2-2h$. The remaining $m=d-h$ parts
each require at least one first test, giving

$$
q\ge m\ge d-\sqrt{2t}-O(1).
\tag{2}
$$

We claim the additional constraint

$$
Wq+Wt\ge T+Wm-(W-1)B-1 .
\tag{3}
$$

For each part $q_i+s_i\ge i$ by concatenation, except for
at most one part owning the globally zero signature, where
one fewer is possible. Thus on the set-aside parts
$Wq_i+s_i\ge i$, and on parts with $q_i\ge2$ we have
$Wq_i+s_i\ge i+W$ since $2(W-1)\ge W$, subject to that
single possible unit loss.

Consider a remaining part with $q_i=1$. Unless it receives
a zero second signature at a **nondefault** instruction,
we have $s_i\ge i$, again subject to the same zero exception.
Indeed the one first test gives at most two classes. If both
occur they get different instructions, since a first zero
goes to the default and the part was not set aside. With
$x,y$ second tests in those branches the nonzero second
signatures can accommodate at most

$$
(2^x-1)+(2^y-1)\le 2^{x+y}-1
$$

vertices. A zero on the default branch in this case is a
globally zero vertex. If there is only one class, it uses a
nondefault instruction and the same count applies. A part
with a nondefault zero can lose at most one unit from the
bound by (1)'s partwise count. There are at most $(W-1)B$
such parts since at each nondefault instruction the decoder
must distinguish the zero responses by the label alone.
Summing proves (3), including the possibility of an additional
global zero loss.

For $t\le T/W$, (2) implies $q\ge m\ge R-O(1)$. Combine
(1) and (3) to obtain both lower bounds
$T/W+(1-1/W)R-O(1)$ and $T/W+R-(W-1)B/W-O(1)$.
For $t>T/W$ use (2) and monotonicity of $t-\sqrt{2t}$ for
$t\ge1$. This gives the displayed result.

## Construction

Assume $d$ is sufficiently large for fixed $W$. Let
$S=\min(R,(W-1)B)$ and $U=\lfloor(T-S)/W\rfloor$.
We choose some weights of sum exactly $U$ as the default
group. Its size $h$ is $\sqrt{2T/W}+O_W(1)$, and $d-h$
is divisible by $W-1$. We also need the remaining weights
to have gaps of size $O_W(1)$ between successive entries.

Here are details. Take the largest $h$ with $h(h+1)/2\le U$
and $h\equiv d\bmod(W-1)$. Start with $1,\ldots,h$.
The sum deficit is less than $(W-1)(h+W)$, since $h+W-1$
would overshoot. Raise the last $4W$ weights by this total,
distributing increments as equally as possible, larger
increments last. For large $d$ this fits since
$h/d\to1/\sqrt W$ and the maximum increment is at most
$h/4+O_W(1)$. The remaining weights are an interval with at
most $4W$ deletions, so the gap condition holds.

Ask one whole-part test for each remaining weight, costing
$d-h=R+O_W(1)$. On zero, search the default group and extra
singleton in $U$ tests. Use nonzero signatures within each
ordinary part and zero for the singleton.

Partition the remaining weights into $W-1$ equal-size groups
whose sums differ by $O_W(1)$. Process successive blocks of
$W-1$ sorted weights. Within each block assign the largest to
the currently lightest group, the next largest to the next
lightest, and so on. The new spread is at most the larger of
the old spread and the span of the block, as is seen by
subtracting any two new totals. Each span is $O_W(1)$.

On a positive first response send the instruction for its
group. In each such group allow up to $B$ parts to use their
own zero second signature, assigning them distinct labels.
Other parts can reuse any label since their signatures are
nonzero in disjoint coordinate sets. A part that can use zero
saves one test. Equal group sizes give the same saving in each
group, with total $\min(d-h,(W-1)B)=S+O_W(1)$.
Every second batch now costs at most $U+O_W(1)$.
This attains the lower bound. $\square$

## A question about timing

If the total number of bits passed between batches is fixed,
how many should reach the controller? Here a label permitted
to reach the controller can always be copied to the decoder.
What happens when a test has to begin before all of those bits
arrive? The time at which a bit becomes usable can then matter
even with the final transcript fixed.

[IS4–5](delay.md) give the exact one-bit delay law. The question
for several arrival times remains open.

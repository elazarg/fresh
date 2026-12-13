# Hidden matchings defeat the common-input argument

[General problem](helper-cube.md#remaining-question) · [Hidden choice](hidden-choice.md) · [Checks](check_hidden_choice.py)

**DT75.** The following explicit source computation defeats two
steps that have been useful for proving transfer. Few helper probes
cannot discard a constant fraction of its leaves, yet there is
no common experiment or even a collection of experiments agreeing
with one base on most probes in the sense of [DT73](hidden-choice.md).
This remains true on **every relaxation preserving uniqueness for
this tree**. The task itself transfers. It is an obstruction to a
proof method for a given tree, and gives a test for proposed general
arguments.

## One hidden matching

Index two arrays $x,y$ by binary vectors of length $n$, and write
$N=2^n$. A tag array has exactly one positive bit, at $h$. The
helper promise is

$$
       x_u\oplus y_{u+h}=u\cdot(u+h)\pmod 2\qquad\text{for every }u .
$$

Addition and dot product are binary. Every individual bit is an
available probe. Each fixed $h$ gives a product of pairs and fixed
bits. There are $N$ different matchings. The helper has
$N2^N$ legal inputs.

Let the device label be $i$ in the same index set, available on A
in $n$ binary probes. A also has an unrestricted private flag and
a private $n$-bit index $u$. Use the following completed tree.

* Read $i$ and the helper tag at $i$. Return zero on a miss.
* On a hit, read the flag. If clear return one.
* Otherwise read $u$. For $u\ne0$, reject if the tag at $i+u$
  is set. Then read both $x_u,y_{u+i}$ and return whether their
  equation holds.

Every legal helper yields $[i=h]$, whatever the private choices.
The depth is at most $2n+5$. On **any** enlarged domain preserving
uniqueness a positive tag still forces every equation of its matching
and excludes every other tag. Compare the clear flag with each
choice of the check. Even three-coordinate local legality suffices
for those implications.

## Almost every record survives

Give the two colors equal mass and distribute it uniformly on the
original reachable leaves of each color, as in DT69. There is one
negative leaf and $1+2N$ positive leaves per $i$. In particular
the positive leaves have uniform tag index.

Consider any adaptive strategy making $q$ helper probes. Answer
all zero. At most $q$ possible tags were probed. Among the rest,
at most $q^2$ matchings have an edge joining two probed data
positions. Each pair $(u,v)$ determines just one $h=u+v$.
Every other matching extends these answers because each edge
still has a free endpoint. This is a feasible transcript when
$q+q^2<N$.

For each such surviving tag, at most $q$ check indices have an
endpoint touched by a probe, losing at most one of two accepting
leaves per such index. All negative leaves survive if two tags
remain. Hence even **within the positive side** the discarded
fraction is at most

$$
                \eta=(q+q^2)/N+q/(1+2N) .
$$

This tends to zero for polynomial $q$ in the depth. A single
helper word can realize positive leaves of at most one tag.

## Why changing the fictitious input does not suffice

Fix any base, even an illegal one. For each positive leaf allow an
arbitrary distribution of realizing words in any uniqueness-preserving
relaxation. Choose a uniform positive leaf, then such a word.
On average over the $2N$ data probes the probability of differing
from the base is at least

$$
                      (1-N^{-1/2})/4 .
$$

Indeed write $a_u,b_v$ for the signs of the base bits and
$H_{uv}=(-1)^{u\cdot v}$. Summing a nonconstant binary character
gives $HH^\mathsf T=NI$, so $a^\mathsf T H b\le N^{3/2}$ by
Cauchy–Schwarz. The base violates at least
$(N^2-N^{3/2})/2$ equations across all matchings. In a fixed
matching its violated edges are disjoint. Each demands at
least one changed endpoint. Average over the uniform tag and
divide by $2N$.

Giving discarded records unchanged dummy words can lower this
bound by at most $\eta$. Counting negative records as well
still leaves half that lower bound. In particular some probe
changes with constant probability. This rules out the
per-probe concentration used in DT73 for this distribution,
even allowing different completions at every leaf. It does
not rule out other sampling rules or a bound counting only
changes that affect outputs.

## What the example teaches

The A label bits are themselves cheap standalone functions.
Transfer them and read the corresponding tag. This solves the
problem on B in polynomial cost. Even on A the extra consistency
checks could simply be omitted. The disagreement of the raw
replies was enormous but **none of it mattered to the output**.

A stronger simulation could try to bound the number of sample
answers that need separate work, allowing arbitrary disagreement
on probes whose effects cancel. A lower bound would have to
survive changing the source tree as well.

[DT76–77](path-tests.md) use different completions on different
paths and test whether the whole record forces a given answer.
This works even on a variant where the matched data changes the output.

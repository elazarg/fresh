# Why a predetermined bit is harder to separate

**DT38.** The [noisy address construction](noisy-address.md) gives many
possible correct outputs. Suppose instead that a **single Boolean
function** of $k$ signs must be computed on the whole cube, with
zero error and no other input. Keep the same devices. A has eight
positions with one minority. B has two positions with one blank.
Write $R_A,R_B$ for their minimum worst expected query costs.

I get $R_B\le R_A$ in each of these cases.

* $k\le10$.
* The function is symmetric in the signs, at every length.
* [An OR of disjoint ANDs](defect-search.md), with any group
  sizes. At **nine** positions instead of eight this last class
  already gives a reversal.
* Every certificate fixes at least $5k/26$ signs.

The general [DT35](noisy-address.md#parameters-and-scope) question
remains open. The short-length argument uses a special feature of
a unique output. If fixing one sign can force the answer, there
is a way to defer paying for that sign until it is needed.

## A better account of second probes

Simulate an optimal source algorithm as in [DT31](noisy-address.md).
For each fresh coordinate independently, with probability $3/4$
buy the sign on B in random order and reply with it twice. Otherwise
reply with a fair sign followed by its opposite, and buy the sign
only on the third request. Complete the row consistently with a
uniform minority position. Each purchase costs $3/2$ in expectation.

Let $T$ count touched coordinates, $N$ those with a second distinct
request, and $J$ those where the first reply was **wrong** and there
was a second request. Fix the true signs. The first request costs
$1/8$ extra in expectation. Given a correct first reply the conditional
probability of still being unpaid is $1/7$. Given a wrong first reply
it is one. Deciding whether to ask a second time gives no additional
information about that coin once the first reply and the other tapes
are fixed. In the paid case continuing saves at least one probe. In
the unpaid case it saves at least half a probe, including the possible
third request. Thus the replacement's expected cost minus the expected
virtual source cost is bounded by

$$
 \tfrac18\mathbb E T-\tfrac{13}{14}\mathbb E N
                         +\tfrac37\mathbb E J
 \ \le\ \tfrac5{28}\mathbb E T-\tfrac{13}{14}\mathbb E N. \tag{1}
$$

The last step counts **all** first errors, of mean $\mathbb E T/8$.
It does not assume that errors among continued probes have that rate.

A correct leaf certifies the result by the coordinates on which the
sign is determined. The answers on every other coordinate are freely
combinable. A single read never determines a sign, so $N$ is at least
the minimum certificate size on this input. This proves the third
claim, also for search if a certificate means a subcube accepting
one common output. In particular for a Boolean function with no
certificate of size zero or one, (1) suffices through ten signs.

## Postponing all one-sign decisions

Constants have zero cost. A function of one relevant coordinate is
cheaper on B. Otherwise all one-sign certificates force the **same**
bit $b$. Indeed, assignments to distinct coordinates are compatible
and cannot force opposite results. Opposite assignments of one
coordinate forcing opposite results would determine the whole function.

Call the $j\ge1$ coordinates with these certificates switches and fix
each to its nontriggering value. On the remaining $k-j$ signs let the
restriction be $g$. If $g$ is constant the function is constant or
an OR of triggering literals, up to negating the output. In the latter
case, on the nontriggering input A must certify every switch for
mean cost at least $9j/4$, whereas B can read all switches for $3j/2$.

For nonconstant $g$, run the original source algorithm with **free
fabricated switch rows** of the nontriggering values and independent
uniform minority positions. Use (1) on all remaining coordinates.
If $g=b$, return $b$ immediately. Otherwise buy the actual switches
on B and return $b$ if any triggers, returning $1-b$ otherwise.
The virtual computation is an average of legal fixed source inputs.

* When $g=b$, every certificate for this result on the remaining
  signs also forces $b$ in the original function. It fixes at least
  two signs since all one-sign triggers were removed. Thus (1)
  bounds the excess by $5(k-j)/28-13/7$.
* When $g\ne b$, at least one remaining sign must be certified.
  Moreover the virtual computation must certify **all** switches.
  Each costs at least $9/4$ in expectation. The first two distinct
  reads are mandatory and disagree with probability $1/4$ under a
  uniform minority location, even with adaptive choice of positions.
  Disagreement requires a third. Replacing all switches therefore
  saves at least $3j/4$ in expectation. The excess is at most
  $5(k-j)/28-13/14-3j/4$.

Both expressions are negative for $k\le10$. This proves the
short-length claim. The argument does not require the source tree
to identify its own certificates. $\square$

## Symmetric functions of arbitrary length

Suppose $f$ depends only on Hamming weight and is nonconstant.
Choose adjacent weights $r-1,r$ giving opposite outputs. On layer
$r$ each of the $r$ ones is sensitive. On layer $r-1$ each of the
$k-r+1$ zeros is sensitive. Take the layer with the larger such
number $s=\max(r,k-r+1)$.

Use a uniform input on that layer and independent uniform minority
placements. Every correct tree must certify all $s$ sensitive signs.
In the order of first visits to distinct coordinates they form a
uniform size-$s$ subset of the $k$ positions. To see this, expose the
actual value on each new visit to the analyst, and extend the order
arbitrarily after stopping. Conditional on all exposed values and
their private placements, unvisited positions remain exchangeable.
The expected last sensitive position is $s(k+1)/(s+1)$ by symmetry
of the $s+1$ gaps.

This many first visits are required in expectation. In addition each
sensitive position needs at least $5/4$ more reads on average, by
the two-read calculation above. Therefore

$$
 R_A \ge \frac{s(k+1)}{s+1}+\frac54s
 \ge \frac32 k+\frac{k-3}{8}+\frac4{k+3}
 > \frac32 k \ge R_B .
$$

This remains true after independently complementing input bits.
The proof uses actual sensitivity, not an assumed optimal query order.
$\square$

## Next test

A reversal needs some short certificates, while no single Hamming
layer can force the discovery of too many dispersed sensitive signs.
[DT39–40](defect-search.md) settle the two-level case
with disjoint groups by pricing the search for a defect separately
from certifying it. Can a three-level formula or overlapping
groups reuse enough of that search to reverse the comparison?

# Memory of resource use survives unrestricted read order

**DT91, resolved.** In the [DT90 machine](bank-memory.md), remove
the time bound altogether. A bank can be read at most twice and
at most $e$ banks can be read twice. Let $D=3r+1$ be the number
of banks. Even if the tick is public, the peak number $W$ of
controller states at a single tick satisfies

$$
  W\ \ge\ \frac{2^r}{4(D+e)\,V(r,e)},\qquad
  V(r,e)=\sum_{j=0}^e\binom rj .
$$

In particular for $e=\lfloor\rho r\rfloor$ with fixed
$0\le\rho\le1/2$, peak memory is still
$r(1-h_2(\rho))+o(r)$ bits. This holds for every intermediate
time allowance too. There can be only $D+e$ reads, but $e$
can be linear. A depth argument that forbids a single speculative
read would miss this case.

[Finite checks](check_last_level.py) · [A separate feasibility question](one-repeat.md)

## Two futures from the same state

Recall the routing levels $y_1,a_1,\ldots,y_r,a_r,b$. Each level
after the first takes the previous reply as an address. The output
is the parity of the $r$ bits of data block $b$. Reading $a_i$
at address $v$ charges bank $(i,1-v)$. Either block's data bit
$i$ can be read on either bank of that pair. Each $y_i$ level
and the final $b$ level have their own dedicated banks.

For every word $x\in\{0,1\}^r$ form a base input. The first
reply is $x_1$. Each later level maps an address $v$ to
$v\oplus c$ where the successive offsets, **including** the
first reply as offset from zero, are

$$
                    x_1,x_1,x_2,x_2,\ldots,x_r,x_r,0.
$$

The actual routing replies are $x_1,0,x_2,0,\ldots,x_r,0,0$.
Fix both data blocks publicly with opposite parities, for
example all zeros and a single one.

On such an input every actual routing bit is necessary. Flipping
just that raw bit reverses the chosen block, since every later
map is a permutation. Every selected data bit is also necessary.
These are sensitivity arguments on the **full cube**. The
machine is not promised the special inputs. The same argument
works after changing an entire level's offset.

Stop each base run just **before its last previously untouched
routing level** is first probed. Such a probe must occur. Record
the time, the controller state and the original offset of that
level, one bit. The next request specifies its level $L$.
There are at most $2(D+e)W$ records.

Compare two completions. Keep the base input or flip the offset
of $L$. These runs agree through the cut because neither raw
address at that level has been touched. They end in different
blocks. On completion $c\in\{0,1\}$ the actual $y_i$ is

$$
               x_i\oplus c\, [\operatorname{level}(y_i)\ge L].
$$

The mask is known from the record. In particular the decoding
argument need not assume that $L$ was the final selector.

## How much can one record conceal?

Fix a record. Replay both remaining runs from its state. Supply
the first probe of $L$ and all later reads at $L$ using the saved
offset and the completion bit. Data replies are public, as are
the two possible final selector maps. Every other routing reply
uses at most one bit $x_i$. Branch on this bit when first needed
in **either** replay and retain it for both. This defines a
binary decoding tree for the words with this record. Keep only
branches with witnesses. The record has no copy of the past
bank loads. The controller cannot consult those loads either.

At a leaf let $U$ be the indices for which a $y_i$ or $a_i$
level **other than $L$** was probed after the cut in either
run. Query $x_i$ on its first such use even when already implied
by the record. The depth is $|U|$. We count repeated banks across
the two complete runs, with a common prefix charge counted once
in each run. The combined budget is $2e$.

1. **Reconsulted positions.** Each $i\in U$ costs at least one
   repeat across the two runs. A reread of the $y_i$ level
   reuses its dedicated bank. If the $a_i$ level is consulted
   again, that run reads the pair at least three times, counting
   the earlier level probe and the mandatory data bit. Either
   way these charges are disjoint for distinct indices.
2. **A missing data read.** For an index outside $U$, suppose
   one replay does not probe its selected block's bit $i$ in
   the suffix. That bit must have been read in the common
   prefix. The other run therefore reads that bit, its own
   selected data bit, and an $a_i$ bit. This costs at least
   one repeat on the pair. This argument covers having read
   both data bits early.
3. **Two visible predictions.** Otherwise take the bank of the
   first suffix read of the selected data bit on each run and
   undo the known mask. Each resulting bit predicts $x_i$.
   An incorrect prediction repeats the bank used by the
   mandatory actual $a_i$ read on that run, regardless of
   which read came first. If the predictions disagree, at
   least one repeat is necessary. If they agree, a mistake
   costs two.

All classifications and predictions are fixed at the leaf.
Let $u=|U|$, let $v$ count positions of type 2 or disagreeing
type 3, and put $k=u+v$. The $r-k$ remaining bits must lie in
one Hamming ball of radius $\lfloor e-k/2\rfloor$. The $u$
queried bits are fixed. The leaf thus accounts for at most

$$
        2^v V(r-k,\lfloor e-k/2\rfloor)
        \ \le\ 2^{1-u}V(r,e)
$$

words, with negative radius giving zero. Indeed at least half
of the $2^k$ words on the omitted coordinates have weight at
most $\lfloor k/2\rfloor$. Attach any of them to a word in the
smaller ball centered at zero.

Summing over leaves uses $\sum 2^{-u}\le1$ for a binary tree.
One record therefore conceals at most $2V(r,e)$ words. Counting
the $2^r$ base inputs proves the bound. The first run alone
would not charge the data that a solver managed to read early.

## Finite overhead of the upper bound

The [block encoder](bank-memory.md#peak-memory-over-time)
already gives the leading term while using exactly $D$ probes.
For fixed $0<\rho<1/2$ its overhead can be made $O_\rho(\log^2 r)$
bits. Put $R=1-h_2(\rho)$. With $n$ positions left take a block
of length $\max(1,\lfloor Rn\rfloor)$, then repeat. There are
$O_\rho(\log r)$ blocks. A length-$s$ block uses $Rs+O_\rho(\log(2s))$
bits after coding, by the same volume and random covering argument.
Previously coded blocks plus an unfinished raw block occupy at most
$R(r-n)+Rn+1$ bits apart from the summed logarithmic terms.
During output, the next center bit can be computed directly
from its name and the public position. At $\rho=1/2$ one may
instead count ones and choose the nearer constant word.

The lower bound loses $O(\log r)$ bits relative to the volume
rate. It allows the cut to occur at a different tick on every
input. The exact fixed-cut result of DT90 does not follow in
this setting.

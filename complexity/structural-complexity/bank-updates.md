# Charging for the controller updates

**DT98.** The leading memory rate of [DT91](last-level.md)
is attainable at minimum read time with **polynomial-time
construction** and very small per-read circuits. Fix a rational
$0<\rho<1/2$. For every integral block length $1\le s\le r$
one can simultaneously use
$$
 \begin{aligned}
  &3r+1\text{ reads},\qquad \le\lfloor \rho r\rfloor\text{ repeats},\\
  &r(1-h_2(\rho))+O_\rho(r\log(2s)/s+s)\text{ persistent bits},\\
  &O(s2^s)\text{ gates per read}.
 \end{aligned}
$$
Construction time is polynomial in $r$ and $2^s$. Take $s$
diverging arbitrarily slowly and at most $\log_2 r$. Thus for
any fixed positive excess rate over the optimum, a **constant**
gate budget per step suffices for all sufficiently large $r$.
That constant may depend strongly on the excess.

### What counts

Use the [update model](../update-cost/README.md#the-model-and-the-limit-of-the-claim).
Each public tick has its own circuit. Gates take two arguments,
wires, constants, permutations and fan-out are free. Count gates
to choose a raw address and replica, update state and produce
the final bit. The bank hardware is external. The order of
routing levels and of data positions is fixed, so the varying
parts of an address are individual bits. This does not bound
the work on a machine that pays for moving every stored bit.

### Construction

For a length-$s$ block take radius $f=\lfloor\rho s\rfloor$.
With $V$ the volume of its Hamming ball, find a cover greedily.
Among $2^s$ possible centers choose one covering the largest
number of uncovered words. By averaging each step removes at
least a $V/2^s$ fraction. Thus at most
$\lceil (s+1)2^s/V\rceil$ centers suffice. Enumerating the
distances and updating counts takes time polynomial in $2^s$.
A fixed-length center name uses at most
$s(1-h_2(\rho))+O_\rho(\log(2s))$ bits by the binomial estimate
in [DT90](bank-memory.md#peak-memory-over-time). Use at most
$s$ bits since the identity encoding also works.

Keep the current raw block of $y$ replies, previous center
names, and the most recent routing reply. On a block's last
$y$ read, compute the name from that block, retaining the
actual $y$ for the next address. A table with $s$ output bits
uses $O(s2^s)$ gates by computing one indicator per input and
OR-ing the relevant ones. A final incomplete block may be
kept verbatim. At data time keep the block selector and a
running parity. Compute each predicted bank bit from the
corresponding name by the same table bound. The sum of the
block radii meets the repeat budget. If a step keeps old code
bits, it passes them through unchanged. This proves the bounds.
The converse leading rate holds even with free transitions.

[Finite checks](check_continuations.py) build the codes and
verify all block predictions for small parameters.

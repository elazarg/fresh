# RU3 · How long must a cheap machine keep the command?

In [RU1](delay.md) a cheap implementation saves the last command $t$
while it does the hard work. Could it erase almost all traces of that
command quickly, then finish in another representation?

Put $N=2^s$, $M=N/2$. For almost every even permutation $P$ in RU1,
the following holds simultaneously for every correct machine with at
most $s+1$ bits. Stop after the command $t$ and any number of parity
inputs, before the final inner product. Fix the two earlier commands
$a,b$ and all parity inputs so far arbitrarily. Draw the initial
word $x$ and command $t$ uniformly and independently. Let

* $R$ be the logical $s$-bit word at this cut, hence the residual,
* $S$ be the machine state, and
* $G$ be the total gate count up to this point and $g$ the largest individual update size so far.

There is an absolute constant $C$ such that
$$
          H(S\mid R)\ \ge\
          1-C\frac{(G+s)\log(s+g+2)}{s2^s}.
$$

The left side is in bits. It is at most one since the residual is
uniform on $N$ possibilities, is a function of $S$, and $S$ uses
at most $s+1$ bits. With bounded gates per update the machine keeps
$1-o(1)$ extra bits for every $o(s2^s/\log s)$ prefix after the
commands. The original construction can finish the permutation and
discard the command within $O(s2^s/\log s)$ ticks. Thus even erasing
half the extra bit has this same order of cost for bounded-size updates.

## Counting how much can be erased

For fixed side inputs, consider the two physical maps from $x$ to
$S$ for $t=0,1$. Each map is injective, since different words have
different residuals on that branch. Each residual is reached by two
equally likely histories, one from each branch. They either merge or
occupy two different names. If there are $k$ common names between
the two images then
$$
                   H(S\mid R)=1-k/N .
$$

Matching a common name across the two maps reveals one value of $P$.
Indeed undo the known conventions by labeling the map inputs by
$A^aB^b x$ in place of $x$. If $(u,p)$ on branch one and $(v,q)$
on branch zero reach the same name, identical residuals require
$v=P(u)$ and $q=p$. The common parity update cancels. Each $u$
can occur at most twice. Thus the maps reveal at least $\lceil k/2\rceil$
different permutation entries.

For any fixed partial mapping of $d$ distinct inputs to specified
distinct outputs, the probability that a uniform even permutation
extends it is at most
$$
                2\frac{(M-d)!}{M!}\le 2(e/M)^d .
$$
For the inequality, the geometric mean of the $d$ largest factors
of $M!$ is at least $(M!)^{1/M}\ge M/e$. An inconsistent specification
has probability zero. A pair of maps with $k$ coincidences therefore
fits a fraction at most $2^{1-\Omega(ks)}$ of the choices, for
sufficiently large $s$.

## Why long sequences of free wiring do not spoil the count

After fixing side inputs, the only variable inputs are $x$ and $t$.
A layered computation with at most $s+1$ wires and $G$ gates specifies
its final map on these inputs using at most
$$
                  C_0(G+s)\log(s+g+2)
$$
bits, for an absolute $C_0$. Here are details, since simply listing
each layer's wiring would give a weaker result.

Keep a list of live source names. Give all $s+1$ variable inputs
and the constants names from the outset. A wire copy never needs a
new name. At a layer boundary the state uses at most $s+1$ distinct
sources, and all original inputs may also stay available as names.
Inside a layer there are at most $g$ additional sources. Emit the
gates in order, naming the two sources and the gate type, allocating
the first free name to the result. At the end of a layer release gate
names no longer needed by the state. Each gate creates at most one
release. Finally list the output names in order, allowing repetitions.

No separate instruction is needed for reordering wires between gates.
The encoder follows the actual wiring and refers to the appropriate
names at the next use. Constant-only incoming bits introduce no new
names. This scheme needs $O(G+s)$ instructions with indices from a
pool of $O(s+g+2)$ names. It also covers arbitrarily many empty
layers. Encoding $G,g$ in unary, instruction types and short flags
for $a,b$ fits the bound.

## Uniformity over all algorithms and cuts

For any $0\le g\le G$ there are at most
$2^{C_0(G+s)\log(s+g+2)}$ possible descriptions. A description
determines the pair of physical maps, and hence the coincidences
to test. There is no extra union over side inputs, positions or
machine descriptions. Side inputs have already been absorbed into
the choices of gates and source names.

By the permutation estimate and a union bound, with $C$ sufficiently
large, the chance of any such description with
$ks>C(G+s)\log(s+g+2)$ that is consistent with $P$ is at most
$2^{-(G+s)\log(s+g+2)}$ for this pair $G,g$. Summing over all
nonnegative $G$ and $0\le g\le G$ gives $o(1)$. Substituting into
the entropy identity proves the result.

This argument bounds extra information about history given the
residual. [RU2](cache.md) illustrates a different resource. A
deterministic cache can reduce peak work even when this conditional
entropy is identically zero.

[Checks](check.py) · [Overview](README.md)

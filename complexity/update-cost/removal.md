# RU4 · The sharp cost of removing extra memory

Consider any total task in the [stream model](README.md) with at most
$N=2^s$ residuals at each cut. Suppose we have an implementation
using $s+r$ bits and at most $g$ gates per update. At a cut with $q$
residuals and $w$ **reachable** physical states, call $w-q$ the number
of extra names. It counts how many states would disappear if every
history with the same future were merged.

**Theorem.** For $1\le r\le s$, if there are at most $D$ extra names
at every cut, $0\le D\le N$, we can implement the same task with $s$
bits and peak gate count at most
$$
                      g+O\left(\frac{rN}{s}+D\right).
$$
For every pair of budgets $r,D$ this additive overhead is best possible
up to absolute constants in the worst case, even restricting the
larger implementations to $g=O(s)$. For $r>s$ or $D>N$, the direct
$O(N)$ upper bound already applies and is tight by monotonicity.

In particular one pure cache bit can save $\Theta(2^s/s)$ gates,
whereas one bit of arbitrary history can save $\Theta(2^s)$.
A single spare **state** in addition to the $N$ names has a different
interpretation from a single spare **wire**. The theorem measures both
the number of available wires and the actual extra names used.

## A dictionary for fixed sets of state names

We need a nonuniform Boolean circuit for any fixed subset of at most
$N$ keys of $s+r$ bits. Given a key, return membership and its
zero-based rank when present. In reverse, given a valid rank, return
the key. Both circuits take $O(rN/s)$ gates. The following argument
includes the cost of accessing the tables.

**Table observation.** Reading one of $B$ fixed records of $L$ bits
costs $O(BL/s)$ gates whenever $\log B=\Theta(s)$. Pad to a power
of two and apply the [single-output circuit bound](README.md)
to each output bit. In particular a window of polynomial length
$W$ in a fixed string of $O(N)$ bits can be read starting at any
given position for $O(N/s)$ gates. Divide the padded string into
$W$-bit records, read two adjacent records and extract the window.
All local arithmetic and shifting take $\operatorname{poly}(s)$
gates, absorbed in the bound. We can choose a power of two for $W$.

Sort the keys in increasing order. Write each as an $s$-bit high
part and $r$ low bits. Divide the sorted list into groups of
$B=\lceil s^2\rceil$ consecutive keys, except possibly the last.
For a rank query identify the group by comparing the query with
all group starts in parallel, taking the last start at most the
query. A linear chain of selectors maintaining the chosen index
uses $O(s)$ gates per group as do the comparisons. If there is no
such group the key is absent. For a select query the rank already
specifies the group. Empty dictionaries are trivial.

It remains to recover any one whole group in the budget.

* Store the low parts in fixed records of $Br$ bits per group. By
  the table observation this costs $O(rN/s)$ gates. Pad all tables
  to the worst-case number of records.
* For high parts use the [Elias–Fano idea](https://vigna.di.unimi.it/ftp/papers/QuasiSuccinctIndices.pdf).
  The sorted high parts $v_j$ are nondecreasing, so place a one at
  position $v_j+j$ of a string of length $2N$, zero elsewhere.
  Store each group's first one position, length and a flag in an
  $O(s)$-bit directory record.
* If a group's first through last one fit in a window of $s^3$
  positions, fetch a window starting at its first one. Recover
  the first specified number of ones and subtract their global
  ranks. These operations take polynomially many gates.
* Otherwise use a separate table storing all $Bs$ high bits of
  that group literally, with the record address in the directory.
  There are at most $2N/s^3$ such groups since their spans are
  disjoint. This table too costs $O(N/s)$ gates to access.

Compare within the recovered group for membership and rank, or
select by local index. Its size is polynomial in $s$. This proves
the dictionary bound including the cases of sparse groups and
repeated high parts.

## Compiling away the larger representation

At each cut choose one primary physical name for each residual.
Name the residual by the rank of this primary in the primary
dictionary. Put all remaining reachable names in a second dictionary.
Its size is at most $D$. For each of them store the rank of its
corresponding primary in a table of $D$ records of $s$ bits. That
table costs $O(D)$ gates for $D\ge\sqrt N$ by the table observation.
For smaller $D$, pad to $\lceil\sqrt N\rceil$ records and absorb
the cost into $O(N/s)$.

One update first selects the old primary from its compact rank.
Run the original circuit once on that representative. Rank the
result at the new cut, translating a secondary to the corresponding
primary rank if necessary. Everything except the original $g$
gates costs $O(rN/s+D)$. Handle the last answer directly from
the old primary.

This step uses totality. Any two histories with the same residual
leave identical new residuals after either possible next bit.
It is therefore safe to resume from the chosen representative.
Finding the dictionaries efficiently from source code is outside
the theorem. They exist as fixed data of the smaller implementation.

## Lower bound from pure caches

First suppose we want no extra names. In the [cache task](cache.md)
replace $H$ by a permutation of the first $s-1$ bits, leaving $p$
alone. Partition these bits into a fixed prefix and $k=\min(r,s-1)$
low bits. For each prefix independently choose any permutation of
the $k$ low bits. The command $t$ asks whether to apply this map.
The following increment command is unchanged.

The log of the number of choices is
$$
              2^{s-1-k}\log((2^k)!)=\Theta(rN)
$$
uniformly for $1\le r\le s$. The same cycle argument allows at
most $N$ choices for a fixed pair of $s$-bit update circuits. Thus
almost every choice forces $\Omega(rN/s)$ gates on one of the two
updates, including any computation in a different state encoding.

The larger machine can cache the $k$ transformed bits during the
parity inputs, one tick per possible value of the original $s-1$
bits. Compute the equality test once per tick and fan it out to XOR
the prescribed constants into the cache on a match. At the command,
select the appropriate bits and discard the cache. Every update
costs $O(s)$, and throughout there is only one name per residual.

## Lower bound from extra names

It remains to handle $D\ge rN/s$. Restrict the even permutation $P$
in [RU1](delay.md) to a fixed subset of $K=\lfloor D/2\rfloor$ of
the $N/2$ words $u$, fixing everything outside. Use the first $K$
integers. The two commands are now a controlled increment of the
full word followed by the permutation command $t$. The two zero-path
comparisons then recover the conjugates of the increment and $Q$
in exactly the same way. In particular the increment again bounds
the freedom of naming by $N$.

There are $K!/2$ choices, with log $\Theta(Ds)$ since in this regime
$K=\Omega(N/s)$. Thus some choice forces $\Omega(D)$ gates on a
two-command update. The larger machine performs the increment in
$O(s)$ gates, then stores the bit $t[u<K]$ using an $O(s)$ comparison.
It implements the controlled permutation over the later parity inputs
as in RU1. The command creates at most $2K$ additional names, one for
each affected $u$ and each value of the separate parity coordinate.
During the permutation each reversible gate on the data and command
is a bijection, and the reachable set is already closed under flipping
the separate parity bit. So its size never grows. The residual count
stays $N$ by the final inner-product tests. Discard the command when
done. This meets both budgets.

Taking the larger of the two lower bounds gives the order of their
sum. These are worst-case results over tasks and large-machine
implementations satisfying the stated caps.

[Checks](check.py) · [Overview](README.md)

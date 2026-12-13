# RU7 · How many vacant names change the problem?

With $s$ bits a machine has $N=2^s$ names. Consider a short total
stream with polynomial-size update circuits at a larger memory.
At minimal memory some names might go unused even though a whole
bit cannot be dropped.

* If at least an inverse-polynomial **fraction** of the $N$ names
  is free at every cut, the existence assertion of
  [RU6](short.md) alone suffices for efficient compression.
  This holds even when the original computation is an arbitrary
  polynomial-size circuit for the full stream.
* For every fixed $0<\alpha<1$, allowing $2^{\alpha s}$ free
  names at every cut still permits the reduction from circuit
  satisfiability. Efficient removal on all such families would imply
  $\mathrm{NP}\subseteq\mathrm{P/poly}$.

The second allowance is exponentially large in absolute terms but
an exponentially small fraction of capacity. The implications do
not establish a sharp threshold.

## A compiler using imperfect packing

Assume polynomial-size circuits for satisfiability. At a cut, take
the set $S$ of **lexicographically first prefixes** for each residual.
Membership in $S$ has polynomial-size circuits under this assumption.
To check inequivalence of two prefixes, ask for a suffix giving a
disagreement and evaluate the whole-stream circuit twice. Then use
a second existence test to ask for a smaller equivalent prefix.
As in RU6 both tests can be compiled successively.

Suppose $|S|\le(1-\delta)N$, where $1/\delta$ is polynomial in $s$.
We give the encoder and decoder without needing exact numbering
at capacity. Let
$$
       k=\lceil 4s/\delta\rceil,\qquad
       B=\text{the least power of two at least }2k/\delta .
$$
For large $s$, $B$ is polynomial and divides $N$. Choose a
$k$-wise independent uniform hash into $N/B$ buckets. For example
pad the prefix to $m$ bits, $m$ the larger of the prefix length and
$s$. Evaluate a uniformly chosen polynomial of degree less than
$k$ over the field of $2^m$ elements, then take the required high
bits. Interpolation makes any $k$ distinct evaluations independent
and uniform. A polynomial basis and fixed irreducible modulus allow
polynomial-size circuits by binary polynomial multiplication and
reduction.

For a given bucket let $L$ be its load from $S$. Its falling factorial
$(L)_k$ counts ordered distinct $k$-tuples in that bucket. Consequently
$$
 \Pr(L\ge B)
 \le \frac{\mathbb E (L)_k}{(B)_k}
 \le \left(\frac{(1-\delta)B}{B-k}\right)^k
 \le e^{-\delta k/2}.
$$
The last step uses $k/B\le\delta/2$. A union bound over at most
$2^s$ buckets shows some polynomial works simultaneously everywhere
in this layer. Fix it as advice.

Use the bucket and the offset within the bucket as the $s$-bit
name. Each bucket can be exhausted in polynomial size by repeated
satisfiability queries for the next member of $S$ with the given
hash value. Each new query uses the preceding key as a parameter
and finds its successor by bitwise existence tests. There are at
most $B$ iterations. Thus both directions are efficient.

Decode a prefix, append the next input bit, find the least equivalent
prefix by the same existence procedure and encode. Each layer has
its own fixed hash. This proves the claim without assuming an
algorithm for exact counting.

## Exponentially many free names can still leave hard mergers

Modify the [single-cut construction](short.md#from-a-single-cut-to-satisfiability).
Let $V$ have $n$ instance bits and $w=n$ witness bits. Let $K$ count
its accepting instances. Pick a positive integer $\ell$ and put
$$
 L=2^\ell,\qquad E=L/2,\qquad s=2n+\ell+4,\qquad
 B=2^s-E-LK .
$$
As before, load $i$ in $s$ bits and a command $t$, and set
$j=\min(i,B-1)$. Maintain the data tests identifying $j$. For
$j<L2^n$, the low $n$ bits specify an instance $x$ and the next
$\ell$ bits specify a replica $r$. Enable the witness test only
on these $j$ and return $tV(x,z)$ there. The inequality $B>L2^n$
leaves all replicas present.

The exceptional cut has exactly $B+LK=N-E$ residuals.
Earlier cuts require a little care. Immediately **before** the
command the distinct prefixes $i$ leave only $B$ residuals, since
they are clipped to $j$ on both commands. All shorter prefixes
number at most $N/2$. After the command, the high/low selector in
RU6 keeps at most $2^{s-n+2}$ physical names. This is at most
$N/2$ for $n\ge3$. Subsequent data and witness branches fit well
within $N-E$ as well. In detail the data branch has at most
$2^{s-n}$ names by reusing consumed slots. The witness branch has
at most $1+2^{n+w}$ names, counting the disabled case separately.
These bounds sum to less than $N/2$ for $n\ge3$. Thus $s$ is still
the exact minimum number of bits, and at least $E$ names are free
everywhere in the residual count.

For a yes-instance every replica must give two different states on
$t=0,1$. For a no-instance these prefixes have the same residual
within each replica. At most $E$ replicas can get two names anyway,
since different $j$ have disjoint sets of names and **only $E$
names in total** can be used beyond one per residual. For every
no-instance at least half the replicas therefore merge.

A single list of $n+1$ replica indices suffices to detect every
no-instance. Draw them independently and uniformly. For any one
no-instance the chance of missing all merges is at most $2^{-n-1}$.
Take a union bound over instances and fix a successful list.
Compare the small machine's states at both command values on
each listed replica. A merge on any test certifies a no-instance.
This is a polynomial-size decision circuit if the small updates
are efficient. Like the count $K$, the list is nonuniform advice.

Finally take $\ell=cn$ with fixed integer $c$ sufficiently large
that $c/(c+2)>\alpha$. Then $E\ge 2^{\alpha s}$ for all large
$n$. Other values of $s$ can use the same bounds with a trivial
task or padding. No implication about the uniform running time of
finding advice is intended.

[Checks](check_short.py) · [Overview](README.md)

# How many public bits can more time replace?

At $r=N=2^m$ agreeing address blocks, fixed width at least six and
**no false positives**, the public bit cost is
$$
                      m+\log_2 m+O(1)\ \text{bits}.
$$
Even free fresh private coins leave that extra term in place. Getting
down to $m+O(1)$ bits requires **exponentially many blocks in $N$**.
A larger retained state can buy the same saving much sooner.

Use [TM4](private.md#tm4--how-many-random-bits-must-be-available-twice).
Each block is an $m$-bit address $x$ followed by a new $N$-bit table
$y$ in public order. All the $y_x$ agree. A public seed with support
$K$ selects a width-$w$ stochastic streaming program, with public time,
free description and fresh private coins. Inputs are fixed independently
of the seed. Require rejection with certainty on common zero and
acceptance with probability at least $2/3$ on common one. An optional
initial flag forcing acceptance is harmless.

Let $6\le w<N$, let $g$ be the largest power of two at most $w-2$,
and put $D=N/(w-1)$ and $B=N/g$. Thus $D\le B<3D$. For $r\ge4B$
the minimum seed support is
$$
       K=\Theta\!\left(D\left(1+\ln_+\frac{D}{\ln r}\right)\right),
       \qquad \ln_+ u=\max(0,\ln u).
$$
The lower bound allows arbitrary seed weights. The upper bound uses
uniform bits and deterministic transitions given the seed.

## TM11 · One-sided error forces address lists

For seed $j$ and block $i$, consider all states attainable with positive
probability just before the block on histories with every previous
lookup zero. From these states, read each possible address. For each
state just after the address, record the set of addresses that can
reach it. Let $A_{ji}$ contain the addresses occurring in singleton
sets. At least one set contains multiple addresses since $w<N$.
Consequently $|A_{ji}|\le a=w-1$.

Fix an address sequence $x_1,\dots,x_r$ and in each block give the
table with a single one at $x_i$. **Every seed missing all the
addresses rejects with certainty.** Indeed, suppose $x_i\notin A_{ji}$
and the incoming state was attainable on a zero history. Any state
we reach after the address can also be reached on some zero history
followed by a different address. The same table then gives a zero
lookup. Every possible outgoing state is therefore still attainable
on a zero history. Induct from the initial law. At the end all such
states must reject, since the seed has positive mass and false positives
are forbidden. The alternate zero histories may depend on the state. We take the
optional initial flag to be zero throughout the lower bounds.

It follows that every set $S$ of seeds of mass greater than $1/3$
satisfies
$$
                  \exists i\qquad \bigcup_{j\in S}A_{ji}=[N].
$$
Otherwise pick an uncovered address in each column to make every seed
in $S$ miss. Conversely this condition guarantees missed mass at most
$1/3$ for any schedule testing membership in the lists and reading
the named bit on a hit. Realizing arbitrary lists in small width can
be difficult. TM13 uses only lists specified by a common prefix.

## TM12 · How seldom a random subset covers a column

Keep each seed independently with probability $1/2$. The retained mass
has expectation $1/2$ and lies in $[0,1]$, so it exceeds $1/3$ with
probability at least $1/4$. In a fixed column let $d_x$ count the lists
containing address $x$. The chance of covering the entire column is
at most
$$
 \prod_x(1-2^{-d_x})^{1/a}
 \ \le\ \exp\!\left(-\frac{1}{a}\sum_x 2^{-d_x}\right)
 \ \le\ \exp\!\left(-D\,2^{-K/D}\right).
$$
For the first inequality take the product of the indicators of
coverage for individual addresses. Each independent seed choice
appears in at most $a$ factors. Integrate one choice at a time,
applying Hölder with exponent $a$ to the affected factors, padding
with ones. Each factor is replaced by its conditional $L^a$ norm.
These norms iterate to its full $L^a$ norm, giving the product bound.
The last inequality uses convexity and $\sum_x d_x\le aK$.

A union bound over columns gives
$$
            \tfrac14\le r\exp(-D\,2^{-K/D}),\qquad
            K\ge D\log_2\frac{D}{\ln(4r)} .
$$
Also $K\ge D$ by taking all seeds in TM11. Together these give the
claimed lower bound. Independently, a uniform random address sequence
misses each seed with probability at least $(1-1/D)^r$. Hence
$(1-1/D)^r\le1/3$ is necessary even with unlimited public randomness.

## TM13 · Matching schedules from linear to exponential time

Group addresses by the prefix leaving $\log_2 g$ suffix bits. Schedule
one of the $B$ groups per seed per column. Testing a prefix takes a
live and a skip state. On a match accumulate the suffix in $g$ states,
then wait for the corresponding public table position. There switch
to permanent success for a one and skip for a zero. At the next
block restart unless already successful. Counting skip and success
gives width $g+2$ throughout. The initial flag can use success.

Think of each row of the schedule as a codeword over $B$ symbols.
A missed row belongs to the product of the $B-1$ allowed symbols per
column left after deleting the input group. Bounding the number of
such rows is **zero-error list recovery**, here counting multiplicities
and allowing a constant fraction of the entire code as the output list.
See [the list recovery formulation of hashing](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.99/LIPIcs.ICALP.2023.99.pdf#page=6).
The following estimates are self-contained.

**Short schedules.** Use only $4B$ blocks. Choose $K$ rows independently
and uniformly. Each fixed group sequence misses a given row with
probability at most $e^{-4}$. The probability any sequence misses at
least $K/4$ rows is at most
$$
                       B^{4B}2^K e^{-K}.
$$
Take $K=\lceil16 B\ln B\rceil$. This gives the desired order for
$4B\le r\le B^6$, since $\ln r\le6\ln B$.

**Long schedules.** Suppose $r\ge B^6$. Take $K=Bt$ where
$$
        t=\left\lceil 100+\frac{\ln_+(B/\ln r)}{\ln(8/7)}\right\rceil.
$$
In each column independently choose a uniform balanced partition of
the rows into $B$ groups of size $t$. Fix a subset of at least $K/4$
rows. What is the probability that this subset sees every group in
one random column?

Equivalently, keep the partition fixed and take a uniform subset of
the specified size. First sample each row independently with probability
$1/8$. The probability of seeing every group is
$$
       P=(1-(7/8)^t)^B\ge \exp(-2B(7/8)^t)\ge r^{-1/2}.
$$
Here $\ln(1-u)\ge-2u$ for $0\le u\le1/2$ and
$2(7/8)^{100}<1/2$. The sample size $X$ exceeds $K/4$ with probability
at most $(9/8)^K 2^{-K/4}\le e^{-K/20}$ by the expectation of $2^X$.
This is at most $P/2$ since $t\ge100$ and $P\ge e^{-2B}$.
Conditional on size the sample is uniform, and the coverage probability
increases with size by exposing a random ordering. So the fixed
subset sees every group with probability at least $P/2$.

Over $r$ columns, the chance that some subset of at least $K/4$ rows
has **no** fully covered column is at most
$$
                       2^K\exp(-\sqrt r/2).
$$
This is below one for all sufficiently large $B$ since $K=O(B\ln B)$
and $\sqrt r\ge B^3$. For the bounded remaining values of $B$ use
the short construction. TM11 now bounds the missed fraction by $1/4$.

In either construction take the next power of two at least $3K$ and
reduce its uniform index modulo $K$. Each row has mass at most
$4/(3K)$, so missed mass is at most $1/3$. Good schedules can be
found by finite exhaustive search. The program description is free.

## Two ways to save the extra bits

At $r=N$ one can reach $m+O(1)$ public bits with $\Theta(m)$ states,
or about $\log_2 m$ retained bits. The lower bound rules out $o(m)$
states at that seed budget. At fixed width at least six, the same
public budget requires $\ln r=\Omega(N)$ and this suffices.
Even $r=\exp(N^{0.99})$ still costs $m+\log_2 m+O(1)$ public bits.

The two-sided [TM4](private.md) question at fixed width and $r=N$
is resolved in [TM14](seed-fourier.md) by a different argument. TM11 uses
certainty of rejection at a precise point. Each surviving state has
a zero witness, but there need be no **single** zero stream witnessing
many seeds or even appreciable probability within one seed. Two-sided
error controls probabilities for each whole input.

[Finite checks](check_seed_lists.py) · [Complexity map](../../README.md)

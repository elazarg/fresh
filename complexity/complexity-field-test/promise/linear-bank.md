# When exact averages suffice but access costs a linear number of probes

[TM20–22](seed-probes.md) distinguish the number of measurements
available to one run from the number of times it can take a measurement.
Here is a different bank with a sharp threshold **in order of growth**.
It uses a special address and very small, computable perturbations.

* Any $3N/2$ of the $4N$ exact probe means determine the common
  lookup sign, even after averaging over a distribution of blocks.
* A fresh uniform probe on each block gives constant advantage
  after $O(N^2)$ blocks.
* If each run has at most $q$ distinct probes available, its
  worst-case advantage is $O(q/N)$ for **every** number of blocks.

Thus the last comparison requires $\Theta(N)$ available probes for
constant advantage. A fixed positive fraction of all the means can
be known mathematically to suffice for identification, yet actual
samples from a small menu cannot be rescued by unlimited repetition.

The model is exactly the **sign-only interface** in TM21. Each block
has an address $x$ and a sign table $y$ with $N$ entries indexed
from zero. All addressed signs agree. A public seed selects a menu
before the stream. The caller sees the address and chooses one probe
from this menu per block, possibly adaptively, with unlimited outer
memory. It sees only that probe's random sign about the table.
The probe uses fresh coins without exposing them. This restriction
is important. A general streaming machine in TM16 has other options.

## TM23 · A bank of individually weak measurements

Take $N$ a power of two at least 16. Set $M=4N$, $n=N/2$ and
$l=n/2$. Give probe $j$ angle $\theta_j=(j+1/2)\pi/M$, for
$0\le j<M$. Partition probes evenly into $n$ groups, with $g(j)$
the group number from 1 to $n$. Each probe returns a sign with
mean $R_j/(8N)$.

For $x\ne0$ take the [TM20 polynomial](seed-probes.md)
$$
             R_j=\sum_{a=0}^{N-1}y_a\cos((a-x)\theta_j).
$$
For $x=0$ put
$$
 \bar y=\frac1n\sum_{i=1}^n y_i,\qquad
 c_i=y_0/n+2(y_i-\bar y),\qquad
 R_j=n\sum_{i=1}^n A_{ji}c_i .
$$

The matrix $A$ has columns
$$
 A_{ji}=[g(j)=i]+\delta_i V_{ji},
 \quad \delta_i=1/(2n)\ (i\le l),\quad
 \delta_i=\epsilon\ (i>l)
$$
with $0<\epsilon\le1/(2n)$. Each column of $V$ sums to zero and
$|V_{ji}|<1$. Further conditions are given below. Since
$\sum_i|A_{ji}|\le3/2$ and $|c_i|\le4+1/n$, both sign laws
are well defined.

For a fixed probe, **five** post-address states suffice. Use one
special state for zero. Otherwise use the four-state cosine/sine
experiment of TM20, diluting its output with a fair sign to reduce
the mean by a factor of four. Between checkpoints arbitrary table
processing is allowed, so in the special state compute the indicated
mean directly. This implementation hides its internal state.

Averaging $R_j$ over the probes gives $y_x$ for every input.
For nonzero addresses use the vanishing grid averages of the
nonconstant cosine modes. At zero the average entry in each
column is $1/n$ and $\sum_i c_i=y_0$. Thus independent uniform
probes on $192N^2$ blocks and majority give error at most $1/3$
by the variance bound, allowing a tie to count as an error.

### Choosing the perturbations

Write $C_{jd}=\cos(d\theta_j)$ for $0\le d<N$ and
$B_{ji}=A_{ji}-A_{jl}$ for $1\le i<l$. Require

1. every $N+n$ rows of the matrix $[C\ \ A]$ to be independent,
2. for every $1\le h<l$, the first $h$ columns of $B$ on
   **any** $h$ rows to be invertible.

First choose rational $V$ satisfying both at $\epsilon=1/(2n)$.
Indeed each requested determinant is a nonzero polynomial on
the space of column-balanced perturbations. On the selected rows
we may vary all entries freely in a neighborhood, compensating
on a spare row. The selected cosine matrix has full column rank,
by interpolation in the distinct $\cos\theta_j$, so its columns
admit some completion to a basis. For the second requirement one
can vary the differences freely. Thus the product polynomial is
nonzero. Its complement is dense and open, so a rational point
can be taken with all entries strictly bounded by one.

Keep $V$ fixed and shrink $\epsilon$. Condition 2 stays unchanged,
and condition 1 excludes only finitely many values. In particular
for each set $J$ of $h<l$ rows and each $s>l$, the system
$$
     B_{J,[h]}\Delta=2\epsilon V_{J,s}
$$
has a solution with $\|\Delta\|_1\le N^{-3}$ simultaneously
in the sense that one choice of $\epsilon$ works for all these
systems. Take the empty solution for $h=0$. There are finitely
many fixed inverses, so sufficiently small rational $\epsilon$
works. All the searches can use exact algebraic arithmetic. No
bound on the required precision or program size is asserted.

For any distribution on blocks, the vector of expected $R_j$
is $C a+nA b$. Here $a$ consists of the expected cosine
coefficients contributed by nonzero addresses and $b$ of the
expected $c_i$ contributed by zero addresses, using zero outside
each case. By condition 1 any $N+n$ exact expectations determine
both vectors. The mean addressed sign is $a_0+\sum_i b_i$.
This proof even allows the distribution to mix addresses.

## TM24 · Why repetitions cannot replace missing probes

Fix an arbitrary distribution of menus $J$ with $|J|\le q$.
Assume $1\le q<l$, since otherwise $O(q/N)$ is already a constant.
Some $s>l$ has
$$
          \Pr(\exists j\in J:\ g(j)=s)\le q/(n-l)=4q/N.
$$
Call these menus exceptional. The same $s$ will be used against
the entire menu distribution.

Take $x=0$ throughout. For label $\sigma=\pm1$ draw a single vector
$\eta$ of $l-1$ independent uniform coordinates in $[-1/l,1/l]$
and use it in **every** block. With $e_i$ the coordinate vectors,
put
$$
        v=\sigma e_s+\sum_{i<l}\eta_i(e_i-e_l).
$$
Set $y_0=\sigma$ and draw independent table signs of means $v_i/2$
for $1\le i\le n$, with the remaining signs fair. Resample the
table independently each block conditional on $\eta$ and the label.
Every coordinate of $v$ has magnitude at most one and
$\sum_i v_i=\sigma$. Hence $\mathbb E[c_i\mid\eta,\sigma]=v_i$.
The distributions are on finite legal inputs and independent of
the realized menu.

For a nonexceptional menu the vector of conditional expected $R_j$
on its rows is
$$
              n(\sigma\epsilon V_{J,s}+B_J\eta).
$$
Translate $\eta$ by the $\Delta$ of TM23 on the first $|J|$
coordinates, using zeros elsewhere. The means for the positive
label at $\eta$ equal those for the negative label at
$\eta+\Delta$. Couple the two uniform vectors by translation on
the overlap of their cubes, filling the remaining marginals
arbitrarily. The failure probability is at most
$l\|\Delta\|_1/2\le N^{-2}$. The coupling can depend on the
menu because **each marginal law stays uniform**.

On success every probe in the menu has the same conditional
sign distribution in both experiments. The tables are independent
across blocks conditional on the hidden vector, so one can couple
the full transcripts identically, including adaptive choices,
with no dependence on the number of blocks. The total variation
distance is at most $4q/N+N^{-2}$ after averaging over menus.
Worst-case advantage is at most half this by the equal-prior
test. This gives the linear requirement. TM23 supplies the
matching order with all probes available.

The obstruction uses hidden table averages shared across the
stream. Exact interpolation uses more simultaneous means than
are available in these coupled experiments. The claim is about
the stipulated bank. [TM26–29](menu-entropy.md) settle the original
cosine bank. The unrestricted [checkpoint problem](seed-repetition.md)
remains open.

[Checks](check_linear_bank.py) · [Resource comparison](../../RESOURCES.md)

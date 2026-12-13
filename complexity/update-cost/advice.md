# RU11 · How much preprocessing can one probe per tick replace?

Use the [exact streaming problem of RU8](probes.md). There are
$N=2^n$ rows and columns. Each row has one marked cell containing a
bit. The algorithm has exactly the minimum $s=2n+2$ state bits,
can inspect at most $g\ge1$ cells at each tick, and can consult
$A$ bits of table-dependent advice for free. The program itself is
fixed independently of the table. Local computation and program
description length are free.

Write $A_g$ for the least advice length ensuring exact correctness
on **all tables and all input streams**. The saving over just storing
the $N$ hidden bits is $B_g=N-A_g$.

**Result.** Uniformly in integer $g\ge1$,
$$
                 B_g=\Theta(\min\{N,ng\}).
$$
For $ng=o(N^{1/5})$ the more precise bounds are
$$
 \frac{2ng}{\ln 2}-n-O(\log n)
       \ \le\ B_g\ \le\ \frac{2ng}{\ln 2}+O(g).
$$
Thus if $g$ tends to infinity in this range, $B_g\sim 2ng/\ln 2$.
At $g=1$ the lower and upper coefficients of $n$ are approximately
$1.885$ and $2.885$. The exact worst-case coefficient at fixed $g$
is open. If we require coverage of a fixed positive fraction
strictly less than one of all tables, with every stream correct on
each covered table, the saving is $2ng/\ln 2+O(g)$ even for $g=1$.

Equivalently, if $d$ bits are missing from the full $N$-bit advice
vector, the optimal peak number of probes is
$\Theta(1+d/n)$ for $0\le d\le N$. The additive one accounts for
the final cell test. To see that zero probes cannot suffice with
$A\le N$, the answers with $p=1,t=0$ determine the marked position
in every row, and the answers with $p=0,t=1$ determine the bits.
There are $(2N)^N$ possible tables.

## Construction · split a search between alternative histories

Recall the fields $x,t,d,p,b,y$. Here $x$ selects a row and $d$
is a data word of length $n+1$. On the data branch $b=0$, output
the inner product of $(d,x)$ with $y$. On $b=1$, the first $n$
bits of $y$ select a column. Output zero on a blank and $p\oplus tv$
on a marked cell with bit $v$.

Set $q=\min(N,2(n+2)g)$. For every row, fix a guessed bit $a$
and two disjoint lists $L_0,L_1$ of columns totaling $q$, each of
length at most $(n+2)g$. A table is covered when in every row the
guess is right or the mark lies in the union of the lists. Let
$e_i$ indicate that the mark is in $L_i$ **and** its bit differs
from $a$. On a covered row,
$$
                         h(x)=a\oplus e_0\oplus e_1 .
$$

While reading $t$ and the $n+1$ data bits, search only $L_t$,
at most $g$ probes per tick. Store $t$ and a discrepancy flag
until the final data bit. At that last tick replace both by
$ta\oplus e_t$. This fits because before the last tick at most
$n$ data bits are stored together with $x$ and the two control bits.
On receiving $p$, XOR it into the result. The stored bit is now
$$
        p\oplus ta\oplus e_t=p\oplus t h(x)\oplus e_0.
$$
The same offset $e_0$ occurs on both histories. That is what lets
the machine use two different lists at a cut that permits only one
name per residual.

On the data branch ignore the bit. On the other branch, probe the
requested cell once when its column is complete. A blank gives
zero. A mark gives both its bit and its location, hence $e_0$,
so we can remove the offset without rerunning the first search.
The pending address, partial column, stored bit and mode fit as
in [RU8](probes.md).

Choose guesses uniformly and lists uniformly without replacement,
independently by row. Every fixed table is covered with probability
$$
                   p_* = 2^{-N}(1+q/N)^N .
$$
For $q=N$ no advice is needed. Otherwise a list of
$\lceil(1+\ln((2N)^N))/p_*\rceil$ such programs can cover all
tables by the union bound. Fix a good list as part of the code.
Only the index of a working program is table-dependent. Thus
$$
 B_g\ge N\log_2(1+q/N)-n-O(\log n).
$$
For a fixed target fraction of tables the overhead drops to $O(1)$
by averaging the uncovered fraction. To see the uniform order
bound, use $\log_2(1+u)\ge u$ for $0\le u\le1$, so even the
all-table bound saves at least $q-n-O(\log n)$ bits when $q<N$.
The sharper lower bound follows by Taylor expansion.

## Converse · what can be shared before the row is known?

Fix one advice string. Draw a uniform table. A program that succeeds
on all streams for this table determines the row bits by comparing
states just after $p$ for $t=0,1$ and zero $d,p$. This follows from
the exact $2^s$ residual count in RU8. Run that comparison for each
$x$, truncating invalid programs to their probe budgets.

We may first simulate all partial row addresses once, as a binary
tree. Each node reached during the first $n$ bits uses at most $g$
probes, for fewer than $2Ng$ probes altogether. Give this transcript
to every comparison for free. Afterwards each requested row needs
at most $q'=2(n+3)g$ more probes, two paths through $t,d,p$.
Each comparison is a separate decision tree given the common
transcript. A pooled budget for these later probes would overstate
what the machine can do.

Let $H$ count the rows whose marks were found during the common
simulation. Also set aside any undiscovered rows in which more
than half the columns were inspected. At most $4g$ such rows exist.
Conditional on the transcript, reveal their full contents for free.
The remaining rows are independent with fair signs and uniform
positions on their respective untested lists, of lengths
$M_i=N-a_i\ge N/2$. Here $a_i$ counts the excluded cells in row $i$.
Their sum is at most $2Ng$, so
$$
       \sum_i\frac1{M_i}\le 1+\frac{2\sum_i a_i}{N^2}
                      \le 1+4g/N .
$$
If $ng=o(N^{1/5})$, the [separate budget theorem](local.md) bounds
the conditional probability that all the remaining comparisons
predict correctly by
$$
      (1+o(1))\,2^{-N+H+4g}\exp(q'(1+4g/N)).
$$
Its uniformity allows averaging over the common transcript.

To bound $\mathbb E\,2^H$, imagine guessing the remaining hidden
bits after the common simulation. This succeeds with probability
$2^{-N}\mathbb E\,2^H$. The [transcript bound in RU8](probes.md)
at $T=2Ng$ gives $\mathbb E\,2^H\le e^{4g}$. Thus a fixed advice
string covers a fraction at most
$$
                        2^{-N}\exp(2ng+O(g)).
$$
A union bound over all advice strings proves the claimed sharp
upper estimate for the saving. For arbitrary $g$, the original
RU8 bound already gives $O(ng)$, and $N$ is automatic.

## What remains

For fixed $g$, is the $n+O(\log n)$ loss in the random covering
argument necessary for worst-case tables? The local theorem fixes
the success probability of one strategy to leading order in the
exponent. It leaves open how efficiently different strategies
can cover the last exceptional tables.

[Finite checks](check_local.py) · [Separate and pooled probes](pooled.md) · [Overview](README.md)

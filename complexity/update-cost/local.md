# RU12 · Can searches help one another without sharing their budgets?

There are $N$ rows. Each row has one marked cell containing a fair
bit. Positions and bits are mutually independent. Start with $N$
possible positions per row, all equally likely. There are $N$
deterministic decision trees. Tree $i$ has at most $q$ adaptive
cell probes and must output the bit in row $i$. It can inspect
**any row**. The trees can be designed together, but do not see
each other's transcripts. The goal is to get **all bits right**.

For integer $1\le q=o(N^{1/5})$ the optimal probability is
$$
           P_{\rm local}=(1+o(1))\,2^{-N}e^q .
$$
In particular just search $q$ distinct cells of your own row and
guess zero on a miss. This gives $2^{-N}(1+q/N)^N$, asymptotically
optimal even in relative error. Randomizing the list of trees
independently of the table cannot improve the best average probability.

The difficulty is that success events need not be independent.
For example, two trees can try to predict each other's bit. We
bound the total contribution of all interactions.

## A slightly more general upper bound

Allow at most $N$ active rows, and let row $i$ have $M_i\ge N/2$
possible positions, uniform on its own known list. Put
$\sigma=\max(1,\sum_i 1/M_i)$. For $l$ active rows the upper bound is
$$
           P_{\rm local}\le (1+o(1))\,2^{-l}\exp(q\sigma).
$$
The error is uniform in the lists and in the trees. This version
will account for [work done before the requested row is known](advice.md).

Write the hidden signs as $h_i\in\{-1,1\}$ and the predictions
as $f_i$. Expand the probability of agreement as
$$
         2^{-l}\sum_{S\subseteq[l]}
             \mathbb E\left[\prod_{i\in S}h_i f_i\right].
$$
Run just the trees in $S$. If some marked cell of $S$ was never
read, its sign remains fair given the transcript. Thus each
summand is at most the probability that all marks in $S$ are read
by these trees. Write $W_k$ for the sum of those coverage probabilities
over sets of size $k$.

### Large sets

For fixed $S$, fix all signs and the positions outside $S$.
List the $k$ times in the $kq$ probe slots when previously unknown
marked positions in $S$ are discovered, ordering the trees by index.
This determines the positions. On replay, a probe of an undiscovered
row of $S$ misses unless its slot is listed. Pad unused probes with
null operations. Hence
$$
 W_k\le \binom Nk\binom{kq}k(2/N)^k
        \le (2e^2 q/k)^k .
$$
For $K=\lceil 50q+\ln N\rceil$ this gives
$\sum_{k>K} W_k=o(1)$.

### Small sets and discoveries made by other trees

Fix a successful set $S$ of size $1\le k\le K$. Call a row
*foreign* if some tree **other than its own**, among the trees
in $S$, reads its mark. First consider outcomes with no foreign
rows. The first discovery of each mark must occur in the corresponding
tree. In the preceding replay argument there are only $q^k$ choices
of slots, giving total contribution at most
$$
               q^k \sum_{|S|=k}\prod_{i\in S}1/M_i
                     \le (q\sigma)^k/k! .
$$

If there are foreign rows, run the trees in increasing or decreasing
index order. For each foreign row at least one order reads its mark
in another tree **before its own tree starts**. The trees are separate,
so their actions are unchanged by the order. Choose an order in which
at least half the foreign rows are discovered before their own turn.
Write $r$ for the number discovered early, and $m$ for the number
whose first discovery is in another tree, early or late. Then
$$
               1\le r\le m\le\min(2r,k).
$$
The remaining $k-r$ indices, called roots below, will suffice to
specify which trees to run. This saves a factor of order $N$ for
every early discovery.

Use the following record.

1. The order and the set $R$ of $k-r$ roots.
2. The $k-m$ **ordinals** of trees making their own first discovery
   among the $k$ trees, and one probe slot in each.
3. The $m$ other first-discovery slots among all $kq$ slots.

For fixed $R$ there are at most
$$
       2\binom{k}{m}q^{k-m}\binom{kq}{m}\le 2q^k k^{2m}
$$
records. A slot in this record contains no row label. Its probe
address supplies the label.

### How to replay without knowing the missing indices

A direct replay with the original table known outside $S$ would
beg the question of which rows lie outside $S$. Instead take a
second independent table of **positions** on all active rows.
Use the original signs everywhere. Make a temporary table by
replacing just the positions in $S$ by those second positions.

Start with $R$ in a queue sorted in the chosen order. Run the
next tree, answering probes from the temporary table unless the row
was already discovered, in which case use its discovered position.
At a designated discovery slot, record the address as the true mark,
supply its sign and insert the row's tree into the queue if that index
has not yet been scheduled or processed. Reject records inconsistent
with their own instructions. A row first discovered late was already
scheduled as a root.

Except when a temporary mark in $S$ is probed before its true first
discovery, this reproduces the original run. Indeed every tree due
next is either a root or has already been discovered. Earlier probes
of undiscovered rows give the required blanks. For any fixed original
outcome the probability of an exception is at most
$$
                   \eta=2k^2q/N
$$
by a union bound over $kq$ slots, using the independent replacements.
This is $o(1)$ uniformly for $k\le K$.

For precision, first fix $S$. Conditional on the signs and temporary
table, the original positions in $S$ are independent uniforms.
Replay of each record specifies at most one possible $S$ and one
tuple of original positions there. Such a tuple has probability
$\prod_{i\in S}1/M_i$. The law of the temporary table is the **same**
for every $S$. We may therefore sum over $S$ using one common
temporary-table law, counting a record at most once per realization.
Dividing by $1-\eta$ accounts for the possible replay failures.
This is why the procedure can omit the $r$ row labels even under
adaptive cross-row probes.

### Summing the records

The $r$ omitted labels cost at most $(2/N)^r$ in probability,
and summing the remaining weights over the possible roots gives
$\sigma^{k-r}/(k-r)!$. Relative to $(q\sigma)^k/k!$, the contribution
for fixed $r,m$ is at most
$$
       \frac{2}{1-\eta}\, k^{2m}(2k/N)^r
         \le \frac{2}{1-\eta}(2k^5/N)^r .
$$
There are at most $r+1$ choices of $m$ for this $r$. Since $K^5/N=o(1)$,
summing over all $r\ge1$ gives $o(1)$ uniformly. Together with the
no-foreign case this yields
$W_k\le(1+o(1))(q\sigma)^k/k!$ for $1\le k\le K$.
Include the empty set and the large-set tail to finish the proof.

The exponent $1/5$ is a sufficient range for the record count. We
have no evidence that it is a transition. For the application to a
bounded number of probes per input tick, $q$ is only logarithmic in $N$.

[Shared budget](pooled.md) · [Advice threshold](advice.md) · [Checks](check_local.py)

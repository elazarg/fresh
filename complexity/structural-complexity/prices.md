# What does every possible price list miss?

**DT80.** A computation can put a read on one of several memory
banks. Would knowing its optimal cost for **every** fixed set of
prices tell us how much capacity to install on each bank?

Normalize to $d$ additive resources with a budget of one each.
A fixed price $w\ge0$ charges $w\cdot L$ for a path with total
load vector $L$. Peak load means $\max_j L_j$, measured at the
end since costs are nonnegative. Minimize the worst case over
deterministic exact algorithms. A scalar optimizer can depend
on $w$. A capacity guarantee must come from one algorithm.

| What A and B agree on | Largest possible B peak when A fits |
|---|---:|
| Optimal scalar cost for every caller and every price | $d$ |
| Additionally every A probe has identical-reply B options competitive at every price, each charging at most one per resource | $(1+o(1))\ln d/\ln\ln d$ |

Both losses occur with binary probes and a **single required bit**.
Even in the second line, there are no restrictions on the order
of reads. Every menu is finite, local work is free, and all costs
can be scaled to integers by scaling the budget too.

[Checks](check_prices.py) · [Resource guide](../RESOURCES.md)

[DT138–143](repricing.md) study how frequently a controller must
revise its prices and how much it must see of the current request.

## Whole computations

Price all resources at one. A pays at most $d$, so B can keep
its peak at most $d$. This works even if scalar transfer is
known only for the particular task.

For equality, the label is one bit. B stores $d$ arbitrary
words of length $d$, one per bank, each of the same parity,
the label. Each bit read costs one on its bank. A additionally
offers a fresh word of the same parity, with one position per
bank. All words are independent given the label.

For **any** price and any interleaved caller, B simulates reads
of the extra word by returning zeros until its last unseen
position. At that point B reads a whole word on a cheapest bank
to get the parity and completes the answer. Remember all replies.
This is consistent with an A input and costs at most
$d\min_j w_j\le\sum_j w_j$ for the extra word. In the reverse
direction just ignore the extra word. Thus every scalar optimum
agrees, including for callers that accept several answers.

A returns the label with peak one. On B every transcript that
has yet to finish a word permits both parities. Any solver has
peak at least $d$. Every primitive read charges just one bank.
The loss comes from having to finish a whole word on that bank.

## If prices can be applied per probe

Now assume a common input and a stronger local property. For
every A probe of vector cost $a$ there are B probes returning
the same bit on every input, each of cost $b\in[0,1]^d$, with

$$
                \min_b w\cdot b\le w\cdot a
                \qquad\text{for every }w\ge0.
$$

The same argument works for a finite reply alphabet. It gives
a deterministic algorithm for every fixed $R>1$. Keep actual
B loads $L_j$ and products $H_j$, initially zero and one
respectively. When A requests a probe of cost $a$, update
$H_j$ by multiplying by $1+(R-1)a_j$. Choose the B option with
smallest cost under the **new** prices $w_j=R^{L_j}/H_j$.

The potential $\sum_j R^{L_j}/H_j$ cannot increase over a step.
Indeed the contribution after charging $b_j$ is at most
$w_j(1+(R-1)b_j)$ by convexity. Summing and replacing $b$ by
$a$ in this upper bound recovers the previous potential. Thus
the sum never exceeds $d$. If A fits, $H_j\le e^{R-1}$ and

$$
                \max_j L_j\le \frac{\ln d+R-1}{\ln R}.
$$

For large $d$ take $R=\ln d/\ln\ln d$ for the stated leading
constant. With rational costs one can also take an integer
$R$ of this order and compare the finite sums of algebraic
numbers exactly. This proof requires no knowledge of future
requests. Unchanged unit reads can use themselves as options.

## Why random access does not remove the loss

The grouping argument is adapted from the deterministic online
rounding obstruction in [Lattanzi, Lavastida, Moseley and
Vassilvitskii, `6.1](https://www.andrew.cmu.edu/user/moseleyb/papers/weights.pdf).
In that model the next jobs can depend on previous placements.
Here **all** potential questions exist from the start. The
algorithm could inspect the last level first. We encode which
questions matter in a fixed Boolean function.

Take a complete $s$-ary tree of height $k\ge2$, with
$s=2^m$ for the least positive $m$ satisfying $2^m\ge km$.
Use a resource for each leaf and one additional resource for
each internal node. There are $d_k=s^k+(s^k-1)/(s-1)$ resources.

* Each leaf nominates itself. At node $v$ let $G$ be the ordered
  list of the $s$ leaves nominated by its children.
* For **every** possible list $G$ at $v$, the input stores an
  independent $m$-bit index $I(v,G)$ choosing one member.
  That member is nominated by $v$. The list actually used
  depends on the input.
* Node $v$ also has $s$ independent data bits $x(v,i)$. Reading
  one costs a unit on its own node resource. The desired output
  is the XOR over all internal nodes of $x(v,I(v,G))$ using
  each node's actual list.

On B each bit of $I(v,G)$ can be read for a unit charged to
**any** member of $G$. A has these same options and one more,
charging $1/s$ to each member. The cheapest member beats or
ties the average at any prices. Thus the two devices agree
under every fixed linear price for every client. This argument
even preserves the exact replies probe by probe.

A works from the leaves up, using diffuse reads. At each level
a leaf is in at most one actual list, so its total charge is at
most $km/s\le1$. Each node resource pays once. B can attain
peak $k$ by the same traversal assigning the $m$ reads at each
node to distinct members.

**Lower bound.** At the first B read of any bit of any table
entry $I(v,G)$, set that entire index to nominate the leaf
charged by this read. Answer all later reads consistently.
Use zeros for all data bits. These choices extend to a fixed
input, even if an entry was probed long before the children
were inspected.

Suppose peak were below $k$. Complete the unread entries
arbitrarily. Every actual index in this completion must have
been probed at least once. Otherwise its children still give
the same list when we vary just this index. Fewer than $k$
data bits at its node were read, so choose an index pointing
to an unread one. Flipping that data bit now changes just one
term of the XOR with no change in transcript. Any changes of
ancestor indices caused by the new choice are identical in
the two completions. This contradicts correctness.

The leaf nominated by the root has therefore paid for the
first probe of each actual index on its entire chain of $k$
ancestors. This proves the lower bound. No arrival order or
ban on speculation was imposed.

Finally $m=\log_2 k+O(\log\log k)$ by the defining inequality
(test the ceiling of $\log_2 k+2\log_2\log_2 k$ for large $k$).
Thus $\ln d_k=(1+o(1))k\ln k$. Padding with unused resources
between consecutive sizes gives the claimed asymptotic for all
large $d$. The construction uses a large input table. A probe
address can be specified in $O(s\log d_k)$ bits.

## How much work must be committed at once?

**DT82.** More generally let each A probe have alternative exact B
implementations with fixed cost vectors $b\in[0,C]^d$ satisfying
the same local price inequality. Here $1\le C\le d$ is integral.
Each implementation may take several reads. It has to reproduce
the probe on the same input, so choices compose. B algorithms
are free to try other approaches, including interleaving unfinished
implementations.

When A fits, the worst possible optimal B peak is of order

$$
              C\,\frac{\ln d}{\ln(C\ln d)}
$$

for large $d$. The leading constant is one when $\ln C=o(\ln d)$.
All individual B reads in the lower bound charge one unit.

For the upper bound divide loads and charges by $C$ in the
potential argument. The product now obeys $H_j\le e^{(R-1)/C}$,
so peak is at most $(C\ln d+R-1)/\ln R$. Set
$R=C\ln d/\ln(C\ln d)$.

For the lower bound keep the tree and choose the least $m\ge1$
with $s=2^m\ge Ckm$. On B replace **each replica** of each
index bit by its own length-$C$ parity word on the replica's
resource. All words realizing the same bit agree in parity.
A includes the B menu and can also read that bit directly at
cost $C/s$ per member. Reading a whole word on the cheapest
member suffices at any fixed prices. Node data reads are
unchanged. A again fits.

Answer each word by zeros until completion. On the **first
completed word of any bit** of a list entry, set the entire
index to nominate the charged leaf. Incomplete words admit
either parity. To force a completion we must also keep the
solver from reading all the node data bits. There are
$s\ge Ck$ of these, so under peak below $Ck$ the same XOR
argument applies. The winning leaf pays $Ck$ and assigning
distinct replicas within each list attains it.

Here are explicit sizes for the asymptotics. Put
$u=\ln d/\ln(C\ln d)$. When $u\ge2$, take $k=\lfloor u/2\rfloor$.
The construction also works at height one. Since
$s=O(Ck\ln(2Ck))=O(C\ln d)$, the number of resources is at
most $2s^k\le d$ for sufficiently large $d$. When $u<2$,
a single logical bit suffices. Offer $C$ parity words of
length $C$, each on its own bank, plus on A a direct probe
charging one on each of the $C$ banks. This gives peak $C$.
Finally when $u$ diverges take
$k=\lfloor(1-1/\sqrt{\ln(C\ln d)})u\rfloor$. The same estimate
$\ln s\le\ln(C\ln d)+O(1)$ still gives $2s^k\le d$ and now
$k/u\to1$.

## Interpretation

For two normalized additive resources, all scalar prices already
give a factor of two. The large gap needs many separate budget
constraints. And a guarantee on each replacement step permits
adaptive repricing that a guarantee about finished computations
alone cannot justify. The argument does not identify storage
space with additive work or with energy. Space released for
later reuse requires a different model.

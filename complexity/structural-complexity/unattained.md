# A price no finite computation pays

**DT21.** Two devices with 16 and 4 hidden inputs have
[zero-error randomized replacement cost](private-coins.md)
exactly $1/8$. Every finite client has a strictly smaller
increase. In fact to come within $\varepsilon$ of $1/8$
requires and suffices to spend order $1/\varepsilon$ queries
on the source, in worst expectation.

The proof is direct. It does not use the converse in DT19.

* **A** stores eight signs. Exactly one differs from the others.
  Read individual signs. The answer $y=\pm1$ is the majority.
* **B** stores $y$ once and a blank once, in unknown order.
  Read either position. A random order finds $y$ for expected
  cost $\mu=3/2$ on each input.

On the bit alone B is cheaper by $3/4$. On A the first two
queries are mandatory and opposite signs require a third.
With a uniform minority position they disagree with probability
$1/4$ under any adaptive choice of the second position. A
random order attains $2+1/4$ on every input.

Even more, **every deterministic task** is at least as cheap
on B. Simulate the first A sign by $+1$. At the second
request spend two probes to recover $y$ and fix a compatible
row with that first sign. [DT10](online.md) applies.

Why can B ever lose? A single random sign is a cheap, biased
estimate of $y$. A caller can make that bias matter to its
expected running time even though no individual sign certifies
anything about $y$.

## Upper bound and the cost of approaching it

Fix any client, with optimal A cost $R$. We will give two
B algorithms, both based on an optimal randomized A algorithm.
Cache all repeats. Fix an external input and the A algorithm's
coins for the moment.

The first B algorithm simulates a uniform minority position
at the true answer $y$. Here is a way of doing this **without
necessarily buying the answer**.

* On the first distinct A request, with probability $3/4$
  buy $y$ and report it. Answer the second request with $y$
  too. Put the minority uniformly among the six remaining
  positions if further requests arrive.
* Otherwise report a fair random sign, then its opposite at
  the second distinct request. Only at a third request buy
  $y$, which is the reply at every remaining position.

To verify the distribution fix the first position and, for
each first reply, the next position the policy would ask.
Extend short policies arbitrarily. The minority occurs at
the first, second or any specified later position with
probabilities $1/8,1/8, (3/4)/6$ respectively. This is
exactly the adaptive trace law of a uniform minority row.
The virtual A bill therefore averages to at most $R$ after
restoring the caller's coins.

If the policy always stops after one A probe, the expected
extra cost is

$$
d=\tfrac34\mu-1=\tfrac18.
$$

If it asks no A question the excess is zero. If some first
reply leads to a second question, that reply has probability
at least $1/8$. Compared with stopping at one, continuing
saves at least $1/2$ in expected excess conditional on that
reply. In the paid branch every further request is free.
In the other branch stopping at two saves one, and reaching
three saves at least $2-\mu=1/2$. The order on B is freshly
randomized when needed.

For a fixed external input $z$ let $\delta_z$ be the probability
over the caller's coins of anything other than asking exactly
one A question on both possible first replies. This includes
asking none. The first B algorithm costs at most

$$
R+d-\delta_z/16.
\tag{1}
$$

The second B algorithm pretends the A input is a fixed row
until the algorithm asks a second distinct A question. If it
finishes sooner, its output is valid for either $y$, since
either answer can give the first reply. Otherwise restart,
buy $y$ on B and run a fresh optimal A algorithm on a compatible
row. For the initial attempt, the expected external cost is
at most $R-(1-\delta_z)$, by comparing with a complete run
on that fixed row. Restarts have probability at most $\delta_z$.
The resulting bound is

$$
R-1+\delta_z(R+5/2).
\tag{2}
$$

Mix in the second algorithm with probability
$\theta=1/(16R+41)$. The $\delta_z$ terms cancel. Thus
**every** finite client satisfies

$$
\boxed{R_B-R_A\le \tfrac18-\frac{9}{8(16R_A+41)}.}
\tag{3}
$$

The rare possibility of a second question keeps the first
reply honest. If that possibility is too rare, guessing
and restarting pays.

## Clients approaching the bound

Let $M\ge1$ be integral. The external input contains a sign
$s$, a number $a\in\{1,2\}$ and three independent tags.
There are three addresses, two ordinary addresses indexed
by signs $r=\pm1$ and one special address. Reading any
address reveals $(s,a)$ and its own tag at price $W=10M+10$.
Each uses separate shares as in [DT19](private-coins.md#the-client).
Let $P=5M+6$. Supply $P+5M+6$ additional independent bits.

Choose one address and report its packet. At the special
address also give $y$. Return an initial segment of the
ordinary bits of length $P+h$, where

$$
h=\begin{cases}
a-4sr &\text{ordinary address }r,\\
2+M(3sy-a)&\text{special address}.
\end{cases}
$$

All counts are nonnegative and fit. Dependence between the
three external packets is a promise independent of A or B.

A chooses ordinary with probability $M/(M+1)$ and uses a
uniformly sampled sign from the word as $r$. Otherwise it
chooses special and computes $y$ from any three positions.
Since $\mathbb E[r]=3y/4$ in the ordinary branch, the expected
fee is $2/(M+1)$ on **each** fixed input. Therefore

$$
R_A\le W+P+1+\frac{4}{M+1}.
\tag{4}
$$

For a lower bound on B choose a hard distribution. Draw $y$
fairly and the blank position independently and uniformly.
Given $y$, take $\mathbb E[s\mid y]=3y/8$ and independently
$\mathbb E[a]=9/8$, with the stated alphabets. Other bits
may be fair. This distribution may correlate the inputs.
It is used solely to lower-bound a maximum over the full
Cartesian domain.

Work in the weighted model. Free tags force reading the
reported packet. Charge the fee of the **first** address
read even if the algorithm later changes its mind. This is
a lower bound on the actual packet and prefix cost after
adding $W+P$, since a change costs another $W$ and the
entire fee range is smaller than $W$. For the ordinary
prefix, unqueried independent bits cannot be reported.

Let $H$ be a hit on B before that first address. By the
[stopping calculation](erasures.md#the-stopping-calculation)
the expected B cost before it is at least $\mu\Pr(H)$.
On a miss the chosen ordinary sign is independent of $y$,
so its expected fee is $9/8$. After a hit the best ordinary
fee in expectation is $9/8-4(3/8)=-3/8$. The special fee
has expectation two conditional on either $y$. So the
expected cost in excess of $W+P$ is at least

$$
\mu\Pr(H)+\tfrac98\Pr(\neg H)-\tfrac38\Pr(H)
=\tfrac98.
$$

Thus $R_B\ge W+P+9/8$. Combining with (4) gives
$R_B-R_A\ge1/8-4/(M+1)$. With (3) this proves both the
unattained supremum and the asserted order of the budget.
$\square$

[Exact checks](check_composition.py) verify the simulation
law, costs and the hard distribution on the three addresses.
The [flow program](expected_cost.py) independently optimizes
the randomized comparison and returns exactly $1/8$.

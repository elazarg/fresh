# A constant advantage that takes exponentially many queries to use fully

**DT26.** There are devices $A_n$ with $O(n)$ rows and $O(n)$
questions, a single fixed four-row B, and a fixed replacement
price of **one eighth of a query**. That price is attained for
each $n$. Yet every computation attaining it has exponential
worst-case expected cost. The answer of either device alone
takes at most **three** probes.

Use the [zero-error model](private-coins.md), charging the
largest expected number of probes on any fixed input, with
private coins and independent external data. Denote by
$B_n(\varepsilon)$ the infimum of $R_{A_n}(C)$ over all finite
clients with $R_B(C)-R_{A_n}(C)\ge1/8-\varepsilon$.
Write $F_1=F_2=1$ for the start of the Fibonacci sequence.
Uniformly for $n\ge4$ and $0\le\varepsilon\le1/16$,

$$
\boxed{\displaystyle
B_n(\varepsilon)=\Theta\left(\frac{1}{\varepsilon+1/F_n}\right).}
$$

In particular one can obtain any fixed fraction close to the
full advantage at bounded cost, independent of $n$. Exact
attainment costs order $F_n$. The lower bound allows arbitrary
finite external probe menus, output relations and interleaving.

The idea is to make a useful first reply available very cheaply.
Most questions give only a sign, consistent with either true
answer. A few can also certify it. Exploiting the full bias of
the sign forces those certifying questions to be extremely rare.
A replacement can guess and restart if the computation depends
too little on the certificates. To defeat this strategy the
computation must make the restarts expensive.

## A numerical example

For $n=32$ the source has 4,096 rows and 268 probes. Both
devices compute the answer in at most three probes. The
following budgets concern the **surrounding task** and count
its external reads as well.

| Fraction of the maximum surcharge | Sufficient source budget |
|---|---:|
| 92% | 604.385 |
| 99% | 4,804.37625 |
| 100% | 136,869,265.375 |

At 100% at least **136,869,261** are necessary by
[DT27](forced-law.md). Every row of the table still requires
zero error. It is the choice of task that varies. The numbers
come from the formulas below, not a search over clients.

## The devices

B is [the two-position erasure device](erasures.md). It holds
the answer $y\in\{-1,1\}$ once and a blank once. A random order
buys $y$ at mean cost $\mu=3/2$ on either placement.

A has four groups of columns. Each group has columns
$a_1,b_1,\ldots,a_n,b_n$. Put $D=\{a_1,\ldots,a_n\}$. Within a
group take $D$, the following sets and the complements of all
of them in that group.

$$
\begin{aligned}
U_i&=(D\setminus\{a_i\})\cup\{b_i\} &&(1\le i\le n),\\
V_i&=(D\cup\{b_i\})\setminus\{a_{i+1},a_{i+2}\} &&(1\le i<n).
\end{aligned}
$$

Ignore a nonexistent $a_{n+1}$. A row consists of the true
sign $y$, one group, one of its sets $E$, and a color in
$\{1,2,3,4\}$. A probe of column $q$ returns $-y$ for $q\in E$
and $y$ otherwise. In particular the other three groups are
correct throughout.

Only $a_n$ in each group has four probe variants, one per
color. If the variant matches the hidden color **and** the
sign is correct, the reply is marked as certified. Otherwise
the sign is ordinary. The answer alphabet has size four.
The other columns have just one ordinary probe each.

Thus we can use $128n$ rows and $8n+12$ probes. Taking
one sign in each of three different groups and using the
majority always recovers $y$. Every ordinary sign of every
probe is possible for either answer.

In fact B computes the sign more cheaply. Under a uniform
color a first question certifies it with probability at most
$1/4$. An ordinary answer needs at least a second question,
so the worst expected cost on A is at least $7/4$. Moreover
B can replace A in **every deterministic client at zero
extra cost**. Give an ordinary first reply. At the second
distinct request read both B positions and choose a compatible
A row to finish the simulation. This meets the [DT10](online.md)
bound at every prefix.

## Two ways to sample the table

Let $c=1/8$ and $S=\sum_{i=1}^n F_i=F_{n+2}-1$.

**The caller's distribution.** Choose a group uniformly.
Within it put probability $F_{n+1-i}/(2S)$ on each of
$a_i,b_i$. Choose variants uniformly. The set $D$ has mass
$1/2$. Replacing $a_i$ by $b_i$ preserves it. Inserting
$b_i$ and removing the next one or two $a$ columns also preserves it
by the Fibonacci recurrence, including the equal last pair.
Complements have the same mass. Hence on **every** row the
error probability is $c$. At least the three outside groups
can issue a certificate. Its probability is at least
$3/(32S)$.

**The simulator's distributions.** For fixed $y$ choose the
group and color independently and uniformly. If we choose
a set and its complement with equal probability in the
selected group, each column has error probability $c$.
Call this row distribution $\lambda^0_y$.

We also need a tilted distribution $\lambda^1_y$. Within the
selected group, for each $i<n$ give mass $F_i/(8F_n)$ to an
equal mixture of $U_i$ and the complement of $V_i$. Use
the remaining mass on a balanced complementary pair.
The mass allocated is less than $1/4$. Write $v_q$ for
the unit vector at column $q$. In indicator vectors,

$$
\sum_{i<n} F_i(1_{U_i}-1_{V_i})
 =\sum_{i<n} F_i(-v_{a_i}+v_{a_{i+1}}+v_{a_{i+2}})
 = F_n v_{a_n}-v_{a_1},
$$

where $v_{a_{n+1}}=0$. Relative to $c$ the tilt changes the
error probabilities in **each** group by

$$
a_n:\ +c/8,\qquad a_1:\ -c/(8F_n),
$$

and leaves all others fixed. These formulas include the
probability $1/4$ of selecting that group. This tilt is what
will rule out cheaper clients, even those that do not use
the caller's distribution above.

## Simulating all continuations

Let $e_q$ be the probability of a sign error at probe $q$
under either fixed choice of row distribution. Suppress the
index on $\lambda_y$. For the first request $q$, simulate
the desired law by returning each ordinary sign for free with
probability $e_q$ each. On the remaining probability
$1-2e_q$, buy $y$ on B and use the remaining first-reply law.
This is possible because the unmarked correct sign has
probability at least $3(1-e_q)/4>e_q$. The mean excess
at a one-question stop is

$$
\mu(1-2e_q)-1=\tfrac12-3e_q.
\tag{1}
$$

Here is the point that needs checking. If the caller continues,
the unpaid part of the simulation must still tell a coherent
story, even if the next question depends on the first sign.

Fix an ordinary first reply $s$ and a second request $r$.
Consider the two subdistributions of the second reply on the
event of first replying $s$, one for each $y$. Each is
unnormalized, with total mass the probability of that event.
Their common mass is at least $9e_q/16$. To see this, put
$u=\Pr(q,r\in E)$, using underlying columns even for different
variants.

* For $y=-s$ the first reply is an error. The second ordinary
  sign $s$ has mass $u$, and ordinary $-s$ has mass at least
  $3(e_q-u)/4$.
* For $y=s$ the second ordinary $s$ together with the first
  has mass at least $(1-e_q-e_r)/2$, since at most two of
  four colors interfere. This exceeds $u$. Ordinary $-s$
  has mass at least $3(e_r-u)/4$.

The common mass is therefore at least
$u+3(\min(e_q,e_r)-u)/4$. Since every $e$ lies between
$23c/24$ and $9c/8$, this is at least $9e_q/16$.

Take a common subdistribution of mass exactly $9e_q/16$.
In the unpaid branch after $s$, use that law normalized
with probability $9/16$, and otherwise buy $y$. Whenever
$y$ is known, use the residual second-reply law after
subtracting that common subdistribution and normalizing.
This pools the branches paid at the first and second requests.
A certified first reply has already paid for $y$, so in
that case simply use the original conditional row law.
If there is a third request buy $y$ if still needed and
sample the rest of the row conditional on both replies.

Thus every adaptive experiment sees the desired trace law.
In particular the conditional row can be sampled after seeing
the second request. For each such request the **same original
row distribution** predicts the whole trace. Repeats are
cached throughout.

In the unpaid branch a second request costs the simulator
at most $(7/16)\mu$ in expectation. In the remaining $9/16$
a third request can incur at most $\mu-1$ additional excess,
and later requests are free. Compared with stopping at one,
the change in expected excess is at most

$$
-1+\tfrac7{16}\mu+\tfrac9{16}(\mu-1)=-1/16.
$$

In the paid branch the improvement is at least one. This
argument allows the third request to be made selectively.
With $\lambda^0_y$, (1) equals $d=1/8$ for every probe.
A caller making no request incurs zero excess. By direct
simulation this proves
$\Delta_0(A_n,B)\le d$.

## Why every inexpensive client loses something

Fix an arbitrary finite client and an optimal A algorithm
of cost $R$. Fix the external input and actual B input.
Run the tilted simulation. Let $p$ be the probability the
first A question is a variant of $a_n$ in any group, $q_0$
the probability of no A question, and $b$ the probability
of asking at least two distinct A questions. All probabilities
include the caller's private coins. The first two quantities
are determined before any reply.

The tilt preserves the external cost accounting. The expected
virtual A cost is an average over fixed rows, hence at most
$R$. Equation (1) and the saving from continuing give a B
algorithm with cost in excess of $R$ bounded by

$$
d+\frac{3c}{8F_n}-Z,\qquad
Z=\frac{3c}{8}p+dq_0+b/16 .
\tag{2}
$$

The algorithm need not know $p,q_0,b$.

A second algorithm supplies replies from one fixed A row.
If the first requested column is a variant of $a_n$, or a
second distinct question is requested, abandon the attempt.
Otherwise the output is correct for either answer because any
ordinary first reply is possible under both signs. On abandonment
buy $y$ and restart a fresh A algorithm on a compatible row.

The initial external reads cost at most $R-(1-q_0)$ in
expectation, by comparing with a complete run on the fixed
row. Restart probability is at most $p+10b$. Indeed for a
nonvariant first probe the fixed reply has probability at
least $1/10$ under the tilted simulation, even after fixing
the caller's coins. If that reply leads to a second request,
the corresponding event contributes at least a tenth of this
coin mass to $b$. The second excess bound is therefore

$$
-1+q_0+(p+10b)(R+\mu)\le -1+160(R+\mu)Z.
\tag{3}
$$

Mix the first algorithm with weight $J/(1+J)$ and the second
with weight $1/(1+J)$, where $J=160(R+\mu)$. The weights are
independent of the input. The $Z$ terms cancel pointwise, giving

$$
R_B(C)-R\le d+\frac{3c}{8F_n}-\frac{1}{1+160(R+\mu)} .
\tag{4}
$$

A positive gap requires $R\ge1$. A correct deterministic
tree that asks no question at the root would give a universal
output and zero cost on both devices. Thus (4) implies

$$
R\ge\frac{1}{401(\varepsilon+3c/(8F_n))}
$$

whenever the gap is at least $d-\varepsilon$ in the stated
range. This is a lower bound on the cost of **any** witness.
An exponentially small probability in one chosen algorithm
alone would not have proved it.

## A matching client with four addresses

Choose $0\le\tau\le1$ and a positive integer $M$. The
external input has a hidden sign $s$ and four addresses,
one per sign and certification flag. Each returns $s$ and
its own free tag bit at cost three. Use disjoint groups of
three additive shares with all compatible sharings allowed,
as in [DT19](private-coins.md#the-client). There are also
$M+3$ independent ordinary bits.

Choose an address $(r,\text{flag})$, report its packet,
and return the following number of initial ordinary bits.

| Address | Required length |
|---|---:|
| $r=s$, either flag | $M$ |
| $r\ne s$, ordinary | $M+3$ |
| $r\ne s$, certified | $0$ |

A certified address is legal only if $r=y$. The client
depends on $M$ alone.

With probability $1-\tau$ use the caller's random probe
above as the address. With probability $\tau$ determine $y$
in three probes and choose its certified address. When
$s=y$ the expected ordinary length is at most $M+3c$.
When $s\ne y$, the chance of a zero length is at least

$$
P=\tau+(1-\tau)\frac{3}{32S}.
$$

In this case the mean length is at most $(1-P)(M+3)$, which
is at most $M$ for $M\ge3/P$. In all cases

$$
R_A\le 3+M+1+3c+2\tau .
$$

On B use a hard distribution with fair $y$, hidden $s=y$
and uniform independent placement of the blank. The legal
domain still allows all pairs. By uniform deferred shares
we can work with whole packets. Let $H$ denote finding $y$
before reading the first packet. The B probes up to that
point cost at least $\mu\Pr(H)$ in expectation by the
[stopping bound](erasures.md#the-stopping-calculation).

One packet and $M$ ordinary reads are mandatory by independent
tags and ordinary bits, since on this distribution a valid
certified sign cannot disagree with $s$. On $\neg H$ the
first chosen sign disagrees with $s$ with probability half.
Then either reporting that address costs three more ordinary
reads or switching addresses costs at least one extra packet.
This includes an illegal first certificate. Hence

$$
R_B\ge 3+M+\mu\Pr(H)+\tfrac32\Pr(\neg H)=3+M+\tfrac32 .
$$

Take $\tau=\varepsilon/2$ and $M=\lceil3/P\rceil$. This
gives gap at least $d-\varepsilon$ and source cost
$O((\varepsilon+1/F_n)^{-1})$. At $\varepsilon=0$ the gap
is exactly $1/8$. $\square$

At exact attainment there is a sharper upper bound. With
$\tau=0$ and $s\ne y$, an increment of three occurs with
probability $1-c-P_x$, where $P_x\ge 3/(32S)$ is the actual
certificate probability on that row. Errors then agree with
$s$. The expected length is $M+3(1-c)-(M+3)P_x$.
Taking $M=24S-3$ makes this at most $M+3c$.
Together with [the forced sampling law](forced-law.md),

$$
24S-3\ \le\ B_n(0)\ \le\ 24S+11/8 .
$$

## What grows exponentially?

The count is exponential both in the number of source questions
and in the number of source rows. Each table entry uses a
constant alphabet. In the bit length $N=\Theta(n^2)$ of the
**dense** table the result is $2^{\Theta(\sqrt N)}$, a
superpolynomial lower bound. DT28 asks whether
$2^{\Omega(N)}$ is possible in that encoding. Row and column
indices have $O(\log n)$ bits and their entry can be generated
using comparisons and successor on those indices.

The high cost belongs to the surrounding computation. Even
a client reading the whole source table row can charge at
most $8n+12$ distinct device probes, since repeats are free
to simulate. The exact witness above uses just one device probe.
The gap is a constant absolute saving, a vanishing fraction
of the total bill.

[Exact checks](check_accessibility.py) verify the two samplings,
the overlap calculation, small optimization problems and the
four-address costs.

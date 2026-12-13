# What changes when the caller has private coins?

**DT19.** Suppose a computation has to be right every time,
but we charge the largest **expected** number of queries on
any fixed input. The caller's private coins are free and the
input is chosen before the coins are tossed.

The [deterministic simulation](online.md) could invent an
input to explain a conversation after hearing the questions.
That freedom can ruin an expected cost guarantee. A simulator
might always declare that the caller's randomly chosen first
question happened to be the expensive one.

The exact repair is to require that for each B input there
be **one distribution on A inputs explaining every possible
experiment**. The simulator can still generate replies as it
goes. The time it spends need not be independent of the
experiment.

## The comparison

Use the finite devices and solvable clients of [DT10](online.md#model).
Require zero error. Write $R_A(C)$ for the minimum over mixtures
of correct trees of their worst expected cost, and put

$$
\Delta_0(A,B)=\sup_C \big(R_B(C)-R_A(C)\big).
$$

Repeated queries can be cached. The mixture description loses
nothing, since fixing randomness gives a correct tree almost
surely on the finite domain. All optimizations below are over
finite sets or finite linear programs with rational data.

A **policy** $t$ is any deterministic caller asking distinct
A questions adaptively and then stopping. Include the empty
policy. There are at most $m=|Q_A|$ rounds. Define policies
even on inconsistent reply histories, using the individual
reply alphabets. Write $t(x)$ for the trace on A input $x$,
and $\ell$ for the number of questions in a trace.

An online simulator uses B probes and private randomness.
It can do preliminary work, then must reply to each request
before receiving the next. It sees only the requests as they
arrive. For each fixed B input $v$ require a distribution
$\lambda_v$ on A inputs of answer $f_B(v)$ such that for
**every** policy $t$,

$$
\operatorname{Law}(\text{trace on }v,t)
 =\operatorname{Law}_{x\sim\lambda_v}(t(x)).
\tag{1}
$$

There is no requirement to sample $x$ explicitly. Let $d_0$
be the least $k$ such that (1) holds and, for every $v,t$,

$$
\mathbb E[\#\text{B probes}-\ell]\le k.
\tag{2}
$$

Stopping rules are part of the test. We do not require a
bound on the individual realized bills. The empty policy
ensures $d_0\ge0$. A full B read followed by a compatible
row choice gives a finite upper bound.

**Theorem.** $\boxed{\Delta_0(A,B)=d_0(A,B).}$

To compute $d_0$, use one variable per deterministic simulator
for its mixture weight and one per $v,x$ for $\lambda_v(x)$.
Cache B probes. The resulting strategy sets are finite.
Equations (1) for individual traces and inequalities (2) are
linear. This proves decidability and rationality, without an
efficiency claim. In particular the proof involves no physical
source of uncomputable probabilities.

### Upper bound

Fix the external input and the client's coins. Running the
client against replies defines a policy, since external
queries can be answered from that fixed input. By (1) the
run is distributed exactly as on a compatible random A row,
including all decisions to read external data. It is correct.
By (2) the expected surcharge is at most $k$. Average over
the client's coins. The **same** $\lambda_v$ applies to all
coin outcomes, so the resulting A cost is an average of
fixed-input expectations, each at most the original worst
expectation. This proves $\Delta_0\le d_0$.

## Why ordinary clients enforce a common distribution

Here is the difficulty with the converse. Testing two policies
on different inputs would let a solver optimize them separately.
Instead offer the solver a choice of two paths. Attach fees at
their ends which cancel for a fair coin and an honest A row.
They will detect whether the choices of invented rows in
different experiments agree.

### The client

Fix a positive integer $L$. An external input contains two
policies $t_0,t_1$ and two terminal fee functions $h_0,h_1$
taking values in $\{-1,0,1\}$. The only constraint on the
fees is

$$
h_0(t_0(x))+h_1(t_1(x))=0\qquad(x\in X_A).
\tag{3}
$$

The input is independent of the device. Neither policies nor
fees can be inspected directly. The available external probes
are as follows.

* There are two roots, indexed by $i=0,1$. Pad each policy
  to $m$ rounds after stopping, with deterministic blank
  requests and replies. Use a full tree of depth $m$, indexed
  by reply history and routing bits. Give each node a fresh
  independent tag bit. A nonterminal packet contains its tag,
  the next request and an independent routing bit. The child
  address appends this routing bit and the reply. A terminal
  packet contains its tag and the fee for the trace. Values
  off the policy tree may be filled in arbitrarily with the
  same packet format. Tags and routing bits remain free.
* Each packet costs $W$ and is read as a whole. This is a
  unit-probe model. Encode the packet as a group element and
  offer $W$ shares summing to it. Allow every compatible
  sharing. The deterministic proof supplied zeros until
  the last share, which then carried the entire packet.

**A randomized subtlety.** That last zero trick alone would
choose the input sharing after seeing the coins. Instead
return fresh uniform independent shares on the first $W-1$
distinct reads, and complete the sum on the last. This has
exactly the transcript distribution of a fixed uniform
sharing chosen before the algorithm starts, even with
adaptive reads. Average cost is bounded by worst fixed-input
expected cost. Cache repeats. The weighted simulation only
saves cost. Use this version throughout the proof.

* There is also a directly readable ordinary string of
  $m+2L$ independent bits.

Require the solver to choose a root, return every packet on
one full path from it and the corresponding replies, and
give a trace possible on some A row of answer $y$. It must
also return the first
$m-\ell+L(1+h_i)$ ordinary bits, with the fee evaluated at
the returned trace. This is a finite search client.

Put $P=(m+1)W$ and $T=P+m+L$. A chooses a fair root and
answers the requests honestly. The probe bill is $T+Lh_i$,
whose expectation is $T$ on **every** input by (3).
Consequently B has a solver of worst expected cost at most
$T+\Delta_0$.

### Extracting a single online strategy

Take that solver in the weighted model. Every correct run
reads the returned packets, by the free tags, and the
required ordinary bits, by independence. Fix $v,t_0,t_1,h_0,h_1$.
Average over independent fair routing bits and tags, set
ordinary bits to zero, and use the solver's private coins.

Try to follow the solver online. Simulate its B probes,
choose its root at its first packet read, then take each
first child address as its commitment **before** giving it
the next packet. Supply requests only on this path. Ignore
repeated reads. Abort on any first deviation from a single
ordered path, including a wrong route or a wrong reply
alphabet. On abort complete with arbitrary alphabet replies
without further B probes. If no deviation occurs, the solver
must have followed the reported path. Stop the simulation
at the address of the terminal packet, before revealing its
fee. Blank rounds need no real requests. For $m=0$ the root
is already terminal.

This gives a randomized online machine with an internal root
choice $I$. Prior to seeing a root packet it knows neither
policy. From then on it sees only the chosen policy's requests.
Its trace, probe count $K$ and root choice are independent of
the fee functions for fixed policies. They require no access
to the unchosen policy. Preliminary probes are allowed.
Work during padding may be dropped, since it affects no real
reply.

Let $E$ denote an abort and $J$ the number of extra packets
read by the original solver outside its final path. Then

$$
\Pr(E)\le 2\mathbb E J.
$$

Indeed, a conflicting read at an already visited depth or
an inconsistent child forces an extra packet. For a jump
over a depth, the routing bit of the guessed node's parent
has not been seen. It disagrees with the guessed address
with probability half, conditional on the history at that
first jump. The node is then impossible on any output path.
Free tags guarantee a solver cannot finish early. In a run
that followed the path until the terminal address, a later
change of output path also forces an extra packet.

Let $G$ be the event of an abort **or** a later change of
path. Thus $\Pr(G)\le3\mathbb E J$. Outside $G$ the extracted
trace is the reported one. On $G$ their contributions
$-\ell+Lh$ can differ by at most $m+2L$. The extracted probes
are a prefix of the actual ones. Subtract $T$ from the
expected bill to obtain, for $W>3(m+2L)$,

$$
\mathbb E[K-\ell+Lh_I]
 +(W-3(m+2L))\mathbb E J\ \le\ \Delta_0 .
\tag{4}
$$

Here the fee on abort is evaluated on the arbitrary completed
trace. Choose for instance $W=4(m+2L)+1$. Since $K\ge0$,
one should use **zero fees** in (4) to deduce
$\Pr(G)=O((\Delta_0+m)/W)$ on those experiments. This also
bounds the probability of producing an incompatible trace
under zero fees. The extracted trace distribution is the
same under every allowed fee choice.

### The two comparisons

Take a convergent subsequence of the extracted mixtures as
$L$ grows. This is compactness in a finite simplex of pure
online machines with a root choice. One can fix all private
randomness in advance, cache probes and fill unused branches
arbitrarily. Policies, fees and inputs all range over finite
sets independent of $L$.

1. Set both policies to the same $t$ and fees to zero. In
   the limit (4) gives (2) for the machine ignoring the
   internal root label. Its trace is compatible almost surely
   for every $v,t$.
2. For any pair of policies and fees satisfying (3), both
   signs of the fees are available. Since $K-\ell\ge-m$,
   (4) bounds $|\mathbb E h_I|$ by $(\Delta_0+m)/L$.
   Therefore in the limit $\mathbb E h_I=0$. Constant fees
   $+1,-1$ force a fair choice of root for each $v$.

Let $u$ ask every A question in a fixed order. With both
policies $u$, use opposite indicators of the same full trace
as fees. The conditional full-trace laws in the two roots
coincide. They are supported on compatible rows. Split any
duplicate full traces among representatives to obtain
$\lambda_v$.

Finally pair any policy $t$ in one root with $u$ in the
other. Charge the indicator of a particular $t$-trace on
the first side and minus the indicator that the full row
would replay that trace on the second. This satisfies (3).
Extend the latter indicator arbitrarily off valid rows.
The zero mean fee equates the conditional trace probability
to the one predicted by $\lambda_v$. Exchange roots to
obtain the same conclusion on the other side. This proves
(1), hence $d_0\le\Delta_0$. $\square$

The limit proves a supremum. [DT21](unattained.md) shows
that no finite client need attain it. The proof used external
promises, search outputs and arbitrary finite reply alphabets.
[Switching the order of two devices](erasures.md) gives an
explicit example with a one-bit client. [Finite checks](check_composition.py)
also test the fee identities on a small adaptive example.

## Computing the price without listing all simulators

[The implementation](expected_cost.py) uses exact rational
linear optimization. From this directory, for example,

```python
from expected_cost import erasure, expected_cost
from fractions import Fraction

assert expected_cost(erasure(1, 0), erasure(2, 1)) == Fraction(1, 2)
```

Index a public history by the ordered requests and replies.
Store probability mass separately for each set $V$ of target
inputs left possible. A mass $w$ at $V$ means **each**
$v\in V$ reaches that state with probability contribution
$w$. It is not divided by $|V|$. Initially there is unit
mass on the full set. Preliminary work can wait until the
first request without increasing the bill for any policy.

For each possible next request, split each incoming mass
between committing replies and purchasing target probes.
Probing sends the **same** purchased mass to every nonempty
child of its partition. For each fixed input only one of
those children occurs. Process target sets in decreasing
order of size. A reply transfers mass to the corresponding
next public history. Enforce (1) by equating the total
mass for each $v$ at each public history with the weight
of rows that give those replies under $\lambda_v$.

These flows are realizable. For positive incoming mass
randomize proportionally to the outgoing masses. Conversely
a simulator induces such flows by summing over private
histories. A given private history has the same likelihood
for each input consistent with all its observed probes.
Merging private histories at the same $V$ therefore preserves
the flows. A probe constant on $V$ can be simulated for free.

For a fixed $v$, let $w_h$ be the probability of history
$h$ under its specified requests, and $b_{hq}$ the total
probability-weighted purchases there for request $q$. Use
the following recursion for worst remaining excess, already
multiplied by reach probability.

$$
E_h=\max\left(0,\ \max_q
  \left[b_{hq}-w_h+\sum_r E_{hqr}\right]\right).
$$

Stopping contributes zero. The sum is valid since subsequent
requests may depend on the reply. Linear inequalities for each
alternative suffice when minimizing the maximum root value
over $v$. Neither private probe costs nor private coin outcomes
are revealed to the caller.

With `symmetric=True` the code verifies closure of A rows
under adjacent column swaps preserving $y$. A uniform random
permutation of requested columns symmetrizes any feasible
simulator without raising the worst cost. Thus the prior can
be uniform within each permutation orbit. Only one request
order need be represented. In the reverse direction feed each
fresh request the next canonical column. An exchangeable row
gives the same trace law for any adaptive ordering, and the
stopping recursion still covers every stopping rule. This
reduces the eight-sign example to a small exact program.

## Context

The idea of comparing information by all decision problems
and proving equivalence to simulation is related to Blackwell's
order. [De Oliveira's treatment](https://www.sciencedirect.com/science/article/pii/S0899825617302270)
includes adapted garbling when observations arrive over time.
Here the caller selects its probes, the hidden row is adversarial,
and we optimize additive worst expected probe cost under exact
correctness. The two-policy fee construction is our proof for
this model. This comparison is not a priority claim.

[DT22 and DT23](rate.md) give a finite approximation bound
and a product law.

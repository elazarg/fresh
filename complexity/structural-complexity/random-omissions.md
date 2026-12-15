# What does randomness buy when deterministic tests agree?

[Exact deadline transfer](exact-levels.md) · [Checks](check_random_omissions.py)

## DT182 · Two exponents on the same task

Take the devices of [DT181](exact-levels.md) with any fixed
$q\ge1$, $k=2^p$ and $n=k^q$. Let $R_0$ be minimum worst-input
expected probes with zero error. Let $R_{1/3}$ use at most a
fixed budget and have error at most $1/3$ on each input. All
private choices are made before the caller's random coins.

| Version | Exact deterministic | $R_0$ and $R_{1/3}$ |
|---|---|---|
| A | $\Theta_q(np)$ | $\Theta_q(np)$ |
| B | $\Theta_q(n^2kp)$ | $\Theta_q(nkp)$ |

Measured by powers of the original depth, the B exponent
changes from $2+1/q$ to $1+1/q$. Both bounds concern the same
total Boolean task. The hypothesis of DT181 is exact
**deterministic** agreement for standalone deadline tests.
We make no claim of randomized standalone agreement or of
a universal randomized replacement bound.

### When can a copy be used?

Each B device offers a copy for every height and omitted
column. Use only copies omitting at height zero. For each
leaf $j$, choose a uniform omitted column $c_*$ and read the
copy's row $r_0$ and the corresponding helper column $K_{j0r_0}$.
Retry if it equals $c_*$. No flag or key is needed yet.
Even though the row can depend arbitrarily on the omission,
at most $R=n^{10}$ different columns occur anywhere in this
helper array. There are $C=n^{64q}$ choices. The expected
number of trials per leaf is at most $(1-R/C)^{-1}$.
Sample without replacement to guarantee termination. The
conditional chance of another failure after any number of
failed trials can only decrease.

Keep the accepted copy. Buy its first key in $m_0=kp$
tests and use the visible height-zero flag at gate zero.
Now continue the original tournament on the selected copies.
Higher primary flags are intact, and the final product only
uses the previously checked visible height-zero column.
Every surviving candidate can supply its tag. The last
projection checks need no private flags. This has zero error
and worst-input expected cost $O_q(nkp)$. With just one trial
per leaf the chance of any conflict is at most $nR/C<1/3$,
so the same order holds for bounded depth with error.

For a deterministic upper bound use $n+1$ different omissions
at each leaf. If the selected helper column is omitted, try
any visible column. Promote the first hit at that leaf with
its **actual** successful column. Under a positive answer, at
the named leaf a miss is possible only at an exceptional row
whose assigned column equals the omission. There are at most
$n$ such columns. The rest of the tournament is unchanged.
The depth is $O_q(n^2kp)$, matching the DT181 lower bound.

### A distribution that charges for each guess

Use a uniform named leaf $a$ and an independent uniform tag
among $M=n^{20}$ values. Use no exceptions, helper columns
one and every private row one. With probability half take
the true projections as device labels. In copy $(i,c_*)$ at
leaf $j$ make all supports full except the one at $i$, which
is full exactly when $(j,i)$ is active, and empty otherwise.

For the other half keep the helper, tags and rows but let
each device name a leaf outside its own highest nonroot group.
This is possible since $k\ge2$. Every pair is then inactive
for its own device label, and the named leaves cannot all
agree with $a$. In each copy set the support at its omitted
height empty and all others full.

In both cases take the selected key $i$ of every copy
independently uniform on $m_i+1$ values, $m_i=pk^{i+1}$.
Other keys and the positions of any one bits in weighted
words can be fixed identically. Couple the two inputs using
these same choices.

Trace an algorithm of depth $u$ on a provisional input with
the second case's supports. Reject every proposed tag on
all interfaces, including tag-conditional probes. All
products vanish because they include the empty support.
This trajectory is independent of $a$ and the tag. It
respects both runs until a tag is guessed or the selected
key in a copy active for $a$ is correctly supplied or tested.
The chance of the former is at most $u/M$.

Here is the price of guessing a uniform key in $d+1$ places.
Condition on all other random choices. Every probe involving
that key proposes at most one value, and until a correct
proposal the replies are independent of the key. On the path
rejecting all proposals let $l$ distinct values be tried.
The chance of ever being correct is $l/(d+1)$. Even stopping
on success, the expected number $N$ of proposals is at least

$$
 \frac{\sum_{r=1}^l r+(d+1-l)l}{d+1}\ \ge\ l/2.
$$

This applies to adaptive probes of individual word positions,
including ones that would reveal nothing on a correct guess.
Each B probe involves at most one **selected** key since it
belongs to one copy. A fixed copy at height $i$ is active with
probability $k^i/n$ independently of the provisional run.
Summing the bound gives

$$
 \Pr[\text{some active key guessed}]
 \le\sum_{\text{copies}}\frac{k^i}{n}
              \frac{2\mathbb E N_{\rm copy}}{m_i+1}
 \le \frac{2u}{nkp}.
$$

Off these events the algorithm sees the same transcript for
opposite outputs. Thus even randomized success on this
distribution is at most $1/2+(u/M+2u/(nkp))/2$.
This proves the required bounded-error lower bound on B.

On A, use the same labels and helper but all hits in both
cases. Use independent uniform final keys, fixing other keys.
Until a correct tag guess or a correct final-key guess all
replies are identical. The same argument bounds the latter
probability by $2u/(P_q+1)$ with $P_q=8np$. This proves
the A lower bound. A zero-error procedure of expected cost
at most $v$ on every input could be stopped after $\lceil3v\rceil$
probes with error at most $1/3$, giving both expected-cost
lower bounds as well.

### What remains of timing after randomization?

In the deterministic construction, different exceptional
rows can defeat different choices of copy. With coins hidden
from the input, this obstruction costs only a constant expected
number of trials. Discovering the selected keys still costs
a factor of order $k$. Does preservation of every deterministic
search test with $q$ deadlines force a better universal upper
bound for randomized callers than the deterministic exponent
$2+1/q$?

[DT183](hidden-rows.md) answers no. It uses one hidden list
shared by many copies, so a fresh attempt can repeat a failure
until enough of the list is known. Whether the same exponent
is necessary with short addresses remains DT190.

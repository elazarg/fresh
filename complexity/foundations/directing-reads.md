# What can a computation learn before it learns the answer?

[Foundations](README.md) · [Redundant lamps](replacement.md#new-readings-without-new-states) · [Finite checks](check_directing_reads.py)

An address can be independent of the answer and still make the next
read decisive. How can a machine acquire the ability to direct that
read? We first turn any finite decision problem into a choice of
address. Then we study a particular decision, learning how two
independently chosen sign conventions fit together.

**Status.** Proof drafts for finite classical models, including an
asymptotic calculation for a specified accumulation rule. The clock
bound allows arbitrary local computation with one bit of communication.
The interpretation of learning as acquiring control over future
operations is a proposal. No claim of priority or biological mechanism.

## A read can use one discovery and make another

Consider three word reads with all local work free.

~~~python
i = read(address)
j = read(index_table[i])
return read(data[j])
~~~

Take $i$ and all entries of the index table independently uniform on
$m$ addresses. Let the data be independent fair bits, independent of
the addresses. The answer $F$ is independent of the **entire** index
table and $i$. Yet with one data read left, knowing $j$ changes optimal
success from $1/2+1/(2m)$ to one. Without the address, any chosen cell
is right with probability $1/m$ and otherwise its bit is independent
of the answer.

The middle read exploits the previous discovery in choosing a cell
and explores by learning where to look next. These roles can coincide
in time. In a problem with a single terminal reward there need be no
tradeoff between immediate reward and information, as in a bandit.
The usual algorithmic question here is **adaptivity**. For instance,
[Hellerstein et al.](https://arxiv.org/abs/2208.03810) compare the
expected costs of adaptive and fixed orders of Boolean tests.

For a fixed input law and a history $h$, one possible objective for
the designer is the best probability of correctness with $k$ more
unit-cost queries. With free storage and computation it obeys

$$
 V_0(h)=\max_y\Pr(F=y\mid h),\qquad
 V_{k+1}(h)=\max_q \mathbb E[V_k(h,q,X_q)\mid h].
$$

Here $X_q$ is the reply and an idle action permits early stopping.
The program need never evaluate this recursion. Changing the budget,
query menu or loss can change which discovery is useful. There is no
assumption that every executing program optimizes a common objective.

## Two bit reads realize any finite decision problem

Fix a finite hidden state $\theta$, prior, observed signal $T$ and
nonempty finite action set with payoffs $u(\theta,a)\in[0,1]$.
Draw four independent fair bits $R,S,D_0,D_1$ independently of
$(\theta,T)$. For every payoff table the target is the same total
Boolean function of four bits.

$$
 J=R\oplus S,\qquad F=D_J.
$$

Provide one more cell $H_a$ per action. Given $\theta,J$, draw these
hints independently of each other and everything else, with

$$
 \Pr(H_a=J\mid\theta,J)=(1+u(\theta,a))/2.
$$

The algorithm gets $T$ and may read **any two individual cells**
adaptively. Neither $J$ nor $\theta$ is a cell. Define the decision
value $U(T)=\mathbb E_T\max_a\mathbb E[u(\theta,a)\mid T]$.

**Claim.** Optimal success is exactly

$$
                  P^*_2(T)=\tfrac34+\tfrac14 U(T).
$$

Even together, $T,R,S$ and all the hints are independent of $F$.
The payoff table is encoded in the **input law**. Only the number of
extra cells varies with the action menu. Scaling payoffs by a fixed
factor in $(0,1)$ gives full support on the bit strings if desired.

**Proof.** Condition on $T=t$. A hint is fair even conditional on
$\theta$. After reading $H_a=b$, the posterior probability that
$J=b$ is $(1+\mathbb E[u(\theta,a)\mid t])/2\ge 1/2$. A data read at
$b$ gives the correct bit on a hit and a fair guess on a miss. This
is the better of the two data addresses. Any second read outside the
data leaves success at $1/2$.

If the first read is $R$ or $S$, the address remains fair, so one
remaining read gives at most $3/4$. If it is $D_i$, a second data
read gives at most $3/4$ since two fair bits agree half the time and
the address is still fair. With a second read outside the data, the
unread data bit is still fair. The observed bit therefore remains a
best guess for every reply, including replies making $J=i$ unlikely.
Guessing it gives $3/4$ on average even if the second address depends
on its value. Randomization only mixes strategies. Maximizing over
the first hint and averaging proves the formula. $\square$

Consequently, comparing two signals on this family of two-read tasks
for every payoff table is equivalent to comparing their decision
values. Allowing every prior gives the classical
[Blackwell comparison of experiments](https://www.sciencedirect.com/science/article/abs/pii/S0899825617302270).
The reduction concerns distributional success. It gives no speedup
for computing the best address, which is free in this query model.

## A convention carried by coincidences

Suppose two encoders represent a fresh fair sign $L$ using their
own fixed orientations $s_A,s_B\in\{-1,1\}$. On each trial draw
independent fair signs $X_1,X_3$ and independent noise $N$ of mean
$0<\rho<1$, all independent of $L$. Set the other two signs by

$$
 X_1X_2=s_A L,\qquad X_3X_4=s_B L N.
$$

Only the relative convention $\theta=s_As_B$ matters. Give it a
fair prior and keep it fixed across $n$ independent trials. Three
connections observe the instantaneous products

$$
 A=X_1X_2,\qquad B=X_1X_3,\qquad C=X_1X_4.
$$

Each proper subset of these three streams is independent of $\theta$.
For each trial $A$ and $B$ are independent fair signs, independent
of $N$, and $C=\theta ABN$.
The single-trial law is

$$
 \Pr_\theta(A=a,B=b,C=c)=\tfrac18(1+\theta\rho abc).
$$

In particular $ABC=\theta N$. Majority of the aligned products has
exponentially small error for fixed $\rho$. What survives if each
connection separately accumulates its signed coactivity, as in a
simple Hebbian rule? The activity law is fixed, with no feedback.
The observer receives only the three final integer sums $W_A,W_B,W_C$
and can decode them by **any** function.

For $\rho=3/5$ the optimal accuracies are as follows, rounded to
percentages.

| Trials | Aligned histories | Three sums |
|---:|---:|---:|
| 1 | 80.00% | 80.00% |
| 3 | 89.60% | 66.20% |
| 5 | 94.21% | 58.75% |
| 9 | 98.04% | 55.48% |
| 15 | 99.58% | 54.12% |
| 31 | 99.99% | 52.80% |
| 81 | >99.9999% | 51.71% |

**Claim.** At fixed $0<\rho<1$, the best success from the sums is

$$
 P^*_{\rm sums}=\tfrac12+
 \frac{\rho}{2\sqrt n}(2/\pi)^{3/2}+o(n^{-1/2}).
$$

**Proof.** Use independent fair entries in all three histories as
reference law $Q$. For one history $Z$ with sum $W$, let

$$
 J_s(W)=\binom ns^{-1}\sum_{|I|=s}\prod_{i\in I}Z_i.
$$

By exchangeability this is the conditional expectation of any one
such product given $W$. Orthogonality of different sign products gives
$\mathbb E_Q J_sJ_t=\mathbf1_{s=t}/\binom ns$. Expand the likelihood
$\prod_i(1+\theta\rho A_i B_i C_i)$ and condition on the three sums.
Half the difference of the two resulting densities relative to $Q$ is

$$
 D=\sum_{s\ {\rm odd}}\rho^s\binom ns J_s(W_A)J_s(W_B)J_s(W_C).
$$

Thus $2P^*_{\rm sums}-1=\mathbb E_Q|D|$. The first term is
$\rho W_AW_BW_C/n^2$. The squared $L^2(Q)$ norm of the remainder is
the sum of $\rho^{2s}/\binom ns$ over odd $s\ge3$. Through $n/2$ the
denominators are at least $\binom n3$, and the remaining tail is
exponentially small. This gives remainder norm $O_\rho(n^{-3/2})$.
Independence under $Q$ and $\mathbb E_Q|W|/\sqrt n\to\sqrt{2/\pi}$
give the claim. The last limit follows from the central limit theorem
and bounded normalized second moments. $\square$

Noise matters. At $\rho=1$ the parity of the total number of minus
signs in the three sums gives $\theta^n$, perfect for odd $n$.

**A redundant connection.** Add $X_3X_4=BC$. This is already known
at each instant from the old readings. Its separate sum $W_{BC}$
allows a new test. Under $\theta$, the normalized sums of $A$ and
$BC$ converge jointly to standard normals of correlation $\theta\rho$.
Guess from the sign of $W_A W_{BC}$, breaking ties fairly. The
limiting accuracy is $1/2+\arcsin(\rho)/\pi$, about $70.48\%$ here.
Indeed the two Gaussian projections have angle $\arccos(\rho)$ after
correcting the sign. The direction of a standard planar Gaussian is
uniform, giving disagreement probability $\arccos(\rho)/\pi$.
Accumulating $A(BC)$ directly restores the full majority test.

In the [lamp experiment](replacement.md#new-readings-without-new-states)
the minimum number of rows summing to a target parity controls the
cost of detecting a replacement. Here the same number for the
four-sign product goes from three to two to one. It counts how many
signals must meet within a trial to form the desired product. The
cost here is loss under separate temporal averaging.

## Which clocks must agree?

Change the communication rule. One observer of $A$ can now compute
**any one bit** from its entire history. A decoder receives that bit
and the full ordered histories $B,C$. There is no interaction.
The connection between the three histories may itself be uncertain.

Draw a pair of permutations $(\sigma,\tau)$ of $n$ positions from
any known joint law, independently of $\theta$ and the activity.
The permutations are hidden. The triples
$(A_i,B_{\sigma(i)},C_{\tau(i)})$ follow the independent trial law
above given $\theta,\sigma,\tau$. Form the $n^2$ by $n$ matrix

$$
 M_{(j,k),i}=\Pr(\sigma(i)=j,\ \tau(i)=k),\qquad
 \lambda=\|M\|_{2\to2}.
$$

**Claim.** Let $\beta=2P^*_{\rm bit}-1$ and
$L_\rho=\sup_{r\ge1}\sqrt r\,\rho^r$. For all such joint laws,

$$
       \frac{\rho^2}{9L_\rho}\lambda
       \ \le\ \beta\ \le\ L_\rho\lambda .
$$

Thus even if the reordering correlates many positions at once,
the probabilities of matching **one event** determine the scale of
the best possible bias for fixed noise.

### Upper bound

Write the bit as a sign $f(A)$. The pair $(B,C)$ alone is independent
of $\theta$, so the optimal bias for this message is
$\mathbb E|D_f|$ with $D_f=\mathbb E[\theta f(A)\mid B,C]$.
Indeed every sign decoder has the form $a(B,C)+f(A)g(B,C)$ with
$|g|\le1$. The first term contributes zero and the choice
$g=\operatorname{sign}D_f$ attains the bound. Random coins independent
of the experiment can be fixed.

For a subset $I$, write $A_I=\prod_{i\in I} A_i$ and expand
$f(A)=\sum_I\widehat f_I A_I$. Conditional on $\theta,B,C$ and the
permutations, the $A_i$ are independent with means
$\theta\rho B_{\sigma(i)}C_{\tau(i)}$. The law of $B,C$ is uniform
for every alignment. Averaging over $\theta$ leaves only odd degrees.
At degree $r$ the coefficient vector of $D_f$ on products $B_J C_K$
is $\rho^r M_r\widehat f_r$, where

$$
 (M_r)_{(J,K),I}=\Pr(\sigma I=J,\ \tau I=K),\qquad
 |I|=|J|=|K|=r.
$$

We show $\|M_r\|\le\sqrt r\,\lambda$ in Euclidean operator norm.
For vectors $x_I,y_{J,K}$ put

$$
 p_i^2=\sum_{I\ni i}x_I^2,\qquad
 q_{jk}^2=\sum_{J\ni j,\ K\ni k}y_{J,K}^2
$$

with nonnegative roots. For fixed permutations count each term $r$
times, once per $i\in I$, and apply Cauchy–Schwarz to each such sum.
The map $I\mapsto(\sigma I,\tau I)$ is injective. Hence

$$
 r\left|\sum_I x_I y_{\sigma I,\tau I}\right|
 \le\sum_i p_i q_{\sigma(i),\tau(i)}.
$$

Averaging bounds $r|\langle M_r x,y\rangle|$ by
$\lambda\|p\|_2\|q\|_2=\lambda r^{3/2}\|x\|_2\|y\|_2$.
Orthogonality and $\sum_I\widehat f_I^2=1$ now give
$\mathbb E|D_f|\le\|D_f\|_2\le L_\rho\lambda$. For known alignment
every $M_r$ is an isometry, giving the sharper bound $\rho$.
Reporting one fixed sample attains it, however long the history.

### Lower bound

Take unit right and left singular vectors $u,v$ for $\lambda$, with
$M^\top v=\lambda u$. Send $f(A)=\operatorname{sign}\langle u,A\rangle$
and define $Z=\sum_{jk}v_{jk}B_j C_k$. Orthogonality picks out only
the degree-one coefficients on each stream, so

$$
 \mathbb E[D_f Z]=\rho\lambda\,\mathbb E|\langle u,A\rangle|
 \ge \rho\lambda/\sqrt3 .
$$

The linear form has second moment one and fourth moment at most
three by expansion. Interpolating these moments gives the inequality.
Also $\mathbb E Z^4\le9$. Condition first on $C$, apply the same
fourth-moment bound over $B$, then use Cauchy–Schwarz on products of
squared row forms in $C$. This gives at most
$9(\sum_{jk}v_{jk}^2)^2$.

Finally Cauchy–Schwarz twice gives

$$
 (\mathbb E[D_f Z])^2
 \le\mathbb E|D_f|\,\mathbb E[|D_f|Z^2]
 \le 3\mathbb E|D_f|\,\|D_f\|_2.
$$

Substitute the upper bound on $\|D_f\|_2$ to conclude. $\square$

### Circular clocks

Let $\sigma(i)=i+U$ and $\tau(i)=i+V$ modulo $n$, and let
$p_d=\Pr(V-U=d)$. The row $(j,k)$ of $M$ sums to $p_{k-j}$.
Every row of $M^\top M$ thus sums to $\sum_d p_d^2$. Since the
matrix is nonnegative, its largest eigenvalue equals that row sum.
Consequently

$$
             \beta=\Theta_\rho\left(\sqrt{\sum_d p_d^2}\right).
$$

If $B,C$ agree on time up to a known offset, even a completely
unknown common shift relative to $A$ leaves constant advantage.
Uniform uncertainty over $r$ relative offsets gives bias of order
$1/\sqrt r$. The vulnerable relation is the one between the two
histories available **in full**. The argument concerns a one-bit
message and gives no such limitation for full access to all histories.

## Returning to the read

Use the message and two full histories as $T$ in the two-read
experiment, with actions $\pm1$ and payoff $\mathbf1_{a=\theta}$.
Generate the fresh memory independently of the histories given
$\theta$. Optimizing the message as well gives

$$
                 P^*_2=\tfrac78+\tfrac18\beta .
$$

Thus the gain over a blind choice of hint is of order
$\|M\|_{2\to2}$ for fixed noise, while the histories still convey
zero information about the final answer. For the three sums instead,
the same gain vanishes like $n^{-1/2}$.

**Open question.** If the first observer may send several bits,
which properties of the matching law beyond $M$ determine the value
of the next read? A useful test would be two laws with identical
single-event matches and different costs of reaching a specified
accuracy. Related models price [one bit of persistent memory](../complexity-field-test/promise/observation-value.md)
or [communication for estimating correlations](https://arxiv.org/abs/1901.09100).
The observer here has unlimited local memory and sends one terminal
message about a three-way correlation.

## Replay

From the repository root run

~~~sh
python3 -B complexity/foundations/check_directing_reads.py
~~~

The script optimizes small two-read trees, reproduces the table with
integer arithmetic and enumerates short one-bit messages. These
checks cover finite instances. The limiting and uniform bounds rely
on the arguments above.

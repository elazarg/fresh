# What survives a small observation error?

[Exact results](hidden-histories.md) · [Checks](check_hidden_histories.py)

Call a family of observation schedules **$\epsilon$-private** here
if each allowed transcript has total variation distance at most
$\epsilon$ between **every pair** of words for each fixed public
program. This is statistical distance, with no likelihood-ratio
requirement. Exact privacy corresponds to zero.

## ER96 · A bound for observable changes on any input path

Use any finite causal system with $M$ possible hidden starts,
and suppose any two individual binary reads at distinct times
are $\epsilon$-private. Fix a word. At each time choose a binary
read and an alternative current letter. Let $p_t$ be the probability
over the start that changing just that letter changes this read.
The choices may depend on the word but not the realized start.
Then for every $\lambda>0$,
$$
 \sum_{t=1}^n\ln\left(1+\frac{p_t^2}
     {\lambda p_t+(t-1)\epsilon^2}\right)
          \le M\ln\left(1+\frac n{M\lambda}\right).              \tag{1}
$$
Use zero for $0/0$. This is a bound on sensitivity, independent of
the desired task and of the transition rules. At zero error divide
by $\ln(1/\lambda)$ and send $\lambda$ to zero to count responsive
times along the path. [ER92](hidden-histories.md) gives the stronger
simultaneous assertion across paths for exact privacy.

**Proof.** Use signs for the reads. Regard the read at $t$ as a
unit vector $u_t$ in the space of functions of the hidden start with
its probability inner product. Write $u'_t$ for that read on the
changed word, and $z_t=(u_t-u'_t)/2$. Then
$$
 \langle u_t,z_t\rangle=\|z_t\|^2=p_t,\qquad
 |\langle u_i,z_t\rangle|\le\epsilon\quad(i<t).
$$
The second assertion uses causality, since the earlier read stays
the same function of the start. The product of the two signs has
expectations differing by at most $2\epsilon$ under the two words.

Put $V_t=\lambda I+\sum_{i<t}u_i u_i^\top$ in orthonormal coordinates.
Cauchy–Schwarz bounds $p_t^2$ by
$(u_t^\top V_t^{-1}u_t)(z_t^\top V_t z_t)$. The second factor is at
most the denominator in (1). The first factor plus one is
$\det V_{t+1}/\det V_t$, by factoring out $V_t^{1/2}$ and using
the single nonzero eigenvalue of the rank-one increment.
Telescope and use the arithmetic mean of the final eigenvalues
to bound their geometric mean. This proves (1).

**Example.** With $n$ changes each of probability at least a fixed
$p>0$, take $\lambda=1$. Then
$M=\Omega_p(\min(n,\epsilon^{-2})/\ln(2n))$.
For $\epsilon=n^{-\gamma}$ with fixed $\gamma>0$ the leading
number of hidden bits is at least $\min(1,2\gamma)\log_2 n$,
up to $O_p(\log\log n)$. ER97 below attains this coefficient
for the task of responding at every tick under pair observations.

### Arbitrary reversible predictors

In [ER91](hidden-histories.md#er91--waiting-costs-space-even-for-specialized-prediction)
with bias at least $c/\sqrt n$, ER94 still requires at least
$c^2 n/(2\ln 2)$ expected changes to the state. Some program and
word therefore have that sum of change probabilities over the
hidden start. Since each is at most one, at least a constant
fraction of the times have state-change probability bounded below
by a positive constant depending on $c$. At each of these select
a coordinate with change probability at least $c'/w$. With
$\lambda=1$ in (1), $\ln(1+x)\ge x/2$ for $0\le x\le1$ gives
$$
        2^{w-1}\ln(1+n)\ge
         \Omega_c\!\left(\frac{n}{w^2(1+n\epsilon^2)}\right).
$$
For $\epsilon=n^{-\gamma}$ this forces
$w\ge\min(1,2\gamma)\log_2 n-O_{c,\gamma}(\log\log n)$
(we need only consider $w\le\log_2 n$). In particular an extra
logarithmic cost over consecutive observations survives when
$\gamma>1/4$.

## ER97 · Fixed error changes the leading cost

For fixed $s,d$ in the [selectable-time model](observation-times.md),
let $0<\epsilon\le1/2$.
The entire reversible encoding of ER88 can be implemented with
**exact** uniform $s$-bit snapshots and $\epsilon$-private adaptive
transcripts using
$$
  m\le 2\log_2(1/\epsilon)
       +O_{s,d}\big(1+\log_2\log_2(4n/\epsilon)\big)
$$
base bits. For fixed positive error, even selectable observations
therefore permit bias $c/\sqrt n$ for any fixed $0<c<\sqrt{2/\pi}$
at width $\tfrac12\log_2 n+O_{s,d,c,\epsilon}(\log\log n)$.
The coefficient $1/2$ is necessary even without hiding, by
[ER65](one-clean-bit.md#er65--the-width-for-near-equality) and
its bound $B(n,m')\le m'/n$ for $m'=2^{w-1}$ labels.
Compare the exact lower bound of at least $\log_2 n-O(1)$
bits for two selectable times.

**Proof.** Write $a=s+d-1$. Keep $s$ independent base bits
of common parity $P$ and $l$ additional independent base bits
$R$. At each time use the mask $P F_t(R)$ in ER88, including
at time zero. Choose sign tables $F_t$ so that for every nonempty
set $T$ of at most $d$ times and every parity $\chi$ of at most
$a$ of the $l$ bits,
$$
      |\mathbb E_R\chi(R)\prod_{t\in T}F_t(R)|\le\eta,
                \qquad \eta=\epsilon\,2^{-a}.
$$
Draw every table entry as an independent fair sign. Each displayed
average is over $2^l$ independent signs. Its tail probability is
at most $2\exp(-2^l\eta^2/2)$. There are at most
$(n+2)^d(l+1)^a$ tests. Taking
$l=\lceil2\log_2(1/\eta)+2\log_2\log_2(4n/\eta)\rceil+C_{s,d}$
makes the union bound smaller than one for a sufficiently large
constant. The tables can be found by finite search for rational
tolerances. Their description and evaluation are free in this model.
Compare the classical [almost independent constructions](https://johanhastad.se/almostindep.pdf).

For any product of selected transcript bits the proof of ER88
still gives input independence when all masks cancel. Otherwise
at most $d$ masks survive, and the displayed bound makes its
expectation at most $\eta$ in magnitude by independence from
the logical trajectory. For a single snapshot the common parity
already forces zero in the latter case, since fewer than $s$
base reads remain. The other nonempty snapshot moments vanish
as in ER88. Thus snapshot uniformity is exact.

A fixed transcript of an adaptive observer specifies a product
of at most $a$ indicator functions of signs. Expanding them, the
absolute coefficients sum to one, so the probability of this
transcript differs by at most $2\eta$ between words. At most
$2^a$ leaves give the required total variation bound. Randomized
choices follow by conditioning on the observer's coins.

For the responsiveness example in ER96, use $s=1,d=2$, no
logical label bits, and flip the logical sign by each arriving
bit. Changing that bit always changes the physical $z$.
Take the cheaper of these approximate masks and the exact masks
of [ER90](observation-times.md). The hidden start uses $m+1$
bits, as claimed. This example computes prefix parity. The
coefficient for prediction at intermediate errors remains open.

[Exact observation laws](hidden-histories.md) · [Resource guide](../RESOURCES.md)

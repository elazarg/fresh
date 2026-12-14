# How much of the next request must be visible?

[Revision timing](repricing.md) · [Checks](check_repricing.py) · [Resource guide](../RESOURCES.md)

## DT142 · Bits of preview versus opportunities to react

Use the [DT138 model](repricing.md#dt138--three-timing-rules).
Before setting prices the controller gets at most $B$ bits about
the reference vector $a$. It can choose the encoding based on the
entire past. Afterwards the full reference and actual charges are
revealed. Equivalently the controller offers at most $2^B$ possible
price vectors given the past, and the encoder seeing $a$ selects
among them. At most $k$ intervals of constant prices are allowed
on each run. No change means keeping the same vector.

Write $s=d/k$ and $F(d)=\ln d/\ln(2+\ln d)$. The worst optimal
peak is
$$
 \Theta\left(s+F(d)+\ln\left(1+\frac{d}{B+1}\right)\right)
$$
uniformly for integers $B\ge0$ and $1\le k\le d$. In particular:

* At $k=d$, even $B=d^{0.99}$ bits per tick leave the cost at
  order $\ln d$. Achieving order $F(d)$ requires
  $B+1\ge d\exp(-O(F(d)))$, and that condition suffices.
* With $B$ at least $d/(\ln d)^C$ for any fixed $C$, the peak is
  $(1+o(1))(s+F(d))$ uniformly in $k$. The preview can be a vanishing
  fraction of the number of banks.
* The lower bound for limited preview uses only binary vectors.
  A single tick can involve many banks. The claim does not impose a
  single-bank restriction or charge for learning the exact past.

### Why an arbitrary encoding can fail

The first two terms follow from DT141 even with full preview. Fix
the past. Among $m$ surviving banks with unused reference budget,
each possible price vector has a cheaper half and a dearer half,
breaking ties deterministically. Take $m$ a power of two, starting
with the largest such power at most $d$.

Independently mark each survivor with probability $1/2$. With positive
probability **for all possible price vectors at once**, there are
at least $m/8$ marked banks in the dearer half and $m/8$ unmarked in
the cheaper half, provided $m\ge64(B+1)$. Indeed each count has mean
$m/4$ and lower-tail probability at most $e^{-m/32}$ by the binomial
Chernoff bound. The union bound costs $2^{B+1}$.

Spend one reference unit on every marked bank. Whichever prices are
selected, charge one actual unit on each of $m/8$ unmarked cheap
banks. This passes the price test, pairing each actual unit with a
dearer reference. Keep exactly these unmarked banks for the next
round. They have paid one more unit yet still have fresh reference.
Iteration costs one tick per round and forces
$\Omega(\ln(d/(B+1)))$ peak when this ratio diverges.

### A controller that requests detail only on a few banks

For $B=0$ use DT139. Otherwise use the two thresholds of DT141,
$W=\lceil(128s)^{1/3}\rceil$, $T=s+W+1$, $U=W^3$. The price is one
through load $T$, then $W$ through an additional $W^2$ load, crossing
each threshold at the end of a tick. Keep
$R=\max(2,\lceil\ln d/(\ln\ln d)^2\rceil)$ for large $d$, taking
$R=2$ for small $d$.

**Low stage, no preview.** Begin with $P=U/2$. Use a price between
$P/8$ and $P/2$, resetting to $P/4$ at entry and whenever needed.
After the tick multiply $P$ by $1+b_j/8$. Promote the bank when $P$
reaches
$$
 Q=4UR^3+4dL/B,\qquad
 L=\left\lceil\log_2(2+\lceil\log_2(1+4R)\rceil)\right\rceil.
$$
Start the high stage with one quarter of this bank's ending low
potential.

**High stage, limited preview.** Use the DT140 formula with $r=R$,
target $x=(R-1)P/(1+4R a_j)$, and keep the price while it lies in
$[x,4x]$. At entry or on leaving that range post
$\tfrac32\,2^{\lceil\log_2 x\rceil}$, between $1.5x$ and $3x$.
The encoder can specify “keep” or the rounded exponent using $L$
bits per high bank, since $P$ is known and the range of $x$ spans a
factor at most $1+4R$. The controller learns exact $a$ for updating
the potential after the decision. No bank addresses are needed.
The current list of high banks is known before the message.

### Both budgets hold on every prefix

Let $N$ have entered the intermediate price $W$ and $J$ have entered
the low stage. Let $E$ be the sum of all ending low potentials, counting
the current low potential on unfinished stages. Let $H$ sum current
high potentials and put $D=d-N(T-W)$. Then
$$
                         E/4+H\le D-JU/2 .
$$
Indeed low increases cost at most $w_j b_j$ and high increases at
most $w_j(b_j-a_j)$ by DT140. Sum the price test. Before the low
stage reference payments are at most $d+NW$, and actual payments
at least $NT+JU$. Low reference payments are at most $E/2$ by
monotonicity. Initial potentials contribute $JU/2$ in low stages
and at most $E/4$ in high stages. Combining gives the inequality.

Thus the number of high banks is at most $4D/Q\le B/L$ at every
message, using the inequality on the preceding prefix. Also it is
at most $D/(UR^3)$. Low stages need at most $2D/U$ first postings
and $2E/U\le8D/U$ further resets by doubling. Each high stage starts
at least at $Q/4\ge UR^3$. Writing $A$ for total actual load across
high stages, DT140's log estimate gives
$$
 RA\le \frac{1/R^2+4/R}{\ln R}\frac{D}{U}<4D/U .
$$
Their total target log variation is at most $RA+4R D/(UR^3)\le5D/U$.
Every high reset after entry requires variation at least $\ln(4/3)$.
Including high entries, all low and high postings together number
less than $128D/U$ when $D>0$, and zero when $D=0$. As in DT141,
$N+128D/U\le k$, strictly if $N>0$. An initial posting fits.

**Peak.** The first two thresholds cost $s+O(s^{2/3})$. Low stages
finish below $9Q/8$, costing at most $\ln(9Q/(4U))/\ln(9/8)$ actual
load per bank. This is $O(\ln R+\ln(1+d/B))$. Each high stage costs
at most $(\ln d+4R)/\ln R=(1+o(1))F(d)$. This proves both the order
and the stated leading result.

## DT143 · Per tick and total communication have the same leading law

Let $k=d$, so the controller can always change its mind. Compare

* a cap of $B$ bits at each tick,
* a total cap of $d+B$ bits over all ticks, using an instantaneous
  prefix-free code chosen at each history. Silence costs zero only
  if no information is communicated at that history.

For both experiments the optimal peak, uniformly in integers $B\ge0$,
is
$$
 (1+o(1))\left(F(d)+\max\left\{0,\log_2\frac{d}{B+1}\right\}\right).
$$
The $d$ in the second budget pays for a one-bit flag per tick.
With a total budget below $d$ the peak is still asymptotic to
$\log_2 d$, by monotonicity and the blind upper bound below.

### A common upper bound

Write $l=\ln d$, $\delta=1/l$, $R=\lceil l/(\ln l)^2\rceil$
for large $d$. Start every bank with $P=1$. While low, post
$(1-\delta)P$ and multiply $P$ by $1+(1-\delta)b_j$. Promote at
$$
 Q=l^6(1+d/(B+1)).
$$
Start the high stage at $\delta/2$ times the ending low potential.
Use exactly the high rule of DT142 including its rounded price and
reset interval. No low price uses preview.

Let $E,H$ again sum ending low and high potentials. The low increase
equals the actual payment, and total low reference payments are at
most $(1-\delta)E$. High increases are bounded by net payments.
Including initializations gives
$$
                       \delta E/2+H\le d .
$$
A low stage therefore costs at most $\ln(2Q)/\ln(2-\delta)$ in
actual load. A high stage starts above one and costs at most
$(\ln d+4R)/\ln R$. Adding proves the claimed upper estimate,
since $\ln l=o(F(d))$. Without any messages one can simply omit
promotion. Then $E\le d/\delta$ and the low rule alone costs at most
$(1+o(1))\log_2 d$.

**Encoding.** There are at most $2d/(\delta Q)$ high stages. Their
total actual load is $O(dR/(\delta Q))$ by the DT140 log estimate,
using $\sum \ln(P_1/P_0)\le \sum P_1/P_0\le 2d/(\delta Q)$.
Hence there are $O(dR^2/(\delta Q))$ high resets including entries,
by log variation. On each tick send one flag. Only if a high reset
is needed, send a count and the sorted addresses and rounded prices
of those resets. Each price needs only its index among the $O(\ln R)$
dyadic possibilities given past information. Fixed-width counts
and addresses give a prefix-free code. Total extra communication
over all ticks is
$$
       O\left(\frac{dR^2\ln d}{\delta Q}\right)=o(B+1).
$$
This fits $d+B$ for large $d$, including $B=0$ by integrality.
It also fits the per-tick budget if $B\ge 2$ since even concentrating
all extra bits on one tick is affordable. For $B=0,1$ use the blind
rule in the per-tick model.

### Almost half the banks can survive a round

Reserve half the banks unused. On a surviving set of size $m$ in
the other half, consider any collection of at most $2^b$ possible
prices. If $m\ge (b+1)l^4$, one reference marking works against all
of them and leaves at least $\lfloor (1/2-4/l)m\rfloor$ survivors.
Indeed independently mark each bank with probability $1/2$. In
each of the price orders from most to least expensive, require every
prefix of length $u$ to contain $u/2\pm m/l$ marks. Hoeffding's bound
and a union bound give failure probability at most
$2^{b+1}m\exp(-2m/l^2)<1$ for large $d$.

Spend unit reference on each marked bank. Drop the first
$\lceil2m/l\rceil$ unmarked banks in the selected order. In each
prefix the remaining unmarked banks are no more numerous than the
marked ones. They can therefore each charge a unit against a distinct
marked bank costing at least as much. Keep the claimed number as
survivors. All retain their full reference.

### Why a long message cannot bypass the lower bound

Let $p=\max(0,\log_2(d/(B+1)))$. We can assume $p\ge\sqrt{F(d)}$,
since otherwise DT141 alone suffices. Set
$b=B+\lceil 10\log_2 d\rceil$. For the per-tick model this already
bounds the log menu size. For the total model consider the first
$2\log_2 d$ ticks on histories leaving the reserved half untouched.
If any legal reference on the unreserved half requires a codeword
longer than $b$, use it, with actual charge equal to reference.
The remaining budget is then smaller than the remaining tick count
by at least $7\log_2 d$ for large $d$.

On the remaining ticks give zero reference and actual charges
whenever the code is nontrivial. Each such tick costs at least one
bit by prefix-freeness. This forces at least $7\log_2 d$ ticks with
only one price possible, unless the budget is violated. On those
ticks run the preceding near-halving tournament on the reserved half
with $b=0$ until fewer than $l^4$ banks remain, then pad with zeros.
It forces $(1-o(1))\log_2 d$ load, enough for the claim since
$F(d)=o(\log d)$. Thus we may proceed assuming all relevant codewords
have length at most $b$. Prefix-freeness bounds their number by $2^b$.

### Add the full-preview obstruction on the survivors

Apply the near-halving rounds on the unreserved half for
$$
 j=\left\lfloor (1-1/\sqrt l)p-10\log_2 l\right\rfloor
$$
ticks. For large $d$ this is positive and $j=(1-o(1))p$.
Before each step the required size condition holds. Indeed after
$i$ steps the size is at least $d\,2^{-i}\exp(-O(i/l))/3$ for
$i\le j$, by the retained fraction (absorbing flooring by $1/l$
while the size is at least $l^4$). At $j$ this still exceeds
$(B+1)l^{9}$ and hence $(b+1)l^4$. If $p/F(d)$ diverges, the load
$j$ suffices. If $p=O(F(d))$ then $j=o(\ln d)$, so $d^{1-o(1)}$
survivors remain. On these run the DT138 full-preview tournament
of maximum height $h$ with $h^h$ banks fitting among the survivors.
It uses at most half the original number of ticks, has $h\sim F(d)$,
and gives a winner of load $j+h$. Subsequences cover arbitrary
budget sequences.

**Scope.** The leading law uses worst-case deterministic policies,
full feedback after every tick, and the stated instantaneous code
convention. If silence is distinguishable from a transmitted bit at
no cost, the argument forcing blind ticks need no longer apply.

## DT144 · Can all three costs be forced together?

**Resolved.** [DT145–147](joint-preview.md) give a three-term sum
for a per-tick cap and a different leading law for a pooled budget.

What is the sharp leading peak when $s$, $F(d)$ and
$\log_2(d/(B+1))$ have comparable sizes? DT141 and DT143 establish
two pairwise sums. The first construction spreads early reference
payments over all banks. The second needs many survivors with a
full unit of reference left. Can the adversary preserve that option
while forcing payments for infrequent revision?

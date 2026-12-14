# The cost of keeping revisions available

[Joint preview model](joint-preview.md) · [Budget checks](check_scarce_preview.py)

There are $d$ banks and $d$ ticks. On tick $t$ a reference allocation
$a_t\in[0,1]^d$ is chosen with total reference at most one on each
bank. After a message about the current request, a deterministic
controller posts a positive price vector $w_t$. A supplier can charge
any $b_t\in[0,1]^d$ satisfying $w_t\cdot b_t\le w_t\cdot a_t$.
The whole step is then revealed. The controller can have at most
$k$ intervals of constant prices including the initial posting.

The message code is prefix-free at each history and can depend on
all past observations. The encoder knows the current reference and
the past. A **blind** tick uses a trivial code with a single message,
so its price is known before the request. A nontrivial code costs
at least one bit on every request. Set the total budget to $0\le C\le d$
bits and define
$$
                  u=1-C/d,\qquad s=d/k,\qquad L=\log_2 d .
$$
Thus $ud$ ticks at least must be blind. The cost is worst-case peak
cumulative load, minimized over controllers and encoders.

## DT148 · A square-root law

The optimum is $(1+o(1))P$, uniformly over these budgets, where
$$
  P=\frac{s+L+\sqrt{(s-L)^2+4usL}}{2}.
$$

At $s\sim L$ this is $(1+\sqrt u+o(1))L$. Removing a quarter of
the available bits from the one-bit-per-tick total increases capacity
by half. With no communication the law gives $s+L$, agreeing with
[DT146](joint-preview.md#dt146--prices-with-few-revisions-and-sparse-messages).
At $C=d$ it gives $\max(s,L)$, agreeing to leading order with
[DT147](joint-preview.md#dt147--pooling-communication-changes-the-leading-cost).

For $u>0$ the formula is the unique root above $L$ of
$$
               \frac{ud}{P-L}+\frac{(1-u)d}{P}=k .
$$
Think of two periods with different allowances. While many blind
decisions can still be forced, a bank needs about $L$ unused capacity.
Later most of the capacity can be used directly. Both periods spend
the **same pool of revisions**. Proving that they must pay separately,
and that a single policy can implement this division, are the two
parts of the result.

## DT149 · A threat from a possible future

It suffices to work along sequences with $s/L$ bounded above and
away from zero, and $u$ bounded away from zero. When $s/L$ tends
to zero or infinity, the two endpoint costs are asymptotically
equal and sandwich every intermediate cost. For $u\to0$ with
comparable scales use the $C=d$ lower bound and the upper bound
below with any fixed positive deficit, then send that deficit to
zero. This subsequence convention will be used throughout.

Take a policy of peak $M=O(L)$, since the blind strategy already
achieves this order. For fixed small $\eta>0$ with $3\eta<u$,
use the protected-bank play of [DT145](joint-preview.md#dt145--three-contributions-on-a-single-winning-bank)
for $n_2=\lfloor(1-\eta)d\rfloor$ ticks. On every tick choose the
cheapest bank with unused reference under the previous prices,
breaking ties in fixed order.
Spend one unit of reference on a different untouched bank and charge
the target one if prices persist. Sacrifice initial and changed
postings by charging zero. At most $k=o(d)$ banks are loaded,
each retains its reference, and each interval charges only one
target. There are always enough donors.

Stop provisionally at $n_1=\lfloor(u-\eta)d\rfloor$. Whatever the
past messages, **at least $\eta d$ blind ticks can still be forced**
because the entire budget $C$ would not pay for all remaining ticks.
Use zero allocations at any nontrivial tick. On a blind tick pair
surviving banks, consume each dearer's unit reference, and charge
one to each cheaper member, keeping the cheaper ones. The price
test holds by summation. A set of $m$ banks with fresh reference
can therefore be made to pay another $\lfloor\log_2 m\rfloor$ on
one of its members, with fewer than $\eta d$ blind ticks for large
$d$. This uses parallel charges on a single tick.

Consequently fewer than $\lceil d/L^3\rceil$ loaded banks at $n_1$
can have load above
$$
                  M-L+3\log_2 L+2 .
$$
Otherwise this continuation exceeds $M$. Those exceptional banks
carry $o(d)$ total load. This is a restriction on the prefix even
when the adversary **continues the original play** to $n_2$.

Let $k_1,k_2$ count price intervals meeting the first and second
parts of that original play. They sum to at most $k+1$, allowing
a shared interval at the cut. Since each interval charges one
target, irrespective of how often a target is revisited,
$$
 k_1 (M-L+O(\log L)) \ge (u-\eta)d-o(d),\qquad
 k_2 M\ge(1-u)d-o(d).
$$
The first inequality also shows that $M-L=\Omega(L)$ in this
regime. If $s/L\to\sigma$, $u\to u_0>0$ and $M/L\to x$, adding
after division and letting $\eta$ tend to zero gives
$$
              u_0/(x-1)+(1-u_0)/x\le 1/\sigma .
$$
This proves the lower bound. The adversary need not pay the cost
of actually carrying out both continuations.

## DT150 · Refresh many banks when one becomes urgent

For the upper bound take $s=\Theta(L)$ and $u$ bounded away from
zero and one. The case $u\to1$ follows by using no messages,
and the remaining regimes were discussed above. Use
$l=\ln d$, $\delta=1/\ln l$ and the parameters
$$
\begin{aligned}
 t&=ud+\lceil d/l^2\rceil,&
 A&=P-L+\delta L,& B&=P+\delta L,\\
 W&=\lceil L^{2/5}\rceil,&
 V&=W^2,& U&=W^3,\\
 R&=\lceil l/(\ln l)^2\rceil,& Q&=U l^{12}.
\end{aligned}
$$
No messages are used on the first $t$ ticks. In particular the
slack $\lceil d/l^2\rceil$ will be available for sending details
afterwards.

### The initial price and the two periods

Banks start at price one. Only banks still at that initial stage
are subject to the following rule.

* **Early.** At the end of a tick when any such bank reaches
  cumulative load $A$, move **all** such banks of load at least
  $V$ to the next stage. At the end of tick $t$ also make this
  move unconditionally for the banks above that smaller threshold.
* **Late.** Move each remaining initial bank on reaching cumulative
  load $B$, counting its early load too.

Here $V=o(L)$ and $A,B=\Theta(L)$, so the thresholds are ordered
as required. The next stage holds price $W$ through an additional
load $V$. On crossing that threshold start an active potential at
$U/2$. All stage changes take effect on the next tick.

### Active prices and messages

Use the [DT146 active rules](joint-preview.md#dt146--prices-with-few-revisions-and-sparse-messages)
with one timing change. Recall the details:

* While low maintain $w_j\in[(1-2\delta)P_j,(1-\delta)P_j]$,
  resetting to the upper endpoint on entry or when necessary.
  Increase potential $P_j$ by the actual payment $w_j b_j$.
* **Stay low throughout the early period**, even above $Q$.
  At the cut promote every low potential at least $Q$ to the high
  stage. Later do so on reaching $Q$. Start high at $\delta/2$
  times the ending low potential.
* For a high bank put $x=(R-1)P_j/(1+4R a_j)$. Reset on entry or
  outside $[x,4x]$ to $\tfrac32\,2^{\lceil\log_2 x\rceil}$. Update
  $P_j$ by multiplying by $(1+(R-1)b_j)/(1+4R a_j)$.
  Only high resets require preview. All changes on a tick use one
  posting.

Let $X$ be total actual load paid at price one **in the initial
stage**, $N$ the number leaving that stage, and $J$ the number
entering active pricing. Let $E$ sum ending low potentials (including
current low potentials) and $H$ sum current high potentials. The
same accounting as DT146 gives on every prefix
$$
             X+JU/2+\delta E/2+H\le d+NW .
$$
Indeed initial and intermediate reference payments are at most
$d+NW$, and actual payments there are at least $X+JU$. Low
increases equal payments and low reference payments are at most
$(1-\delta)E$. High increases are bounded by actual minus reference
payments. Add the two initializations, at most $JU/2+\delta E/2$.
Since $NV\le X$, we have $NW=O(d/W)=o(\delta d)$.
Write $d'=d+O(d/W)$ for this enlarged upper bound.

Low postings number $O(d'/(\delta^2 U))=o(\delta k)$ by summing
log growth between resets. There are at most $2d'/(\delta Q)$
high entries. Their total log growth is at most $2d'/(\delta Q)$
using the upper bound on $H$ and the minimum initial high potential.
By [DT140](repricing.md#dt140--using-the-current-reference-sparingly)
the sum of high loads is $O(d'R/(\delta Q))$ and the count of high
postings is $O(d'R^2/(\delta Q))=o(\delta k)$. One flag per late
tick and $O(l)$ bits per reset (count, addresses and rounded indices)
cost $d-t+o(d/l^2)\le C$ bits. The price index needs only the
rounded exponent among the possibilities given $P_j$. Even an
early bank with very large potential uses this same encoding.

### The shared revision budget

Let $X_1$ be the initial-stage load of banks moved by early
threshold events, excluding banks moved only by the forced refresh
at the cut. Each such event has a distinct triggering bank of load
at least $A$. After it, every remaining initial bank has load below
$V$. Hence another event requires at least $A-V$ ticks. The number
of early postings for these events is at most
$$
                     \min(X_1/A,\ t/(A-V)).
$$
The late moves need at most $(d'-X_1)/B$ postings by their distinct
loads, even counting charges before the cut. Put $y=\min(X_1,t)$.
The total including the cut, initial price and all active resets is
at most
$$
       y/(A-V)+(d'-y)/B+o(\delta k)
       \le t/(A-V)+(d'-t)/B+o(\delta k).
$$
Using $t=ud+o(\delta d)$, $d'=d+o(\delta d)$ and
$V=o(\delta L)$, the last expression is at most $k$ for large $d$.
Indeed substituting the unpadded denominators $P-L,P$ gives $k$
by DT148, and the added $\delta L$ in each saves $\Omega(\delta k)$.
This is the reason to move many banks together. Counting each early
move as a separate revision would lose the time bound.

### Peak

Initial load is at most $A+1$ for banks moved early or at the cut.
They pay at most $V+1$ at the intermediate price and
$\ln(2d'/(\delta U/2))/\ln(2-2\delta)=(1+o(1))L$ load while low,
using $E\le2d'/\delta$. The high stage adds only $O(l/\ln l)=o(L)$
by the log estimate per bank. Their total is at most $P+o(L)$.

Late movers have initial load at most $B+1$. Their low stage ends
below $2Q$, so costs $O(\ln l)$ load. Their other two stages add
$o(L)$ as before. Unmoved banks also fit. This proves the upper
bound and completes the law.

**Scope.** The price test allows vector loads with many positive
coordinates. The simultaneous pairing in the lower bound uses this
freedom. A restriction to one-bank requests is a separate problem.

[Checks](check_scarce_preview.py) · [Research overview](../GENERAL.md)

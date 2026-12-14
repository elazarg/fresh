# Can the same banks pay for three limitations?

[Revision model](repricing.md) · [Preview and communication](preview.md) · [Finite checks](check_joint_preview.py)

**Yes for a per-tick cap. A shared budget can be strictly cheaper.**
The effect occurs when changes to a decision are scarce. It disappears
in the leading term when prices may change every tick.

Use the [DT138 interface](repricing.md#dt138--three-timing-rules).
In each of $d$ ticks a reference allocation $a\in[0,1]^d$ is chosen.
Each bank has total reference budget one. A deterministic controller
posts a positive price vector $w$ after receiving a message about $a$.
The supplier can then choose any $b\in[0,1]^d$ with
$w\cdot b\le w\cdot a$. Both allocations become visible. There are
at most $k$ intervals of constant prices, including the initial posting,
with $1\le k\le d$. The first interval is free of any prior price.
Peak means the maximum cumulative actual charge on one bank.

Put
$$
 s=d/k,\qquad l=\ln d,\qquad L=\log_2 d,\qquad
 F=l/\ln(2+l),\qquad p=\max(0,\log_2(d/(B+1))).
$$
The encoder may depend on the full history and the current reference,
with no future information. All asymptotics below hold along arbitrary
integer parameter sequences as $d$ grows.

| Preview budget | Least worst-case peak, up to a factor $1+o(1)$ |
|---|---|
| At most $B$ bits per tick | $s+F+p$ |
| At most $d+B$ bits in total, prefix-free at each history | $\min\{s+F+p,\ \max(L,s+F)\}$ |

For instance set $k=\lceil d/L\rceil$ and $B=1$. One bit every tick
costs about $2L$. The almost identical total allowance of $d+1$ bits
costs about $L$. Both models permit the controller to choose the
questions as it learns. Even the maximum separation in the leading
formulas is a factor two since $p\le L$.

## DT145 · Three contributions on a single winning bank

First prove the per-tick lower bound. If $s=o(F+p)$ use
[DT143](preview.md#dt143--per-tick-and-total-communication-have-the-same-leading-law).
If $s/L\to\infty$ use the few-revisions obstruction of DT138.
It remains, by subsequences, to handle $s=\Omega(F)$ and $s=O(L)$.
In particular $k=o(d)$. If $p<\sqrt F$ the full-preview lower bound
[DT141](repricing.md#dt141--the-two-costs-add-to-leading-order)
already suffices.

### Pay for revisions without using the winner's reference

Set $\eta=1/\sqrt{\ln l}$ for large $d$. Reserve $\lfloor\eta d\rfloor$
banks completely untouched. For $\lfloor(1-3\eta)d\rfloor$ ticks do
the following on the other banks.

1. With the previous prices choose a cheapest bank among those with
   unused reference, breaking ties by a fixed order. Call it the target.
2. Spend one reference unit on a different bank with unused reference
   that has never received actual load.
3. If prices are unchanged charge the target one. On a revision or
   the initial posting, charge zero. The first tick needs no target.

The test holds even when the controller sees the donor before deciding.
While prices persist the target stays cheapest because the reference
set only shrinks and the target stays eligible. Thus at most $k$
banks receive load. A donor always remains because at most the elapsed
number of ticks plus $k+1$ banks are excluded from the unreserved set,
and $k=o(\eta d)$. **Every loaded bank retains its entire reference.**

Unless peak already exceeds $s+F+p$, at least
$\Omega(\eta d/L)$ banks have load at least $(1-5\eta)s$. Indeed
total load is at least $\lfloor(1-3\eta)d\rfloor-k$. Lighter banks
account for at most $(1-5\eta)d$, and each remaining bank carries
$O(L)$.

### Concentrate without exhausting those references

On the heavy set apply the [near-halving argument](preview.md#almost-half-the-banks-can-survive-a-round)
for
$$
 j=\lfloor(1-1/\sqrt l)p-12\log_2 l\rfloor
$$
rounds. Each round chooses one marked reference subset that works
against all possible price lists, then charges unmarked banks.
It retains a fraction $1/2-O(1/l)$ with a full reference and
one more actual unit. The argument works even with
$b=B+\lceil10L\rceil$ bits per round. Indeed the starting set has
at least $d/l^2$ members for large $d$. After $i\le j$ rounds
there are at least $(d/l^2)2^{-i}\exp(-O(i/l))$ survivors. This
exceeds $(b+1)l^4$ even at $j$, so induction justifies each use.
Here $j=(1-o(1))p$.

If $p/F\to\infty$ this suffices. Otherwise $p=O(F)$ on the remaining
subsequences, leaving $d^{1-o(1)}$ survivors. Use the [full-preview
tournament](repricing.md#the-unavoidable-costs) on $h^h$ survivors,
where $h$ is the largest integer with $h^h$ fitting both the survivor
count and $\lfloor\eta d\rfloor$. Thus $h\sim F$. Each group of $h$
spends reference $1/h$ per member, charging its cheapest member one.
Regroup winners for $h$ rounds. The tournament costs at most $h^h$
ticks and respects every reference. Including the earlier phases
there are enough ticks. Pad with zeros. The winner carries at least
$(1-5\eta)s+j+h$.

## DT146 · Prices with few revisions and sparse messages

Here is a matching upper bound, also valid under the total allowance.
Use
$$
 \delta=1/\ln l,\quad W=\lceil(s/\delta^3)^{1/3}\rceil,\quad
 U=W^3,\quad T=(1+\delta)s+W+1,\quad
 R=\left\lceil l/(\ln l)^2\right\rceil,\quad
 Q=U l^{12}(1+d/(B+1)).
$$
We work at sufficiently large $d$. The slight slack in $T$ will also
be useful in DT147.

* Each bank starts at price one. At the end of a tick reaching load
  $T$ switch to price $W$ for the next tick. After an additional
  $W^2$ load, start the low stage with potential $P=U/2$.
* In the low stage maintain $w_j$ in
  $[(1-2\delta)P,(1-\delta)P]$. Reset it at entry and as needed to
  the upper endpoint. Increase $P$ by $w_j b_j$. At the first
  crossing of $Q$ start the high stage at $\delta/2$ times the ending
  low potential.
* Use the [DT142 high rule](preview.md#a-controller-that-requests-detail-only-on-a-few-banks).
  Set $x=(R-1)P/(1+4R a_j)$. Reset at entry or outside $[x,4x]$
  to $\tfrac32\,2^{\lceil\log_2 x\rceil}$. Update
  $P'=P(1+(R-1)b_j)/(1+4R a_j)$.
  Only this stage requests any current information.

Write $N,J$ for the numbers entering the intermediate price and
low stage. Let $E$ sum ending low potentials including those still
running, and $H$ sum current high potentials. On every prefix
$$
 \delta E/2+H\le D-JU/2,\qquad D=d-N(T-W).
$$
Before low entry the reference pays at most $d+NW$ and actual
payments are at least $NT+JU$. Low increases equal actual payments,
and low reference pays at most $(1-\delta)E$. High increases are
at most $w_j(b_j-a_j)$ by direct substitution. Add the initial
potentials $JU/2$ and at most $\delta E/2$, and use the price test.

### Counting postings and messages

There are at most $2D/U$ low entries. Between resets a low potential
grows by a factor at least $(1-\delta)/(1-2\delta)$. Its total
log growth summed over banks is at most $2E/U$. Thus all low postings
number $O(D/(\delta^2 U))=O(\delta D/s)$.

There are at most $2D/(\delta Q)$ high entries. As in DT140, a
high stage with load $A$ has $A\ln R\le\ln(P_1/P_0)+4R$ for its
ending and initial potentials. The log ratios sum to at most
$2D/(\delta Q)$ since $P_0\ge\delta Q/2$. Total log variation of
the price targets within the stages is at most the sum of
$RA+4R$ over them. Every further reset needs variation at least
$\ln(4/3)$. This gives $O(DR^2/(\delta Q))$ high postings.
Together with the intermediate prices the number of changes is at
most $N+o(D/s)$. For large $d$ this is strictly below $k$, since
$D=d-N((1+\delta)s+1)$ and $D\ge0$. An initial posting fits.

The encoder need only send high resets. A flag at each tick, followed
when needed by a count and sorted bank indices and rounded price
indices, costs at most
$$
 d+O(dR^2 l/(\delta Q))=d+o(B+1)
$$
bits in total. Each reset takes $O(l)$ bits since the old potential
is known and the allowed rounded exponents occupy $O(\ln R)$
consecutive values. Fixed-width counts and fields give an instantaneous
code. For $B\ge2$ even a single tick containing all extra bits
fits the per-tick budget for large $d$. For $B=0,1$ the bound on
high entries forces none, so omit all messages.

### Counting load

The first two thresholds cost $T+W^2+2=s+o(s+F)$, since
$W^2=O(s^{2/3}(\ln l)^2+1)$. A low stage finishes below $2Q$,
so its load is at most
$$
 \frac{\ln(4Q/U)}{\ln(2-2\delta)}
       = p+o(p+F).
$$
This follows by concavity of the log applied to
$P'/P\ge1+(1-2\delta)b_j$. The high stage starts above one, so
its load is at most $(\ln d+4R)/\ln R=(1+o(1))F$. This completes
the per-tick proof.

## DT147 · Pooling communication changes the leading cost

Now allow $d+B$ total bits with a prefix-free code at each history.
No bit is required if the controller has chosen in advance at that
history to receive no information on this tick. A nontrivial code
costs at least one bit for every possible message.

### Lower bound

Full preview already forces $(1-o(1))(s+F)$. In addition we force
$(1-o(1))\min(L,s+F+p)$. For $s=o(F+p)$ use DT143, and for
$s/L\to\infty$ or $p<\sqrt F$ the full-preview bound suffices.
Use the remaining regime of DT145.

Keep its reserved banks for a separate near-halving tournament with
no preview. Until the main construction finishes, use each tick
with a **trivial** code for one round on the reserve. These prices
are determined by history, so the marking can be chosen against that
single vector. Within $2L$ such ticks this gives $(1-o(1))L$ peak,
since the reserve starts at $\lfloor\eta d\rfloor$ and can continue
down to $l^4$ survivors.

Use nontrivial ticks for the main construction. Choose the donor
against the last **main** price, ignoring any intervening reserve
prices. Sacrifice the first main tick and any main tick with a
different price from the preceding main one. The subsequence of main
prices still has at most $k$ intervals. Until either construction
succeeds there is time for the fewer than $2L$ reserve ticks.

If the chosen encoder uses a message longer than
$b=B+\lceil10L\rceil$ for a legal main reference, play it and
charge the reference itself. The unused communication budget is
then below the remaining tick count by at least $7L$ for large $d$.
Indeed all preceding nontrivial ticks paid at least one bit and fewer
than $2L$ ticks were trivial. Use zeros on further nontrivial ticks.
Enough trivial ticks are forced to finish the reserve tournament.

Formally, at a main near-halving round first check for any such long
message among the legal markings of the current main survivors.
If there is none, all price lists for these markings number at most
$2^b$ by prefix-freeness, so DT145 applies. During the other phases
one can simply use the prescribed references. Thus either the
reserve pays nearly $L$ or the main winner pays nearly $s+F+p$.
Taking the larger of this guarantee and the full-preview bound gives
the displayed formula.

### Upper bound by saving flags

DT146 already buys $s+F+p$. To obtain $\max(L,s+F)$ it suffices
to consider $s=O(L)$, since otherwise DT146 is asymptotic to $s$.
For $t=\lfloor d/l^4\rfloor$ ticks use **no communication**. Reprice
freely on this short prefix. Start $P=1$ on each bank, post
$(1-\delta)P$, and add the actual payment to $P$. The sum of
potentials remains at most $d/\delta$, as the reference pays at
most $(1-\delta)$ times the sum of ending potentials. Each bank's
load so far is at most $\ln(d/\delta)/\ln(2-\delta)=(1+o(1))L$.

Now use DT146 with $Q=U l^{12}$. Give banks whose prefix potential
is at least $Q l^8$ immediate entry into the high stage with
initial potential $Q$. Start all others afresh at price one. The
latter banks have accumulated only $O(\ln l)$ load because $s=O(L)$.
Put $I=d/(\delta l^8)$. The exceptional banks have total new initial
potential at most $I$. In the DT146 accounting set $d'=d+2I$ and
$D=d'-N(T-W)$. Then
$$
                  \delta E/2+H+I\le D-JU/2.
$$
In particular $D\ge I$. The sum of all high initial potentials is
at most $\delta E/2+I\le D$. Each high stage starts at least at
$\delta Q/2$, so the bounds on their number and log ratios still
hold with this $D$.

Here are explicit budget checks. The remaining number of postings,
including the restart, is at most
$$
 1+N+o(D/s)\le 1+\frac{d'}{(1+\delta)s}
$$
for large $d$, using $N=(d'-D)/((1+\delta)s+1)$.
The $t$ initial postings fit in the slack because $t=o(\delta k)$.
Extra bits beyond one flag on each remaining tick number
$O(d'R^2 l/(\delta Q))=o(t)$, so the whole strategy fits even $d$
bits. Exceptional banks add only $(1+o(1))F=o(L)$ further load.
Other banks add at most $s+F+o(s+F)$. This proves the upper bound.

**What changed?** One policy spends the same small allowance every
tick. The pooled policy can commit to a short period with no incoming
message, then spend the saved flags on the few banks that become
expensive. This argument uses the exact signaling convention of
DT143. A free externally visible silence signal would change the
communication model.

## DT148 · Fewer bits than ticks

What is the leading peak with a total of $C<d$ bits and restricted
revisions? The two endpoints suggest looking first at $C$ a fixed
fraction of $d$ and $s$ proportional to $L$. A blind tick can be
used to force concentration or to build a large population of
freshly loaded banks. Can the controller afford to handle all blind
ticks early without using up its opportunities to revise?

[Replay checks](check_joint_preview.py) · [Research priorities](../FRONTIERS.md)

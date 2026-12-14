# Which past information is worth keeping?

[Erasure](README.md) · [Independent letters](hidden-histories.md#er98--arbitrary-letters-and-arbitrary-decisions) · [Checks](check_correlated_streams.py)

Imagine a display that shows exactly the bit just received.
An implementation with a single bit of memory suffices. Why
keep a second bit that has no effect on any future display?

One answer is that it might let us **erase less**. If yesterday's
bit is coming back tomorrow, we could hold it until the incoming
bit itself certifies what we are discarding. A later parity can
serve the same role, even when every pair of letters is independent.

We give an exact rule for every stream of linear measurements
of independent fair bits. Arbitrary nonlinear updates cannot
outperform a schedule of parity accumulators. Outside this
source model even the entropies of **all contiguous intervals**
can miss a linear amount of loss.

## ER176 · Loss depends on who checks the erased state

A finite deterministic machine starts in a fixed state and at
tick $t$ sets $S_t=f_t(S_{t-1},X_t)$. The entire persistent
state is counted. Time and the program are public. The joint
input law can have arbitrary correlations. The reader sees
a prescribed output from each new state. Reading is free
and no transcript is fed back. After $n$ ticks a public
blank symbol forces the machine to clear its state, so
$X_{n+1},S_{n+1}$ are constant. Pad later inputs by constants.
Write $X_{i:j}$ for an inclusive interval, empty when $i>j$.

Charge the remaining uncertainty in each predecessor, measured
in bits, given the new state, the current letter and the next
$h$ letters. Write

$$
 E_h(S)=\sum_{t=1}^{n+1} H(S_{t-1}\mid S_t,X_{t:t+h}).
$$

The auditor alone gets the extra letters. The machine is causal
and cannot use them to produce its state. $E_0$ is the loss
from [ER94](hidden-histories.md#er94--a-resource-inequality-for-arbitrary-state-updates),
including cleanup. $E_\infty$ means that the entire unread
suffix is supplied. These are information accounts. We make
no assumption converting them to heat or work.

Require a deterministic output task on **all input strings**,
including those of probability zero. At each time let $P_t$
identify two prefixes if their current answers agree and every
common future word gives agreeing future answers. As in
[predictive states](../foundations/parts.md), this is a
deterministically updatable state, obtained from any correct
implementation's $S_t$ by a map. Include the final cleanup.

**Theorem.** For every such machine,

$$
\begin{aligned}
 E_h(S) &= E_\infty(P)
 +\sum_{t=1}^n I(X_t;S_t\mid P_t,X_{t+1:n})\\
 &\quad+\sum_{t=1}^n I(S_{t-1};X_{t+h+1:n}\mid S_t,X_{t:t+h}).
\end{aligned}
$$

Thus the smallest predictive machine minimizes the fully
conditioned loss for **every** source law. For independent
letters it also minimizes the local loss. On correlated
streams both nonnegative terms matter. The first charges
information beyond the predictive state. The second measures
correlations with the distant future lost in the local update.

To prove it, deterministic updating gives

$$
 H(S_{t-1}\mid S_t,X_{t:n})
 =H(S_{t-1}\mid X_{t:n})-H(S_t\mid X_{t:n}).
$$

Sum through the clearing step, telescope, and use constant
endpoints to obtain $E_\infty(S)=\sum_t I(X_t;S_t\mid X_{t+1:n})$.
Since $P_t$ is a function of $S_t$, the chain rule gives the
first excess. Removing the distant suffix from the auditor's
information gives the second.

### When every current bit is readable

From now on the output is the current letter itself.
$E_\infty(S)=H(X_{1:n})$ for **every** implementing machine.
For finite $h$ a useful second telescope is

$$
 E_h(S)=
 \sum_{j=1}^n H(X_j\mid X_{j+1:j+h})
 -\sum_{j=h+1}^n I(X_j;S_{j-h-1}\mid X_{j-h:j-1}).       \tag{1}
$$

Indeed the contribution at $t$ is the difference between
$H(S_{t-1}\mid X_{t:t+h})$ and $H(S_t\mid X_{t:t+h})$.
Removing the last conditioning letter from the former adds
the mutual information charged in the second sum. Removing
the first conditioning letter from the latter adds the
corresponding entropy in the first sum, since $S_t$ displays
$X_t$. The remaining terms cancel. In particular,

$$
                       E_0(S)=\sum_{j=1}^n H(X_j\mid S_{j-1}).
$$

With a blank start and cleanup, local predecessor loss is
exactly the total uncertainty of the incoming letters from
the machine's own previous states.

## ER177 · The exact optimum for linear streams

Let $Z$ be a vector of independent fair bits and let
$X_j=v_j\cdot Z$ for known nonzero binary vectors $v_j$.
The state at tick $t$ may use at most $b_t\ge1$ bits. Updates
and encodings can be arbitrary.

For every $v_j$ in the span of its predecessors, take the
**latest start** $i_j<j$ for which

$$
             v_j\in\operatorname{span}(v_{i_j},\ldots,v_{j-1}).
$$

Associate to it the set of integer ticks $i_j<t<j-h$.
This set can be empty. Vectors independent of their predecessors
give no interval. Pack as many of the intervals as possible,
using at most $b_t-1$ intervals at each tick. Empty intervals
are always taken. Let the maximum be $M_h$.

**Theorem.** The minimum of $E_h$ is exactly $n-M_h$.
In particular at $h=0$ the smallest memory profile achieving
the fully conditioned loss has one display bit plus one bit
per strict interval interior crossing each tick.

**Converse.** For this linear source, the sum of forward
conditional entropies in (1) equals the sum of backward
conditional entropies
$\sum_j H(X_j\mid X_{\max(1,j-h):j-1})$. This equality
actually holds for any source. Expand the entropies of
overlapping windows by the chain rule in opposite orders,
padding both ends by constants. A backward term is zero
precisely for a dependent vector with $i_j\ge j-h$.
Every other term is one, since a linear bit outside a span
is independent of those observations.

Assign unit saving to the zero terms. For dependent $j$ with
$i_j<j-h$, assign saving

$$
             u_j=I(X_j;S_{j-h-1}\mid X_{j-h:j-1}).
$$

All other savings vanish by independence or determinacy.
By (1), $n-E_h$ is the sum of these savings. Each is
between zero and one.

Whenever $i_j<t<j-h$, $X_j$ is independent of $X_{t:j-1}$
by the latest-start rule. The state $S_t$ and these letters
determine $S_{j-h-1}$ and $X_{j-h:j-1}$. Therefore

$$
 u_j\le I(X_j;S_t\mid X_{t:j-1}).
$$

Sum this over the intervals using tick $t$. Add all missing
nonnegative terms for $j>t$ and apply the chain rule. The
result is at most

$$
       I(S_t;X_{t+1:n}\mid X_t)\le H(S_t\mid X_t)\le b_t-1 .
$$

The last bit is reserved by the mandatory display. This
shows that every implementation gives a fractional packing.

Fractional packing has the same optimum as whole intervals.
For each integer tick give the arc $t\to t+1$ capacity
$b_t-1$. Give each nonempty interval a backward arc from
$j-h$ to $i_j+1$ of capacity one and benefit one. A circulation
uses a forward arc by exactly the total packed weight covering
that tick, by flow balance across its cut. With integer
capacities there is an integral optimum. Indeed a fractional
circulation has an undirected cycle of fractional arcs,
since no vertex can have just one such incident arc. Perturb
along the cycle in a nondecreasing-benefit direction until
an arc becomes integral and repeat.

**Construction.** Keep the display bit. For a selected
interval with $i_j<j-h$, choose an expression for $v_j$ in
the defining span. Accumulate its terms through tick
$j-h-1$, starting from the display at $i_j$. Store the
partial parity at strict interior ticks only. At tick
$j-h-1$ that parity and the auditor's $h$ letters determine
$X_j$. If $j-h-1=i_j$, the display alone gives the partial
parity. Thus $u_j=1$. Each interval uses one bit at the
specified ticks, and at every update all required parities
can be computed from the preceding state and current letter.
The displayed answer is correct even off the source support.
This meets the converse.

**Example.** Display $m$ independent bits twice in the same
order, with $m\ge2$ and a constant $b$-bit budget over time.
At $h=0$ the first copy ends with $m-1$ intervals covering
the last tick of that copy. With one bit none can be packed.
With $2\le b\le m$, take the intervals for the first $b-1$
bits and the last bit. This attains $M_0=b$ because just
after the first copy has been read, the other $m-1$ choices
use a strict interior there. At $b=m$ the loss is $m$.
At $b=1$ the same display costs $2m$.

## ER178 · Identical interval entropies and different erasure costs

Let $m=2^\ell\ge2$. Display independent fair bits in the order

$$
                      A,\ U_1,\ldots,U_m,\ D,\ J_1,\ldots,J_\ell .
$$

Read the $\ell$ consecutive selector bits least significant first,
with zero-based binary value $J-1$, giving a uniform index
$J\in\{1,\ldots,m\}$. Append one last arriving bit $Y$.
Compare two joint source laws

$$
              Y=A,\qquad Y=A\mathbin{\oplus} U_J .
$$

The length is $n=m+\ell+3$. In both sources the entire
stream has entropy $n-1$. Every proper contiguous interval
has the uniform law. Indeed one omitting $Y$ is made of
fresh bits, and one containing $Y$ omits the independent
mask $A$. All interval entropies agree, even though the
full joint laws differ.

**Theorem.** At $h=0$ and constant memory bound $b\ge2$,
the two minimum losses are respectively

$$
                  n-1,\qquad n-\min\{1,(b-1)/m\}.
$$

In the first source one extra bit keeps $A$ throughout.
For the second, $V_i=A\oplus U_i$ are independent fair
bits. Write $S$ for the state just after displaying $D$.
It has to reveal $D$, independent of $V$. Therefore

$$
             \sum_i I(V_i;S)\le I(V;S)\le H(S\mid D)\le b-1 .
$$

The final pre-$Y$ state is a function of $S$ and $J$.
Since $J$ is fresh and $Y$ is fair independently of $J$,

$$
             I(Y;S_{n-1})\le I(Y;S,J)
                      = m^{-1}\sum_i I(V_i;S).
$$

All earlier letters are fresh, so (1) gives the lower bound.

**Achievability with the selector itself charged.** Set
$q=\min(b-1,m)$. Retain the first $q$ bits $V_i$. While
computing them keep $A$, the earlier selected parities and
the required display. Replace $A$ by the last selected parity
when its $U_i$ arrives. This uses at most $q+1$ bits.
Keep the selected parities intact while displaying the
remaining $U_i$ and $D$.

Start with the list of retained values. At each selector
bit $x$ keep only list positions of parity $x$, numbering
from zero and renumbering after each step. Since the bits
arrive least significant first, the final list is the
singleton $V_J$ for $J\le q$ and empty otherwise. There
is no need to store the selector prefix.

After at least one selector bit, the length is at most
$\lceil q/2\rceil$. For $q\ge2$ the number of possible states,
including the display and list length, is at most

$$
                2\sum_{r=0}^{\lceil q/2\rceil} 2^r\le 2^{q+1}.
$$

For $q=1$, a displayed one forces the list to be empty.
A displayed zero permits the empty list or one of two
singleton values. These four possibilities fit in two bits.
The state therefore determines $Y$ on a fraction $q/m$
of selectors, with a fair independent value otherwise.
This attains the lower bound.

Concatenate independent copies of either source at fixed
$m>b-1$. All contiguous interval entropies still coincide,
and the gap grows linearly with the number of blocks.
Earlier blocks cannot invalidate the information bound,
since the new $V_i$ and selector are fresh. Starting a
new computation at each block attains it. No extra blank
ticks between blocks are needed.

## Connections and limits

For repeated coordinate vectors, the intervals are the gaps
between repeated requests, familiar from
[offline paging](https://cs.uwaterloo.ca/research/tr/2012/CS-2012-15.pdf#page=5).
For general linear inputs the dependencies are closely related
to [Forney's shortest bases for linear realizations](https://dspace.mit.edu/entities/publication/dba3ab26-e918-4ac1-af87-d839a05213fc).
The check equations $X_j=\sum_{u=i_j}^{j-1}c_u X_u$ have
distinct right endpoints and distinct left endpoints. Two
equations with the same left endpoint would cancel that
endpoint and shorten the later equation, a contradiction.
The question here is the exact **partial** loss optimum under
a prescribed width profile, allowing arbitrary nonlinear
updates and additional evidence at audit time.

The extra local charge in ER176 has a parallel in
[Boyd, Mandal and Crutchfield on modularity](https://arxiv.org/abs/1708.03030),
where operations with limited access can dissipate correlations.
Here the quantity is conditional entropy on a specified
finite state trajectory. In particular the auditor does
not supply the operational capability to reverse a step.
The selector bound is a classical random access argument.
The experiment also budgets the memory needed to apply it.

## ER179 · An expensive prediction can be free alongside others

For binary streams where each letter given any immediately
preceding interval is either determined or a fresh fair bit,
the latest-start rule still gives the same fractional upper
bound on savings. Define $i_j$ by determinacy instead of span.
The converse proof of ER177 uses just these two cases.
At $h=0$, being able to make each selected prediction with one
extra bit on its interval is sufficient to attain every packing
optimum. Here is how far that sufficient condition is from
necessary.

Take independent fair bits $A,B_1,\dots,B_m,D,C_1,\dots,C_m,E$
and display

$$
       A,\ B_1,\dots,B_m,\ D,\ C_1,\dots,C_m,\ E,\
       B_m,\dots,B_1,\ Y=A\oplus(B\cdot C).
$$

The repeated bits give nested intervals. The last interval
starts at $A$ and contains them all since $A$ remains a fresh
mask when omitted. These are all the dependencies.

**Theorem.** Every memory profile attains the interval packing
optimum at $h=0$. Yet to predict $Y$ alone with certainty,
the minimum peak number of extra bits beyond the display
is $1+\lceil m/2\rceil$.

Indeed any packing of fewer than $m+1$ intervals can be
replaced by equally many inner intervals. Keeping the chosen
$B_i$ until their repeats achieves their savings. If the entire
packing fits, store $A$ and all $B_i$ as they arrive. Fold
each arriving $C_i$ into the running parity starting from
$A$, using the stored $B_i$. Release each $B_i$ when it
returns. This uses exactly the available interval slots,
with a new starting value supplied by the display.

For the lower bound suppose $d$ extra bits suffice throughout.
Choose the value of $D$ with the **smaller** display
class just after $D$. There are at most $2^d$ states
in that class. Both values occur with probability one half. Likewise
choose the smaller display class for $E$. The two choices
are jointly possible for all $A,B,C$ by independence.

One state after $D$ receives at least $2^{m+1-d}$ pairs
$(A,B)$. Their $B$ vectors are distinct. Otherwise the
remaining observations before $Y$ could be identical with
opposite $Y$. Let $r$ be the binary rank of these vectors,
so $r\ge m+1-d$. Starting at that fixed state the state
after $E$ depends only on $C$. It must distinguish every
different list of dot products of $C$ with the indicated
$B$ vectors. For a differing coordinate resume on the same
repeated $B$ and the two required predictions differ.
There are $2^r$ lists, so $d\ge r$ and $2d\ge m+1$.

Equality $2d=m+1$ is impossible. Every first state class
then contains at most $2^d$ pairs by the same rank bound.
Thus exactly $2^d$ classes occur and each contains exactly
$2^d$ distinct $B$ vectors of rank $d$. Each is a whole
subspace and contains $B=0$. Only two input pairs have
$B=0$, forcing $d=1$ and $m=1$. Now for each first state
let $A_0,A_1$ be the two values of $A$ at $B=0,1$ respectively.
For the two possible values of $C$ the required predictions
as a function of the repeated $B$ have tables
$(A_0,A_1\oplus C)$. The two first states have opposite
$A_0$ values, so all four possible tables occur. They need
four different states after $E$, contradicting the bound of two.

Finally $1+\lceil m/2\rceil$ extra bits suffice. Keep $A$
and the first $\lfloor m/2\rfloor$ bits of $B$, fold their
products with the corresponding $C_i$ into $A$ as they
arrive, and release these stored $B_i$. Keep the remaining
$C_i$ and use the repeats of $B$ to fold in the remaining
products. The resulting bit gives $Y$.

## Which nonlinear sources admit the interval rule?

Can one characterize the streams with the determinacy or
freshness property above for which every memory profile attains
the packing bound? ER178 excludes an answer based only on
the latest starts. ER179 excludes requiring every prediction
to have an individual one-bit implementation.

[ER183](one-dependency.md) gives an exact answer for one
masked return with uniform proper intervals. [ER180–182](compatible-cuts.md)
and [ER184](spending-loss.md) ask whether the best choices
of width at neighboring times are compatible.

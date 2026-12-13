# What is one known bit worth?

[Model with a fixed start](small-width.md) · [Betting equivalence](wagers.md) · [Checks](check_clean_bit.py) · [Related work](../LITERATURE.md#reversibility-and-noise)

**Follow-ups.** [ER69–73](return-error.md) allow the machine
to fail the identity test occasionally. [ER74–76](local-marginals.md)
let an observer choose which bits to inspect.

Take a reversible register with one bit set to zero and a second
register holding an unknown uniform label among $m$ possibilities.
For $m=2^b$ this is $b$ random bits. The whole initial state is
one bit short of maximum entropy, whatever $m$ is.

Each of $n$ input bits selects one of two permutations, which can
depend on the tick. After any tick a reader of the current state
and the time must guess the latest bit. As in [ER51](small-width.md),
the code of the program, including the readouts, is sampled for
free independently of the word. The label is independent of the
program and the word. Neither party has a separate copy. Let
$B(n,m)$ be the optimum guaranteed bias (twice success probability
minus one) over all fixed input prefixes and ticks. The probability
averages over the program and label.

* With the **same label required back at the end**, the answer is
  $1/n$ for every $m$.
* With the **same uniform law required after every prefix**, even
  conditional on the program, one can reach the unrestricted
  optimum $B(n,m)$. Its ceiling is
  $\beta_n=\mathbb E|S_n|/n\sim\sqrt{2/(\pi n)}$ for a simple
  symmetric walk $S$ starting at zero.
* Approaching the ceiling in relative error requires and suffices
  that $m/\sqrt n\to\infty$. Exact equality has an entirely
  different scale. The minimum number of random bits is
  $n-O(\log n)$ for odd $n$ and $n/2+O(\log n)$ for even $n$.

For instance, 101 ticks require **97** random bits for equality.
At 102 ticks **53** already suffice. The even horizon allows ties.

## A three-tick experiment

Let $c=0$ and let $j$ be one unknown fair bit. Mask each input
by an independent fair program bit. Use the following operations
on the masked bits $x,y,z$, undoing the respective mask on each
guess.

1. If $j=0$, XOR $x$ into $c$. Guess $c$.
2. XOR $y$ into $j$. Guess $1\oplus j\oplus c$.
3. XOR $z$ into $c$. Guess $c$.

At tick one the guess is perfect on the initial $j=0$ half and
fair on the other half. At tick two it is perfect on the initial
$j=1$ half and fair on the other. At tick three the previous
$c$ was zero with probability $3/4$. Thus each success probability
is $3/4$ for every fixed word. This is optimal by ER65.
Throughout, $j$ alone is uniform even given the original word
and every mask. With exact return the optimum drops to $2/3$.
The second update is the interesting one. A bit can help record
an input even when reading that bit alone tells us nothing.

## ER63 · Preserving a uniform law

Start a fair betting game with $K_0=m$ and cap $2m$. At tick $j$
choose an integer $0\le r_j\le\min(K_{j-1},2m-K_{j-1})$ before an
independent fair sign $\epsilon_j$ is tossed. Set
$K_j=K_{j-1}+\epsilon_j r_j$. Then

$$
 B(n,m)=\max_{\text{randomized policies}}\min_j\mathbb E[r_j/m].
$$

This equality still holds if every update must act on the label
by a permutation independent of the current clean bit. Such an
update permutes the labels and optionally flips the bit at each
label. The label stays uniform for every fixed word and program.
Its correlation with the bit can change.

**Proof.** For an upper bound, use independent fair inputs and
maximize the weighted sum of the signed scores with nonnegative
tick weights. [ER55](wagers.md) gives decreasing coefficients
$v_i$ by backward induction. At the last boundary they are zero.
Each backward step sorts the list of $v_i\pm\lambda$ for the
current weight $\lambda$ and averages consecutive pairs. The
prefix sum through rank $k$ is the maximum weighted expected
stake from fortune $k$. Our initial law is flat on the top $m$
ranks, so its score is the prefix sum through $m$ divided by $m$.

For attainability there is a symmetry to enforce in the ER55
construction. Name ranks $i$ and $\bar i=2m+1-i$ by the same
label with opposite bits, the top half having bit zero.
Inductively $v_{\bar i}=-v_i$. Sort the entries so the mate of
$(i,+)$ is $(\bar i,-)$ at the reflected position. This is
possible even at zero because the involution has no fixed entry.
Averaging preserves antisymmetry. The two entries assigned to
each source rank give edges to their named destinations. Opposite
sources receive opposite edges.

Quotient the source and destination ranks by the involution,
and likewise the edges. Every vertex of this bipartite multigraph
has degree two. Color each cycle alternately with the two input
bits and lift each color to both edges of its orbit. At each rank
there is exactly one incoming and one outgoing edge of each
color. Each input permutation commutes with the bit flip. Predict
the color of the plus edge at its destination. This realizes the
calculated scores from every rank at once.

In fact the readout can be the **first bit alone**. At opposite
destinations the colors of the plus entries are opposite, since
one is the color of the other's minus entry. Thus the prediction
equals the first bit XOR a function of the label. Absorb this
flip into the update, and undo it at the start of the next
update. The same works for the mask correction below. This only
changes the naming of the two states at each label.

Finally mix programs and use independent input masks, undoing
each mask on readout. For each fixed prefix this attains the fair
average. Masks only exchange the roles of the two permutations.
As in ER55, equality of support functions at all nonnegative
weights identifies the downward closures of the achievable score
vectors. This proves the claim even for unequal tick targets.

With **no** known bit a uniform initial law on the whole state
space stays uniform under any permutation. Then even the joint
state has zero bias on fair inputs.

## ER64 · Returning the actual label

More generally let the initial label be $(h,i)$ uniform among
$g m$ pairs. Require the original $h$ back at tick $n$ for every
word, with no intermediate requirement. The optimum is exactly
$B(n,m)$ regardless of $g$. Thus restoring the entire random
register gives $B(n,1)=1/n$ by ER51.

**Proof.** Fix the program. At time $t$ apply the permutation
specified by the remaining $n-t$ zeros. The preimage of the
final states bearing a given $h$ has size $2m$. All states
reachable from that initial $h$ at time $t$ lie in this preimage,
since the zero suffix is one legal future. Name these $2m$
states locally at each time, keeping the initial names. Each
update on reachable states is an injection into the next set
and extends to a permutation on $2m$ names. Restrict the
readouts too. Mixing these smaller programs over $h$ is legal
with the free program convention. Conversely, carry $h$ along
untouched. The lower bound even preserves the uniform joint law
of the labels at each tick.

At $m=1$ one may simply choose a uniform tick to store its bit
and guess elsewhere. The upper bound allows the machine to borrow
the whole register until the final tick. This is why the
quantifier over suffixes matters.

## ER65 · The width for near equality

Write $Z_j=(K_j-m)/m$ and $S_j=\sum_{i\le j}\epsilon_i$. Orthogonality
of martingale increments gives

$$
 \sum_j\mathbb E[r_j/m]=\mathbb E[Z_n S_n]\le\mathbb E|S_n|,
 \qquad
 \sum_j\mathbb E r_j\le\sum_j\mathbb E r_j^2
 =m^2\mathbb E Z_n^2\le m^2.
$$

In particular $B(n,m)\le\min(\beta_n,m/n)$. The first bound has
an exact stability property,

$$
 \frac{B(n,m)}{\beta_n}\longrightarrow1
 \quad\Longleftrightarrow\quad
 \frac m{\sqrt n}\longrightarrow\infty.
$$

**The reference strategy.** For a horizon $N$ use the martingale
$H_j=\mathbb E[\operatorname{sign}(S_N)\mid\epsilon_1,\ldots,\epsilon_j]$
with sign zero at a tie. Its increments are $\epsilon_j d_j$
with $d_j\ge0$. For odd $N$, conditional on $S_{j-1}=s$, the
coefficient $d_j$ is the probability an independent walk of
length $N-j$ ends at $-s$. For even $N$ it is the average of
the two point probabilities at $-s\pm1$. These formulas follow
by taking half the difference between the two child values.
Exchangeability gives $\mathbb E d_j=\mathbb E[\epsilon_j
\operatorname{sign}(S_N)]=\beta_N$ at every tick. At tick one this gives

$$
 \beta_N=2^{1-N}\binom{N-1}{\lfloor(N-1)/2\rfloor}.
$$

**Sufficiency.** Fix $0<\delta,\eta<1$. Take the least odd
$N\ge(1+\delta)n$ and follow only the first $n$ ticks. Then
$d_j\le C/\sqrt{\delta n}$ by the central binomial bound. The
target capital $m+(1-\eta)mH_j$ stays at least $\eta m$ from
each boundary. Round each target stake $(1-\eta)m d_j$ to the
nearest integer. Without stopping, the cumulative capital error
is a martingale with increments bounded by $1/2$. Stop betting
permanently if the absolute error exceeds $\eta m-1$ before a
step. Both outcomes of each accepted step are feasible. For
$\eta m>1$ the probability of stopping is at most
$n/[4(\eta m-1)^2]$ by taking the second moment at the first
crossing or the horizon. Thus every normalized expected stake
is at least

$$
 (1-\eta)\beta_N-\frac1{2m}
 -\frac C{\sqrt{\delta n}}\frac{n}{4(\eta m-1)^2}.
$$

Divide by $\beta_n$, take the limit inferior, then send
$\delta,\eta$ to zero.

**Necessity.** Near equality forces
$\mathbb E[|S_n|(1-Z_n\operatorname{sign}S_n)]=o(\sqrt n)$.
Outside $|S_n|\le u\sqrt n$ this bounds the mean square error
from the sign by $o(1)/u$ for fixed $u>0$. The exceptional set
has probability $O(u+1/\sqrt n)$ by the same binomial bound.
Letting $u$ decrease gives $Z_n-H_n\to0$ in mean square for
$N=n$. Reveal the independent policy seed at time zero. By
orthogonality,

$$
 \sum_{j=1}^n\mathbb E[(r_j/m-d_j)^2]=o(1).
$$

Suppose $m/\sqrt n\le A$ along a subsequence, with $A>0$.
For $t=(j-1)/n\in[1/3,2/3]$ and $x=S_{j-1}/\sqrt n$ bounded,
Stirling's formula in the point probabilities gives uniformly
for either parity

$$
 \sqrt n\,d_j=\sqrt{\frac{2}{\pi(1-t)}}
                 \exp\left(-\frac{x^2}{2(1-t)}\right)+o(1).
$$

Choose a fixed large $R$ so on $R\le x\le R+1$ these scaled
coefficients stay between some $c_A>0$ and $1/(2A)$ for all
large $n$. At every bulk tick this event has probability bounded
below by a positive constant, again by Stirling on the reachable
lattice. But $\sqrt n\,r_j/m$ is zero or at least $1/A$.
Each of order $n$ terms contributes at least a constant times
$1/n$, a contradiction.

## ER66 · Exact equality at odd horizons

For $n=2a+1$ and $s$ the number of ones in the binary expansion
of $a$,

$$
 B(n,m)=\beta_n \quad\Longleftrightarrow\quad 2^{n-1-s}\mid m .
$$

**Proof.** Equality forces $Z_n=\operatorname{sign}S_n$ on
every path almost surely over the policy seed, since there
are no ties. Conditional expectations force the entire process
to be $H_j$ of ER65. Its first stake $m\binom{2a}a/2^{2a}$
must be integral. The exponent of two in $\binom{2a}a$ is $s$
by summing the powers of two in factorials.

It remains to check that this first obstruction suffices at
**all** histories. Let $C_t(u)$ count winning completions with
$u$ positive signs in the first $t$. We claim

$$
                  2^{\max(0,s-t)}\mid C_t(u).
$$

At the root $C_0(0)=2^{n-1}$. For $0\le u<t$ the adjacent
difference $C_t(u+1)-C_t(u)$ equals $\binom{n-t}{a-u}$,
taken as zero out of range. For a nonzero entry its valuation
is the number of binary carries when adding $a-u$ and
$a-(t-1-u)$, by the factorial formula. Each unit decrement
can remove at most one set bit. At least $s-(t-1)$ original
ones therefore survive in both summands, each forcing a carry.
The sum of the two neighboring counts equals $C_{t-1}(u)$.
Apply induction to the sum and divide the sum and difference
combinations by two to prove the claim.

Consequently $K_t=2m C_t(u)/2^{n-t}$ is always integral under
the stated divisibility condition. The child values average to
the parent and increase with the sign. This gives legal integer
stakes with normalized expectations $\beta_n$ at every tick.

## ER67 · Exact equality at even horizons

For $n=2q$, write $m_*$ for the least number of labels attaining
$\beta_n$. Then

$$
       \frac{2^q}{q+2}\le m_*\le 4\cdot 2^q .
$$

In fact every integer $m\ge4\cdot2^q$ works. Freedom on tied
words changes the exponential rate even though ties have
probability only of order $1/\sqrt n$.

**Lower bound.** Equality fixes the final capital at $2m$ for
positive sums and zero for negative sums. Fix a policy seed
satisfying this on every path. After $q-1$ pluses there are
$q+1$ signs left. Exactly one completion loses and $q+1$ tie.
By fairness, the deficit of the current capital from $2m$ is
strictly positive and at most $2m(q+2)/2^{q+1}$. It is an
integer, proving the bound.

**Construction.** Let $p$ be the conditional probability of a
final tie and $T=m(1+H)$ the reference capital at a node. When
ties are possible and $\ell$ steps remain, suppose a tie needs
$a$ pluses and $b$ minuses, so $a+b=\ell$ and $0\le a,b\le q$.
Then $p=2^{-\ell}\binom{\ell}a$. At any internal node the
reference stake is $mp$, by the even coefficient formula in
ER65. Write subscripts $+,-$ for the children.

At actual capital $K=T+e$, aim for the two child values

$$
                 T_\pm+e\,p_\pm/p .
$$

Their average is $K$. Round the desired stake (plus value minus
$K$) randomly to adjacent integers with its mean preserved.
This gives errors $e_\pm=e\,p_\pm/p\pm\xi$, where $\xi$ is
the rounding error of absolute value less than one. If a child
has $p_\pm=0$, its target is an integer boundary and the other
target is integral too. There is then no rounding. Once ties
are impossible, freeze at the forced boundary.

To check legality, the ratio $|e|/p$ along a path is at most
the sum of $1/p$ over the nodes entered with positive $p$.
For $\ell\le q$ the summand is at most $2^\ell$. For
$\ell=q+k>q$ it is at most $2^{q+k}/\binom{q+k}k$ by the
restrictions on $a,b$. Starting at $k=1$ these
bounds are nonincreasing, since the ratio to the previous term
is $2k/(q+k)\le1$. Their sum is at most $q\,2^{q+1}/(q+1)$.
Adding the first geometric sum gives less than $4\cdot2^q$.

Thus $|e|\le mp$ throughout. The target children lie in
$[0,2m]$, since $T_\pm$ is at least $mp_\pm$ from both
boundaries. The desired stake is nonnegative because it is
$mp+e(p_+/p-1)$ and $0\le p_+/p\le2$. The endpoints of the
legal stake interval are integers, so rounding stays legal.
This completes the pathwise induction. At each fixed prefix
the mean error over rounding coins stays zero. Each expected
stake there is therefore the reference stake, proving equality
at **every** tick.

## ER68 · How fast does the penalty disappear?

The proof of ER65 detects any fixed ratio $m/\sqrt n$ but
does not give the sharp loss as this ratio grows. For
$\sqrt n\ll m\ll n$, is $1-B(n,m)/\beta_n$ of order $n/m^2$?
The squared rounding errors suggest this scale. The score gap
weights errors by the final distance from a tie, so converting
a quadratic loss to that score could change the exponent.
See also the [different scaling problem with a fixed start](scaling.md).

The model charges states and gives the program a free independent
seed. All horizons are finite and the constructions use finite
distributions. No claim about the time needed to compile the
program, or about a physical arrow of time, is implicit here.

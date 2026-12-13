# The state that a false positive can replace

**ES5–6.** Give the machine a [grid game](README.md) as one symbol
$S\subseteq[d]$, followed by a point address $j\in[d]$. The answer
is whether that point occurs in the equilibrium set, equivalently
$j\in S$. Supply $r$ successive pairs. They may all differ, but their
answers agree. As in [TM3](../complexity-field-test/promise/private.md),
time is public, coins fresh and private, the state is the only
memory, and the input is fixed independently of the coins.
Every symbol has an arbitrary stochastic transition. This measures
the memory needed to retain a game for later interrogation. No
bound on processing its explicit syntax is intended.

For $d\ge2$ the following holds.

| States | No false positives | Both errors allowed |
|---|---|---|
| At most $d$ | Worst-case detection zero | No advantage over guessing |
| $d+1$ | Best worst-case detection exactly $1/d$ for every $r\ge1$ | $\Theta_e(d)$ pairs to reach any fixed error $0<e<1/2$ |
| $d+2$ | $\Theta_e(d)$ pairs suffice and are necessary for detection $1-e$ | $O_e(d)$ pairs suffice |

With $d+1$ states even unlimited time fails to substitute for
one more state under the zero false-positive requirement. Permitting
a fixed positive error on both sides restores linear time.
The noiseless point query in this model differs from the externally
corrupted answer in [ES2](README.md#es2--a-sharp-noise-cost-across-all-subsets).

## ES5 · The one-sided obstruction

At each block boundary mark the states unreachable with positive
probability under **any** legal zero prefix. Initially both labels
have the same law, so the marked mass is zero. Let $g$ be the
least marked mass over legal one prefixes, with the empty prefix
allowed initially. To have no false positives, the final readout
can detect only on marked states.

Fix an incoming one prefix attaining $g$. For each intermediate
state $z$ after reading the game, let $J_z$ be the set of addresses
whose transition can reach a new marked state with positive
probability. If an unmarked incoming state can reach $z$ on game
$S$, then $J_z\subseteq S$. Indeed that incoming state occurs on
some zero prefix, and every address outside $S$ can continue it.

Suppose the new minimum exceeds $g$. The game $\varnothing$
requires at least one intermediate state with $J_z=\varnothing$.
For each singleton game $\{j\}$ queried at $j$, some unmarked
mass must reach a state with $J_z=\{j\}$, since the old marked
mass alone cannot give the increase. This needs $d+1$ states.
With exactly that many, every $J_z$ is empty or a singleton.
Now send the full set $[d]$. Averaging its next marked mass over
all addresses gives at most $1/d$, including the contribution
from previously marked paths. This bounds every strict increase
and proves the obstruction.

The same proof gives a quantitative bound at larger widths.
With $d+1+b$ states and an increase, at most $b$ additional
nonempty sets $J_z$ of size at least two are available. Remove
one representative from each of these sets from $[d]$ to
form $S$. On unmarked paths reading $S$ only singleton or
empty sets can occur. Averaging over $j\in S$ gives

$$
g'\le g+(1-g)/(d-b),\qquad 0\le b<d.
$$

For $b=1$ this implies the stated linear lower bound, using
$g'\le g+1/(d-1)$. The argument counts only states at the
intermediate layer.

For the $1/d$ construction, sample an address uniformly, storing
it if present and otherwise storing a dummy. Accept on a match.
Ignore earlier blocks. With one more state, keep a match forever
and repeat on unmatched paths. Detection is $1-(1-1/d)^r$.

## ES6 · How much can a block improve the decision?

Take the convex hulls of the reachable laws for the two labels
at a boundary. Write $g$ for their minimum total variation
distance. The initial gap is zero and final error $e$ forces
$g\ge1-2e$. Consider a block increasing the gap to $g'>g$.

There is a single readout into $[0,1]$ separating the new
hulls with all zero expectations at most $p$ and all one
expectations at least $p+g'$. Indeed minimize the maximum
of $(Q-P)f$ over pairs in the two hulls, where $0\le f\le1$.
The maximum is total variation. Finite minimax interchanges
the choices, since the hulls and the readout cube are polytopes.

Take incoming laws attaining $g$. Their componentwise minimum
has mass $1-g$. Normalize it to a law $C$. The remaining parts
of both laws have mass $g$. For each intermediate state $z$
make a vector $v_z\in[0,1]^d$ of readout probabilities after
each possible address. For game $S$ let $x_S$ be their average
when starting from $C$ and processing that game. Because the
same legal pair can extend every past of its label,

$$
(x_S)_j\le p/(1-g)\quad(j\notin S),\qquad
(x_S)_j\ge (p+g'-g)/(1-g)\quad(j\in S).
$$

Thus the hull of the $v_z$ contains a whole axis-parallel cube
of side $l=(g'-g)/(1-g)$. For any linear functional choose $S$
to be its positive coordinates. Then $x_S$ scores at least as
high as the maximizing cube corner. Separation gives containment.

The one-word geometry is familiar from classical random access
codes. See [Random Access Codes, Theorems 16–17](https://arxiv.org/pdf/2604.21274#page=14)
for the centered cube and $d=2^k-1$. Here the incoming laws
can differ and the common part gives a possibly off-center cube.
The following trace proof handles every $d$.

This requires at least $d+1$ states. At exactly $d+1$ the hull
is a simplex. Write its barycentric coordinates as
$\lambda_i(x)=a_i\cdot x+b_i$, and let $c$ be the cube center.
Nonnegativity on the cube gives $\lambda_i(c)\ge l\|a_i\|_1/2$.
On the other hand, differentiating $x=\sum_i v_i\lambda_i(x)$
and taking traces gives

$$
d=\sum_i a_i\cdot(v_i-\tfrac12{\bf1})
\le \tfrac12\sum_i\|a_i\|_1 ,
$$

since $\sum_i a_i=0$. Summing the first inequality gives
$1\ge ld$. Consequently $g'\le g+(1-g)/d$ on every block.
In particular $r\ge d(1-2e)$.

### A general consequence for repetition

For any total nonconstant Boolean word function let $\gamma_w$
be the largest difference between minimum acceptance on ones
and maximum acceptance on zeros for a single width-$w$ word.
Initial probabilities and readout may be randomized. The common
incoming law $C$ above is a valid initialization for one word.
The separating readout then gives gap at least $(g'-g)/(1-g)$
on that word, by the very same subtraction of the residual
mass $g$. This uses no address structure. Therefore after $r$
agreeing words the best gap obeys

$$
\gamma_{w,r}\le 1-(1-\gamma_w)^r .
$$

To see why this is informative but incomplete, at width $d+1$
the address task has $\gamma_w=1/d$ by ES5 and the cube bound.
With one extra state the absorbing construction actually reaches
$1-(1-1/d)^r$. In contrast, [two-state comparison](../complexity-field-test/promise/comparisons.md)
has one-word gap of order $1/N$ and exponential time to constant
confidence. The one-word gap alone misses the cost of retaining
earlier evidence while processing new inputs.

## A construction using the last address differently

Keep just two states $L,H$ at block boundaries. Use $d-1$
other states for addresses $1,\ldots,d-1$. For target error
$e\in(0,1/2)$ put

$$
\epsilon=e^2/(8d),\quad b=4\epsilon/e^2,\qquad
a=\begin{cases}e\epsilon/2 & d\in S,\\
2\epsilon/e & d\notin S.\end{cases}
$$

On the game symbol, move $H$ to $L$ with probability $a$,
otherwise keep $H$. From $L$ send probability $b$ to each
address in $S$ below $d$, keeping the rest at $L$.
The assigned mass is at most $1/2$. On an ordinary address,
send $H$ and its matching state to $H$, everything else to $L$.
On address $d$, keep $H$ and send $L$ to $H$ with probability
$\epsilon$. Send every address state to $L$.

For incoming probability $u$ of $H$ the new probability is

$$
u(1-a)+(1-u)b{\bf1}_{j\in S}
\quad(j<d),\qquad
u(1-a)+\epsilon\big(ua+(1-u)(1-b|S\setminus\{d\}|)\big)
\quad(j=d).
$$

All maps are increasing contractions. For a zero input at
$u=e$, ordinary addresses decrease by at least $e^2\epsilon/2$.
Address $d$ loses $2\epsilon$ and gains at most $\epsilon$.
For a one input at $u=1-e$, ordinary addresses gain at least
$eb-2\epsilon/e=2\epsilon/e$. At $d$ the gain is at least
$e\epsilon/2-(1-e)e\epsilon/2=e^2\epsilon/2$.
By monotonicity and contraction every looser symmetric error
bound improves by at least $e^2\epsilon/2$ until the target
is reached. Start fair and read $H$ as one. This takes $O_e(d)$
blocks. $\square$

The special address deliberately introduces a small chance of a
false positive. This frees the state that would otherwise store
its index. [Checks](check_addresses.py) test all maps for small
alphabets and enumerate the one-sided support obstruction.

## Next question

How fast can the permitted false-positive probability tend to zero
with $d$ before linear time becomes impossible with $d+1$ states?
The exact zero boundary and the fixed positive regime give
different answers.

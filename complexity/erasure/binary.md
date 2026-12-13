# Four states can force a reversible machine to remember every bit

Does the last-bit example depend on being allowed to stop at any
time? Consider a total Boolean function on exactly $n$ bits. There
is **one** readout, after the last step. The input order is fixed.
The ordinary width is the maximum number of different residuals
at any cut. The reversible width is the minimum peak number of
states with injective updates for each fixed input bit. As in
[ER1](README.md#counting-copies), terminal garbage counts.

**ER6.** For ordinary width at most $k$, the maximum possible
reversible width has the following growth.

| $k$ | Reversible width | Base of exponential growth |
|---|---|---|
| 1 | 1 | 1 |
| 2 | $\Theta(\phi^n)$ | $\phi^2=\phi+1$ |
| 3 | $\Theta(\tau^n)$ | $\tau^3=\tau^2+\tau+1$ |
| 4 or more | $\Theta(2^n)$ | 2 |

Here $\phi,\tau$ are the positive roots. The bound for three
ordinary states still allows arbitrary changes of the transition
table at each time. The difference between three states and four
is about $0.121$ bits of reversible memory per input bit.

## The four-state example

Start at $(a,b)=(0,0)$. Use these two updates and return $b$.

$$
0:(a,b)\mapsto(0,a),\qquad
1:(a,b)\mapsto(1,b).
$$

The output is the bit immediately preceding the last zero,
with default zero if it does not exist. At each cut $1\le t<n$,
the suffix consisting of one zero and then all ones asks for
the latest bit $a$. Hence the state of any correct machine
determines that bit. Under reversibility we can then undo the
last update and repeat. All $2^t$ prefixes have to be distinct.
At $n-1$ this costs $n-1$ bits. Storing the entire word always
costs at most $n$ bits. All four ordinary states are reachable
after three bits and distinguishable whenever at least one more
bit remains, by also trying the all-ones suffix.

## Why three fall short

At any step the two successors of a residual form an ordered
pair. **No two residuals have the same pair.** Otherwise their
remaining functions agree on both first-letter restrictions.

Sort the current copy counts from ER1 as $x\ge y\ge z$, padding
with zeros, and put $S=x+y+z$. For each new residual choose one
incoming letter maximizing its sum. For the sorted new counts,
the largest one, the sum of the top two and the total are bounded
respectively by

$$
S,\qquad S+x,\qquad 2S-z.
$$

Each predecessor contributes at most once to a given row. In
two rows it can contribute twice only when the rows chose opposite
letters and it has the specified pair of successors. At most one
predecessor has that pair. In three rows there are at most two
pairs crossing between the rows choosing zero and those choosing
one, so at most two predecessors can contribute twice.

All three bounds are met by the sorted vector $(S,x,y)$. Moreover
each displayed bound is a nonnegative combination of old prefix
sums, since $2S-z=S+(x+y)$. Thus starting at $(1,0,0)$ and
iterating $(x,y,z)\mapsto(S,x,y)$ bounds all sorted prefix sums at
all times. With two states the same proof iterates
$(x,y)\mapsto(x+y,x)$.

## Attaining the bounds

For $k=2,3$ start at state 1. For the first $n-1$ ticks let zero
reset to 1 and one advance around the $k$-cycle. End with a
separate binary query. The last bit selects a coordinate of the
pair assigned to the current state. Give states 1, 2, 3 the pairs
$(0,1),(0,0),(1,1)$ respectively, omitting the third for $k=2$.
They remain distinguishable at every earlier time, since an
all-ones continuation up to the query permutes them. States not
yet reachable have count zero.

The reset contributes the entire sum to state 1 and the cycle
shifts each of the first $k-1$ counts forward. This realizes the
sorted recurrences exactly. At the final step the two output
counts sum to $S+x$ since the first state contributes twice and
all others once. This is also the upper bound for the final
two rows. We therefore have exact finite maxima for $k=2,3$.
The growth rates follow by comparing the initial positive terms
of the sum recurrences with constant multiples of $\phi^t$ or
$\tau^t$ and inducting.

For scale, ten bits and a single final answer give maxima of
144 states for $k=2$ and 423 for $k=3$. The four-state example
already requires at least 512.

## Next question

At width four the lower bound leaves one bit of slack. What
fraction of $2^n$ is the exact extremal reversible width for a
single Boolean output, and can extra ordinary states increase it?

The [ER9 review](ER9-review.md) gives the finite maxima at every
cap and the unrestricted ceiling $43/64$. A [forward check and
five-state follow-up](five.md) bound the remaining limiting
constant to 17 decimal places and prove strict nonattainment.

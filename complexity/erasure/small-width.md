# What can a reversible register do with just two states?

[ER51 in the index](../RESULTS.md#er51) · [Literature](../LITERATURE.md#reversibility-and-noise) · [Exact checks](check_small_width.py)

With one bit of memory, a reversible register can remember one
uniformly chosen input bit and guess at all other times. **This
is optimal.** An unrestricted encoder of the whole word can do
much better with a one-bit message, even if the decoder never sees
any other input bits. The distinction persists with free shared
randomness on both sides.

## The comparison

Use the [free random program](order.md) model for $n$ binary ticks.
The program is drawn independently of the input. For each program,
time and input bit the update must be injective. The program
specifies the initial state and readouts. Its description is free.
A reader asks for the latest bit at any fixed tick. Let $b(n,W)$
be the best guaranteed **bias**, twice the success probability
minus one, over every fixed prefix and tick, with at most $W$
states including garbage. Time is public.

**ER51.** For integers $W\ge2$, $n,k\ge1$,

$$
\frac{W-1}{n+k-1}\left(1-\frac{2W(W+1)}{3k}\right)
\le b(n,W)\le\min\{1,(W-1)/n\}.
$$

In particular $b(n,2)=1/n$ exactly by the random tick strategy.
At the chosen tick use XOR with the input, starting at zero.
Use identity at all other ticks and a fair random guess outside
the chosen tick. For $2\le W=o(\sqrt n)$ we have
$b(n,W)\sim(W-1)/n$ by taking $k=\lceil W\sqrt n\rceil$.
Width one gives zero bias.

The [large-memory result](quota.md) fixes the error strictly below
one half while $n$ grows. Its constants depend on that error. ER51
lets the success probability approach chance and fixes the number
of **states**, or grows it slowly.

## Where the upper bound comes from

Fix the program and feed it uniform independent bits. Pad each
layer to $W$ states and extend each partial injection to a
permutation. If the state law before one tick is $p$, the two
conditional next laws $a,b$ are permutations of $p$. The new law
is $q=(a+b)/2$. The best bias on this tick is the total variation
$\|a-b\|_1/2$ by choosing the more likely bit at each state.

Write $D(p)=\sum_{i<j}|p_i-p_j|$. The key inequality is

$$
D(p)-D(q)\ge \|a-b\|_1/2.
$$

This is the binary permutation case of the weight argument of
[Braverman, Rao, Raz and Yehudayoff, Lemma 4](https://www.math.ias.edu/files/Braverman_Rao_Raz_Yehudayoff.pdf#page=6).
Reverse the layered graph, using the indicator of the original
start state as the final value. The backward evaluation values
are then precisely the forward probabilities. The two edge
weights at state $i$ sum to $|a_i-b_i|$. Their pebble game
also gives the idea of averaging neighbors.

Here is a direct verification. In $(D(a)+D(b))/2-D(q)$ each
pair contributes zero unless its order reverses, in which case
it contributes the smaller of the two distances. At height $u$,
let $r(u)$ count indices with $a_i>u\ge b_i$. Equally many have
$b_j>u\ge a_j$. Each of the $r(u)^2$ pairs switches order. The
length of heights counted for this pair is at most the smaller
distance. Integrate to obtain a lower bound of
$\int r^2\ge\int r=\|a-b\|_1/2$.

Initially $D=W-1$ and it remains nonnegative. Sum over time and
average over programs. A guarantee for every prefix implies
the same bias under this uniform test at every time.

## Making the gain available at every tick

Start with $p=(1,0,\ldots,0)$ in decreasing order. For $k$ ticks
independently choose one of the two matchings of the path on
$1,\ldots,W$ given by odd or even left endpoints, with equal
probability. On zero do nothing. On one swap each matched pair.
Read out the more likely bit given the new state and the matching.

Conditioned on the matching schedule, uniform inputs average
each matched pair. The law remains sorted. The bias is the sum
of the differences within matched pairs, exactly the drop of
$D$ since other pairs contribute the same total. Thus the
expected sum of biases is $W-1-\mathbb E D(p_k)$.

To bound the remainder, take $v_W=0$ and
$v_i-v_{i+1}=i(W-i)$. Averaging the two matchings gives

$$
\mathbb E[v\cdot(p-q)\mid p]
=\tfrac14\sum_{i<W}i(W-i)(p_i-p_{i+1})
=\tfrac14 D(p).
$$

The second equality counts pairs separated by each gap. Summing
and using monotonicity gives
$k\mathbb E D(p_k)\le 4v_1=2W(W-1)(W+1)/3$.

There are two remaining quantifiers. To cover **every word**,
XOR each input with its own independent fair program bit and
undo that mask on readout. Use the decoder designed for uniform
inputs, ignoring the masks except for these two operations.
To cover **every tick**, place the length-$k$ run with a start
uniform on $2-k,\ldots,n$. Simulate any portion preceding tick
one on independent fair bits when choosing the initial state.
Ignore any portion after tick $n$. Outside the run use identity
and fair guesses. Each real tick sees each internal position
exactly once among the $n+k-1$ starts. This proves the lower bound.

## How much is lost by reading a source code as a register?

Given a final state and the true bits strictly **after** tick $t$,
we can undo those updates and read the guess at $t$. In reverse
time this is [source coding with feed-forward](https://www.eecs.umich.edu/techreports/systems/cspl/cspl-351.pdf#page=1).
The decoder learns earlier true symbols in its decoding order.

Allow an arbitrary one-bit encoder of the full word. With free
shared randomness the optimal guaranteed bias, even with this
decoder information, is

$$
\mathbb E|X_1+\cdots+X_n|/n\sim\sqrt{2/(\pi n)}
$$

for independent fair signs $X_i$. Without the extra information
this is the classical [shared-randomness random access code](https://arxiv.org/abs/0810.2937).
Send the majority of independently masked signs with fair ties,
then unmask the requested prediction. Symmetry gives the same
bias everywhere.

For the converse fix all randomness. In decoding order let
$a_i,b_i\in\{-1,1\}$ be the predictions for the two messages.
They may depend on preceding true signs. The total signed score
is bounded by the larger of $\sum a_i X_i$ and $\sum b_i X_i$.
Each sum has mean zero, so the expected maximum is
$\mathbb E|\sum (a_i-b_i)X_i/2|$. Each coefficient is predictable
and belongs to $\{-1,0,1\}$. Skipping a step cannot improve the
expected final absolute value. Indeed with $j$ steps remaining
the ordinary walk value $V_j(x)=\mathbb E|x+X_1+\cdots+X_j|$
is convex, so $V_{j-1}(x)\le V_j(x)$. Backward induction gives
the bound, and the asymptotic follows by Stirling's formula.

At $n=3$ the two success probabilities are $2/3$ and $3/4$.
The extra decoder information cannot explain the gap. It comes
from requiring that the message be maintained reversibly at
every prefix. Compare [TM1](../complexity-field-test/promise/timing.md),
which changes compatibility across cuts by restricting the inputs
instead.

This is a comparison and proof draft. The weight inequality and
ordinary majority code have prior sources. The conversion to a
uniform guarantee at small width is the part to check separately.
[ER52](threshold.md) gives the sharp leading term above the
transition. The constant at $W\sim a\sqrt n$ remains open.

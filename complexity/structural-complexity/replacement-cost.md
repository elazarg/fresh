# How much can one substitution cost?

The [online test](online.md) gives an integer $\Delta(A,B)$.
This is the worst increase caused by replacing A with B.
[One Boolean result](boolean-test.md) suffices to witness it.
Here are two concrete computations and a composition law.

## DT14 · A single bit realizes the maximum

Take [the residue example](partial-return.md#a-trit-hidden-in-a-binary-word).
The answer $y$ is the weight of an $n$-bit word modulo three.
There is also a second $n$-bit word. Both devices read individual
bits of either word. A alone may ask for the bit $q$ equal to
$y$ at 0 and 1 and to the second word's parity at 2. Write B
for the ordinary device. Every fixed nonconstant function of
$y$ costs exactly $n$ queries on both.

Give the client an independent address $j\in\{0,1,2,3\}$.
A test of equality to any single address costs $n$. Use separate
blocks of $n$ bits with the indicated parities to implement
these tests by [unit probes](returning.md#unit-probes-suffice).
All compatible sharings are allowed. The requested bit is

| $j$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Output | $[y=0]$ | $[y=1]$ | 0 | 1 |

The optimal costs are

$$
D_A=2n+1,\qquad D_B=3n.
$$

A asks for $q$, then tests $j=q$. On yes it can read the
first word to settle the predicate. On no it need only test
$j=3$, since the other variable predicate must be false.
B can test $j=0$ and $j=1$ in turn, reading the first word
after either yes, or testing $j=3$ after two negative replies.

For the lower bound reply as on two all-zero words and give
negative answers to the first two distinct address tests.
These replies have common completions. On the zero words the
output row has two zeros and two ones, so even with both
words known a single negative address test is insufficient.
After exactly two negative tests at least one device probe
is necessary. Indeed the two remaining columns either are
opposite constants or include a nonconstant column. Thus A
pays at least $2n+1$, including the possibility of three tests.

For B, as long as any first-word bit remains unread, both
0 and 1 remain possible residues on this path. The two
remaining columns still cannot give a common fixed answer.
Thus B pays another $n$ or performs a third address test.
The argument works with arbitrary interleaving.

This difference of $n-1$ is maximal. To simulate A on B
use ordinary probes until the flag is requested. If a flag
is needed, read all remaining first-word bits, then answer
the flag by $y$ for $y=0,1$. At $y=2$ choose the parity of a
completion of the second word consistent with everything
read so far. Retain that completion for any later questions.
The first flag replaces one probe by at most $n$, so the
overhead never exceeds $n-1$. Therefore
$\Delta(A,B)=n-1$ and $\Delta(B,A)=0$.

### The price of losing a preview

In [DT9](returning.md) the cost gap was $h-1$. It too is
maximal in the weighted model. If the preview is requested
before the partial read, spend $h$ to obtain the partial
reply, which includes the preview. Keep it for later.
If already obtained, use the preview for free. This gives
$\Delta(A,B)=h-1$. The conclusion holds for the unit-probe
implementations as well. For any fixed client one can replace
the share blocks by weighted probes using the zero-until-last
simulation in both costs separately.

## DT15 · Additivity and cancellation

Write $A_1\otimes A_2$ for independent inputs with separate
menus, joint answer $(y_1,y_2)$, and a free choice of which
device to query next. Then

$$
\boxed{\Delta(A_1\otimes A_2,B_1\otimes B_2)
 =\Delta(A_1,B_1)+\Delta(A_2,B_2).}
$$

For the upper bound run the two online simulators separately.
Each answer has a compatible history in each factor, so the
pair has a compatible joint history. The two outstanding bills
sum, regardless of the order in which the probes arrived.

For the lower bound use independent external inputs for the
two [Boolean witnesses](boolean-test.md) and request the XOR
of the two result bits. For exact worst-case queries its cost
is the sum of the two optima. To check this, after any history
the possible inputs still form a product. A fixed XOR forces
each bit to be fixed separately. In either component the
adversary can answer a probe so that the remaining optimum
in that component drops by at most one, by the minimax
recursion. Apply this to the sum. Sequential evaluation gives
the other inequality. Subtracting the two costs proves the
formula. This uses the deterministic direct-sum principle,
also studied by [Jain, Klauck and Santha](https://arxiv.org/abs/1004.0105).

In particular

* An unchanged independent component cancels from the comparison
  because $\Delta(H,H)=0$.
* Replacing $k$ independent copies has exactly $k$ times the
  worst extra cost. No joint strategy can reduce that worst case.
* Equivalence up to a constant additive cost independent of
  the number of copies is exactly zero credit in both directions.

The qualifier **worst** matters. A particular computation can
often ignore a changed component entirely. Shared hidden inputs,
joint probes, bounded-error algorithms and time spent computing
the probe strategy are outside this theorem.

[Finite checks](check_online.py) evaluate the online game and
the Boolean example directly, and check additivity on small
products.

## DT17 · Two unrestricted parities

In DT14 the four address tests carry a promise. Exactly one
test is positive. Here is the same sharp gap on a full binary
cube. Let $u,v$ be parities of two independent $n$-bit blocks,
read by individual coordinates. Use the same devices as in
DT14 and request

| Residue $y$ | Required bit |
|---|---|
| 0 | $u\Rightarrow v$ |
| 1 | $v\Rightarrow u$ |
| 2 | $u\land v$ |

A asks for the flag. At flag zero start with $u$. On one
return $v$, since both possible functions then agree. On
zero determine $y$ from the first word and return $[y=0]$.
At flag one exchange $u,v$ and the roles of residues 0 and 1.
This costs at most $2n+1$.

For B use the [weighted parity reduction](online.md#the-external-input).
Answer the first $n-1$ distinct first-word reads by zero.
If B completes the first word before reading either parity,
finish with zero. The implication still needs both parities
in the worst case.

Otherwise answer the first parity read by one. If that was
$u$, the remaining function on residues 0 and 1 is respectively
$v$ and the constant one. If that was $v$, it is respectively
the constant one and $u$. Both residues remain possible until
the last first-word read. If B asks for the other parity
before that read, answer zero, forcing it to distinguish the
two residues. If B completes the word first, choose the
residue requiring the remaining parity. Either way it pays
$3n$. Reading everything relevant attains that bound.

The simulation in DT14 gives $D_A\ge D_B-(n-1)=2n+1$.
Thus two independent parities and a unique output bit expose
the maximum. [DT18](unrestricted.md) gives a general reduction
with a larger external input.

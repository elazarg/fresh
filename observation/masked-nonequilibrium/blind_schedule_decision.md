# Exact reversal-blind schedule existence is undecidable

An input consists of a finite strictly positive rational Markov kernel
with `P²=Π`, where `Π` resets uniformly, and named binary sign sensors.
Distinguish two endpoint sensors `s,e` from the finite interior alphabet
`A`. Start in stationarity. The question is whether **some nonempty**
`w ∈ A⁺` makes the entire readout law under the fixed schedule `s w e`
equal for the forward and stationary time-reversed chains. The decision
problem is undecidable, even for the kernels and sensors produced by the
[marked schedule construction](schedule_language.md). All proper readout
marginals in that construction are independent fair signs.

Given a Post correspondence instance with tiles `(u_i,v_i)`, use one
interior sensor label per tile. The tile strings can be taken over two
symbols. Encode those symbols by nonzero ternary digits 1 and 2. Write
`c(u)` for the resulting base-three integer, with `c(empty)=0`. The code
is injective, since there are no leading zeros, and
`c(uv)=3^|v| c(u)+c(v)`. For each tile `i`, define the integer matrix
```
      [ 3^|u_i|       0      0 ]
M_i = [    0       3^|v_i|   0 ].
      [  c(u_i)     c(v_i)   1 ]
```
Multiplication on the right transforms the row `(x,y,1)` to the two
updated codes and a final 1. Thus with `α=(0,0,1)` and
`β=(1,-1,0)ᵀ`, the number `f(w)=α M_{i_1}···M_{i_k} β` is zero
exactly when the two concatenations for `w=i_1···i_k` coincide.
The correspondence instance has a solution if and only if this
happens for some nonempty `w`.

Apply the marked schedule construction to these rational data.
Its transition entries are strictly positive after choosing a rational
scaling `τ` small enough, and all the construction steps are effective.
For a schedule `s w e` of interior length `k`, the forward likelihood
against independent uniform signs has a single extra term
```
[τ^(k+1) f(w) / 5^(k+2)] product of all k+2 observed signs.
```
The reversed kernel gives independent uniform signs on that schedule.
Indeed, under forward dynamics the reversed schedule begins with `e`
and ends with `s`, so no perturbation run can match ordered guards.
Under the forward schedule the guards are unique, so every surviving
nonempty perturbation run fills the entire window. The full observed
laws coincide exactly when the displayed coefficient is zero.
This reduces Post correspondence to reversal-blind schedule existence.
The nonempty restriction matters because the affine encoding gives a
zero coefficient to the empty interior. Allowing completely unmarked
schedules would also introduce trivial blind experiments.

The reduction also works with two interior sensors across all instances.
Give each tile a distinct fixed-length binary code of length at least one,
and call the set of codes `C`. Replace the tile matrices by binary
transfer matrices with a buffer for proper prefixes of codes. Each buffer
state carries a copy of the three-dimensional row. Reading a bit extends
the prefix with the identity matrix, or, on completing a valid tile code,
applies its matrix and returns to the empty buffer. Invalid extensions
give zero, and the output reads only the empty buffer. Hence this part
returns the original coefficient on complete code sequences and zero on
malformed or unfinished inputs. Add the indicator of the regular
language `{0,1}* ∖ C⁺`, using a separate finite automaton and direct sum of
the two representations. That indicator is one on all malformed inputs,
unfinished inputs, and the empty word. The total coefficient vanishes
exactly on nonempty valid encodings of correspondence solutions.
Applying the same marked construction now uses four sensors in total.
The hidden state count and rational matrix entries may depend on the
instance. The schedule likelihood uses `K^(k+2)` in place of
`5^(k+2)`, with `K` equal to two plus the resulting transfer dimension.

A given finite schedule can be tested with exact rational arithmetic
by multiplying transition matrices and sign emission filters for
each possible readout. The undecidability concerns the existential
quantifier over all nonempty interiors for a variable input kernel, even with a fixed sensor alphabet. In particular, enumerating schedules finds a witness
if one exists without giving a general termination guarantee otherwise.
The [unary case](schedule_language.md#unary-schedules-and-the-skolem-problem)
is separate.

The encoding of Post correspondence as the zero set of an integer
weighted series is classical. Kostolányi records the construction and
its earlier attributions, and Rote discusses the related use of
correspondence encodings in probabilistic automata. The additional
step here is to transfer the exact zero test to full observed-law
equality under stationary reversal of one positive, two-step-reset
chain. [Post, A Variant of a Recursively Unsolvable Problem](https://doi.org/10.1090/S0002-9904-1946-08555-9),
[Kostolányi, On Some Decidability Questions Concerning Supports of
Rational Series](https://www.sciencedirect.com/science/article/abs/pii/S0020019022000473),
[Rote, Probabilistic Finite Automaton Emptiness Is Undecidable for a
Fixed Automaton](https://drops.dagstuhl.de/storage/00lipics/lipics-vol345-mfcs2025/html/LIPIcs.MFCS.2025.86/LIPIcs.MFCS.2025.86.html)

Run the affine encoding and binary buffer checks with
`python3 observation/masked-nonequilibrium/blind_schedule_decision_check.py`.

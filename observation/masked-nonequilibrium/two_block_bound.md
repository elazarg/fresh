# A fixed-alphabet bound for two-block sensor realizations

Let `U_t` be an iid sequence with law `μ`. Sensor `a` emits
`f_a(U_t,U_{t+1}) ∈ {-1,1}` when read at time `t`, with the same
function at every time. Suppose every nonempty fixed schedule of
length strictly less than `n` has zero sign-product expectation, for
`n ≥ 2`.
For a schedule `w` of length `n`, write `n_a` for its number of
occurrences of sensor `a`. Then
```
|E(product of the n signs)| ≤ product_{a:n_a>0} n_a^(-n_a/2)
                              ≤ (q/n)^(n/2),
```
where `q` is the number of available sensors. In particular the
first possible sign-product witness tends to zero for two fixed
sensors, regardless of the size of the iid hidden alphabet.

For an iid equilibrium comparison, all shorter fixed schedules being
independent fair signs implies the hypothesis. The two-block output
is one-dependent, so a strict marginal of an `n`-step experiment
splits into independent contiguous read blocks, each shorter than
`n`. All strict marginals are therefore uniform. If the parity
bias is `b`, Fourier inversion on the binary cube gives the full
law `2^(-n)(1 + b product_t z_t)`. Its total variation distance
from iid equilibrium is `|b|/2`. The bound hence applies to that
distance at first detection.

## Operator proof

On the real Hilbert space `L²(μ)`, use the transfer operators
```
(A_a g)(u) = integral f_a(u,v) g(v) dμ(v).
```
They have Hilbert–Schmidt norm one, since the squared kernel has
integral one. Integrating out the iid hidden variables gives the
word bias as `<e,A_{a_1} ... A_{a_n}e>`, where `e=1` has norm one.

More generally, let any finite family `A_a` of Hilbert–Schmidt
operators and unit vector `e` have all these shorter word coefficients
zero. For `1 ≤ k < n`, put
```
W_0 = {0}
W_k = span{A_v e : 1 ≤ |v| ≤ k}
E_0 = span{e}
E_k = W_k orthogonal-complement W_(k-1) inside W_k.
```
All the `E_k` are mutually orthogonal, including `E_0` by the
shorter-word assumption. Each `A_a` maps `W_k` into `W_(k+1)`
and `E_0` into `W_1`.

Apply the letters of a witness from right to left. After the first
`k` operations, the vector lies in `W_k`. Its component in
`W_(k-1)` can make no contribution after the remaining `n-k`
operators and the final inner product against `e`. It is a linear
combination of vectors of the form `A_v e` with `|v| ≤ k-1`,
and completing the witness would give a word of length at most
`n-1`. Thus at each step through `n-1` we may project onto
`E_k`. This remains true after inserting earlier projections
because each intermediate vector still belongs to its `W_k`.
At the final step project onto `E_0`. The only contributing blocks
are therefore those along
```
E_0 → E_1 → ... → E_(n-1) → E_0.
```
For a fixed label `a`, the blocks used along this path are matrix
blocks between distinct pairs of orthogonal subspaces. Their squared
Hilbert–Schmidt norms sum to at most `||A_a||_HS²`. The absolute
word bias is at most the product of their operator norms, each no
greater than its Hilbert–Schmidt norm. Applying the arithmetic–geometric
mean inequality separately to the `n_a` blocks of each label gives
```
|b| ≤ product_{a:n_a>0} (||A_a||_HS / sqrt(n_a))^n_a.
```
For the final alphabet-wide bound, convexity of `x log(x)` gives
`sum_a n_a log(n_a) ≥ n log(n/q)`, allowing zero counts.

The occurrence bound is sharp for the abstract Hilbert–Schmidt class,
including a two-label alphabet. Use an orthonormal basis
`e_0,...,e_(n-1)` and a directed cycle through the basis. Assign its
successive arcs the desired labels in the order in which operators are
applied. Operator `A_a` is the sum of the corresponding rank-one
arc matrices with coefficient `1/sqrt(n_a)`. Every shorter nonempty
word coefficient vanishes and the designated word attains equality.
These matrices need only have Hilbert–Schmidt norm one. Equality for
binary-valued sensor kernels with two keys remains unverified.

## Scope and prior work

This is a limitation of iid two-block realizations. A chain satisfying
`P²=Π` in stationarity is one-dependent, and such finite Markov chains
can fail to be iid two-block factors. The general implication from
one-dependence to a two-block representation therefore cannot be used
to extend the bound. The proof would still apply to any realization
of the same parity word series with uniformly bounded Hilbert–Schmidt
transfer operators. [Aaronson, Gilat, and Keane, On the Structure of
1-Dependent Markov Chains](https://cris.tau.ac.il/en/publications/on-the-structure-of-1-dependent-markov-chains-2/)
This limitation persists for strictly positive transition matrices.
Matúš gives a five-state one-dependent Markov sequence that has all
cylinder probabilities positive and lacks a two-block representation.
[Matúš, On Two-Block-Factor Sequences and One-Dependence](https://doi.org/10.1090/S0002-9939-96-03094-8)

Reachable subspaces of word products are standard in probabilistic
automata. The quantitative estimate here uses orthogonal grades and
a norm budget across repeated occurrences of a label. A targeted
search located the standard antecedents but did not establish
priority for the estimate. [Tzeng, A Polynomial-Time Algorithm for
the Equivalence of Probabilistic Automata](https://doi.org/10.1137/0221017)

Run the finite checks with
`python3 observation/masked-nonequilibrium/two_block_bound_check.py`.

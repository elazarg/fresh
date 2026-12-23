# Repricing the nine-part construction

**Conditional result.** Under the scheduling, separation and counting
assumptions of the [Pulikkoonattu–Shivaram nine-part construction](https://github.com/geekymode/shannon_capacity_graph_c7/tree/9fadb5431e7f6c7c2dd18822957c49e831f34cfd/matching-ternary),

$$
    \Theta(C_7)>3.258852543150110448 .
$$

The increase over their trial rate $3.25885254315$ is
$1.10448\cdot10^{-13}$. The construction uses
[Champagne's trial 60](https://github.com/champagnej/c7-matching-9a/tree/4d24d54fd516d5933cc6542ef3dc0b7bf4b2451c/v14)
and [Abdul-Hadi's matching framework](https://github.com/nazeeh111/open-mathematics/tree/0a939e165ae0679b2c36bb6efc2550636bdbe60f/problems/40-shannon-capacity-c7/matching).
The [bounds tracker](https://teorth.github.io/optimizationproblems/constants/9a.html)
flags the underlying matching argument for review. The computation
here checks finite arithmetic. It does not resolve that review.

## Where the extra digits come from

Keep all 41 packings, policies, prices and starting multipliers. Change
the trial rate $t$ and recompute both the integer word weights at
$t^{-5}$ and the correction imposing exact balance. A trial of
$3.258852543150092$ still passes the original test on every signature.
A further increase uses the frequencies of the signatures.

In the notation of the
[integer certificate](https://github.com/nazeeh111/open-mathematics/blob/0a939e165ae0679b2c36bb6efc2550636bdbe60f/problems/40-shannon-capacity-c7/matching/integer.tex),
let $V_\sigma$ be the sum of the local numerators for signature
$\sigma$, $C_\sigma$ its positive integer multiplier, $G=10^{45}$,
$Z=\sum_\sigma C_\sigma V_\sigma$, and $\lambda_\sigma=C_\sigma V_\sigma/Z$.
For a type $s=(k,a)$ let $B_s$ be its total supply, counting
occurrences with multiplicity and weight $C_\sigma V_\sigma$.
Write $B_k=B_{(k,0)}+B_{(k,1)}$ and let $x_s$ denote the rational price.
Define

$$
  R_\sigma=\frac{Z}{C_\sigma G^6}
        \prod_{s=(k,a)\in\sigma}\frac{B_s}{B_k x_s}.
$$

The essential observation is the identity just before the common
lower bound on $AB$ in
[the counting proof](https://github.com/nazeeh111/open-mathematics/blob/0a939e165ae0679b2c36bb6efc2550636bdbe60f/problems/40-shannon-capacity-c7/matching/count.tex).
The product of the local completion factor and the role matching
factor satisfies

$$
    \log(AB)=\sum_\sigma\lambda_\sigma\log R_\sigma.
$$

Here $U_\sigma=V_\sigma/G^6$ in the lower estimate, so
$U_\sigma/\lambda_\sigma=Z/(C_\sigma G^6)$. The balanced counts
cancel the artificial prices exactly. The same identity applies to
the expanded table provided its scheduling assumptions hold.
It is sufficient that this average be positive. In particular, even
at a leaf the proof uses only $B\le|\Sigma|$, and therefore
$A\ge AB/|\Sigma|$. No individual gain bound is needed there.

For clarity, take any $0<\gamma<\log(AB)$. In the end-effects
estimate one can replace $\log\rho$ by $\gamma$. For fixed positive
$\gamma$ first choose the batch parameters $L,R$ large enough that
the per-copy loss $D(L,R)<\gamma/2$. The 36 pools only change the
constants in terms tending to zero. Then take the height large
enough to cover the root and leaf charges. Finally take $N$ through
multiples of $Z$ so the logarithmic multinomial losses are negligible
compared to $S=NF^h$, where $F=LR$. These choices give a finite
partial code with weight above one at $t$. Filling the free positions
recursively as in the conversion lemma gives $\Theta(C_7)>t$.
This uses the existence argument and does not reuse the numerical
end-effect estimates for a larger minimum margin.

## Exact sign test

At $t=3.258852543150110448$, **12 of the 1,045 signatures have
negative margins**. The minimum relative margin rounded down in
units of $10^{-35}$ is $-94292393995565820328837$.
Use $\log r\ge1-1/r$ for all $r>0$. With $Q=10^{35}$ the checker
computes the following integer using downward division throughout.

$$
 \left\lfloor
 \frac{\sum_\sigma C_\sigma V_\sigma
    \left\lfloor Q(1-1/R_\sigma)\right\rfloor}{Z}
 \right\rfloor
 =1035679169419817953.
$$

Thus $\log(AB)>10^{-17}$ without a floating-point logarithm.
[rate.py](rate.py) also verifies all 72 exact supply and demand
equalities, positivity, and the bound on the total number of marks.

## Reproduction

Use Python 3.11 or later with assertions enabled, the pinned sources
above and the prerequisites in the nine-part repository. The optional
Python package `gmpy2` speeds up the exact linear solve. No Lean build
is required for this calculation.

From the root of this repository, set `T` to the prepared nine-part
source directory containing `replay.sh`. The following runs its setup
through the pinned base patches and C compilation, then calls the
weighted checker in the resulting working directory. Only use a
trusted copy of the pinned script. The temporary source checkout
is discarded by its exit trap.

~~~sh
export RATE="$PWD/complexity/seven-cycle/rate.py"
cd "$T"
{
    sed '/^if python3 -c /,$d' replay.sh
    echo 'python3 -Bu "$RATE" "$E"'
} | sh -s
~~~

The setup script obtains its own directory from `$0`. Run the
pipeline from inside `$T` so that this resolves correctly.
The checker can also be run directly from the patched `anc` directory
with the prepared trial directory as its only argument. It leaves
the original schedule file unchanged.

For a second, smaller increase with the original minimum-gain test,
insert the following in a scratch copy of the nine-part replay
immediately after running `refit.py`. Run through the three Python
calculations, stopping before copying the outputs and invoking Lean.

~~~sh
sed -i 's/3258852543150000000000000000000/3258852543150092000000000000000/' "$E/schedule.json"
~~~

The three checks gave the same total checksum and the minimum gain
floor $101861302250695741887901>10^{23}$. This is the result for
$3.258852543150092$ only. At the larger trial the weighted calculation
uses the upstream local tables and balance solver. As a cross-check,
the separate blockwise expansion through the computation of the
table, before the minimum-gain test, produced the identical
1,045 rows. The checker uses bit sets in place of the nested loops
in the private product comparison. Bit $j$ records separation from
row $j$. For an external product rule a row separates from every
expansion if at least one of the two children separates from all
its expansions. Intersect over all rules for the external label.
No end-to-end Lean proof was performed.

| Quantity | SHA-256 |
|---|---|
| Smaller trial, hexadecimal total | `5aa51e785f8e5a91ee95e36a79975f42cd3c1de8d1c08d179f2d4291a2061e9b` |
| Larger trial, hexadecimal total | `ab540e407b1d04216505f4aca055ec553102b37a3a105b6eb77d45d6a07a2a43` |
| Larger trial, normalized table as in `rate.py` | `bbf76bf7803fbe5c5d6df457749c7571645f37dc43196471bc4d51510e0b9630` |

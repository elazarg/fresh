# Independent audit of the C7 Ptolemy certificate

1 December 2026. This audit covers the finite reduction in `c7_ptolemy_bound.md` and its exact-arithmetic certificate. It does not independently verify the external tensor-spectrum or curvature theorems and does not establish literature priority.

## Result

No validity objection was found to the stated conditional consequence

\[
\Gamma_F(C_7)\leq 49/8-2^{-17}.
\]

The argument applies to the original, potentially asymmetric price matrix. It does not average price matrices or assume that Ptolemy is preserved by averaging.

## Checks performed

- Read the entire research note and verification script.
- Independently formed the linear equality system from fourteen tight triangle inequalities and seven row sums. Exact linear algebra gives rank 20 on the 21 pair coordinates, and its full solution is the stated one-parameter circulant family: distance-one entries `7/8`, distance-two entries `b`, and distance-three entries `7/8-b`.
- Checked the near-equality argument rather than only the exact optimizer: total triangle slack is at most `4 delta`, the all-one copositive quadratic slack is at most `8 delta`, and copositivity on `1+t e_i` gives each row-sum error at most `sqrt(2 delta)`.
- Ran `verify_graph_results.py` successfully. Its exact inverse has determinant `-4`, maximum row-error coefficient norm `39/4`, and maximum slack coefficient norm `32`. At `delta=2^-17` these yield `epsilon=5/128`.
- Checked both triangle inequalities used to constrain `b`, giving `17/64 <= b <= 127/256` at that epsilon. The reference and actual factors appearing in the Ptolemy comparison lie in `[0,1]`.
- Checked the ordered quadruple `(0,2,6,3)`, the reference deficit `a*b`, the `5 epsilon` perturbation bound (one factor is exact), and the remaining positive margin `19/512`.

Nonnegativity of prices comes from the pseudometric assumption; the pair-vector copositivity test supplies the upper bound `P_ij <= 1`. This is only a wording distinction in the note, not a missing hypothesis.

## External premise checked at statement level

[Anand, The Asymptotic Rank of the Five-Cycle Tensor, Theorem 2.3](https://arxiv.org/html/2611.36285v1) explicitly states that **every** spectral wire-price pseudometric embeds isometrically in a CAT(0) space after zero-distance identifications. The price is the ordinary distance `P_ij=log_2 phi(E_ij(2))`, not its square or square root. The adjacent Theorem 2.2 supplies the copositive constraint.

The original [OpenAI curvature source](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex) was also read through its curvature theorem. It states that every spectral space embeds, preserving prices, into a complete geodesic CAT(0) spectral space. The underlying proof was not audited. Ordinary-distance Ptolemy is the relevant standard CAT(0) consequence.

Thus the finite certificate proves the claimed strict improvement if the quoted external statements hold. The retained decrement `2^-17` is deliberately conservative; this audit makes no claim about the optimum obtainable from Ptolemy or the full CAT(0) constraints.

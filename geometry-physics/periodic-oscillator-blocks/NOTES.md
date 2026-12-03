# Equal local switching statistics can conceal a Floquet instability

Two periodic drives of the same scalar oscillator can have identical
cyclic block counts through any specified order, even when one gives
bounded motion and the other has a positive amplitude growth exponent
bounded away from zero in physical time. The two available frequencies
and their slot durations are fixed across all orders.

Take unit mass and solve `x'' + ω(t)^2 x = 0`, with time in seconds and
angular frequencies `1` and `3` radians per second. One slot of mode
`A` has frequency 1 and duration `π/4` seconds. One slot of mode `B`
has frequency 3 and duration `π/6` seconds. Their evolution matrices
on the column `(x,x')ᵀ` are
```
A = (1/√2) [ 1  1 ]      B = [ 0   1/3 ] .
           [-1  1 ]          [-3    0  ]
```
In what follows words are listed in matrix multiplication order, so
the chronological drive reads the displayed word from right to left.
Reversing both full words preserves equality of cyclic block counts.

## Two reorderings using the same slots

Set `H=AB`, `C=A²`, and `G=C H C⁻¹`. All inverses can be written
with positive letters since `A⁸=B⁴=I`. Use these five blocks, with one
particular literal spelling for each:
```
A
H^m      = (AB)^m
G^m      = (A² AB A⁶)^m
H^(-m)   = (B³ A⁷)^m
G^(-m)   = (A² B³ A⁷ A⁶)^m
```
For a required block order `k≥1`, insert the spacer
`S=A^(8 ceil(k/8))` after each of the five blocks, including the last.
The spacer has identity evolution. Compare
```
A S H^m S H^(-m) S G^m S G^(-m) S
A S H^m S G^m    S H^(-m) S G^(-m) S .
```
The words have the same cyclic counts for every block of at most `k`
letters. A window that touches any of the five blocks cannot touch
another across a spacer. Its letters are determined by the block it
touches, its position relative to that block, and the common spacer
letter. The other windows are all within spacers. Counting the first
kind by block and the second kind by spacer proves equality. The words
also have the same total duration and time fraction in each mode.

## One bounded drive and a uniform growth gap

The first monodromy is exactly `A`, a rotation. Repetition keeps its
powers bounded. Moving the starting phase conjugates the monodromy
by an invertible partial-period evolution, and evolutions within a
period are bounded. The equation is therefore Lyapunov stable for
every starting phase of this periodic drive. The bounds may depend
on the particular drive.

The second monodromy is `A H^m G^m H^(-m) G^(-m)`. The matrix
`C=[0,1;-1,0]` has the property `C D C⁻¹=D^(-T)` for every real
two-by-two matrix `D` of determinant one. Thus with `D=H^m`,
```
H^m G^m H^(-m) G^(-m) = (D D^(-T)) (D D^(-T))ᵀ .
```
This matrix is symmetric. Since `A=(I+C)/√2` and the trace of a
skew-symmetric times a symmetric matrix is zero, the unstable trace is
`||D D^(-T)||_F² / √2`.

The trace of `H` is `-10/(3√2)`, so its eigenvalues are real and
distinct with magnitudes `λ>1` and `1/λ`. Write `U,V` for the
associated spectral projections, with `U+V=I`. The leading term
in `D D^(-T)` is `λ^(2m) U Vᵀ`, and the other terms stay bounded.
The leading matrix is nonzero. Otherwise `U=UUᵀ` would make `U`
symmetric, which would make `H` symmetric by its spectral
decomposition. The displayed matrices give nonsymmetric `H`.
Consequently the second trace is positive and asymptotic to
`λ^(4m) ||U Vᵀ||_F²/√2`. It exceeds two for large `m`, and its
spectral radius satisfies `log ρ = 4m log λ + O(1)`.

The common physical duration is
```
T_(k,m) = (32m + 1 + 40 ceil(k/8)) (π/4) + 8m (π/6) .
```
For each fixed `k`, letting `m` grow makes the unstable
amplitude exponent `(log ρ)/T_(k,m)` tend to
`3 log(λ)/(7π) ≈ 0.08035 per second`. Thus for every `k` one can
choose `m` large enough to obtain an exponent at least half that
fixed positive value while the other drive stays bounded.
For example, `k=m=1` has period `(235/12)π` seconds. The first
trace is `√2` and the second is approximately `29.3493`, giving
an amplitude exponent of about `0.0549 per second`.
A restoring term that is smooth, nonzero away from zero and identically
zero near zero makes the equation nonlinear while preserving the local
stability contrast. Near zero the stable solutions remain in the linear
region when started sufficiently close. Hyperbolic solutions on the
unstable side leave a fixed neighborhood from arbitrarily close starts.

## Equal short records of the imposed frequency

Choose initial time uniformly within each period. For any fixed
recording horizon `T`, choose `k≥2` so that
`T ≤ (k−1) min(π/4,π/6)`. Apart from endpoints of probability zero,
a record of the **imposed switching frequency** meets at most `k`
consecutive slots, since the slots strictly between its start and end
are traversed completely. Given the initial cyclic `k`-word and the
offset into its first slot, the frequency path on the recording window
is determined. The phase law is the sum over all occurrences of that
word, with Lebesgue measure on offsets in its first slot divided by the
common period. Matching block counts therefore give exactly the same
full frequency-record law. A record of the oscillator displacement
can distinguish the drives.

## PDF draw and alternatives

From `msc2020.pdf`, run `pdftotext -layout` and parse lines beginning
with a leaf code of two digits, one uppercase letter and two digits.
Group by the first two digits, sample eight sorted family labels with
`random.Random("msc2020-third-brine").sample(...,8)`, then use the same
generator to choose from sorted leaves within each family. Physical
PDF pages and corresponding short descriptions follow.

| Page | Code | Description |
|---|---|---|
| 115 | 44A40 | Calculus of Mikusiński and other operational calculi |
| 73 | 31B05 | Harmonic, subharmonic, superharmonic functions in higher dimensions |
| 142 | 54A20 | Convergence in general topology (sequences, filters, limits, convergence spaces, nets, etc.) |
| 182 | 70K28 | Parametric resonances for nonlinear problems in mechanics |
| 22 | 11H31 | Lattice packing and covering (number-theoretic aspects) |
| 205 | 85A05 | Galactic and stellar dynamics |
| 141 | 53C42 | Differential geometry of immersions (minimal, prescribed curvature, tight, etc.) |
| 194 | 78M31 | Monte Carlo methods applied to problems in optics and electromagnetic theory |

The useful connection was between parametric resonance and topology
induced by finite-window frequency statistics. The equal windows are
created by packing blocks behind identity spacers, a scheduling analogy
rather than a lattice packing result. A proposed application to stellar
stability would need a model linking this controlled oscillator to the
observed system, so the result stops at the oscillator.

A second branch asked whether inversion in a causal convolution algebra
is continuous under vague convergence. For `δ₀+μ` with a uniform positive
delay in `μ`, the local convolution inverse is the finite-on-compacts
Neumann series `Σ_j (−μ)^{*j}`. Under vague convergence of nonnegative
`μ` with the common delay, each term is continuous by product-measure
convergence on compact sets. This is a standard local Volterra argument.
A third branch tried to turn harmonic averages into Monte Carlo by
replacing a diffusion path with successive exits from inscribed spheres.
This is the established walk-on-spheres method. The attempt to extend it
to harmonic functions on immersed manifolds with ambient Euclidean
spheres leaves the intrinsic mean-value setting, so no extension is
claimed. [Mikusiński, Operational Calculus](https://shop.elsevier.com/books/operational-calculus/mikusinski/978-0-08-025071-7),
[Muller, On Discrete Operators Connected with the Dirichlet Problem](https://doi.org/10.1002/sapm195635189)

Fixed-frequency jumps and parametric amplification are classical.
Factor-count equivalence is also established in combinatorics on
words. Examples of discontinuity of Lyapunov exponents for
`SL(2,R)` cocycles are related, but here the oscillator's two matrices
are fixed, both drives are periodic, and the imposed records agree
exactly up to any selected horizon. Targeted searches did not establish
priority for that combination. [Janszky and Adam, Strong Squeezing by
Repeated Frequency Jumps](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.46.6091),
[Karhumäki, Saarela, and Zamboni, On a Generalization of Abelian Equivalence](https://arxiv.org/abs/1301.5104),
[Knill, The Upper Lyapunov Exponent of SL(2,R) Cocycles](https://abel.math.harvard.edu/~knill/offprints/lyapunovdiscontinuity.pdf).

Run the exact matrix and block-count checks with
`python3 geometry-physics/periodic-oscillator-blocks/check.py`.

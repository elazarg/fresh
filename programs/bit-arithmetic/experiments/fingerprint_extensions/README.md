# Four extensions of exact bit-vector fingerprints

The strongest new application in these experiments is functional equivalence of two Ascon round implementations. A separate extension to the arithmetic fingerprint diagnoses the exact width where a rewrite stops working. Splitting on a single low bit makes that diagnosis apply to 528 of 2,195 previously recorded width-sensitive candidates. The three-variable Ruler benchmark gives a weaker case for expanding the existing upstream patch.

## Width diagnosis

Use the same fixed integer literals at every width. At a certified input, evaluate the integer difference between the expressions. The smallest number of trailing zero bits among the nonzero differences is exactly the number of low bits guaranteed to agree for every input. The next width is the first failure, and reducing a minimizing input to that width supplies a witness. If all differences are zero, equality holds at every width. The reason is that reducing each evaluation modulo any power of two commutes with every operation in the fragment, and the same test set is complete for every such modulus. Counting trailing zeros uses only the 2-part of the fixed divisor. [Underlying theorem](../../NOTES.md#4c-a-width-independent-minimal-test-set--proved-points-certified-by-machine) · [Fixed-divisor framework](https://arxiv.org/abs/1803.05780)

The quartic `4*(x&y)*(x&~y)*(~x&y)*(~x&~y)` first differs from zero at width nine, with witness `x=5, y=6`. The diagnostic also handles functions equal at no positive width and works when the first failure lies beyond a native machine word. A canonical zero difference short-circuits the test. [Implementation](width_profile.py)

**Literal masks.** The unextended procedure diagnosed just eight of the 2,195 recorded two-variable candidates that hold at four bits and fail at larger widths. A one-bit case split recovered **520 more**. Of the 528 diagnosed candidates, 526 first fail at width five and two at width six. Every first width matched the corpus’s independent exhaustive result, and an independent word interpreter confirmed every returned witness. The remaining 1,667 are outside the implemented procedure. These are reconstructed synthesis candidates selected to be width-sensitive. They do not estimate the frequency of bad published rules. On the 162 published Ruler baseline records, all 118 previously translated records were valid at all widths. On the 433 Alive InstCombine records, the diagnostic recovered the three deliberately single-bit identities that fail at width two. These are value-semantics checks on the stored translations. [Corpus results](corpora.json) · [Corpus provenance](../../TANGIBLE.md)

To split on the lowest `m` bits, fix a suffix for each input and write each word as `2^m X + s`. For any literal mask contained in the suffix, `E & mask` becomes a constant. OR and XOR by that mask change the known suffix of `E` by an integer offset. In the remaining polynomial each minterm is `2^m t + b`, where `t` is a high-word minterm and `b` is fixed by the suffix. The high variables still have the original degree bound. Test each slice and take the earliest failure. Every narrow input has a lift to some slice, including at widths below `m`. The cost is exponential in the number of suffix bits fixed across all variables. For example, ten integer probes across the even and odd slices decide that `x*x*x*x = (x & 1)` holds through width four and first fails on `x=2` at width five.

## Guarded rewrites

The prototype accepts conjunctions of equalities between uniform bitwise expressions. At one bit, discard the input patterns that violate the guards. If `q` patterns remain, the admissible words use only those patterns at every position. Choose any one as background. The other `q−1` minterms form an arbitrary disjoint tuple, and the background minterm equals minus one minus their sum. This also works when the zero pattern is forbidden. There are `binom(q−1+d,d)` sufficient probes at degree `d`. An empty pattern set makes the guard unsatisfiable at every positive width.

Under `(x & y) == 0`, six quadratic probes certify that `8*x*y` is zero through width four and first fails at width five on `(1,2)`. Without the guard, `(1,1)` already fails at width four. Exhaustive cross-checks covered every nonempty subset of the four two-variable bit patterns, 21 expression pairs, and widths one through four, for 1,260 verdicts. A separate 75 exhaustive checks exercise suffix specialization. [Cross-checks](corpora.py)

On the stored 433-rule Alive InstCombine collection the guard pass proved **11 previously skipped rules** at every word width. All 11 fail at width one if their guards are removed. Independent 64-bit Z3 checks agreed on all 11. One example is `(a ^ c) | y = (a | y) ^ c` under `(y & c) == 0`. Between six and ten probes were sufficient per rule. All eleven are bitwise cases amenable to a one-bit truth table; the corpus demonstrates coverage for guards, while the disjoint-product example exercises the nonlinear extension. Integer comparisons, arbitrary masks containing fixed bit positions, and LLVM poison conditions need their own semantics. [Per-rule guards, witnesses of necessity by width, and results](corpora.json)

## Three input words in Ruler

The experiment adds independently certified 8-, 36- and 120-point tables for three-word expressions of degrees one, two and three. Both modes use one release binary and the existing two-word patch. A runtime parameter changes the maximum variable count, preserving upstream’s one-second Z3 fallback. The benchmark alternates mode order over four rounds per workload in fresh processes on the shared six-core host. It measures complete synthesis on both stock workloads. The diagnostic workload instead times five direct validator calls, including parsing. Its source contains the three expected equalities and two expected inequalities. [Rust workload](three_words.rs) · [Build, table certificates and benchmark harness](three_words.py)

| Workload | Two-word median | Three-word median | Z3 calls per run | Outcome |
|---|---:|---:|---:|---|
| Stock 32-bit synthesis | 13.10 s | 12.67 s | 241 → 229 | Both modes learned the same 122-rule set three times and the same 121-rule set once |
| Stock 4-bit synthesis | 20.67 s | 21.81 s | 691 → 681 | Identical 180-rule set in every run |
| Five constructed 32-bit queries | 370 ms | 0.112 ms | 5 → 0 | Identical five verdicts |

The stock 32-bit workload used ten new linear checks, zero quadratic checks and two cubic checks per run. The 4-bit workload used eight linear and two cubic checks. The direct query test shows the potential when the queries are deliberately selected, while the stock runs show no consistent end-to-end gain or gain in learned rules. The two-word validator remains the better-supported default contribution. [Raw timings, call counts and hashes](three_words.csv) · [Original two-word benchmark](../../upstream/ruler/README.md)

## Rotation-equivariant Boolean functions

Suppose rotating every input word rotates the output by the same amount. Each output bit is a Boolean polynomial of degree at most `d` in the individual input bits. Then evaluating one representative of each rotation orbit of supports of size at most `d` is sufficient **and necessary** in the worst case for this function class, counting full-word input queries.

* **Upper bound.** The values on supports of size at most `d` determine every coefficient of the square-free Boolean polynomial, by subtracting the contributions from proper subsets (XOR over the Boolean field). Rotation recovers the values on every support from its representative.
* **Lower bound.** For each orbit of monomials of degree at most `d`, XOR its distinct monomials. The resulting scalar polynomials are rotation-invariant and linearly independent because their monomial sets are disjoint. Broadcast such a scalar into every output bit. These word functions are equivariant, and at any query they return just one independent bit. Fewer queries than orbits leave some nonzero linear combination indistinguishable from zero, even along an adaptive algorithm’s all-zero transcript. This lower bound applies to unrestricted probe values, including dense ones.

| 64-bit input words | Generic quadratic probes | Individual supports of weight ≤2 |
|---:|---:|---:|
| 1 | 34 | 2,081 |
| 2 | 131 | 8,257 |
| 5 | 806 | 51,361 |

For one word the representatives are zero, one single bit, and each possible circular distance between two set bits. The checker enumerated orbit coverage and also distinguished **all 2,048** equivariant unary maps of degree at most two on four-bit words by their fingerprints. This proof concerns Boolean degree in individual input bits, a different degree from the integer minterm degree in the Ruler patch. Fixed rotations preserve Boolean degree. Addition with carries can raise it sharply. [Executable checks](rotations.py)

### Ascon round equivalence

The reference and optimized 64-bit Ascon rounds both start by XORing the same round constant into lane 2. Removing this common input translation exposes a rotation-equivariant core. Both substitution layers combine bits from the same column and have Boolean degree at most two. All later rotations and XORs are linear. The harness checks these structural conditions by walking every assignment in the pinned round bodies and checking the rotate primitive. It also compiles the actual upstream headers in separate translation units. [Reference round](https://github.com/ascon/ascon-c/blob/446347f21b209f3921c65ece70027c366cbe1693/crypto_aead/asconaead128/ref/round.h) · [Optimized round](https://github.com/ascon/ascon-c/blob/446347f21b209f3921c65ece70027c366cbe1693/crypto_aead/asconaead128/opt64/round.h)

The same-column restriction excludes every quadratic monomial joining different bit positions. This leaves **16 sufficient input states** for the 320-bit round core: zero, five single-lane inputs, and ten pairs of lanes with bit zero set. Both C implementations returned identical full states on those 16 and on all 806 general probes. All 256 byte constants were checked on the translated 16 states. The 6-, 8- and 12-round unrolled schedules also matched instruction by instruction at the level of round constants, so their functional equality follows by composition. An independent Z3 comparison of the two extracted word expressions found no differing input at 64 bits. These checks concern the pinned permutation code and its word semantics. They establish neither a security property nor compiler correctness. [Measurements, schedules and solver result](rotations.json)

A negative control explains the importance of checking the grammar. Adding `x0 & ror(x1,1)` is invisible to all 16 local probes, but the 806-point test catches it on `(1,2,0,0,0)`. A cubic product of three lanes escapes even the 806 quadratic probes. The compiled timings exclude source checks, compilation and table construction. The Z3 time covers one solver check, so the two measurements describe different phases.

## Reproduction

From the repository root, with the repo’s Python environment, a C compiler, Git and the Ruler benchmark’s system dependencies installed:

```sh
dir=programs/bit-arithmetic/experiments/fingerprint_extensions
.venv/bin/python -B "$dir/width_profile.py" '8*x*y' 0 --guard '(x&y)==0'
.venv/bin/python -B "$dir/width_profile.py" 'x*x*x*x' 'x&1' --low-mask-bits 1
.venv/bin/python -B "$dir/corpora.py" --output /tmp/mba-corpora.json
.venv/bin/python -B "$dir/rotations.py" --output /tmp/mba-rotations.json
RUSTUP_TOOLCHAIN=1.98 LIBCLANG_PATH=/usr/lib/llvm-21/lib .venv/bin/python -B "$dir/three_words.py" --output /tmp/mba-three-words.csv
```

The Ruler CSV destination must be new. Both upstream-dependent experiments accept `--cache PATH`. The default disposable directory is `programs/bit-arithmetic/external/mba-extensions/`. It holds the pinned checkouts, Cargo registry, native libraries and compiled Ruler. The files beside this note retain the harnesses and results.


[Scaling arguments](SCALING.md) and the [implementation and workload report](IMPLEMENTATION.md) extend the experiments to many-variable expressions, packed truth tables, sparse modular arithmetic, composite-radix digit operations and weighted automata. The report includes the high-arity GAMBA scan and the shortest observation that distinguishes two sources in the debiaser study.

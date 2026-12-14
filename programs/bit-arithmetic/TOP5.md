# Bit arithmetic

1. For polynomial mixed Boolean–arithmetic expressions of bounded degree, one minimum set of inputs decides equality at each word width. Two variables at degree four take just 35 inputs, all below 16. The proof specializes Evrard’s valuation-ordering theorem. [Results and proofs](NOTES.md)

2. Lean verifies the carry-free light-set and width-generic theorems and the divisibility lemma. The expression translation and the minimal-set theorem have separate mathematical proofs. [Research note](lean/README.md)

3. The checker proves all 51,062 supplied benchmark pairs. A separate simplifier takes only the input expression and certifies each output for every width, with heuristic length minimization. [Benchmark results](GAP.md) · [Simplifier evaluation](SIMPLIFY.md)

4. The functional checker distinguishes a printed parity error in a masking conversion from the already correct reference code. [Masking identities](MASKING.md)

5. The small-set equality test also changes what a rewrite synthesizer learns. On Ruler’s stock 32-bit recipe, it found 122 directed rules in a median 11.55 s. Upstream Z3 found 120 in 29.39 s. [Ruler benchmark and patches](upstream/ruler/README.md)

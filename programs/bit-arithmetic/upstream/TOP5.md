# Bit arithmetic / upstream

1. The exact bit-vector validator eliminates all 15 inconclusive queries on Ruler’s stock 32-bit recipe and raises its learned directed rule count from 120 to 122. [Benchmark](ruler/README.md)

2. Ruler’s Z3 translator accepts a false 128-bit identity by truncating the literal 2⁶⁴ to zero. Preserving the literal’s full value fixes both false acceptance and false rejection in the regression test. [Independent fix](ruler/wide-literal.patch)

3. The printed parity term reverses when a conversion passes from n to n+1 shares. A three-share counterexample distinguishes the printed formula from the correct implementation. [ERRATUM_EMAIL.md](ERRATUM_EMAIL.md)

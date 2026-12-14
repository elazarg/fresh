# Ruler bit-vector synthesis

1. Exact validation cut Ruler’s stock 32-bit recipe from a median 29.39 s to 11.55 s. It learned both directions of a quadratic distributive identity missed with upstream’s one-second Z3 timeout. Ten input pairs decide that identity. [Benchmark and rule](README.md)

2. The 64-bit arithmetic recipe used the cubic prefix twice and gained two directed rules. Across four synthesis recipes, quartic checks occurred only in dedicated correctness tests. The shift control was 12% slower with the full patch. [Timings](timings.csv) · [Degree counts](coverage.csv)

3. Ruler’s existing Z3 translator discards the high half of a 128-bit literal. Restoring those bits prevents certification of the false identity `x + 2⁶⁴ = x`. [Independent patch and regression test](wide-literal.patch)

4. Before validation, the certified points and a fixed seed of small random points left exactly the same number of false candidates on both tested workloads. The reason to adopt the certified points is that agreement can prove equality. [Sampling controls](README.md#using-the-points-during-candidate-discovery)

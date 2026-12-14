# Exact bit-vector rewrite validation in Ruler

The target is the Rust bit-vector domain in [Ruler/Enumo at 7ed456d](https://github.com/uwplse/ruler/tree/7ed456de94df26fdddc0c15417a987d101dc57b5). The benchmark runs its rule generator through candidate enumeration, e-graph compression, validation and rule minimization.

## What changed in synthesis

Ruler’s stock 32-bit recipe finished in **11.55 s with the exact validator**, down from **29.39 s with Z3** (2.55×, median of three). All three exact runs learned the same 122 directed rules. All three Z3 runs learned the same 120 and returned 15 inconclusive verdicts apiece. Limiting the new validator to linear expressions left 15–16 inconclusive verdicts. The nonlinear case therefore matters even on a recipe written before this patch. [Raw per-run times, verdicts and rule-set hashes](timings.csv)

The 122-rule set contains every rule from the 120-rule set. The two additions are the two directions of `a * (-(~b)) = a + b*a`. Since `-(~b) = b+1` in word arithmetic, this is distributivity in a spelling the generator discovered. It is quadratic, so ten input pairs suffice for this equality. The 35-point limit is needed only when a candidate’s degree bound reaches four.

The stock 32-bit run dispatched 53 linear and 10 quadratic queries to the fast path. The 64-bit arithmetic run dispatched 80 linear, 12 quadratic and two cubic queries. Across all four recipes, the validator never needed the quartic prefix. Its quartic correctness is covered by an all-width certificate and width-specific regression tests. The end-to-end speedups establish the value of the smaller prefixes. [Per-degree counts from separate stock-sample runs](coverage.csv)

| Workload | Median seconds, Z3 / linear / exact | Directed rules, Z3 / linear / exact | Z3 calls, upstream → exact | Inconclusive, upstream → exact |
|---|---:|---:|---:|---:|
| Stock 4-bit | 20.37 / 17.20 / 18.52 | 180 / 180 / 180 | 754 → 691 | 0 → 0 |
| Stock 32-bit | 29.39 / 28.84 / 11.55 | 120 / 119–120 / 122 | 317 → 241 | 15 → 0 |
| 64-bit arithmetic and Boolean ops | 23.91 / 22.31 / 17.06 | 122 / 122 / 124 | 171 → 76 | 3 → 0 |
| 64-bit shifts | 15.34 / 14.89 / 17.19 | 74 / 74 / 74 | 388 → 384 | 0 → 0 |

The 64-bit arithmetic recipe improved by 1.40× and gained two directed rules under the original timeout. On the stock 4-bit recipe, all nine runs produced byte-identical rule lists, the linear-only median was fastest, and the observed time ranges overlap. Timing differences of a few seconds on this shared VPS warrant caution. The rule counts and solver verdicts can also vary when a query approaches the one-second limit. In particular, one stock 32-bit linear-only run learned 119 rules and the other two learned 120.

The shift control produced identical rules in all nine runs. Only four calls qualified for the fast path. Its full-validator median was 12% slower than upstream, and the full run was slower in each of the three rounds. Linear and full handled exactly the same four queries on this workload. These data show a cost in this campaign but do not isolate its cause.

## Using the points during candidate discovery

| Workload | Median seconds, full-width random + Z3 / table + Z3 / table + exact | Invalid candidates reaching Z3, same order | Inconclusive, same order |
|---|---:|---:|---:|
| Stock 32-bit | 28.78 / 26.29 / 7.62 | 163 / 93 / 93 | 15 / 15–16 / 0 |
| 64-bit arithmetic and Boolean ops | 7.19 / 7.51 / 2.32 | 0 / 0 / 0 | 3 / 3 / 0 |

On the 64-bit recipe, either set of extra inputs eliminated all 46 false candidates seen with stock sampling. The exact validator then recovered the two directions of a distributive rewrite. Every run with extra samples produced 122 rules with Z3 or 124 with the exact validator. Changing the discovery samples changed some of the individual rules Ruler chose, as the different final hashes show. On the stock 32-bit recipe the table filtered out 70 more false candidates than full-width random inputs did in every trial. The table-plus-exact runs returned precisely the same 122 rules as exact validation with stock samples. [Raw discovery measurements and hashes](discovery.csv)

A further control sampled 35 random pairs per variable pair uniformly from the table’s coordinate range, 0 through 10. With one fixed-seed run per workload, this reproduced the table’s invalid-candidate counts **exactly**: 93 at 32 bits and zero on the 64-bit arithmetic recipe. It left 15 and three inconclusive Z3 results respectively. Small inputs account for the observed filtering gain on these examples. The evidence specific to the certified table is its ability to **prove** the equalities that survive filtering. The proposed upstream patch therefore changes validation only. [Range-matched control](bounded.csv)

## Contributions

Both changes are available as independent commits on the fork, each based on the benchmarked upstream revision. [128-bit literal fix](https://github.com/elazarg/ruler/commit/d3c20021a130586fe201455c72f1dac790d53dc7) · [Exact bit-vector validation](https://github.com/elazarg/ruler/commit/87dc4055ac7677baa459e8bbf3970206788549a4)

- [Exact validation patch](ruler.patch). In the ordinary `Bv::validate` entry point, detect a polynomial on at most two input words with degree at most four. Evaluate both expressions at a shared list of word pairs with Ruler’s existing bit-vector evaluator. The prefixes have 1, 4, 10, 20 and 35 pairs respectively. Other candidates continue to the existing Z3 validator. This changes validation only. Candidate discovery and minimization are shared across variants.
- [128-bit literal fix](wide-literal.patch). Ruler’s Z3 translator casts every literal to `u64`. At width 128 it therefore translates `x + 18446744073709551616 = x` into `x + 0 = x`. The fix passes larger literals to Z3 at their full precision. The regression test also checks that shifting that literal right by 64 yields one. This patch applies independently and the benchmark widths are at most 64.

The exact patch includes its own finite proof certificate. For each degree, the script reads the table from the Rust source and verifies closure of its evaluation rows under appending any pair of bits. All interpolation coefficients have odd denominators and hence exist modulo every word modulus. The [original construction](../../NOTES.md) explains how the points were found. In the contribution, the table can be independently checked with standard Python and no external dataset.

Ruler is a plausible upstream target because its validator receives the two expression trees, a word width, and a question about equality on every input. That supplies the hypotheses of the theorem directly. A bit-vector SMT front end could use it for unconditional equalities before bit-blasting. Deciding equality under surrounding assumptions requires further reasoning. A CNF SAT solver receives clauses with no explicit words or degree bounds, so applying this specific method there would first require recovering or carrying that structure. These experiments benchmark Ruler only.

## Workloads and measurement

| Workload | Input to Ruler |
|---|---|
| `bv4-stock` | Upstream `tests/recipes/bv4_base.rs`, including shifts and three variables |
| `bv32-stock` | Upstream `tests/recipes/bv32.rs`, the synthesis part of `cargo bv32`, including shifts and three variables |
| `bv64-mba` | Two variables, atoms through size five, constants 0 and 1, complement, negation, AND, OR, XOR, multiply, subtract and add |
| `bv64-shifts` | Same generator and size limit with complement, negation and the two shifts. A control for workloads with little eligible arithmetic |

The three backends use upstream Z3 alone, the exact path restricted to degrees zero and one (`linear`), or the full path (`exact`). Each runs in a fresh process. Times cover synthesis through obtaining the final directed rule list. Compilation, sorting and hashing that list, and comparison to historical rule files are outside the timer. Every solver verdict is counted. A SHA-256 digest of the sorted full directed rule strings checks output equality even when two runs have the same rule count. The standard upstream one-second Z3 query timeout remains in effect.

A separate discovery experiment appends samples to Ruler’s existing evaluation vectors before it groups candidate expressions. For each pair of the recipe’s two or three variables, it adds 35 rows with other variables set to zero. `random-z3` uses full-width pseudorandom pairs with a fixed seed of 42. `table-z3` uses the 35 certified pairs with the same row budget. Both use Z3 for every candidate. `table-exact` uses the same table for discovery and enables the exact validator. Duplicate sample rows count toward the budget in both treatments. These search changes are confined to the benchmark harness.

## Reproduction and cache

Use Git, Python 3, patch, tar, Cargo/Rust, libclang, and the system Z3 development library. The recorded run used Ubuntu 26.04.1 x86-64 on the shared 6-core Haswell VPS, Rust 1.98.1, Rust z3 crate 0.12.1, and system libz3 4.13.3. Both variants dynamically link the same Z3 to avoid building a private copy. Upstream normally requests static Z3 and Rust 1.86. The harness uses the already-installed compiler, uses one Rayon thread, limits Cargo to two jobs, and cycles the backend order across three rounds.

From this folder the campaigns and range-matched control can be reproduced with

```sh
export LIBCLANG_PATH=/usr/lib/llvm-21/lib   # path used on the benchmark host
python3 bench.py --rounds 3 --output /tmp/ruler-timings.csv
python3 bench.py --discovery --workloads bv32-stock bv64-mba --rounds 3 --output /tmp/ruler-discovery.csv
python3 bench.py --skip-build --bounded-control --workloads bv32-stock bv64-mba --rounds 1 --output /tmp/ruler-bounded.csv
```

The CSV destination must be a new file. A custom `--cache PATH` changes the working location. The default is `programs/bit-arithmetic/external/ruler-bench/`. It holds the pinned checkout, Cargo registry, extracted builds, binaries and regenerable rule sets. The entire `ruler-bench/` directory is disposable after a run. The patch files, harness, dependency lock and [raw measurements](timings.csv) are retained here.

The discovery binary also supports an untimed diagnostic with the original upstream samples. For example, after the second build, this prints the number of exact validations at each degree on the stock 32-bit recipe. A missing degree has count zero.

```sh
RAYON_NUM_THREADS=1 BENCH_BACKEND=stock-exact ../../external/ruler-bench/ruler-discovery bv32-stock \
    2>&1 | awk '/^BENCH_DEGREE/ {count[$2]++} END {for (d=0;d<=4;d++) print d, count[d]+0}'
```

## Verification on upstream’s pinned Rust

Each patch applies independently with `git apply`. With both applied to the pinned Ruler revision, Rust 1.86.0 passed all 25 library tests, five fingerprint tests and the 128-bit literal regression. This verification used system Z3 and the benchmark lockfile with one dependency downgraded by `cargo update -p textwrap --precise 0.16.2` for Rust 1.86 compatibility. The fingerprint tests include comparing 6,555 expression pairs to exhaustive truth tables over all 256 pairs of 4-bit words, a quartic equality that changes verdict from width 8 to 9, and fallback for shifts. The 128-bit regression was also run separately on upstream before and after the literal fix. The first assertion failed on upstream and both passed after the fix.

```sh
cargo test --locked --release --lib --test bv_mba
cargo test --locked --release --test bv128 validate_wide_literals -- --exact
python3 scripts/check-bv-mba.py
```

The Python certificate passed at all five degrees. It checks the actual table compiled into the patch and uses only standard-library rational arithmetic.

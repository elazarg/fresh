# Fingerprint implementations and experimental decisions

The common [command-line tool](../../tools/fingerprint.py) has four modes. The binary-word engine is also called by [the existing rewrite checker](../../tools/rulecheck.py). Each numerical comparison returns an exact verdict within its supported fragment. The binary, modular-polynomial and digit checkers report an input witness on a mismatch. The automaton checker reports a shortest distinguishing string, including the empty string when it distinguishes the initial outputs.

| Direction | Implemented | Evidence and decision |
|---|---|---|
| Pure bitwise words | A packed truth table over the shared source variables | One batch per rule proved 16 of the 18 stored cvc5 instances. The polynomial engine proved the other two. |
| Many input words and shared intermediates | Extract maximal uniform bitwise expressions, establish their joint one-bit image, and lift probe counterexamples to source words | A constructed 32-input distributive law reduced to four intermediates and four probes. The stock Ruler fallback traces contained zero covered calls with fewer intermediate words than source variables. Keep this in the local checker; these recipes give little reason for a native port. |
| Ordinary arithmetic and sparse products | An exact checker modulo any positive integer, with probes selected from the monomials of both expressions | Four probes certified the stored multiplication-of-shares rule at moduli 2, 9, 12, 257 and 2⁶⁴. |
| Digitwise functions and quadratic arithmetic | A generic lookup-table checker for radix b, using actual words at the requested width | At four digits, exact checks and failing mutants were exercised in bases 2, 3, 4, 6 and 10. The construction also works for composite radices. |
| Strings and weighted state machines | Reachable linear-basis comparison over the rationals and prime fields | Reproduced the repo’s debiaser timing law at every record length. Revealing retained bits gives a two-observation witness. Differential tests include exact path sums and a 23-symbol first failure. |

The existing [guard and width diagnosis](README.md#width-diagnosis), [three-word Ruler ablation](README.md#three-input-words-in-ruler), and [rotation and Ascon checks](README.md#rotation-equivariant-boolean-functions) cover the preceding investigations. These implementations build on the [scaling arguments](SCALING.md).

## Ruler replay

The harness fetched upstream Ruler at `7ed456de94df26fdddc0c15417a987d101dc57b5`, applied the existing two-word patch, and captured every call still sent to Z3 during two stock synthesis runs. We replayed those exact directed candidates at their original widths through the new Python implementation.

| Stock recipe | Learned rules | Remaining Z3 calls | Additional decisions in replay | Z3 check time on covered / all calls |
|---|---:|---:|---|---:|
| 4-bit | 180 | 691 | 9 packed Boolean and 6 arithmetic | 11.51 ms / 2.440 s (0.47%) |
| 32-bit | 122 | 241 | 4 packed Boolean and 8 arithmetic | 11.11 ms / 3.957 s (0.28%) |

Every additional verdict agreed with Z3. The covered arithmetic queries used independently attainable intermediate words. None reduced the number of source words. At four bits 640 calls involved operators outside the replay translator and 36 more fell outside the checker. At 32 bits those counts were 208 and 21. The logged time surrounds `solver.check()` on one run of each recipe. It excludes Z3 context creation, translation, and Python replay. These measurements identify the work covered; they are not an end-to-end speedup measurement. [Raw counts, times and examples](theory_trials.json) · [Capture harness](capture_ruler.py)

## Four and five source variables in GAMBA

Across 16,000 pairs in six pinned GAMBA datasets, 1,889 pairs used at least four distinct input variables. At 64 bits the new checker proved all 1,440 such NeuReduce pairs (441 with four variables and 999 with five), plus 99 of the 449 four-variable MBA-Flatten pairs. The other 350 fell outside the checker. Every proof used the joint set of attainable one-bit patterns. None reduced the number of intermediate words below the source-variable count. Eight seeded random assignments per accepted pair also agreed with a separate interpreter. The repo’s earlier checker already proved all pairs in both datasets across widths. This run establishes where the new proof method applies; it measures neither incremental coverage nor a runtime advantage over that checker. [Counts and arity distributions](gamba_arity.json) · [Pinned scan and cross-check](gamba_arity.py) · [Earlier results](../../NOTES.md)

## Running the tools

From the repository root:

```sh
tool=programs/bit-arithmetic/tools/fingerprint.py
examples=programs/bit-arithmetic/experiments/fingerprint_extensions
python3 -B "$tool" word '(x & y) + (x | y)' 'x + y'
python3 -B "$tool" word '8*(x & ~y)*(~x & y)' 0 --width 5
python3 -B "$tool" polynomial '(a+b)*(c+d)' 'a*c+a*d+b*c+b*d' --modulus 12
python3 -B "$tool" digits "$examples/trit_minmax.json"
python3 -B "$tool" automata "$examples/debiaser_timing.json"
```

**Words.** Omitting `--width` compares at every positive binary width. A mismatch reports the first failing width. At a specified width the witness applies to that width. The engine admits integer arithmetic on maximal uniform bitwise expressions and recognizes identities involving correlated intermediate words. It partitions intermediates by shared inputs, so a product over four independent XORs of eight inputs each avoids enumerating 2³² assignments. Preimages of observed bit patterns reconstruct witnesses on the original inputs. A partial image must be enumerated completely before restricting the arithmetic domain. A standalone call outside the implemented syntax or probe budget returns an explicit error or undecided result; the ordinary repo checker retains its earlier fallback for supported rewrite syntax. [Word engine](../../tools/word_fingerprints.py)

**Modular polynomials.** The grammar includes integer literals, named variables, addition, subtraction, multiplication and unary negation. Complement denotes `−1−x`. When every monomial is squarefree, the input supports that actually occur form a sufficient table. On those supports the evaluation matrix, ordered by inclusion, is triangular with diagonal one. For repeated powers, the union of the coordinatewise lower closures of the monomials gives a Newton table. Both constructions work over the integers and reduce modulo any positive modulus. [Arithmetic engine](../../lib/polynomial_probes.py)

**Digits.** Supply JSON with `base`, `arity`, `width` in digits, named `tables`, and arithmetic expressions `lhs` and `rhs` in the table names. Each table contains bᵏ output digits. Input digit tuple (d₀,d₁,…) has index d₀+b d₁+…. Both expressions must have degree at most two under the structural degree bound. The ternary example compares the squares of `min+max` and `x+y`, with min and max taken digitwise. [Runnable example](trit_minmax.json) · [Digit engine](../../lib/digit_equivalence.py)

The composite-radix case follows from the same quadratic proof. Each non-background pattern indicator t has least digit 0 or 1, so b divides t(t−1), and b divides the product of different indicators. The probe b·eᵢ isolates b(b−1) times a pure quadratic coefficient. Since b−1 is invertible modulo bʷ for every b≥2, this also determines b times that coefficient modulo bʷ. The cross probes isolate b times each mixed coefficient. At four decimal digits, the general two-input quadratic table uses 5,050 probes. The planted false identity in the campaign is refuted by the actual decimal words 1 and 10.

**Automata.** Supply JSON with `left` and `right` automata. Each has an initial row, a final column encoded as a list, and a transition matrix per symbol. A missing symbol represents a zero transition. Use integers or quoted rational strings for weights. The default field is rational; `--prime P` uses a prime field and requires invertible denominators there. An equality result lists the words whose reachable rows form a basis. Breadth-first processing guarantees that a reported counterexample is shortest. [Runnable example](debiaser_timing.json) · [Weighted-automata implementation](../../lib/weighted_equivalence.py)

For the debiaser application, one source emits independent bits with probability 1/4 of one. The other starts at stationarity with fair marginals and switches state with probability 3/8. Checking basis rows for the empty word and a single discard certifies that every keep/discard history has equal probability. Distinguishing whether a keep emits zero or one changes the observation model. Two successive keeps that both emit zero have probabilities **9/256** and **27/1024**. No shorter marked record distinguishes the sources. This gives an executable independent certificate of the earlier timing-law argument and a concrete witness for the richer observation model. [Debiaser study](../../../../complexity/algorithm-first/off-contract/debiaser.md) · [Model construction and exact results](theory_trials.py) · [Saved results](theory_trials.json)

## Verification and reproduction

```sh
python3 -B programs/bit-arithmetic/tests/test_fingerprint_theories.py
cache=programs/bit-arithmetic/external/theory-trials
RUSTUP_TOOLCHAIN=1.98 LIBCLANG_PATH=/usr/lib/llvm-21/lib python3 -B "$examples/capture_ruler.py" --cache "$cache"
python3 -B "$examples/theory_trials.py" --cache "$cache" --output /tmp/theory-trials.json
python3 -B "$examples/gamba_arity.py" --cache "$cache/gamba" --output /tmp/gamba-arity.json
```

The offline test covers 364 word-width verdicts, 224 integer-modulus verdicts, 64 digit rules compared with exhaustive search, and 48 machine pairs compared with explicit path sums, plus targeted positive and negative controls. Only the Ruler trace capture needs the checkout and build dependencies. The cache path holds the checkout, Cargo registry, builds and captured traces. The code, input examples and summarized measurements are retained here.


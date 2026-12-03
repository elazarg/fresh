# T1: the all-width checker on external rewrite-rule collections

Started 26 November 2026 (Claude). This is the TOOLS.md row T1 test: take rule collections that
were checked at a fixed width or with SMT, decide every rule in our fragment at **every** width,
and look for (a) rules that are true at their validation width and false at another width,
(b) rules that z3 cannot decide in 10 s at 64 bits but the checker proves, and (c) coverage.

Tags: **[proved]** = decided at all widths by the checker (`lib/nested.py` normal form or the
`lib/bitserial.py` automaton), **[verified]** = checked by computation independent of `lib/`
(see "Cross-checks"), **[data]** = a measurement or count, **[open]** = not settled.

## 0. Verdict for the kill criterion

The kill criterion is: "No rule in those collections falls in our fragment, or SMT already
decides all of them quickly at 64 bits." For the **published compiler and solver rule
collections it is met**. The rules that fall in the fragment are few and shallow, and z3
proves every one at 64 bits in under 0.3 s [data]. The checker finds no wrong rule in them
except three Alive rules that their authors deliberately restricted to `i1` [proved, verified].

Two results get past the criterion, each only in part:

* **(a), in a synthesiser's search space.** At 4 bits, Ruler/Enumo's own in-fragment grammar
  admits 560 to 2195 candidate rules that are valid there and false at width 5 or 6 (§3).
  An example is `a*a*a*a ==> a & 1`. Each one is refuted with a witness [proved, verified].
  The synthesised Enumo rule sets are not in the repository, so whether any such rule is in
  a *published* output is **[open]**. Ruler re-validates rules with z3 at the target width
  before porting them (§3.3), so these rules are not a soundness bug in Ruler. They endanger
  only someone who reuses a 4-bit rule set at another width without re-checking it.
* **(b), in masking-conversion identities.** The affine property of Goubin's
  `Phi(x,a) = (x^a) - a` is the identity behind higher-order Boolean-to-arithmetic conversion.
  At 5 and 7 terms, z3 cannot decide it within 10 s at 64 bits. The checker proves both for
  all widths in 12 ms and 0.23 s (§2.4). A minor result: the identity is known to be true,
  and z3 does prove the 5- and 7-term instances after 19 s and 46 s. The checker's time grows steeply with the
  number of terms (124 s at 11 terms).

## 1. Sources (all fetched as data into `external/`, nothing executed)

| collection | repository @ commit | files used |
|---|---|---|
| Ruler (OOPSLA'21) bit-vector rules | `github.com/uwplse/ruler` @ `7ed456de94df26fdddc0c15417a987d101dc57b5` | `baseline/bv4.rules` (synthesised and z3-validated at 4 bits), `baseline/bv32.rules` |
| Alive InstCombine transformations | `github.com/nunoplopes/alive` @ `d32f848ef2117be301a3a3f17cf0bf1cbc056e1c` | `tests/instcombine/*.opt`, `llvm-pass/suite.opt`, `tests/unit/*.opt`, `tests/skip/*.opt`, `tests/announcement_examples/*.opt` |
| cvc5 RARE bit-vector rewrite database | `github.com/cvc5/cvc5` @ `23caf9a43114822ead2e59b7aba2b7f0a0d83119` | `src/theory/bv/rewrites`, `rewrites-elimination`, `rewrites-simplification` (in-fragment rules hand-instantiated into `experiments/rulelists/cvc5_rare_bv.tsv`) |
| Hacker's Delight 2-1, 2-2 | book; hand-transcribed **from memory**, not machine-extracted | `experiments/rulelists/hackers_delight.tsv` |
| Masking conversions | Goubin CHES 2001 B2A; affine property used by Coron CHES 2017 / Bettale–Coron–Zeitoun TCHES 2018; hand-transcribed | `experiments/rulelists/masking.tsv` |

The Enumo bit-vector rule sets (`tests/recipes/bv4_fancy.rs`, `tests/bv*.rs`) are generated when
the tests run and are not committed. The same is true on the branches `main`, `oopsla21-aec`,
`oopsla23-aec` and `all-results-updated` (checked with `git ls-tree`). That is why §3 rebuilds their
candidate space instead of reading their output. Souper/Hydra and LLVM's InstCombine lit tests
were not tried (§5).

## 2. Coverage and verdicts on the collections  [data; verdicts proved and verified]

"In fragment" means that after translation the rule uses only `+ - * & | ^ ~`, integer literals,
variables and symbolic constants. Symbolic constants `C`, `C1`, ... are universally quantified,
so they are treated as variables. Shifts by a literal become multiplication by a power of
two. An Alive precondition is kept only when it is `hasOneUse(..)` (dropped: it is about
profitability, not semantics) or `C == expr` (substituted). Any other precondition puts the
rule outside the fragment.

| collection | rules | in fragment | distinct | proved all widths | different | with a product of variables | z3 64-bit, 10 s | max z3 time | max checker time |
|---|---|---|---|---|---|---|---|---|---|
| Ruler `bv4.rules` + `bv32.rules` | 162 | 118 (59 + 59) | 62 | 118 | 0 | 9 | 118 unsat | 0.13 s | 0.2 ms |
| Alive `tests/instcombine` | 433 | 71 | 66 | 68 | **3** (all pinned to `i1`) | 7 | 68 unsat, 3 sat | 0.23 s | 0.4 ms |
| Alive `llvm-pass/suite.opt` | 414 | 79 | 70 | 76 | **3** (same three) | 9 | 76 unsat, 3 sat | 0.26 s | 0.3 ms |
| Alive unit/skip/examples | 40 | 4 | 4 | 4 | 0 | 2 | 4 unsat | 0.06 s | 0.2 ms |
| cvc5 RARE BV (135 rule definitions) | 18 instances of 15 rules | 18 | 18 | 18 | 0 | 0 | 18 unsat | 0.02 s | – |
| Hacker's Delight 2-1, 2-2 | 30 | 30 | 30 | 30 | 0 | 0 | 30 unsat | 0.25 s | – |
| Masking conversions | 7 | 7 | 7 | 7 | 0 | 1 | 5 unsat, **2 unknown** | 10 s (timeout) | 0.23 s |

### 2.1 Why so little is in the fragment (Alive, `tests/instcombine`)
These are the first reasons each out-of-fragment rule was rejected [data]: `icmp` 128;
`shl` by a non-literal amount 53; `select` 25; `lshr` 25; `ashr` 16; `sdiv` 15; `sext` 13;
`udiv` 13; `zext` 9; `srem` 6; `trunc` 5; `alloca` 5; preconditions such as `isPowerOf2`,
`MaskedValueIsZero`, `WillNotOverflow` and `C1 & C2 == 0` about 25. In Ruler, 44 of 162 rules use
`<<`/`>>` by a variable. In short, compiler rules that mix `mul` with bitwise operators nearly
always also involve shifts by symbolic amounts, comparisons or preconditions on constants.
All of these are outside the theory (NOTES.md §9).

### 2.2 The only "different" rules: Alive rules meant for one bit
| rule | as written | width in the file | checker | smallest failing width, inputs |
|---|---|---|---|---|
| AddSub:1152 | `add i1 x, y => xor x, y` | `i1` | different | 2, x=1 y=1 |
| AddSub:1556 | `sub i1 x, y => xor x, y` | `i1` | different | 2, x=0 y=1 |
| MulDivRem 283 | `mul i1 X, Y => and X, Y` | `i1` | different | 2, X=2 Y=1 |

These are correct as written, because the file restricts them to `i1`. They are listed only to
show that the pipeline reports a width restriction when one exists. They are not bugs
[proved, verified].

Five in-fragment Alive rules carry `nsw`/`nuw` flags (AddSub:1156-2/-3, 1309-2/-3, 1546). Their
*value* equality is proved with the flags ignored. The poison side condition that the flags
add is not something the checker handles [proved for the value part only]. Three rules
use `shl x, 1`. That is translated to `x*2`, which is LLVM's semantics only at width ≥ 2
(at width 1 the LLVM shift is poison).

### 2.3 Speed on these collections
On every in-fragment compiler or solver rule, z3 answers at 64 bits in at most 0.26 s [data].
Here the checker is faster (≤ 0.4 ms), but z3 is not a bottleneck. **(b) does not occur in
these collections.**

### 2.4 Masking conversions: the one place where z3 struggles  [proved, verified; timings data]
`Phi(x,a) = (x ^ a) - a` is affine in `a` over GF(2): `Phi(x, a1^...^ak) = Phi(x,a1)^...^Phi(x,ak)`
for odd `k`. Goubin's B2A conversion and its higher-order versions rest on this.

| identity | checker (all widths) | z3 64-bit | z3 at other widths |
|---|---|---|---|
| Goubin B2A, `((xp^g)-g) ^ xp ^ ((xp^(g^r))-(g^r)) == (xp^r)-r` | proved (automaton), 1.0 ms | unsat 0.6 s | 8: 0.03 s, 32: 0.3 s, 128: 3.0 s, 256: 11.6 s |
| affine, k = 3 | 1.4 ms | unsat 5.6 s | 32: 2.7 s, 128: 14 s, 256: 59 s |
| affine, k = 5 | 12.5 ms | **unknown at 10 s**, unsat at 19.3 s (120 s limit) | 8: 1.6 s, 16: 3.7 s, 32: 11 s |
| affine, k = 7 | 0.23 s | **unknown at 10 s** and at 30 s, unsat at 46.3 s (120 s limit) | 8: 1.7 s, 16: 7.5 s, 32: 14 s |
| affine, k = 9 | 5.1 s | not run | |
| affine, k = 11 | 124 s | not run | |

z3 5.4.1 from the workspace `.venv`, default tactics; one run each, so the timings are only
indicative. z3 does eventually prove k = 5 and k = 7 at 64 bits (19 s and 46 s), so this is
"slower than a 10 s budget", not "out of reach". The checker proves the identity once for **every**
width. z3 has to be run again for each width, and its time grows with the width.

### 2.5 Masking conversions, round 2 → [`MASKING.md`](MASKING.md)
Published Boolean↔arithmetic conversions (Goubin 2001, CGV 2014, CGTV 2015, Hutter–Tunstall 2016,
Coron 2017, Bettale–Coron–Zeitoun 2018, Barthe et al. 2018), with 120 identities at orders 2–7.
All affine-property identities and all Goubin-type B2A algorithms hold at every width
[proved, verified]. The printed pseudocode of Coron 2017 (Alg. 3 l. 6) and BCZ 2018 (Alg. 2 l. 5)
has the parity factor wrong, `(n ∧ 1)` instead of `(¬n ∧ 1)`. The authors' C code is right, and as printed
the conversions fail from 3 (resp. 2) shares on, already at width 1 [proved, verified]. The adder-based
conversions hold exactly up to the width their loop count is designed for [proved, verified].
z3, bitwuzla and cvc5 time out (20 s) on the full 3- to 6-share conversions at 32–128 bits,
which the checker now proves for every width in under a second, thanks to the new
`lib/xorlin.py` (affine k = 11: 124 s → 1.5 ms) [data]. A solver rewrite is drafted locally
(`upstream/`), and nothing was sent.

## 3. Rules a 4-bit-validating synthesiser would accept that are false at 5 bits  [proved, verified]

### 3.1 Method
Ruler/Enumo validate a candidate rule with z3 **at the synthesis width** (`src/bv.rs`,
`impl_bv!`, `validate`: `BV::new_const(.., $n)`, 1 s timeout). The bv4 recipes use constants
`0 1`, variables `a b c`, unary `~ -` and binary `& | * -- + << >>`
(`tests/recipes/bv4_fancy.rs`, terms up to 5 atoms, then a 6-atom canonical workload).
`experiments/bv_synth_reconstruct.py` rebuilds the in-fragment part of that space: the same
grammar without the two shifts, optionally with `^`. It enumerates every term up to N nodes and
groups terms by their exhaustive table of values at width W, which is exactly what z3 accepts
at W. It then lists each class that splits at higher widths: the class's smallest member
paired with the smallest member of each other function in the class. Every pair is passed to
`rulecheck.decide`. The smallest failing width is found by exhaustive search below the width
the tool reports, and the witness is re-evaluated by two evaluators that do not use `lib/`.

### 3.2 Results
| vars | max nodes per side | operators | validation width W | distinct functions | rules valid at W, false at some width | smallest failing width |
|---|---|---|---|---|---|---|
| 1 | 7 | `& \| * - + ~ neg` | 4 | 638 | 2 | 5 (2) |
| 2 | 7 | same | 4 | 4,852 | 4 | 5 (4) |
| 2 | 9 | same | 4 | 85,233 | **560** | 5 (536), 6 (24) |
| 2 | 9 | same + `^` | 4 | 165,091 | **2,195** | 5 (2,159), 6 (36) |
| 3 | 7 | same + `^` | 4 | 28,899 | 36 | 5 (36) |
| 1 | 11 | same + `^` | 8 | 102,575 | 1 | 9 (1) |

The checker returned "different" for every one of these pairs, with no "unknown", and every
witness was confirmed. Every pair was also checked to be equal at W by exhaustive evaluation
[verified]. The counts are lower bounds on distinct wrong *functions*. Distinctness is judged on
sample points (all small inputs plus 256 random 64-bit inputs), so two different functions can
be merged, but two equal functions are never split.

Smallest examples (in Ruler syntax the first is `(* a (* a (* a a))) ==> (& a 1)`, 4 atoms, inside
the 5-atom bv4 workload):

| rule (valid at 4 bits) | first fails at | witness |
|---|---|---|
| `a*a*a*a == a & 1` | width 5 | a = 2 (16 vs 0) |
| `a*a*(a+a) == (a+a)*(a & 1)` | width 5 | a = 2 |
| `a & (a + (a & a*a)) == a & -(a*~a)` | width 6 | a = 43 |
| `a*a*(a \| ~1) == a*a*(a \| -a)` | width 6 | a = 60 |
| `(a ^ -a)*(a ^ -a) == (a+a)*(a+a)` | width 6 | a = 3 |
| at W = 8: `a*a*(a \| ~(1 \| -a)) == a*a*(a \| -(a \| ~1))` | width 9 | a = 504 |

Why the first rule holds at 4 bits: an odd `a` satisfies `a^4 ≡ 1 (mod 16)`, and an even `a` gives
`a^4 ≡ 0 (mod 16)`. At 5 bits, `2^4 = 16 ≠ 0`. This is the "fixed-width ring is bigger" phenomenon of NOTES.md §3,
and it shows up already at 4 atoms.

### 3.3 What this does and does not show
* It shows that **validation at the synthesis width is not enough to reuse a rule at another
  width**. In-fragment rules small enough for Enumo's bv4 workload already fail at 5 bits
  [proved, verified].
* It does **not** show a bug in Ruler. When Ruler ports bv4 rules to a wider domain it
  re-validates them at the new width (`src/logger.rs`, `write_bv_derivability`:
  `ported_bv4_rules.partition(|rule| rule.is_valid())`; `src/enumo/rule.rs`: `is_valid` =
  z3 says `Valid`). That z3 call has a 1 s timeout, so a true rule that times out is also
  dropped. The checker would make this step exact for in-fragment rules.
* Whether a published Enumo bv4 rule set contains any of these rules is **[open]**. That
  needs Enumo's output, which means running their Rust code. We did not do that: the brief
  is to treat downloads as data, and no prebuilt output exists.
* (b) for synthesiser-sized rules: in a random sample of 40 all-width-true pairs with at least
  3 products (2 vars, ≤ 9 nodes per side), z3 proved all 40 at 32 bits within 1 s and at
  64 bits within 10 s (max 3.6 s) [data]. **Rules of synthesiser size are not hard for z3.**
  Its trouble starts at the size of obfuscation identities (NOTES.md §9: 0/20 GAMBA nonlinear
  pairs at 16+ bits), and no rule collection we found contains identities that size.

## 4. Cross-checks
* Every "proved" rule was evaluated by `rulecheck.ev`, which is written in `tools/rulecheck.py`
  and imports nothing from `lib/`. It was run exhaustively at widths 1–5 where the number of
  inputs is at most 2^12, and on 200 random inputs at widths up to 64. No disagreement
  [verified].
* Every "different" verdict: the witness was evaluated with `ev` **and** with z3 constant
  folding (`z3.simplify` on bit-vector values) at the failing width, and both agree that the
  two sides differ. Exhaustive search at every smaller width (or z3 where too large) found no
  earlier failure [verified].
* Every rule from the collections in §2 was also handed to z3 at 64 bits. z3 never contradicted
  the checker: each "sat" is one of the three `i1` rules [verified].
* One bug in my own translator was found and fixed during the run. Alive constant expressions
  such as `C1+C2` were substituted without parentheses, which made "combine subs" look false.
  Operands are now parenthesised. Preconditions `C == f(C, ..)` are rejected rather than
  substituted.

## 5. Not done, and why
* Souper/Hydra rules, and LLVM InstCombine lit tests (`.ll` with CHECK lines). The Alive
  collection already shows the pattern: rules with `mul` and bitwise operators almost always
  bring shifts by symbolic amounts, comparisons or constant preconditions with them. Parsing
  LLVM IR tests is a larger job, and the expected yield in our fragment is small. **[open]**
* Shifts by a symbolic constant (`shl x, C`) are the largest single reason for rejection in
  Alive (53 rules). For each fixed `C` the rule is in the fragment, but that is not an
  all-width statement, so it was not attempted.
* Goubin's A2B conversion and the Karroumi/Coron style adders loop a width-dependent number of
  times, so they are not single expressions in our fragment.

## 6. Reproduce
All commands run from `programs/bit-arithmetic/` with `P=/home/ubuntu/workspace/fresh/.venv/bin/python`.
The whole set takes about 3 minutes.

    mkdir -p external && cd external
    git clone --depth 1 --filter=blob:none --no-checkout https://github.com/uwplse/ruler.git ruler
    (cd ruler && git checkout 7ed456de94df26fdddc0c15417a987d101dc57b5 2>/dev/null; git sparse-checkout set --no-cone /baseline/ /src/bv.rs /src/logger.rs /src/enumo/rule.rs '/tests/*.rs' /tests/recipes/ && git checkout)
    git clone --depth 1 --filter=blob:none --sparse https://github.com/nunoplopes/alive.git alive
    (cd alive && git sparse-checkout set --no-cone /tests/instcombine/ '/tests/unit/*.opt' /tests/skip/ /llvm-pass/suite.opt /tests/announcement_examples/)
    git clone --depth 1 --filter=blob:none --no-checkout https://github.com/cvc5/cvc5.git cvc5
    (cd cvc5 && git sparse-checkout set --no-cone '/src/theory/bv/rewrites*' && git checkout)
    cd ..
    $P -I tools/rules_external.py ruler external/ruler/baseline/bv4.rules external/ruler/baseline/bv32.rules --out out/ruler.jsonl
    $P -I tools/rules_external.py alive external/alive/tests/instcombine/*.opt --out out/alive_instcombine.jsonl
    $P -I tools/rules_external.py alive external/alive/llvm-pass/suite.opt --out out/alive_suite.jsonl
    $P -I tools/rules_external.py alive external/alive/tests/unit/*.opt external/alive/tests/skip/*.opt external/alive/tests/announcement_examples/*.opt --out out/alive_unit.jsonl
    for f in hackers_delight masking cvc5_rare_bv; do $P -I tools/rules_external.py list experiments/rulelists/$f.tsv --out out/$f.jsonl; done
    $P -I experiments/bv_synth_reconstruct.py 1 7 4
    $P -I experiments/bv_synth_reconstruct.py 2 9 4 --z3 40
    $P -I experiments/bv_synth_reconstruct.py 2 9 4 --ops '&|^*-+'
    $P -I experiments/bv_synth_reconstruct.py 3 7 4 --ops '&|^*-+'
    $P -I experiments/bv_synth_reconstruct.py 1 11 8 --ops '&|^*-+'

The commit hashes are those of the shallow clones made on 26 November 2026. A fresh shallow clone of
cvc5 or Ruler `main` may be newer; the `.rules`/`.opt` files used are small and stable.
Per-rule results (inputs, verdict, method, witness, z3 status and time) are in `out/*.jsonl`.

New files: `tools/rulecheck.py`, `tools/rules_external.py`, `experiments/bv_synth_reconstruct.py`,
`experiments/rulelists/*.tsv`, `out/*.jsonl`, `external/` (downloaded data), this file.

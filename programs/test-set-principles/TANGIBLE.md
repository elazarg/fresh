# Tangible result: saturating and min/max folds of LLVM, decided at every bit width

Theorems used, from `NOTES.md`: **Theorem W** (§6). Unsigned saturating arithmetic
(`uadd.sat, usub.sat, umin, umax, ~, 0, MAX`) forms the Łukasiewicz chain. So an identity holds at
every width iff it holds on `[0,1]`, iff it holds at one width `w` with `2^w − 1 > q^n·L/2`.
**Theorem O.3** (§7). For `smin, smax, neg, abs` (constants `MIN, MIN+1, 0, MAX`) and for
`smin, smax, ~`, an identity holds at every width `≥ 2` iff it holds at 2 bits.

Tags: **[proved]** argued here or in NOTES.md · **[verified]** machine-checked as stated ·
**[data]** counted, no proof · **[open]**.

## 0. Summary

* **What was collected.** 178 rewrite rules transcribed by hand from the C++ source of
  InstSimplify and InstCombine, plus 4 forms with a precondition substituted away and 10 negative
  controls. Separately, 758 fold instances harvested automatically from 45 regression-test files.
  Sources: llvm-project `a64589166b566f3d5ce0b064664ee55341c0e67c` (2026-11-26); see §1.
* **Headline 1 (negative): no LLVM fold fails at any width ≥ 2.** **[verified]** Every
  hand-transcribed rule (176 of 178) and every generic test instance (562 of 573) holds at
  **every** bit width. The few exceptions fail at width 1 only:
  * 2 rules and 11 test instances fail at width 1 and are proved valid at every width ≥ 2;
  * in the test instances the cause is our generalisation of the literal constants, not LLVM.
  The 10 negative controls are the guards that LLVM's own comments say are needed. Each fails
  as expected: dropping the guard gives a fold that fails at some width.
* **Headline 2 (the theorem's reach is narrow).** In the hand-transcribed set:
  * 42 rules fall in Theorem W's fragment (plus 2 substituted forms). Of these, 28 use only
    `umin/umax` (the 0–1 principle already covers them) and 6 only `umin/umax/~` (Kleene
    algebra, 2 bits suffice).
  * Only **8 genuinely need the Łukasiewicz structure**: 6 one-line InstSimplify identities and
    the two constant-combining rules `uadd.sat(uadd.sat(x,C2),C) → uadd.sat(x, uadd.sat(C,C2))`
    and its `usub.sat` analogue. A 9th, the `usub.sat`-of-`sub nuw` rule, joins after its
    precondition is substituted away.
  * 37 rules are in Theorem O's fragments.
  * 13 rules are covered only by Proposition W+ (U-terms under wrapping `+/−`). The remaining
    86 of 178 are outside every fragment, mostly because of wrapping `+/−`, `icmp/select`,
    poison flags, mixed signedness and signed saturation (§3, §4).
  * Among the test instances, the 15 MV-type instances are all one-operation identities such as
    `uadd.sat(a, 0) → a`.
* **Headline 3 (transfer from fixed-width proofs).** For every rule and test instance inside the
  fragments, the theorems turn one per-width proof into an all-width proof:
  * Theorem W bound: `w_W ≤ 8` for all fragment rules except 2 substituted forms (`w_W = 9`).
    It is `≤ 8` for all 56 U-instances in the tests.
  * Consequently a complete check at the test width (i8 or wider) already implies every width.
  * Theorem O: any single width ≥ 2 decides all widths ≥ 2.
  * This is the precise sense in which Alive2's fixed-width verification already says everything
    for these folds, and it is new as a *statement* (§5). For the 99 rules outside Theorems W/O
    those theorems say nothing. The all-width proofs there come from Proposition W+ (13 rules)
    and from a separate, elementary symbolic-width encoding (§2.3), not from the theorem.

## 1. Sources and what was read

`external/llvm/` is a sparse, blob-filtered, depth-1 clone (35 MB). It was read only and never
built or executed.

    git clone --depth 1 --filter=blob:none --sparse https://github.com/llvm/llvm-project.git external/llvm
    git -C external/llvm sparse-checkout set --no-cone '/llvm/lib/Transforms/InstCombine/*.cpp' \
        '/llvm/lib/Analysis/InstructionSimplify.cpp' '/llvm/lib/Analysis/ValueTracking.cpp' \
        '/llvm/test/Transforms/InstCombine/*sat*.ll' '/llvm/test/Transforms/InstCombine/*minmax*.ll' \
        '/llvm/test/Transforms/InstCombine/*min*max*.ll' '/llvm/test/Transforms/InstCombine/saturating-add-sub*.ll' \
        '/llvm/test/Transforms/InstSimplify/*sat*.ll' '/llvm/test/Transforms/InstSimplify/*max*' \
        '/llvm/test/Transforms/InstSimplify/*min*'
    # commit a64589166b566f3d5ce0b064664ee55341c0e67c

Hand-transcribed rules (file:line at that commit; full list in `llvm_folds.py`):

| source | rules |
|---|---|
| `InstructionSimplify.cpp` 6849–6868 (`foldMinMaxSharedOp`), 7179–7230 (min/max with constants), 7303–7335 (sat with 0 / MAX / self) | 61 |
| `InstCombineCalls.cpp` 2971–3058 (`uadd/usub/sadd/ssub.sat`) | 6 (+1 substituted, +2 controls) |
| `InstCombineCalls.cpp` 1264–1510, 1816–1870, 2182–2530 (min/max: clamp, neg nsw, `~` motion, abs, reassociation, factorisation, distribution) | 70 (+3 substituted, +3 controls) |
| `InstCombineAddSub.cpp` 986–1000, 1258, 1983, 2380–2411, 3019–3047 | 17 |
| `InstCombineSelect.cpp` 1160–1476 (select/icmp idioms → `uadd.sat`, `usub.sat`, `sadd.sat`, `ssub.sat`) | 24 (+5 controls) |

Not transcribed, because they depend on analysis results rather than being identities:
* overflow-based rewrites driven by known bits (`computeOverflow`);
* `isICmpTrue`/range folds;
* `xor` with a known power of two;
* width-changing `sext/zext/trunc` narrowing (`matchSAddSubSat`, `InstCombineCasts.cpp` 1177–1203);
* `i1`-only rules;
* `cttz/ctlz`, `shl`, `mul` combinations.

GCC `match.pd` was not examined.

Alive2 links: the tree contains **one** Alive2 link (`ValueTracking.cpp:4155`, unrelated). The
proofs cited in reviews live in commit messages and review threads, which were not downloaded.
"Alive2 verifies at the width in the test file" therefore refers to the test widths. **[data]**
In the harvested instances these are i8: 423, i32: 304, i64: 14, i16: 7, other: 10.

## 2. Method

### 2.1 Rules as identities with symbolic constants

A constant matched by `m_APInt(C)` becomes a universally quantified variable. A constant
computed by the fold becomes a term in those variables, for example:
* `Val->uadd_sat(*Val2)` becomes `uadd.sat(C, C2)`;
* `~C` becomes `bnot(C)`;
* `C1 − C0` becomes wrapping `sub(C1, C0)`.

Guards on constants become preconditions, for example `MinC s> MaxC`, `C ≠ MIN`, same sign and
no overflow. Flags (`nuw`, `nsw`, `abs(x, true)`) are poison conditions, checked with LLVM's
refinement rule: wherever the precondition holds and the source is not poison, the target is not
poison and equal. This handles LLVM's width-generic constants soundly:
* `m_AllOnes`, `m_Zero`, `m_One` and `getSaturationPoint` are the width-generic constants
  `M1, Z, ONE, SMIN/SMAX`;
* relations between constants are preconditions.

No rule needed to be excluded for its constants.

Precondition elimination by substitution **[proved]**. An order precondition `B ≤ A` describes
the image of `(A, B') ↦ (A, umin(B', A))`. So the conditional rule is valid iff the identity with
`B := umin(B', A)` is valid. This turns the following into pure identities (rows `/subst`):
* `umax(umin(x,A),B) → umin(umax(x,B),A)` for `B ≤ A`;
* the `nuw` precondition of `usub.sat(sub nuw C, a)`;
* `x, y ≠ MIN` for `neg nsw`, via `x := smax(x, MIN+1)`.

### 2.2 Deciding the fragment rules (the theorems)

* **U** (`uadd.sat, usub.sat, umin, umax, ~, 0, MAX`):
  * compute `n` (variables), `L` (variable occurrences), `q` (larger side) and
    `w_W = min{w : 2^w−1 > q^n L/2}`;
  * check all `2^{n·w_W}` inputs at width `w_W` (numpy, chunked, up to `2^27` inputs);
  * independently, decide the identity on `[0,1]^n` as a z3 linear-real-arithmetic query
    (Theorem W (iii)).
  * Either one is an all-width proof by Theorem W.4.
* **S** (`smin, smax, neg, abs`, constants `MIN, MIN+1, 0, MAX`) and **K** (`smin, smax, ~`):
  exhaustive at 2 bits, which decides all widths ≥ 2 by Theorem O.3. Width 1 is checked
  separately.
* **U+ring** (U-terms combined only *above* them by wrapping `+, −, neg`):
  * *Proposition W+ [proved]:* if the real identity `Σ ±s_i = Σ ±t_j` holds on `[0,1]^n`, then
    the wrapping identity holds at every width.
  * *Proof:* at cap `m = 2^w−1` each U-term equals `m·f(x/m)` exactly, because `Ł(m)` is a
    subalgebra of `[0,1]`. So both integer sums are equal, and hence equal mod `2^w`. ∎
  * This is sufficient, not shown to be necessary.

### 2.3 Deciding everything else: symbolic width (an extension, not the theorem)

Write `h = 2^{w−1}`. A word is an integer in `[0, 2h−1]`. Every operation used here is a
piecewise-linear function of `(h, operands)`:
* `uadd.sat = min(a+b, 2h−1)`;
* signed view `a − 2h·[a ≥ h]`;
* `sadd.sat` = clamp to `[−h, h−1]`;
* wrapping `add` = `a+b − 2h·[a+b ≥ 2h]`;
* `icmp` and `select`;
* the poison conditions of `nuw/nsw/abs`;
* the constants `0, 1, −1, MIN, MAX, MIN+1`.

Hence "valid for every integer `h ≥ 1`" is a quantifier-free linear integer arithmetic query,
decided by z3. **[proved]** It implies validity at every machine width, because at
`h = 2^{w−1}` the encoding *is* LLVM's semantics. It is complete except when a counterexample
occurs only at a non-power-of-two `h`. That never happened here: each such case was re-run with
`h ∈ {2^0..2^63}` and failed at an actual machine width.

* **[verified]** The encoding agrees with direct evaluation and with z3 bit-vectors on every
  operation, every input, at widths 1–4 (12,920 triples, `llvm_folds.py` self-test).
* **[verified]** Cross-checks for every rule:
  * z3 bit-vector checks at widths 1–16, 24, 32, 48, 64;
  * exhaustive evaluation at widths ≤ 6 when small enough;
  * all engines agree on every rule (`consistent=True` throughout `out/llvm_folds.out`).
* **[verified]** Every counterexample was re-evaluated by a separate python-integer evaluator at
  its width, and all were confirmed.

Novelty: none is claimed for §2.3. Translating bit-vectors to integer arithmetic for
width-independent reasoning is known (Niemetz et al., CADE 2019; NOTES §9). The only observation
is that for this operator set the translation is linear in `h`.

## 3. Results: hand-transcribed rules (`llvm_folds.py` → `out/llvm_folds.out`, `.json`)

| fragment | rules | all widths | fails somewhere |
|---|---|---|---|
| U (Theorem W) | 42 (+2 subst) | 42 (+2) | 0 |
| S (Theorem O.3) | 31 (+2 subst) | 31 (+2) | 0 |
| K (Theorem O.3, `smin/smax/~`) | 6 | 6 | 0 |
| U+ring (Prop. W+) | 13 | 13 | 0 |
| out (symbolic width only) | 86 | 84 | 2, at width 1 only |
| **total transcribed** | **178** | **176** | **2** |
| negative controls (guard removed) | 10 | 0 | 10 |

All entries are **[verified]**. The all-width verdicts are **[proved]** by Theorem W / O.3 / W+
or by §2.3.

### 3.1 Theorem W rules, with bounds

The 8 rules that genuinely use saturation (the rest of U is `umin/umax[/~]`):

| rule | identity | n | L | q | w_W | exhaustive at w_W | `[0,1]` |
|---|---|---|---|---|---|---|---|
| `simp.uadds.max` (IS:7303) | `uadd.sat(x, MAX) → MAX` | 1 | 1 | 1 | 1 | ✓ | ✓ |
| `simp.uadds.zero` (IS:7314) | `uadd.sat(x, 0) → x` | 1 | 2 | 1 | 2 | ✓ | ✓ |
| `simp.usubs.zero_lhs` (IS:7324) | `usub.sat(0, x) → 0` | 1 | 1 | 1 | 1 | ✓ | ✓ |
| `simp.usubs.max_rhs` (IS:7324) | `usub.sat(x, MAX) → 0` | 1 | 1 | 1 | 1 | ✓ | ✓ |
| `simp.usubs.self` (IS:7329) | `usub.sat(x, x) → 0` | 1 | 2 | 2 | 2 | ✓ | ✓ |
| `simp.usubs.zero` (IS:7333) | `usub.sat(x, 0) → x` | 1 | 2 | 1 | 2 | ✓ | ✓ |
| `calls.uadds.combine` (IC:3027) | `uadd.sat(uadd.sat(x,C2),C) → uadd.sat(x, uadd.sat(C,C2))` | 3 | 6 | 3 | 7 | ✓ (2^21) | ✓ |
| `calls.usubs.combine` (IC:3028) | `usub.sat(usub.sat(x,C2),C) → usub.sat(x, uadd.sat(C,C2))` | 3 | 6 | 3 | 7 | ✓ | ✓ |
| `calls.usubs.nuwsub/subst` (IC:3003) | `usub.sat(usub.sat(C, umin(a,C)), C1) → usub.sat(usub.sat(C,C1), umin(a,C))` | 3 | 8 | 4 | 9 | ✓ (2^27) | ✓ |

Lattice-only and Kleene rules have `w_W` between 2 and 8:
* `foldMinMaxSharedOp`;
* `factorizeMinMaxTree` (`w_W = 8`);
* reassociation (7);
* `max(~a, ~y) → ~min(a, y)` and its relatives (4–7);
* `calls.umax.clamp_canon/subst` (9).

All are exhaustive-✓ and `[0,1]`-✓. **[verified]** For these, the 0–1 principle (lattice) and
Theorem O.3 (Kleene, 2 bits) give much smaller decisive widths. Theorem W is not needed.

### 3.2 The two width-1 failures

**[verified; reachability open]**
* `InstCombineSelect.cpp:1388`: `(a == INT_MAX) ? INT_MAX : a + 1 → sadd.sat(a, 1)`.
  * At i1, `INT_MAX = 0` and `1 = −1`.
  * At `a = 0` the source gives `0`, while `sadd.sat(0, −1) = −1`.
  * Direct evaluation confirms this.
  * Proved valid at every width ≥ 2 (symbolic `h ≥ 2`).
* `InstCombineSelect.cpp:1428`, threshold `INT_MIN − C + 1` variant, with `C < 0`:
  * fails at i1 for `x = 1, C = 1`;
  * valid at every width ≥ 2.

The code has no `i1` guard. Whether InstCombine can reach these matchers at `i1` is **[open]**.
It is probably not reachable: `add i1` is canonicalised to `xor`, and `i1` selects with constant
arms are turned into logic first. We did not run `opt`. **This is not a demonstrated
miscompile.**

### 3.3 Negative controls (guards that LLVM documents)

**[verified]** Each control fails, with a counterexample confirmed by direct evaluation:
* `ssub.sat(X,C) → sadd.sat(X,−C)` without `C ≠ MIN` fails at every width.
* Combining two `sadd.sat` with constants of *different* sign fails at widths 2–64, e.g.
  `x=3, C2=1, C=1` at 2 bits. This is the case the code refuses.
* `smax(−x,−y) → −smin(x,y)` without `nsw`:
  * fails at 2 bits, hence by Theorem O.3 at every width ≥ 2;
  * the `nsw`-substituted form is valid by the 2-bit check.
* `umax(smax(x,C0),C1) → smax(x, umax(C0,C1))` without non-negativity.
* Distribution without `nuw`.
* `(X u> ~C−1) ? −1 : X+C` with `C = −1` allowed (the comment "Negative one does not work
  here").
* `(X u≥ −C)` with `C = 0` allowed ("Zero does not work").
* The wrap check with `u≤` ("only valid for strict comparison").
* The `sadd.sat` threshold rule without `C > 0`.
* `INT_MAX − X` without `nsw`.

## 4. Results: harvested test instances (`llvm_tests_harvest.py` → `out/llvm_tests.out`, `.json`)

**Parsing [data].**
* 2,638 test functions in 45 files.
* 942 parse in the supported subset: scalar or splat-vector integers, a single width, the
  operations of §2.3, `call void @use`.
* Not parsed:
  * 637 have `i1` results (`icmp` tests);
  * 271 have other signatures (pointers, floats, multiple returns);
  * 146 mix widths;
  * the rest use `and/or/shl/mul/sext/...`, `poison/undef`, `llvm.assume`, or `range(...)`
    argument attributes (preconditions, deliberately rejected).
* 184 are unchanged by `opt` (negative tests).
* That leaves **758 fold instances**.

**Re-verification at the test width [verified]: 758 / 758.** This is the per-width claim of the
test file, and it checks the parser. A first run reported 4 failures in `minmax-fold.ll`
`test_umin_sub1_nuw*`. The cause was the argument attribute `range(i32 1, 0)` (`w ≠ 0`), which
the parser had dropped. It is now rejected as a precondition.

**Generalisation.** Literals `0, 1, −1, MIN, MAX, MIN+1` become width-generic constants. Any
other literal makes the instance width-specific: 185 such "concrete-constant" instances (e.g.
`uadd.sat(uadd.sat(a,10),20) → uadd.sat(a,30)` at i8) are not generalised. The C++ rule behind
them is the symbolic one in §3.

| fragment | instances | valid at every width | notes |
|---|---|---|---|
| U | 56 | 56 | 38 lattice, 3 Kleene, 15 MV (all single-op: `uadd.sat(a,0)`, `usub.sat(a,a)`, …); `w_W ≤ 8` for all, ≤ test width for all 56 |
| S | 38 | 38 | 2-bit check |
| K | 2 | 2 | 2-bit check |
| U+ring | 27 | 27 | e.g. `umin(a,b)+umax(a,b) → a+b`, `sub(add(x,y), umin(y,z)) → add(x, usub.sat(y,z))` |
| out | 450 | 439 | reasons (an instance can have several): icmp/select 362, wrapping ± 125, mixed signedness 41, poison flags 36, constant 1 (25), signed saturation 16 |
| concrete-constant | 185 | — | width-specific by construction |

All counts are **[verified]**. The 11 out-instances that fail do so **only at width 1** and are
proved valid for all widths ≥ 2. They are artifacts of our generalisation, because `1 = −1` and
`MIN+1 = 0` at one bit:
* `adjust-for-minmax.ll` `smax2`, `smin3`, `smin3_vec`;
* `minmax-fold.ll` `test_umax_smax1`, `test_smax_add1_nsw*` (3);
* `saturating-add-sub.ll` `sadd_sat_eq_int_max` (the rule of §3.2);
* `select-min-max.ll` `smax_smin`;
* `maxmin_intrinsics.ll` `smax_smax_constants_commute3`, `smin_smin_constants_commute3`.

For instance, `smax(smax(−1,x), MIN+1) → smax(−1,x)` holds iff `−1 ≥ MIN+1`, which is false
only at 1 bit. The C++ rules state such constants relationally, so these are not LLVM defects.

## 5. Comparison with the state of the art

* **What Alive2 and the tests establish.** Correctness at the widths in the test file (here
  mostly i8 and i32), for the concrete constants in the test.
* **Where our all-width statement adds information** (all **[proved]** unless noted):
  1. *Fragment rules (U, S, K: 81 transcribed rules + 4 substituted; 96 test instances).*
     Theorem W.4 / O.3 make a complete check at **one** sufficiently large width equivalent to
     all widths. For every one of them the decisive width is ≤ 8: `w_W` for U, 2 for S/K. So an
     exhaustive or complete Alive2 run at i8 *already certifies every width*. Exceptions are the
     two substituted forms with `w_W = 9`, which need i16 or wider. That transfer is new
     information as a statement. As a correctness result it is unsurprising: every such rule
     also holds trivially.
  2. *Only 8 (9 with substitution) of these depend on Łukasiewicz structure.* For the rest the
     0–1 principle or the Kleene 2-bit principle gives the same with smaller widths. The
     constant-combining rules `uadd.sat∘uadd.sat` and `usub.sat∘usub.sat` (IC:3027–3028) are the
     only non-trivial LLVM rules where Theorem W is the natural proof.
  3. *Symbolic-constant form.* Tests check one constant pair (10, 20) at i8. The all-width proof
     covers all constant pairs at all widths at once. For U rules Theorem W does this. For the
     signed combine (IC:3027, same-sign guard) and the `sadd.sat` select idioms it is §2.3.
  4. *Outside Theorems W/O (99 rules = 13 U+ring + 86 out; 477 generic instances).* Theorems W and O give nothing; Prop. W+ covers the 13 + 27 U+ring cases. The
     all-width proofs come from the symbolic-width LIA encoding, which is elementary. Signed
     saturation remains outside Theorem W (NOTES §10 item 4 is still **[open]**). The LIA method
     decides individual signed rules but gives no small-width principle.
* **Width-generic constants.** LLVM's C++ always states constants width-generically:
  * `m_AllOnes`, `m_Zero`, `m_One`;
  * `getSaturationPoint(IID, BitWidth)`;
  * `APInt` relations `C0 == C1+1`, `~C`, `−C`, `C1−C0`, `uadd_sat`.

  We modelled each as a variable or a term, with exact preconditions. None had to be excluded.
  The only width-sensitive point found is that the constant `1` coincides with `−1` and `MIN+1`
  with `0` at width 1 (§3.2, §4).

**Honest bottom line.**
* Theorem W's fragment is too narrow for most real folds: 44 of 182 hand rules, with 9 using
  saturation non-trivially. Real folds mix in wrapping arithmetic, comparisons, flags and
  signedness.
* Every fold inside the fragment holds, and its all-width validity was already implied by a
  complete i8 check.
* The concrete deliverables are three:
  * the explicit per-rule bounds (`w_W ≤ 9`), which make "i8 or i16 exhaustive ⇒ all widths" a
    theorem for these rules;
  * an all-width proof of all 178 transcribed rules at widths ≥ 2 and at width 1 except for 2
    rules;
  * no counterexample to any LLVM fold at any width ≥ 2.

## 6. Reproduction

    cd ~/workspace/fresh/test-set-principles
    /home/ubuntu/workspace/fresh/.venv/bin/python llvm_folds.py > out/llvm_folds.out          # ~3.5 min
    /home/ubuntu/workspace/fresh/.venv/bin/python llvm_tests_harvest.py > out/llvm_tests.out  # ~3.5 min

`foldcheck.py` is the engine:
* parser, the four semantics (`evn`, `bv`, `lia`, `lra`), fragment classifier, Theorem W bound;
* z3 5.4.1, numpy 2.5.5.

Outputs:
* `out/llvm_folds.{out,json}`: per-rule fragment, bound, verdicts, counterexamples and their
  direct re-evaluation;
* `out/llvm_tests.{out,json}`: per-instance results.

Peak memory is below 1 GB. Nothing outside `programs/test-set-principles/` was written. `external/` is
untrusted input and was only read.

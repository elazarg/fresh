# Closing the `qsynth_ea` gap

Scope: `lib/nested.py`, `lib/bitserial.py`, `lib/datasets_run.py`, `tests/test_bitserial.py`, new `tests/test_nested.py`.
`lib/mbatool.py` and `NOTES.md` are untouched. Public entry points keep their conventions:
`nested.equal(e1, e2, vars) -> (bool, N)` with `N.opaque` a list of `(name, AST)`;
`bitserial.check(e1, e2, vars) -> ("equal", None) | ("different", (inputs, width)) | ("unknown", reason)`.

## 1. Numbers

`qsynth_ea.txt` (GAMBA repository, 500 pairs), same driver, same machine:

| | proved | how | unknown | timeout | time |
|---|---|---|---|---|---|
| before | 404 | 55 minterm form + 229 abstraction + 120 automaton | 94 | 2 | 79 s |
| after | **500** | 55 canonical form (no opaque atom) + 445 normal form modulo the atom relations | 0 | 0 | about 1.5 s |

No pair of this file needs the automaton any more. Every proof is an all-width proof and is
cross-checked on random 64-bit inputs by the independent interpreter (`datasets_run.interp`); as
a second opinion z3 was run at 8 bits on the 24 shortest of the 96 formerly undecided pairs:
17 `unsat` (equal), 7 timeouts at 15 s, no `sat`.

Re-run of the other files of NOTES.md section 8 (all were at 100 % and still are):

| file | pairs | before | after |
|---|---|---|---|
| MBA-Blast `dataset1` | 62 | 62 | 62 |
| MBA-Blast `dataset2` 8/16/32/64-bit | 4 × 2500 | all | all |
| GAMBA `mba_obf_linear` | 1000 | 1000 | 1000 |
| GAMBA `neureduce` | 10000 | 10000 | 10000 |
| GAMBA `mba_obf_nonlinear` | 1000 | 680 + 320 | 680 + 320 |
| GAMBA `mba_flatten` | 3000 | 2940 + 60 | 2940 + 60 |
| GAMBA `syntia` | 500 | 382 + 118 | 382 + 118 |
| GAMBA `loki_tiny` | 25000 | 13054 + 10456 + 1490 automaton | 13054 + 11891 + 55 automaton |
| GAMBA `qsynth_ea` | 500 | 404 | **500** |

51,062 pairs, 51,062 proved, none refuted, no interpreter disagreement; the twelve files take
47 s together (the old pipeline needed 79 s for `qsynth_ea` alone).
`python -I lib/datasets_run.py --legacy FILE` runs the old pipeline for comparison.

## 2. Diagnosis: the 94 were not "products feeding carries"

NOTES.md section 8 says the undecided pairs are ones where a product of variables feeds a carry
and that nothing short of bit-blasting decides them. That is not what was wrong. `qsynth_ea` is
produced by rewriting every operator of the ground truth with an MBA identity of its (already
rewritten) arguments. Each such step is a polynomial identity *once equal arguments are known to
be equal*, and that is where the old code failed:

* Opaque atoms were shared only when their minterm polynomials were literally equal. In line 137,
  `c*(b+c)` occurs once as written and once as `(c&u)*(c|u) + (c&~u)*(~c&u)` with `u = b+c`.
  These are the same number only modulo the relation `u = b+c`, so two unrelated atoms were
  created and the bits of one number were treated as independent of the bits of the same number.
* Recognition of bitwise arguments ignored the relations (NOTES.md, open point 5): with
  `u = ~(a+d)`, the argument `(u|a) + (a+d) + 1` is the bitwise function `a & ~u`, but only
  after `a+d+1` is rewritten to `-u`.
* The two timeouts (lines 72 and 284) were the elimination step: 2 variables + 4 opaque atoms
  give 63 minterm variables, and substituting into a polynomial of degree 4 to 5 with `Fraction`
  coefficients expands densely. Both pairs now take 0.03 s.

All 94 + 2 pairs are consequences of ring identities modulo the atom relations; none needs any
fact about the bits of a product.

## 3. What changed, and why each step is sound

### 3.1 `lib/nested.py`: normal form modulo the relations

*Coordinates.* For a set `W` of atoms let `a_W` be the AND of the atoms in `W` (`a_∅ = −1`).
The `a_W`, `W ≠ ∅`, are a unitriangular integer change of basis of the free minterms
(`a_W = Σ_{c ⊇ W} t_c`), so Theorem A holds verbatim: a polynomial in the `a_W` of independent
variables vanishes at every width iff it is the zero polynomial. A bitwise function of the atoms
is `Σ_W α_W a_W` with integer `α` (its multilinear form; AND is multiplication with
`a_W a_V → a_{W∪V}`) and mentions only sets inside its own support. Nothing is ever lifted to
the `2^k − 1` minterms of all atoms, which is what made six atoms the old limit.

*Relations become substitutions.* An opaque atom `u` is created for an arithmetic value `E`
under a bitwise operator; `u` is by definition the word `E`, so `a_{u} = E` holds at every width,
with `E` a polynomial in the `a_W` of earlier atoms. In this basis the relation eliminates one
variable, so the quotient of `Z[a_W]` by all relations has the normal form "substitute
`a_{u} := E_u`". It is the elimination of the old `difference` docstring (`T_c`, `s_c`) written in
coordinates where it is a plain substitution, with integer coefficients throughout. Every value
is kept in this N-form. *Soundness:* each step replaces a number by an equal number mod `2^n`;
`test_normal_form_semantics` checks that the N-form of a random expression, evaluated with the
atoms computed from their definitions, equals the interpreter's value.

*Recognition modulo the relations* (weakness 1). When a bitwise operator meets a value `p`
(an N-form), `_recognise` looks for a bitwise function `f` of the atoms with `N(f) = p`:
lookup of `p` and `−1−p` among the definitions (this is atom sharing, now modulo the
relations), else a search over the coefficients `α_{u} ∈ {−1, 0, 1}` of the opaque atoms that
occur in the linear part of `p`, latest atom first; the remaining `α_W` are read off. *Soundness
does not rest on the search:* a candidate is used only after `b_valid` confirms that its truth
table is 0/1-valued and `number(f) == p` holds exactly. Then `f` and the value are equal numbers
at every width, hence equal bit by bit. A missed `f` only costs completeness (one more atom
with a true relation).

*Sharing and caps* (weakness 4). Subexpressions are hash-consed structurally, so a repeated
subtree is evaluated once. Size caps (`MAX_TERMS`, `MAX_WORK`, `MAX_SUPPORT`) raise `TooLarge`,
which the driver treats as "undecided", never as an answer. No benchmark pair hits a cap.

The first implementation is kept as `LegacyNested` / `legacy_equal`; `test_dominates_legacy`
checks that everything it proved is still proved.

### 3.2 `lib/bitserial.py`: the automaton runs on the remainder (weakness 2)

`NormalMachine` takes the remainder `d = N(e1) − N(e2)` and the atom definitions:

* one adder (constant + integer combination of bit streams, state = carry) per opaque atom in
  the cone of influence of `d`, computing the bits of `u` from `E_u`, and one adder for `d`,
  whose output must be 0 at every position;
* the linear parts are exact. Without products of variables the machine is therefore a decision
  procedure, as before; `test_two_machines_agree` checks on 800 random pairs that it returns the
  same verdict and the same shortest counterexample width as the old syntax-compiled automaton;
* nonlinear parts: the lattice spanned by the nonlinear parts of all polynomials in the cone is
  replaced by a basis of its *saturation* (`saturated_basis`, unimodular column reduction), and
  each basis vector is one free input stream. Each nonlinear part is an exact integer combination
  of the streams, so all linear dependencies between different products are kept, and because
  the basis is saturated nothing else is lost relative to "one free stream per monomial".
  *Soundness:* the true product values are one admissible choice of stream values;
* simulation is bit-sliced: for a fixed carry state every node bit is a `2^m`-bit integer (its
  truth table over the `m` input letters), adders are ripple adders on bit planes, successor
  states are found by partition refinement. Carry bounds: with `S = Σ|coef|` and
  `C = max(|const|, S)` the carry stays in `[−C, C]`, and the plane count covers `C + S`.

Three additions on top, each sound on its own:

1. **Exact prefix** (weakness 3, see section 4). The low `K` bits of everything are determined
   by the low `K` bits of the variables. `prefix_states` evaluates them exhaustively, exactly,
   and the automaton continues from the set of carry states so reached, with product streams
   free from position `K` on. A nonzero low part is a genuine counterexample. `K = 1 … 4` are
   tried while the answer is "differs only because products are free".
2. **Exact refutation over Z** (`refute`). Inputs may be arbitrary integers read as infinite
   two's-complement words; every operation and every atom has an exact integer value there
   (`Nested.exact`), which reduces mod `2^n` to the `n`-bit value. If `d` evaluates to `D ≠ 0`,
   the two sides differ at width `v_2(D) + 1` on the inputs reduced to that width.
3. **Verified linear relations** (`reduce_by_relations`). The definitions do not generate every
   true relation: `y & 2y & −y = 0` holds by a carry argument and is not in the ideal. Candidate
   `Z`-linear relations between the AND-monomials occurring in `d` and in the definitions it
   depends on are read off the rational null space of exact integer samples; each candidate is
   used **only after the automaton has proved it at every width**. Proved relations then rewrite
   `d` and (when the result is integral) the definitions, and the automaton runs on what is left.
   *Soundness:* rewriting with proved relations and rational coefficients gives `D·d ≡ d'` at
   every width for some nonzero integer `D`; if `d' ≡ 0` at every width then `D·d ≡ 0` at width
   `n + v_2(D)`, and since every expression is a T-function (low bits depend on low bits only)
   `d ≡ 0` at width `n`.

`check` = normal form, automaton, prefixes, refutation, relations, then the old syntax
automaton as a fallback. "equal" and "different" are certain; everything else is "unknown".

### 3.3 `lib/datasets_run.py`

The normaliser runs first. No opaque atom and zero remainder is `proved` (Theorem A in the
`a_W` basis; the count per file equals the old "minterm form" count). Zero remainder with
atoms is `proved-nested`. A nonzero remainder without atoms is a polynomial MBA that is not an
identity and goes to the old fixed-width analysis of `mbatool`. Otherwise the remainder goes to
`check_remainder`; a counterexample is confirmed with `interp` before `DIFFERENT` is printed,
and if everything fails a small exhaustive/random search with `interp` is the last step.

### 3.4 Tests

`tests/test_mbatool.py` is unchanged and passes. `tests/test_bitserial.py` passes; two tests were added
and one assertion was replaced by a stronger one (a "different" verdict used to be compared with
"equal up to 4 bits"; a witness may now be wider, so the witness itself is evaluated).
New `tests/test_nested.py`, everything against the independent interpreter:

| test | size | result |
|---|---|---|
| N-form evaluates to the value of the expression | 1500 expressions, widths 1, 2, 3, 7, 64 | all |
| agreement with `mbatool` on polynomial MBA (both complete) | 1304 pairs | identical verdicts |
| dominates the first implementation | 700 pairs | 418 old proofs kept, 54 new |
| node-by-node obfuscation is proved | 600 generated pairs | all |
| near misses (one node of a true identity changed) | 1200 | 148 still equal, 1050 refuted, 2 unknown; no false "equal"; every "equal" confirmed on all inputs up to 3 or 4 bits and on random wider ones; every "different" witness checked |
| random, mutated and half-obfuscated pairs with products | 900 | same |
| recognised bitwise functions re-verified | about 3400 | all |
| saturated lattice bases | 300 | exact reconstruction, full rank mod 2 |
| near misses of the real benchmark (`python -I tests/test_nested.py qsynth_ea.txt`) | 1000 mutants of the 500 lines | 164 still equal (confirmed), 836 refuted (witness checked), 0 unknown |

No unsound verdict was observed in any run.

## 4. Products feeding carries: what is exactly true, what is used, what is not

Bit `j` of a product depends on bits `0..j` of the factors and on nothing else, and the low `K`
bits of a product are a polynomial function of the low `K` bits of the factors. So the first
`K` bits can be made exact for any fixed `K` (addition 1 above), which decides statements such as
`(x*y)&1 == x&y&1`, `(x*x)&2 == 0`, `(x*(x+1))&1 == 0`. Multiplication is not finite-state, so no
bounded lookahead and no finite carry state is complete: the checker is exact on the low `K ≤ 4`
bits and treats the higher bits of every product as free, subject to all linear dependencies
between products and to all ring identities (normal form). I added nothing specific to squares
or to particular bit positions.

## 5. What remains undecided, exactly

On the public benchmark files: nothing.

In general the checker answers "equal" iff one of the following holds, within the size caps:

* the difference is zero in `Z[a_W]` modulo the atom definitions (complete for polynomial MBA);
* the remainder is zero for every assignment of the product streams above bit `K` (complete
  when no product of variables reaches the remainder's cone: Presburger with bitwise operators);
* the same after rewriting with automaton-proved linear relations between AND-monomials.

A true identity is missed when it needs a property of a product at unbounded bit positions.
Among generated near misses (a true node-by-node obfuscation with one node changed) the
undecided ones were 6 of 1500 from the built-in generator and 3 of 2000 mutants of benchmark
lines (separate runs with other seeds than the test file, which has 2 of 1200 and 0 of 1000); no counterexample was found for any of them by exhaustive search up to 12 input bits and
random wider inputs, so they are presumably true identities (not proved). They fall into three
kinds, each with a minimal representative kept in `test_automaton_on_products` or below:

1. **Valuation of a product.** `(x*x) & ((x & −x) − 1) == 0`: a product is zero below the lowest
   set bit of any factor. All three benchmark mutants are of this kind (e.g. a mutant of line 462
   needs "`e*e + d` agrees with `d` below the lowest set bit of `e`").
2. **A factor confined by a constant mask.** `(b&1)*(b&1) == b&1`, `(x&2)*(x&2) == 2*(x&2)`.
   Here the product *is* finite-state, but the checker does not use that a masked factor is
   bounded. (Constants under bitwise operators are outside the theory of NOTES.md section 9; they
   are handled as opaque atoms.)
3. **Zero divisors by case split.** `f*g == 0` because for every input one of two carry-defined
   factors vanishes, e.g. `(b & ~(b+1)) * (1 + (b & (b+1)) − (b & (b+2)))`.

Two further, smaller sources of incompleteness, neither observed on a benchmark:

* linear relations are searched only between AND-monomials that already occur in the remainder
  or in the definitions it depends on, and a relation whose proof itself needs kind 1 to 3 is
  not found;
* recognition can miss a bitwise function when two different truth tables are equal as numbers
  (some joint bit pattern of the atoms never occurs); the resulting extra atom is computed
  exactly by the automaton whenever its definition is product-free.

A sound next step for kind 1 would be a "zero prefix" rule (a product stream is 0 as long as
one factor has been 0 so far, one flag per factor in the automaton state) and for kind 2 exact
multiplication by a bounded factor. I did not add them: they are separate rules for separate
shapes, and the exact valuation `v_2(xy) = v_2(x) + v_2(y)` already needs a counter.

## 6. For the owner of NOTES.md

* Section 7, third bullet and section 6, item 5: recognition modulo the relations is done.
* Section 8, last row and last sentence: `qsynth_ea` is 500 of 500; the stated reason for the
  94 undecided pairs was wrong (section 2 above). The totals become 51,062 of 51,062.
* Section 8, `loki_tiny`: the split is now 13054 + 11891 + 55.

## 7. Reproduce

    python tests/test_mbatool.py && python tests/test_bitserial.py && python tests/test_nested.py
    python -I lib/datasets_run.py /path/to/qsynth_ea.txt            # 500 pairs  proved=55  proved-nested=445
    python -I lib/datasets_run.py --legacy /path/to/qsynth_ea.txt   # old pipeline: 404 proved, 94 unknown, 2 skipped
                                                                # (93 + 3 on a loaded machine: line 426 sits near the 10 s limit)
    python -I tests/test_nested.py /path/to/qsynth_ea.txt             # adds the near-miss test on the benchmark

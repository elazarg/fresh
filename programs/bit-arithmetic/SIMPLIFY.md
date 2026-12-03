# From checker to simplifier: `lib/simplify.py`

The checker in this directory decides whether two given MBA expressions are equal. A reviewer's
fair objection: on every benchmark pair it was handed the answer. `lib/simplify.py` takes **one**
expression and produces a short one, and reports it only together with an all-width proof that it
equals the input. `tools/simplify_eval.py` measures how short, against the ground truths of the public
benchmarks, which the simplifier never sees.

Status legend as in NOTES.md: **[proved]**, **[verified]** machine-checked, **[data]** measured,
**[heuristic]** no guarantee of any kind beyond correctness.

    python lib/simplify.py "(x&y)*(x|y) + (x&~y)*(~x&y)"                    x*y          [17 -> 3 nodes, minterm]
    python lib/simplify.py "-4*(x&y)-(x^y)+5*(~(x|y))-(~(x^y))-(~y)-(x|~y)-(~x)"   -4*x - 3*y - 1   [32 -> 9, minterm]
    python lib/simplify.py "x*y + x + y + 1"                                ~x*~y        [9 -> 5, minterm]
    python lib/simplify.py "x*x*x - 3*x*x + 3*x - 1"                        (x - 1)**3   [17 -> 5, minterm]
    python lib/simplify.py "(x+y) - ((x+y)&z)"                              (x + y)&~z   [9 -> 6, nested]
    python lib/simplify.py "((x*x + y) & z) + ((x*x + y) | z) - z"          x*x + y      [17 -> 5, nested]
    python lib/simplify.py "(x - y)&~((y - x)&(2*y - 2*x))"                 x - y        [16 -> 3, automaton]

The last word is the existing checker that proved output = input at every bit width.

## 1. What is guaranteed, and what is not

* **Correctness [proved, by the existing checkers].** `simplify()` returns `verified` =
  `minterm` (canonical polynomials equal, Theorem A), `nested` (`nested.equal`) or `automaton`
  (`bitserial.check`): an end-to-end proof, input against output, at every width. Otherwise it
  says `stepwise` — REMOVED after review, see programs/bit-arithmetic/NOTES.md §10: such candidates are no longer returned — (each rewrite step was proved by one of those checkers, but the end-to-end check
  did not decide; equality then follows from congruence and substitution, which is an argument
  of mine and not a run of a checker; this did not occur in the evaluation) or `identity`
  (nothing shorter found, input returned). For the first three statuses the simplifier adds no
  trusted code: a bug in it can make the output long, not wrong, as long as the three checkers
  are right. (`tools/simplify_eval.py` additionally compares input and output on random 64-bit values
  with its own interpreter; no disagreement in any run.)
* **Canonical output [verified on the benchmarks].** For polynomial MBA the computed output is a
  deterministic function of the conjunction-basis polynomial on the variables it depends on, so
  two inputs that are equal at every width give the same string. The one exception is built in:
  if that string is longer than the input, the input is returned.
* **Shortness [heuristic]**, except where the oracle of §2.4 applies. "Shorter than the ground
  truth" below mostly means that the benchmark ground truths are not shortest forms.

Size = number of AST nodes: variables, constants and operators; a negative literal or a negative
leading coefficient (`-3*x`) costs nothing extra; parentheses are free. The same count is applied
to the outputs and to the ground truths.

## 2. Method

### 2.1 Canonical form, in the conjunction basis

`mbatool` gives the polynomial `P` in the free minterms. The simplifier moves it to the
*conjunction basis* `x, y, x&y, …` (one variable per nonempty set `S` of variables, the AND of
`S`). This is a unimodular linear change of coordinates (`t_c = Σ_{S ⊇ c} ±b_S`), so it is as
canonical as the minterm form, and two things become visible at once **[proved]**:

* `P` does not depend on a variable iff no conjunction containing it occurs;
* `P` is a sum of functions of disjoint groups of variables iff the monomials split that way.

It is also much sparser on real inputs: `x*y` is one monomial instead of four, and with six atoms a
product of three variables has 32³ minterm monomials. The change of basis is done one variable at
a time (`y_c = t_c + t_{c|i}`), which only ever substitutes two-term forms.

### 2.2 Degree ≤ 1: exact search over combinations of truth tables  **[heuristic search, exact arithmetic]**

A linear MBA is its *signature* `s` (the value on each of the `2^k` truth-table rows). An
expression `d + Σ a_i·B_i` with truth tables `B_i` exists iff every `s_c + d` is the sum of the
`a_i` whose `B_i` contain row `c`. Candidates:

1. value partition: one table per distinct value;
2. the conjunction basis and the disjunction basis (Möbius transforms of `s`) — this is what
   finds `w + x + y + z`;
3. *subset-sum coefficient sets*: small multisets `{a_i}` such that every value is a subset sum
   (searched by "next coefficient = an uncovered value minus an existing subset sum", plus one
   redundant coefficient), then every way of assigning subsets to rows, up to a cap.
   `x + y`, `(x^y) + 2*(x&y)` and `(x|y) + (x&y)` are three such choices for the values `{1, 2}`;
4. each of these for several constant shifts `d` (which is how `~x` competes with `-x - 1`).

Each truth table is printed by a table of shortest formulas over `~ & | ^` — exact for ≤ 3
variables (256 functions, computed by increasing size; checked against brute force for 2), a
cofactor decomposition of the table and of its complement beyond that. The cheapest candidate
by node count wins; ties go to fewer terms, then fewer minus signs. This is SiMBA's idea
(a linear MBA is determined by its signature, look for a nice basis) with a wider candidate set;
the arithmetic is exact and the result is checked against `P`, so no sampling is involved.

### 2.3 Degree ≥ 2  **[heuristic]**

1. Exact factorisation over `Z` (sympy), preceded by a cheap irreducibility certificate: restrict
   the polynomial to a random integer line; if the univariate restriction has full degree and is
   irreducible, so is the polynomial **[proved]** (a failed certificate proves nothing and the
   full factorisation runs). Each factor is simplified recursively, with either sign: `x + 1`
   becomes `-(~x)`, so `x*y + x + y + 1` prints as `~x*~y`.
2. If the whole does not factor: split off the part of degree ≤ 1 and factor the rest; also try
   to *complete* the product (replace a homogeneous linear factor `F` by `F + 1` and simplify the
   remainder), which turns `x*y + x + y + z + 1` into `~x*~y + z`.
3. Otherwise homogeneous components, then Horner collection on the conjunction that occurs in
   most monomials, then the plain list of monomials.
4. A common integer factor is pulled out when that is shorter.

### 2.4 The exact oracle  **[proved minimal within its grammar; table verified]**

`oracle(k)` enumerates polynomial MBA expressions by increasing node count and keeps **one
representative per canonical polynomial**. This is enumerative synthesis with observational
equivalence replaced by exact equivalence: Theorem A makes the canonical polynomial a complete
invariant, so no two inequivalent expressions are merged and no equivalent one is kept twice.
Because expressions are built from representatives, the first representative found is a shortest
expression of its class in the grammar

    variables, 0, ±1, ±2;  ~  -  +  -  *  &  |  ^;  bitwise operators only on bitwise arguments;
    every subexpression of degree ≤ 4 with coefficients ≤ 1024

Sizes: 1 variable to 9 nodes (1,685 classes), 2 variables to 9 nodes (19,880), 3 variables to 7
nodes (8,249); about 3 s to build, on first use. `test_oracle_table` checks every entry and
compares the sizes with a brute-force enumeration of all 31,162 trees of up to 5 nodes.

Use: (a) if the heuristic output is longer than the table entry for the same polynomial, the entry
is returned; (b) an output that *is* in the table at its own size is **certified shortest** in
that grammar (column `shortest` below). It is the "exact fingerprint" of the earlier notes used as
a lookup key with no false matches. It says nothing about expressions that need other constants
(`5*x - 3` is not in the table) or that are larger than the table.

### 2.5 Nested MBA: inside-out, with the relations of the opaque atoms  **[sound; heuristic]**

For `(x+y) - ((x+y)&z)` the minterm calculus does not apply. As in `lib/nested.py`, an arithmetic
argument `E` of a bitwise operator becomes an atom `u` (shared between equal arguments; the atom
stands for `E` or `~E`, whichever prints shorter), and the expression becomes a polynomial MBA
`p` over variables and atoms. The simplifier works bottom-up — children first, then the node —
and at each node does two things.

*First, without relations* **[proved step]**: every outermost arithmetic argument of a bitwise
operator is replaced by a fresh variable (the same argument by the same variable; an argument
whose values on four random 64-bit inputs equal, or complement, those of an earlier one shares
its variable once `nested.equal`/`bitserial.check` has proved that relation — the fingerprint
only proposes). What is left is a polynomial MBA in few variables, simplified by §2.2–2.4; the
rewrite is an identity in the fresh variables, checked by canonical forms, hence valid after
substituting the arguments back. This recognises `(A&B)*(A|B) + (A&~B)*(~A&B) = A*B` for
arbitrarily nested `A`, `B` at the cost of one small polynomial.

*Then, with relations*: several members of the coset `p + (relations u_j = E_j)`:

* `p` itself;
* `p` with all relations eliminated exactly (the substitution of `lib/nested.py`); **if no atom
  survives, the expression was a polynomial MBA in disguise** and §2.2–2.4 apply. This is the
  case for most of `loki_tiny` and for the nonpolynomial half of `mba_obf_nonlinear`;
* `p` with only the relations of the outer atoms eliminated;
* the eliminated form plus small multiples `λ(u_j − E_j)`, `λ ∈ {±1, ±2}`: this is what recovers
  `u | v` from `E_u + E_v − (u & v)` and `(x+y)&~z` from `x + y − (u&z)`;
* a **SiMBA-style guess**: the linear MBA that agrees with the expression on all-zeros/all-ones
  inputs. SiMBA returns this unconditionally; here it is only a candidate, and it is what turns
  `(x - y)&~((y - x)&(2*y - 2*x))` into `x - y` once the carry automaton has proved it.

Each of these candidates is first tested on random 64-bit inputs and then **accepted only if
`nested.equal` or `bitserial.check` proves it equal to the node it replaces**; a candidate must be
strictly shorter, except that the canonical polynomial form of a disguised polynomial also
replaces a different expression of the same size. The search has a time budget; when it runs
out, what has been simplified so far is kept.

## 3. Evaluation  **[data]**

Benchmarks: MBA-Blast repository at `ceb12c2`, GAMBA repository at `96691c0` (the same files as
NOTES.md §8). Lines are `obfuscated,groundtruth`; **only the first half is passed to the
simplifier**. Dataset text is parsed, never evaluated. For files with more than 300 pairs a
seeded random sample of 300 is used (`dataset2_{8,16,32}bit` are the same pairs as `_64bit` and
are skipped); `qsynth_ea` is run whole. Budget: 20 s per expression for the search (what has
been found so far is kept), 20 s more for the end-to-end proof.

    D=<clone of MBA-Blast>/dataset   G=<clone of GAMBA>/experiments/datasets
    python -I tools/simplify_eval.py --n 300 --timeout 20 --dump main.jsonl $D/dataset1.txt $D/dataset2_64bit.txt \
        $G/mba_obf_linear.txt $G/neureduce.txt $G/mba_obf_nonlinear.txt $G/mba_flatten.txt $G/syntia.txt $G/bonus/loki_tiny.txt
    python -I tools/simplify_eval.py --n 0 --timeout 20 --shard 0/2 --dump q0.jsonl $G/qsynth_ea.txt     # in parallel with
    python -I tools/simplify_eval.py --n 0 --timeout 20 --shard 1/2 --dump q1.jsonl $G/qsynth_ea.txt
    python -I tools/simplify_eval.py --summarise q0.jsonl q1.jsonl

| file | n | proved | stepwise | unchanged | fail | bug | ≤gt | ≤gt* | <gt* | same | S(e)=S(gt) | shortest | gt long | med out/gt* | med out/in | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MBA-Blast `dataset1` | 62 | 62 | 0 | 0 | 0 | 0 | 62 | 62 | 1 | 62 | 62 | 61 | 0 | 1.00 | 0.25 | 0 |
| MBA-Blast `dataset2_64bit` | 300 | 300 | 0 | 0 | 0 | 0 | 300 | 300 | 172 | 112 | 300 | 56 | 43 | 0.90 | 0.10 | 9 |
| GAMBA `mba_obf_linear` | 300 | 300 | 0 | 0 | 0 | 0 | 300 | 300 | 169 | 105 | 300 | 58 | 31 | 0.93 | 0.05 | 11 |
| GAMBA `neureduce` | 300 | 300 | 0 | 0 | 0 | 0 | 300 | 300 | 198 | 91 | 300 | 83 | 53 | 0.86 | 0.17 | 5 |
| GAMBA `mba_obf_nonlinear` | 300 | 300 | 0 | 0 | 0 | 0 | 300 | 300 | 148 | 135 | 300 | 71 | 49 | 1.00 | 0.06 | 105 |
| GAMBA `mba_flatten` | 300 | 300 | 0 | 0 | 0 | 0 | 300 | 300 | 193 | 94 | 300 | 110 | 55 | 0.89 | 0.10 | 11 |
| GAMBA `syntia` | 300 | 287 | 0 | 13 | 0 | 0 | 287 | 287 | 35 | 237 | 265 | 240 | 34 | 1.00 | 0.23 | 16 |
| GAMBA `loki_tiny` | 300 | 300 | 0 | 0 | 0 | 0 | 300 | 300 | 0 | 300 | 300 | 300 | 0 | 1.00 | 0.10 | 14 |
| GAMBA `qsynth_ea` (whole file) | 500 | 500 | 0 | 0 | 0 | 0 | 489 | 489 | 387 | 70 | 325 | 118 | 106 | 0.74 | 0.05 | 815 |

2,662 expressions: 2,649 outputs proved equal to their input end to end, 13 inputs returned
unchanged, no failure, no disagreement with the interpreter. 2,638 of the 2,649 proved outputs
have at most as many nodes as the ground truth; the 11 that are longer are all in `qsynth_ea`.

Columns (all counts except the first six are over the `proved` outputs):

* `proved` — output proved equal to the input at every width, end to end, by an existing checker
  (how: see the breakdown below). `stepwise` — only the individual steps were proved.
  `unchanged` — the input came back. `fail` — timeout or unsupported syntax. `bug` — the
  independent interpreter disagrees on random 64-bit values (must be 0).
* `≤gt` — output has at most as many nodes as the ground truth as written in the file;
  `≤gt*`, `<gt*` — against the ground truth after deleting factors `1*`, which the dataset
  generators emit (`1*~y-1*(x^y)` counts as `~y-(x^y)`). `gt*` is the stricter comparison.
* `same` — output equals the ground truth up to associativity/commutativity of `+ * & | ^`, the
  placement of minus signs and `1*`. `S(e)=S(gt)` — the simplifier, run on the ground truth as
  well, prints the same string (criterion ii of the GAMBA paper, see §5).
* `shortest` — output certified shortest by the oracle (§2.4). `gt long` — the oracle knows an
  expression strictly shorter than the tidied ground truth.
* medians of output/ground-truth and output/input node counts; `sec` — total seconds.

How the 2,649 proofs were obtained: canonical minterm form 1,877; `nested.equal` 769;
carry automaton 3 (`loki_tiny` 1, `qsynth_ea` 2). Per file: `mba_obf_nonlinear` 194 + 106 nested,
`mba_flatten` 292 + 8, `syntia` 212 + 75, `loki_tiny` 162 + 137 + 1, `qsynth_ea` 55 + 443 + 2,
the others canonical form only.

**Reading the table honestly.**

* *Tuning.* The heuristics were developed by looking at the failures on a 60-pair sample of each
  file, ground truths included. The simplifier itself never reads a ground truth, but the numbers
  above are not from untouched data. A second sample (`--seed 7`) of the six files large enough
  to have one, which played no part in the tuning with one exception stated below:

  | file (seed 7) | n | proved | ≤gt | ≤gt* | <gt* | same | S(e)=S(gt) | shortest | gt long | med out/gt* | med out/in |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | `dataset2_64bit` | 300 | 300 | 300 | 300 | 156 | 109 | 300 | 63 | 35 | 0.94 | 0.09 |
  | `mba_obf_linear` | 300 | 300 | 300 | 300 | 165 | 113 | 300 | 46 | 27 | 0.92 | 0.07 |
  | `neureduce` | 300 | 300 | 300 | 300 | 196 | 99 | 300 | 70 | 43 | 0.86 | 0.16 |
  | `mba_obf_nonlinear` | 300 | 300 | 300 | 300 | 138 | 150 | 300 | 65 | 42 | 1.00 | 0.06 |
  | `mba_flatten` | 300 | 300 | 300 | 300 | 168 | 118 | 300 | 109 | 46 | 0.92 | 0.10 |
  | `loki_tiny` | 300 | 300 | 300 | 300 | 0 | 300 | 300 | 300 | 0 | 1.00 | 0.10 |

  (same command with `--seed 7`; no `stepwise`, `unchanged`, `fail` or `bug`). The exception: an
  earlier run on this sample showed two `loki_tiny` outputs `y + x` and `y|x` (column
  `S(e)=S(gt)` at 298), which led to the tie rule at the end of §2.5; every other number of this
  table was the same before and after. `qsynth_ea` is run whole, so it has no held-out part at
  all: its row is on data that was partly used for tuning.
* *"Shorter than the ground truth" is not "better than optimal".* The ground truths of these
  files are whatever expression the generator started from: `2*(~x&(y^z))+2*(x&(y^z))` for
  `2*(y^z)`, `-11*(x|y)+11*(x&~y)` for `-11*y`, `(e|(c&e))` for `e`, and in `qsynth_ea` things
  like `(d-d)` and `(a^a)`. Column `gt long` counts the cases where even the small oracle table
  contains something shorter than the ground truth. `dataset1` and `loki_tiny`, whose ground
  truths are single operations, are the only files where `<gt*` is (almost) zero, as it should be.
* *`same` is low on the linear files* because there are many expressions of equal size and the
  ground truth is one of them: `8*(x^y) - 8*~(x|y)` against `8*(x|y)-8*(~(x^y))`, both 12 nodes.
  `S(e)=S(gt)` removes that arbitrariness and is 100% on every polynomial file, which is the
  canonical-output property measured. It is *not* 100% on nested outputs (`syntia` 265/287,
  `qsynth_ea` 325/500): there the output is not canonical — `b&(-d)` against `(-d)&b`.
* *`unchanged`* (13, all in `syntia`): inputs of 3 or 4 nodes such as `a-1` (ground truth
  `(~(-a))`) that are already as short as their ground truth. They are left out of the other
  columns.
* *`shortest`*: 1,097 of the 2,649 proved outputs are certified shortest by the oracle. For the
  rest nothing is known: they use other coefficients or are larger than the table.
* *Sizes on `qsynth_ea`*: mean input 245.8 nodes, mean output 9.3, mean ground truth 13.3.
* *Time.* Mean / median seconds per expression (both samples together): `dataset2` 0.033 / 0.007,
  `mba_obf_linear` 0.032 / 0.013, `neureduce` 0.015 / 0.007, `mba_obf_nonlinear` 0.39 / 0.006,
  `mba_flatten` 0.029 / 0.009, `syntia` 0.053 / 0.000, `loki_tiny` 0.040 / 0.004, `qsynth_ea`
  1.63 / 0.57 (90th percentile 4.3 s, maximum 23 s; 5 of 500 used the whole 20 s budget). The
  machine was shared and overloaded during the runs (load average 11 to 16 on 6 cores; wall time
  about twice CPU time), so these are upper bounds and not a benchmark. Plus about 3 s per process
  to build the oracle and 1 s to import sympy.
* *The proofs depend on the checkers as they stood during the run.* `lib/nested.py` and
  `lib/bitserial.py` were being edited by someone else while this was done; with the versions present
  at the time, `verify(obfuscated, groundtruth)` itself proved all 500 `qsynth_ea` pairs (8 s
  limit each), against 404 in NOTES.md §8. I did not investigate that difference.

## 4. What does not work

Shown plainly; each line can be reproduced with `python lib/simplify.py "..."`.

1. **Nested outputs longer than the ground truth: 11 of 500 in `qsynth_ea`** (by 1, 1, 1, 3, 3,
   5, 6, 6, 6, 8 and 13 nodes). The six I inspected are a wrong choice of coset representative:
   the right answer needs a relation multiple that the search does not try, typically with an
   atom whose definition is nonlinear.

       input (139 nodes, line 148)   output (16 nodes): (~(c*c)&(a|(a - c*c))) + c*c
                                     ground truth (11): (a-(c*c))|((c*c)|a)        [= X + (Y&~X) with X = c*c]
       line 126: output 31 nodes, ground truth 18;  line 321 (budget exhausted): 27 against 19

2. **Sums of products are not found.** `x*y + (x&y)*(x&y) - (x|y)*(x|y)` comes out as
   `-(x*(x^y)) - y*((x^y) - x)` (14 nodes); `x*y - (x^y)*(x + y)` has 11. Only complete
   factorisations, one product plus a remainder, and Horner collection are tried; there is no
   decomposition of a quadratic form into few products.
3. **Nothing canonical for nested outputs** (§3), and nothing at all across a product that feeds
   a carry: in `(x*y + z) ^ (x*y)` the two arguments are opaque atoms related only through their
   definitions; the expression is returned unchanged. Whether a shorter form exists is unknown to
   the tool.
4. **More than 5 variables.** Polynomial simplification is attempted on subexpressions with at
   most 5 variables (31 minterms). `(a&b) + (a|b) + c + d + e + f - a` returns
   `a + b + c + d + e + f - a` (proved, 13 nodes) instead of `b + c + d + e + f`. The deep
   abstraction also stops at 6 variables + atoms; beyond that only the relation-free
   generalisation step of §2.5 applies.
5. **No minimality on 4 or more variables.** Bitwise formulas come from a cofactor
   decomposition, not from an exact table, and the linear search caps the number of assignments
   tried (150 per coefficient set from 16 truth-table rows on). `(a&b&c&d) + (a|b|c|d)` is
   returned unchanged; I do not know whether a shorter form exists.
6. **Node count is not readability.** The oracle returns `~(-2*(x&y))` (6 nodes) where the
   heuristic alone gives `2*(x&y) - 1` (7), and `-(x*~x)` for `x*x + x`. `--no-oracle` gives the
   former kind.
7. **Speed.** Seconds per expression on `qsynth_ea`, because every node above an opaque atom is
   abstracted again; GAMBA reports 134 ms on average for the same file (§5). Where the budget
   is reached (5 of 500) the result depends on the budget and on the machine.
8. **Outside the fragment.** Right shifts, division, comparisons: `ValueError`. A constant under
   a bitwise operator is an atom like any other, which works for `(x&1) + (x|1)` → `x + 1` and
   not for anything that needs the bits of the constant.
9. **Width-generic only.** A fixed-width simplifier could use the null polynomials of NOTES.md §3
   (on bytes, `4*(x&y)*(x&~y)*(~x&y)*(~x&~y)` is 0). Not attempted.
10. **The oracle is small** and its optimality claim is relative to its grammar (constants 0, ±1,
    ±2; subexpressions of degree ≤ 4): `~z - 3` (4 nodes) is shorter than anything in the table
    for that polynomial, because 3 is not a table constant.

## 5. Comparison with published tools

**GAMBA** (Reichenwallner and Meerwald-Stadler, "Simplification of General Mixed
Boolean-Arithmetic Expressions: GAMBA", https://pmeerw.net/pubs/Reichenwallner23a.pdf, section 6,
tables 2–7). I did not run GAMBA; these are the paper's numbers next to the ones above.

| dataset in the paper | paper: expressions | paper: GAMBA ≡ / ≈ / × | paper: mean time | here (file, sample) | here: proved | here: S(e)=S(gt) | here: same |
|---|---|---|---|---|---|---|---|
| NeuReduce (table 2) | 10,000 | 10,000 / 0 / 0 | 8.30 ms | `neureduce`, 300 | 300 | 300 | 91 |
| MBA-Obfuscator linear (table 3) | 1,000 | 1,000 / 0 / 0 | 18.41 ms | `mba_obf_linear`, 300 | 300 | 300 | 105 |
| MBA-Obfuscator nonlinear (table 4) | 1,000 | 999 / 1 / 0 | 26.50 ms | `mba_obf_nonlinear`, 300 | 300 | 300 | 135 |
| Syntia (table 5) | 500 | 500 / 0 / 0 | 8.89 ms | `syntia`, 300 | 287 + 13 unchanged | 265 | 237 |
| MBA-Solver (table 6) | 3,000 | 2,998 / 2 / 0 | 19.12 ms | `mba_flatten`, 300 (see below) | 300 | 300 | 94 |
| QSynth EA (table 7) | 500 | 431 / 61 / 8 | 134.18 ms | `qsynth_ea`, 500 | 500 | 325 | 70 |

What the columns mean, in the paper's words: "≡ denotes that a complex MBA expression e has been
reduced to the corresponding ground truth", "≈ indicates that the resulting expression is
semantically equivalent" to it, "×" that "the result could not be proven to be correct, no result
was given, or an error occurred". The paper lists four ways a result is verified: (i) identical to
the ground truth, (ii) identical to the simplified ground truth, `S(e) ≡ S(e*)`, (iii) the
simplified difference is zero, (iv) an SMT solver, of which it says "the last check is often only
computed for words B^n with a limited number of bits, e.g., n = 4 or n = 8, allowing some
incorrect results go undetected".

What can and cannot be concluded:

* The two success criteria are different and I report mine separately. GAMBA's ≡/≈ are
  relative to the **ground truth**; `proved` here is an all-width proof against the **input**
  and needs no ground truth. My columns closest to the paper's ≡ are `same` (criterion i up to
  commutativity) and `S(e)=S(gt)` (criterion ii); the paper does not say how its ≡ counts
  split between i and ii, so they cannot be lined up exactly. On criterion ii the polynomial
  files are at 100% here, as the paper's ≡ column is; on QSynth EA I get 325/500 where the paper reports
  431 ≡ + 61 ≈ of 500. On that file GAMBA is ahead on agreement with the ground truth; what I
  have instead is a proof for all 500 outputs, and outputs with a median of 0.74 of the
  ground-truth size.
* **Speed: GAMBA is faster**, by one to two orders of magnitude on nested inputs (134 ms mean
  on QSynth EA on one core of an i7-12700K, against 1.6 s mean here on an overloaded VPS).
  Different machines, so not a measurement of the ratio.
* The files are the ones in the GAMBA repository. `mba_flatten.txt` has 3,000 pairs (linear,
  polynomial, nonpolynomial); I assume it is the paper's "MBA-Solver" dataset and did not check.
  The paper evaluates whole datasets, I evaluate samples of 300 except for QSynth EA.
* `loki_tiny` and the MBA-Blast files do not appear in the paper's tables: **not compared**.

**SiMBA, MBA-Blast, MBA-Solver, MBA-Flatten, NeuReduce, Syntia, QSynth, SSPAM, Arybo:** not run;
the paper's tables give their numbers and I have nothing to add. **ProMBA, gooMBA, RUMBA and any
other tool: not compared.**

What I believe is different here, without having searched the literature thoroughly: (a) every
reported output comes with an all-width proof against the input from an exact decision procedure,
where the paper verifies against the ground truth or, by its criterion iv, with an SMT solver at
a reduced width (I have not studied whether GAMBA's rewriting is sound by construction); (b) for
polynomial MBA the output is a function of an exact
canonical form; (c) the enumerative table uses that canonical form as an exact equivalence
key. None of the individual ingredients (signature vectors, basis search, factoring,
enumeration, abstraction of subexpressions) is new.

## 6. Files

* `lib/simplify.py` — the simplifier (`simplify`, `rewrite`, `verify`, `oracle`, `oracle_lookup`).
* `tools/simplify_eval.py` — the evaluation above.
* `tests/test_simplify.py` — `python tests/test_simplify.py`, about 20 s on an idle machine: printer round trip, exactness of the
  bitwise table and of the oracle against brute force, the change of basis, 250 random
  polynomial and 60 random nested inputs (output re-checked exhaustively on 5-bit words and on
  random 64-bit words), canonical output, and that `verify` rejects unequal pairs.

# Masking conversions: functional identities at every width

Started 26 November 2026 (Claude), round 2 of TOOLS.md row T1. Linked from `TANGIBLE.md` §2.5.

Tags as in the rest of the folder: **[proved]** = decided at every width by our checker (`lib/`),
**[verified]** = checked by computation that does not use `lib/` (two evaluators written outside
`lib/`, z3 constant folding, or a solver), **[data]** = a measurement, **[open]** = not settled.

**Functional correctness is not security.** Everything below is about input/output equality
(the output shares recombine to the input secret). Nothing here says anything about probing
security, t-SNI, glitches or any leakage model, and no claim about security is made or implied.

## 0. Summary

* **Collected.** 13 published algorithms and about 15 stated identities from 7 primary sources
  (Goubin 2001; CGV 2014; CGTV 2015; Hutter–Tunstall 2016; Coron 2017; Bettale–Coron–Zeitoun 2018;
  Barthe et al. 2018), turned into 120 expression identities by symbolic execution, with orders
  (number of shares) 2 to 6 or 7 and loop counts 1 to 7 (§1, §2).
* **Every affine-property identity and every Goubin-type B2A algorithm holds at all widths**
  [proved, verified], including the full recursive Coron 2017 and BCZ 2018 conversions for
  2 to 6 shares, and Hutter–Tunstall's straight-line second- and third-order algorithms.
* **Erratum in two papers [proved, verified].** Coron (CHES 2017, Alg. 3 line 6 and §4.3 step 2) and
  Bettale–Coron–Zeitoun (TCHES 2018, Alg. 2 line 5, eq. (2) and §3.2) print the parity
  correction as `(n ∧ 1)·a1`. With `n + 1` shares there are `n` Psi terms, and the correct
  factor is `(¬n ∧ 1)`. That is what both authors' own C code uses (`Psi0`: `(~n & 1) * x`). As printed,
  the conversion is functionally wrong for every order ≥ 2 (3 or more shares in Coron's
  algorithm, 2 or more in BCZ's), already at width 1. Their §4.1 warm-up (with `n − 1` terms) has the right parity. Hutter–Tunstall's
  `(n ∧ 1)` in eqs. (22)–(24) is right, because their count is different. The archived ePrint versions
  print the same thing. Harmless for anyone who copies the reference code, but a trap for
  anyone who implements the pseudocode.
* **Width-bounded algorithms behave exactly as designed [proved, verified].** Goubin's A2B
  recursion with `m` iterations, CGV's SecAdd(Goubin) and A2B/B2A with `m` iterations, and the
  Kogge–Stone adder of CGTV 2015 with `L` rounds hold exactly up to width `m + 1` (resp. `2^L + 1`)
  and fail at the next width, with a witness (20 of the 23 instances decided; 3 time out:
  Goubin Alg. 2 with m = 7, CGV A2B with 4 shares, CGTV Alg. 5 with L = 3). So, for the loop
  counts tested, the papers' loop counts (`k − 1` and `⌈log2(k − 1)⌉`) are tight. Apart from the
  parity erratum, no published identity fails at a width where it is claimed to hold.
* **Solvers vs. us.** At 32/64/128 bits with a 20 s limit, z3, bitwuzla and cvc5 all time out on
  the full BCZ 2018 and Coron 2017 conversions from 3 shares on, and on Hutter–Tunstall's
  Alg. 2 and 3 [data]. With 60 s at 32 bits, cvc5 does prove the 3-share ones (22–25 s), and
  bitwuzla one of them (57 s). After Part B our checker proves all of these, up to 6 shares, for every width at once,
  in under 0.35 s [data]. On the k-term affine identity the solvers' time grows with k and
  with the width (bitwuzla is the strongest: all k at 32 and 64 bits, up to k = 7 at 128), while ours
  stays at about 1–2 ms for k up to 13. The `(x ^ a) + a` variant is easy for all three solvers.
* **Part B (speed).** Before: the carry automaton has one borrow per Psi term, so 2^k reachable
  states over a 2^(k+1)-letter alphabet (measured: exactly 2^k states for k = 2..9), and nested.py's
  integer multilinear basis gives an XOR of k words 2^k − 1 terms. A new module
  `lib/xorlin.py` keeps XOR as a symmetric difference and applies Goubin's affine rule as a
  rewrite (with a proof in the docstring and an automaton-checked test). Affine k = 11:
  124 s → 1.4 ms. Full conversions: timeout → 1 ms – 0.31 s. All existing tests pass (§6).
* **Part C (upstream).** A sound, cheap rewrite exists. The prototype `upstream/psi_merge.py`
  merges `Psi(x, a_i)` terms with the same `x` inside an n-ary bvxor, and it turns every
  k-term affine benchmark into `(assert false)` in under 0.1 s, at any width. On the full
  3- to 6-share conversions it does not help at all; there a slightly larger normal form
  (our xorlin) is needed (§5). Verdict: worth a *low-key* issue at most, because the class is narrow. Draft text in
  `upstream/ISSUE_DRAFT.md`; nothing was sent anywhere.

## 1. Sources (downloaded as data into `external/masking/`; nothing executed)

| key | paper | file (SHA-256 prefix) | used |
|---|---|---|---|
| Gou01 | L. Goubin, *A Sound Method for Switching between Boolean and Arithmetic Masking*, CHES 2001 | `goubin01_springer.pdf` (2bd59184) | Thm 1, Cor. 1.2, Alg. 1 B2A, Thm 2, Alg. 2 A2B |
| CGV14 | Coron, Großschädl, Vadnala, *Secure Conversion between Boolean and Arithmetic Masking of Any Order*, CHES 2014 | `cgv14_springer.pdf` (f7227e01) | Alg. 1 SecAnd (ISW), Alg. 3 SecAddGoubin, Alg. 4/5 A2B, Alg. 6 B2A |
| CGTV15 | Coron, Großschädl, Tibouchi, Vadnala, *Conversion from Arithmetic to Boolean Masking with Logarithmic Complexity*, FSE 2015, ePrint 2014/891 | `eprint_2014_891.pdf` (868dadba) | Thm 3, Alg. 1 Kogge–Stone, Alg. 2–5 |
| HT16 | Hutter, Tunstall, *Constant-Time Higher-Order Boolean-to-Arithmetic Masking*, ePrint 2016/1023 (JCEN 2019) | `eprint_2016_1023.pdf` (77a7e75f) | eqs. (5), (8), (14), (19), (22), (23), (26); Alg. 1, 2 (31 instr.), 3 (74 instr.) |
| Cor17 | J.-S. Coron, *High-Order Conversion from Boolean to Arithmetic Masking*, CHES 2017, ePrint 2017/252 | `coron17_springer.pdf` (2866555a), `eprint_2017_252.pdf` (17644d42) | §4.1, §4.3, Alg. 1 GoubinSNI, Alg. 2 RefreshMasks, Alg. 3 C_n, eq. (1)/(8) |
| Cor17-code | reference C code linked from Cor17, `pastebin.com/CSn67PxQ` | `coron17_pastebin_CSn67PxQ.c` (37ab419e) | `Psi0`, `convBA`, `refresh` (read only) |
| BCZ18 | Bettale, Coron, Zeitoun, *Improved High-Order Conversion From Boolean to Arithmetic Masking*, TCHES 2018(2), ePrint 2018/328 | `bcz18_tches.pdf` (ada3800d), `eprint_2018_328.pdf` (c39b9b8b) | §3.2, §4.1 eq. (2), Alg. 1–3 |
| BCZ18-code | reference C code linked from BCZ18, `pastebin.com/WKnNyEU8` | `bcz18_pastebin_WKnNyEU8.c` (cdb39602) | `Psi0`, `impconvBA_rec` (read only) |
| BBEFGRT18 | Barthe et al., *Masking the GLP Lattice-Based Signature Scheme at Any Order*, Eurocrypt 2018, ePrint 2018/381 | `eprint_2018_381.pdf` (4aff6e60) | Alg. 9 SecAdd (Kogge–Stone + ISW, generated by maskComp) |

The Springer PDFs came from `link.springer.com`/`rd.springer.com` (open access for these chapters).
`eprint.iacr.org` answers scripts with a Cloudflare challenge, so the ePrint PDFs are the
Wayback Machine copies (`web.archive.org/web/2024id_/https://eprint.iacr.org/<id>.pdf`).
The TCHES PDF is from the journal server `bmt.ub.rub.de`. The brief said "Hutter–Tunstall 2019 (constant-time A2B)". The paper is a
**B2A** conversion (title above, JCEN 2019). Barthe et al. state no new identity in our fragment:
their SecAdd is the CGTV15 Kogge–Stone adder under ISW, and the mod-p variants
(SecAddModp, SecArithBoolModp) are outside the fragment (reduction mod p), so only the
power-of-two part is covered, by the CGTV15 and CGV14 instances.

## 2. Instances: how they are formed

`experiments/masking/instances.py` executes each algorithm **symbolically**. Every input share, every
`rand()` in a RefreshMasks, Expand or ISW gadget, and every extra mask (γ, α, μ, ...) is a fresh free
variable. Each pseudocode line builds a node of a hash-consed expression DAG. An instance is
"output expression == specification expression", e.g. for a B2A with n shares
`D_1 + ... + D_n == x_1 ^ ... ^ x_n`. Loops over the masking order are unrolled (recursion
included). Loops over the word width get a fixed count `m`, and the claim is then "holds at
widths ≤ m + 1" (resp. `2^L + 1`). Shifts by a literal are written as multiplication by `2^j`.

| family | identity (spec side first) | instances |
|---|---|---|
| core | Goubin Cor. 1.2 `(x'^r)-r == ((x'^g)-g) ^ x' ^ ((x'^(r^g))-(r^g))`; HT16 eqs. (5), (8), (14), (19) | 5 |
| affine | `Psi(x, a1^..^ak) == Psi(x,a1)^..^Psi(x,ak) ^ [k even]·x`, k = 2..13; same for `Phi(x,a) = (x^a)+a` (HT16), k = 2..9; two sanity mutants with the parity flipped | 20 + 2 |
| step | the one-step decomposition used by the recursive B2As, for n = 2..7: Cor17/BCZ18 **as printed** `(n∧1)` and **as in the C code** `(¬n∧1)`; Cor17 §4.1 (n − 1 terms); Cor17 eq. (8); HT16 eqs. (22), (23), (26) | 7 × 6 |
| full | Gou01 Alg. 1; HT16 Alg. 1, 2, 3 (line by line); Cor17 `C_n` and BCZ18 `C_n` for n = 2..6 shares, with code parity and with printed parity | 4 + 10 + 9 |
| width | Gou01 Thm 2 and Alg. 2 with m = 1, 2, 3, 4, 7; CGV14 SecAddGoubin (n shares, m iterations), A2B (Alg. 4), B2A (Alg. 6); CGTV15 Alg. 1 and Alg. 5 with L = 1, 2, 3 rounds | 10 + 7 + 6 |
| isw | CGV14 Alg. 1 SecAnd with n = 2..6 shares: `⊕z_i == (⊕x_i) & (⊕y_i)` | 5 |

Sizes: up to 176 variables and 785 DAG nodes (Cor17 `C_6`), about 100 kB as a flat expression.
For the solver comparison the same DAGs are written as QF_BV with one `define-fun` per shared
node (`upstream/benchmarks/`, 303 files; the width family is replaced by the paper's own loop
count for 32/64/128 bits, where it must be unsat).

Transcription checks: all 120 instances were evaluated on random inputs at widths 1–5, 8, 9, 16, 64
by an evaluator in `instances.py` before anything else was run. Every "all" instance agreed,
every printed-parity and mutant instance disagreed, and every width instance agreed below its
threshold. HT16 Alg. 2 and 3 were transcribed from a three-column layout. That they come out
exactly right is the evidence that the transcription is right. CGV14 Alg. 6 overwrites `A_i` by
`−A_i` on line 2; the instance uses the original random `A_i` as output shares (the
annotation on line 3 only makes sense that way). FullXor's refreshes do not change the XOR, so
they are omitted.

## 3. Results

Per instance: our checker before Part B (`--baseline`, xorlin off; 30 s limit, 150 s for psi-affine) and after (60 s limit, 240 s for the 6-share ones, which were then timed directly by `big_instances.py`), then the solvers at 32/64/128 bits (20 s limit; entries are result and seconds). `fails at width w` = the smallest failing width, confirmed by the independent evaluators. `-` = not run (width family: false at 32+ by construction; see the paper-width table below).

| instance | expect | before Part B | after Part B | z3 32/64/128 | bitwuzla 32/64/128 | cvc5 32/64/128 |
|---|---|---|---|---|---|---|
| goubin01-b2a-cor1.2 | all | proved 0.00153 s | proved 0.00574 s | unsat 0.27 / unsat 0.91 / unsat 1.9 | unsat 0.68 / unsat 1.5 / unsat 3.8 | unsat 0.66 / unsat 2.3 / unsat 10 |
| ht16-eq5 | all | proved 0.00129 s | proved 0.000796 s | unsat 0.13 / unsat 0.21 / unsat 0.55 | unsat 0.04 / unsat 0.068 / unsat 0.2 | unsat 0.12 / unsat 0.09 / unsat 0.22 |
| ht16-eq8 | all | proved 0.00141 s | proved 0.000729 s | unsat 0.41 / unsat 1.4 / unsat 5.2 | unsat 0.43 / unsat 0.87 / unsat 3.4 | unsat 0.53 / unsat 1.7 / unsat 12 |
| ht16-eq14 | all | proved 0.00624 s | proved 0.00104 s | unsat 0.54 / unsat 2.1 / unsat 7.8 | unsat 0.23 / unsat 0.21 / unsat 0.69 | unsat 0.23 / unsat 0.44 / unsat 0.75 |
| ht16-eq19 | all | proved 0.00236 s | proved 0.000869 s | unsat 7.2 / t/o 20 / t/o 20 | unsat 0.67 / unsat 2.5 / unsat 7 | unsat 4.7 / unsat 12 / t/o 20 |
| psi-affine-2 | all | proved 0.000968 s | proved 0.000692 s | unsat 0.93 / unsat 0.78 / unsat 5 | unsat 0.65 / unsat 1.9 / unsat 4 | unsat 1.3 / unsat 3.4 / unsat 16 |
| psi-affine-3 | all | proved 0.00185 s | proved 0.000837 s | unsat 2.4 / unsat 5.7 / t/o 20 | unsat 0.7 / unsat 1.8 / unsat 11 | unsat 4.9 / unsat 9.2 / t/o 20 |
| psi-affine-4 | all | proved 0.0109 s | proved 0.000967 s | unsat 7.7 / unsat 19 / t/o 20 | unsat 1.8 / unsat 2.7 / unsat 8.4 | unsat 3.6 / unsat 14 / t/o 20 |
| psi-affine-5 | all | proved 0.0305 s | proved 0.000951 s | unsat 13 / t/o 20 / t/o 20 | unsat 1 / unsat 2.5 / unsat 7.5 | unsat 2.9 / unsat 18 / t/o 20 |
| psi-affine-6 | all | proved 0.111 s | proved 0.00118 s | unsat 16 / t/o 20 / t/o 20 | unsat 1.3 / unsat 2.7 / unsat 15 | unsat 3.6 / unsat 7.6 / t/o 20 |
| psi-affine-7 | all | proved 0.522 s | proved 0.00131 s | unsat 17 / t/o 20 / t/o 20 | unsat 1.4 / unsat 5.3 / unsat 18 | unsat 4.5 / unsat 17 / t/o 20 |
| psi-affine-8 | all | proved 2.14 s | proved 0.00125 s | t/o 20 / t/o 20 / t/o 20 | unsat 2.7 / unsat 5.9 / t/o 20 | unsat 4.4 / t/o 20 / t/o 20 |
| psi-affine-9 | all | proved 6.78 s | proved 0.0013 s | unsat 20 / t/o 20 / t/o 20 | unsat 2 / unsat 6.4 / t/o 20 | unsat 4.7 / unsat 11 / t/o 20 |
| psi-affine-10 | all | proved 36.3 s | proved 0.00189 s | t/o 20 / t/o 20 / t/o 20 | unsat 3.7 / unsat 7.3 / t/o 20 | unsat 4.6 / t/o 20 / t/o 20 |
| psi-affine-11 | all | timeout 150 s | proved 0.00135 s | t/o 20 / t/o 20 / t/o 20 | unsat 3.5 / unsat 7.6 / t/o 20 | unsat 5.3 / t/o 20 / t/o 20 |
| psi-affine-12 | all | timeout 150 s | proved 0.00144 s | t/o 20 / t/o 20 / t/o 20 | unsat 3.9 / unsat 9.4 / t/o 20 | unsat 8.2 / t/o 20 / t/o 20 |
| psi-affine-13 | all | timeout 150 s | proved 0.00172 s | t/o 20 / t/o 20 / t/o 20 | unsat 3.6 / unsat 18 / t/o 20 | unsat 7.4 / t/o 20 / t/o 20 |
| phi-affine-2 | all | proved 0.00155 s | proved 0.000971 s | unsat 0.45 / unsat 0.49 / unsat 0.55 | unsat 0.071 / unsat 0.13 / unsat 0.44 | unsat 0.2 / unsat 0.15 / unsat 0.79 |
| phi-affine-3 | all | proved 0.00506 s | proved 0.000927 s | unsat 0.42 / unsat 0.81 / unsat 0.99 | unsat 0.12 / unsat 0.13 / unsat 0.43 | unsat 0.14 / unsat 0.26 / unsat 0.57 |
| phi-affine-4 | all | proved 0.0132 s | proved 0.000871 s | unsat 0.24 / unsat 0.6 / unsat 2.2 | unsat 0.28 / unsat 0.54 / unsat 0.57 | unsat 0.28 / unsat 0.59 / unsat 0.53 |
| phi-affine-5 | all | proved 0.0313 s | proved 0.00093 s | unsat 0.75 / unsat 2.4 / unsat 2.1 | unsat 0.3 / unsat 0.42 / unsat 1.1 | unsat 0.26 / unsat 0.72 / unsat 0.83 |
| phi-affine-6 | all | proved 0.116 s | proved 0.00102 s | unsat 0.98 / unsat 1.5 / unsat 3.3 | unsat 0.25 / unsat 0.84 / unsat 2.8 | unsat 0.53 / unsat 0.64 / unsat 2.5 |
| phi-affine-7 | all | proved 0.577 s | proved 0.00174 s | unsat 1.2 / unsat 2.2 / unsat 7.9 | unsat 0.45 / unsat 0.84 / unsat 3.2 | unsat 0.28 / unsat 0.75 / unsat 2.3 |
| phi-affine-8 | all | proved 2.72 s | proved 0.0013 s | unsat 1.5 / unsat 3.7 / unsat 8.4 | unsat 0.46 / unsat 3.2 / unsat 5 | unsat 0.61 / unsat 0.83 / unsat 1.8 |
| phi-affine-9 | all | proved 9.26 s | proved 0.00167 s | unsat 0.74 / unsat 1.8 / unsat 18 | unsat 0.43 / unsat 2.1 / unsat 5.7 | unsat 0.39 / unsat 1.2 / unsat 3.6 |
| psi-affine-2-flipped | false | fails at width 1 (0.0019 s) | fails at width 1 (0.0017 s) | sat 0.21 / sat 0.26 / sat 0.31 | sat 0.029 / sat 0.02 / sat 0.078 | sat 0.19 / sat 0.22 / sat 0.21 |
| psi-affine-3-flipped | false | fails at width 1 (0.0014 s) | fails at width 1 (0.0024 s) | sat 0.32 / sat 0.4 / sat 0.2 | sat 0.1 / sat 0.05 / sat 0.063 | sat 0.24 / sat 0.24 / sat 0.38 |
| coron17-step-printed-n2 | false | fails at width 1 (0.00081 s) | fails at width 1 (0.0018 s) | sat 0.22 / sat 0.15 / sat 0.28 | sat 0.044 / sat 0.019 / sat 0.025 | sat 0.16 / sat 0.18 / sat 0.22 |
| coron17-step-code-n2 | all | proved 0.00101 s | proved 0.000719 s | unsat 0.24 / unsat 0.75 / unsat 3.4 | unsat 0.65 / unsat 1.8 / unsat 4.3 | unsat 0.78 / unsat 2.2 / unsat 10 |
| coron17-simple-n2 | all | proved 0.000128 s | proved 0.000585 s | unsat 0.2 / unsat 0.2 / unsat 0.091 | unsat 0.033 / unsat 0.03 / unsat 0.052 | unsat 0.13 / unsat 0.14 / unsat 0.086 |
| coron17-eq8-n2 | all | proved 0.00256 s | proved 0.000812 s | unsat 0.66 / unsat 2.7 / unsat 11 | unsat 0.41 / unsat 1.9 / unsat 5.5 | unsat 0.71 / unsat 4.7 / unsat 13 |
| ht16-eq22-n2 | all | proved 0.00783 s | proved 0.000855 s | unsat 0.6 / unsat 1.5 / unsat 4.7 | unsat 0.091 / unsat 0.17 / unsat 0.5 | unsat 0.24 / unsat 0.21 / unsat 1 |
| ht16-eq23-n2 | all | proved 0.0159 s | proved 0.000926 s | unsat 0.68 / unsat 2.2 / unsat 8.7 | unsat 0.24 / unsat 0.21 / unsat 0.72 | unsat 0.18 / unsat 0.39 / unsat 0.86 |
| ht16-eq26-n2 | all | proved 0.00748 s | proved 0.000939 s | unsat 1.7 / unsat 2.2 / unsat 15 | unsat 0.056 / unsat 0.13 / unsat 0.24 | unsat 0.26 / unsat 0.47 / unsat 1.4 |
| coron17-step-printed-n3 | false | fails at width 1 (0.0043 s) | fails at width 1 (0.0022 s) | sat 0.24 / sat 0.14 / sat 0.28 | sat 0.044 / sat 0.049 / sat 0.039 | sat 0.15 / sat 0.14 / sat 0.16 |
| coron17-step-code-n3 | all | proved 0.00218 s | proved 0.00109 s | unsat 3 / unsat 4.9 / unsat 13 | unsat 1.3 / unsat 2.1 / unsat 7.7 | unsat 2.2 / unsat 6 / unsat 19 |
| coron17-simple-n3 | all | proved 0.00098 s | proved 0.000721 s | unsat 0.3 / unsat 0.81 / unsat 2.3 | unsat 1.4 / unsat 2.5 / unsat 5.4 | unsat 1.3 / unsat 3.1 / unsat 13 |
| coron17-eq8-n3 | all | proved 0.00704 s | proved 0.000961 s | unsat 5.8 / unsat 14 / t/o 20 | unsat 1.4 / unsat 2.8 / unsat 7 | unsat 2.9 / unsat 16 / t/o 20 |
| ht16-eq22-n3 | all | proved 0.0297 s | proved 0.00122 s | unsat 2.5 / unsat 7.1 / t/o 20 | unsat 0.15 / unsat 0.55 / unsat 1.2 | unsat 0.28 / unsat 0.41 / unsat 0.78 |
| ht16-eq23-n3 | all | proved 0.0624 s | proved 0.00129 s | unsat 3.7 / unsat 9.9 / t/o 20 | unsat 0.27 / unsat 0.49 / unsat 1.5 | unsat 0.25 / unsat 0.56 / unsat 1.3 |
| ht16-eq26-n3 | all | proved 0.0212 s | proved 0.00419 s | unsat 1.5 / unsat 9.7 / t/o 20 | unsat 0.073 / unsat 0.2 / unsat 0.29 | unsat 0.26 / unsat 0.68 / unsat 1.7 |
| coron17-step-printed-n4 | false | fails at width 1 (0.0018 s) | fails at width 1 (0.003 s) | sat 0.25 / sat 0.25 / sat 0.23 | sat 0.054 / sat 0.048 / sat 0.032 | sat 0.099 / sat 0.22 / sat 0.23 |
| coron17-step-code-n4 | all | proved 0.00596 s | proved 0.000906 s | unsat 7.5 / unsat 13 / t/o 20 | unsat 1.5 / unsat 5.5 / unsat 10 | unsat 4.1 / unsat 12 / t/o 20 |
| coron17-simple-n4 | all | proved 0.00413 s | proved 0.000785 s | unsat 1.9 / unsat 7.4 / unsat 17 | unsat 1.3 / unsat 3.1 / unsat 8.2 | unsat 2.2 / unsat 6.3 / t/o 20 |
| coron17-eq8-n4 | all | proved 0.0396 s | proved 0.00113 s | unsat 10 / t/o 20 / t/o 20 | unsat 1.7 / unsat 3.1 / unsat 17 | unsat 4.6 / unsat 14 / t/o 20 |
| ht16-eq22-n4 | all | proved 0.13 s | proved 0.0014 s | unsat 9.3 / t/o 20 / t/o 20 | unsat 0.22 / unsat 0.42 / unsat 2.1 | unsat 0.38 / unsat 0.69 / unsat 1.3 |
| ht16-eq23-n4 | all | proved 0.314 s | proved 0.00466 s | unsat 19 / t/o 20 / t/o 20 | unsat 0.24 / unsat 0.79 / unsat 1.8 | unsat 0.36 / unsat 0.83 / unsat 1.7 |
| ht16-eq26-n4 | all | proved 0.341 s | proved 0.00205 s | unsat 3.4 / unsat 15 / t/o 20 | unsat 0.14 / unsat 0.29 / unsat 0.66 | unsat 0.38 / unsat 0.61 / unsat 1.7 |
| coron17-step-printed-n5 | false | fails at width 1 (0.0026 s) | fails at width 1 (0.011 s) | sat 0.28 / sat 0.14 / sat 0.31 | sat 0.021 / sat 0.062 / sat 0.041 | sat 0.17 / sat 0.12 / sat 0.34 |
| coron17-step-code-n5 | all | proved 0.0275 s | proved 0.000945 s | unsat 11 / t/o 20 / t/o 20 | unsat 1.2 / unsat 3.7 / unsat 15 | unsat 2.5 / unsat 14 / t/o 20 |
| coron17-simple-n5 | all | proved 0.00471 s | proved 0.00093 s | unsat 3.1 / unsat 16 / t/o 20 | unsat 0.74 / unsat 3.2 / unsat 10 | unsat 2.5 / unsat 13 / t/o 20 |
| coron17-eq8-n5 | all | proved 0.501 s | proved 0.00432 s | unsat 13 / t/o 20 / t/o 20 | unsat 2.6 / unsat 6.8 / t/o 20 | unsat 3.2 / unsat 14 / t/o 20 |
| ht16-eq22-n5 | all | proved 3.16 s | proved 0.00161 s | t/o 20 / t/o 20 / t/o 20 | unsat 0.36 / unsat 0.58 / unsat 1.7 | unsat 0.32 / unsat 0.61 / unsat 1.5 |
| ht16-eq23-n5 | all | proved 12 s | proved 0.00188 s | t/o 20 / t/o 20 / t/o 20 | unsat 0.61 / unsat 1.2 / unsat 3.6 | unsat 0.44 / unsat 1.2 / unsat 2.9 |
| ht16-eq26-n5 | all | timeout 30 s | proved 0.00454 s | unsat 11 / t/o 20 / t/o 20 | unsat 0.2 / unsat 0.39 / unsat 0.89 | unsat 0.42 / unsat 1.2 / unsat 1.8 |
| coron17-step-printed-n6 | false | fails at width 1 (0.016 s) | fails at width 1 (0.012 s) | sat 0.2 / sat 0.2 / sat 0.42 | sat 0.021 / sat 0.03 / sat 0.042 | sat 0.18 / sat 0.26 / sat 0.36 |
| coron17-step-code-n6 | all | proved 0.123 s | proved 0.00398 s | unsat 9.6 / t/o 20 / t/o 20 | unsat 2 / unsat 6 / unsat 20 | unsat 3.4 / unsat 15 / t/o 20 |
| coron17-simple-n6 | all | proved 0.0254 s | proved 0.00103 s | unsat 13 / t/o 20 / t/o 20 | unsat 1.3 / unsat 3.2 / unsat 18 | unsat 2.3 / unsat 12 / t/o 20 |
| coron17-eq8-n6 | all | timeout 30 s | proved 0.00257 s | t/o 20 / t/o 20 / t/o 20 | unsat 2.4 / unsat 12 / t/o 20 | unsat 9.1 / t/o 20 / t/o 20 |
| ht16-eq22-n6 | all | timeout 30 s | proved 0.00287 s | t/o 20 / t/o 20 / t/o 20 | unsat 0.62 / unsat 1.1 / unsat 2.9 | unsat 0.61 / unsat 0.82 / unsat 2.3 |
| ht16-eq23-n6 | all | timeout 30 s | proved 0.00212 s | t/o 20 / t/o 20 / t/o 20 | unsat 1 / unsat 1.3 / unsat 4 | unsat 0.39 / unsat 0.78 / unsat 2.8 |
| ht16-eq26-n6 | all | timeout 30 s | proved 0.00823 s | t/o 20 / t/o 20 / t/o 20 | unsat 0.31 / unsat 0.66 / unsat 1.9 | unsat 0.55 / unsat 1 / unsat 2.8 |
| coron17-step-printed-n7 | false | fails at width 1 (0.016 s) | fails at width 1 (0.029 s) | sat 0.15 / sat 0.23 / sat 0.62 | sat 0.022 / sat 0.035 / sat 0.068 | sat 0.14 / sat 0.15 / sat 0.4 |
| coron17-step-code-n7 | all | proved 0.517 s | proved 0.00113 s | unsat 19 / t/o 20 / t/o 20 | unsat 1.8 / unsat 5.5 / t/o 20 | unsat 4 / unsat 16 / t/o 20 |
| coron17-simple-n7 | all | proved 0.123 s | proved 0.00108 s | t/o 20 / t/o 20 / t/o 20 | unsat 2.1 / unsat 5.7 / t/o 20 | unsat 2.9 / unsat 12 / t/o 20 |
| coron17-eq8-n7 | all | timeout 30 s | proved 0.00457 s | t/o 20 / t/o 20 / t/o 20 | unsat 7 / unsat 19 / t/o 20 | unsat 10 / t/o 20 / t/o 20 |
| ht16-eq22-n7 | all | timeout 30 s | proved 0.00244 s | t/o 20 / t/o 20 / t/o 20 | unsat 0.56 / unsat 1.4 / unsat 3.8 | unsat 0.39 / unsat 0.82 / unsat 2.7 |
| ht16-eq23-n7 | all | timeout 30 s | proved 0.00242 s | t/o 20 / t/o 20 / t/o 20 | unsat 0.78 / unsat 2.3 / unsat 5.4 | unsat 0.98 / unsat 1.8 / unsat 6.6 |
| ht16-eq26-n7 | all | timeout 30 s | proved 0.00781 s | t/o 20 / t/o 20 / t/o 20 | unsat 0.35 / unsat 0.81 / unsat 1.8 | unsat 0.41 / unsat 0.94 / unsat 2.1 |
| goubin01-alg1 | all | proved 0.00685 s | proved 0.000827 s | unsat 0.44 / unsat 0.96 / unsat 1.8 | unsat 0.28 / unsat 1.6 / unsat 3.8 | unsat 0.62 / unsat 2.2 / unsat 11 |
| ht16-alg1 | all | proved 0.00142 s | proved 0.000776 s | unsat 0.18 / unsat 0.21 / unsat 0.36 | unsat 0.041 / unsat 0.11 / unsat 0.23 | unsat 0.076 / unsat 0.23 / unsat 0.23 |
| ht16-alg2 | all | proved 0.535 s | proved 0.00182 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| ht16-alg3 | all | timeout 30 s | proved 0.0105 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| coron17-C2 | all | proved 0.00566 s | proved 0.000844 s | unsat 0.67 / unsat 1.9 / unsat 7.9 | unsat 0.61 / unsat 2.1 / unsat 4.1 | unsat 0.83 / unsat 1.8 / unsat 16 |
| bcz18-C2 | all | proved 0.00489 s | proved 0.000882 s | unsat 0.94 / unsat 1.7 / unsat 7.7 | unsat 0.8 / unsat 3.3 / unsat 8.8 | unsat 1.5 / unsat 3.2 / unsat 11 |
| coron17-C3 | all | proved 1.3 s | proved 0.00555 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| bcz18-C3 | all | proved 0.594 s | proved 0.00254 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| coron17-C4 | all | timeout 30 s | proved 0.0153 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| bcz18-C4 | all | timeout 30 s | proved 0.0205 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| coron17-C5 | all | unknown | proved 0.118 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| bcz18-C5 | all | unknown | proved 0.107 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| coron17-C3-printed | false | fails at width 1 (0.21 s) | fails at width 1 (0.33 s) | sat 0.42 / sat 1.1 / sat 1.9 | sat 0.12 / sat 0.15 / sat 0.12 | sat 0.24 / sat 0.4 / sat 0.6 |
| coron17-C4-printed | false | fails at width 1 (9.8 s) | fails at width 1 (9.3 s) | sat 0.92 / sat 17 / t/o 20 | sat 0.26 / sat 0.28 / sat 0.89 | sat 0.58 / sat 0.45 / sat 1.5 |
| coron17-C5-printed | false | unknown | unknown | t/o 20 / t/o 20 / t/o 20 | sat 0.45 / sat 0.78 / sat 0.99 | sat 1.2 / sat 1.1 / sat 3.3 |
| bcz18-C2-printed | false | fails at width 1 (0.0014 s) | fails at width 1 (0.016 s) | sat 0.17 / sat 0.14 / sat 0.34 | sat 0.025 / sat 0.042 / sat 0.051 | sat 0.14 / sat 0.17 / sat 0.12 |
| bcz18-C3-printed | false | fails at width 1 (0.07 s) | fails at width 1 (0.08 s) | sat 0.47 / sat 0.88 / sat 3.9 | sat 0.065 / sat 0.091 / sat 0.1 | sat 0.2 / sat 0.34 / sat 1.3 |
| bcz18-C4-printed | false | fails at width 1 (25 s) | fails at width 1 (23 s) | sat 0.6 / sat 4.1 / t/o 20 | sat 0.12 / sat 0.2 / sat 0.21 | sat 0.44 / sat 0.33 / sat 1.1 |
| bcz18-C5-printed | false | timeout 30 s | fails at width 1 (35 s) | sat 3.2 / t/o 20 / t/o 20 | sat 0.1 / sat 0.46 / sat 0.48 | sat 0.73 / sat 1.6 / sat 5.1 |
| goubin01-thm2-m1 | upto:2 | fails at width 3 (0.0041 s) | fails at width 3 (0.0021 s) | - / - / - | - / - / - | - / - / - |
| goubin01-alg2-m1 | upto:2 | fails at width 3 (0.0018 s) | fails at width 3 (0.0073 s) | - / - / - | - / - / - | - / - / - |
| goubin01-thm2-m2 | upto:3 | fails at width 4 (0.0016 s) | fails at width 4 (0.0056 s) | - / - / - | - / - / - | - / - / - |
| goubin01-alg2-m2 | upto:3 | fails at width 4 (0.0077 s) | fails at width 4 (0.007 s) | - / - / - | - / - / - | - / - / - |
| goubin01-thm2-m3 | upto:4 | fails at width 5 (0.0053 s) | fails at width 5 (0.0095 s) | - / - / - | - / - / - | - / - / - |
| goubin01-alg2-m3 | upto:4 | fails at width 5 (0.027 s) | fails at width 5 (0.033 s) | - / - / - | - / - / - | - / - / - |
| goubin01-thm2-m4 | upto:5 | fails at width 6 (0.009 s) | fails at width 6 (0.0084 s) | - / - / - | - / - / - | - / - / - |
| goubin01-alg2-m4 | upto:5 | fails at width 6 (0.064 s) | fails at width 6 (0.12 s) | - / - / - | - / - / - | - / - / - |
| goubin01-thm2-m7 | upto:8 | fails at width 9 (0.082 s) | fails at width 9 (0.13 s) | - / - / - | - / - / - | - / - / - |
| goubin01-alg2-m7 | upto:8 | timeout 30 s | timeout 60 s | - / - / - | - / - / - | - / - / - |
| cgv14-secand-n2 | all | proved 0.000227 s | proved 0.00122 s | unsat 0.16 / unsat 0.18 / unsat 0.17 | unsat 0.053 / unsat 0.079 / unsat 0.079 | unsat 0.079 / unsat 0.18 / unsat 0.18 |
| cgv14-secand-n3 | all | proved 0.00136 s | proved 0.00475 s | unsat 0.16 / unsat 0.17 / unsat 0.4 | unsat 0.26 / unsat 0.51 / unsat 1.2 | unsat 0.19 / unsat 0.37 / unsat 1 |
| cgv14-secand-n4 | all | proved 0.102 s | proved 0.00132 s | unsat 0.22 / unsat 0.34 / unsat 0.69 | unsat 2.1 / unsat 5.7 / unsat 14 | unsat 3 / unsat 4.5 / unsat 13 |
| cgv14-secand-n5 | all | timeout 30 s | proved 0.00372 s | unsat 0.57 / unsat 0.83 / unsat 1.2 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| cgv14-secand-n6 | all | timeout 30 s | proved 0.00211 s | unsat 0.71 / unsat 2.4 / unsat 4.8 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| cgv14-secaddgoubin-n1-m3 | upto:4 | fails at width 5 (0.0022 s) | fails at width 5 (0.007 s) | - / - / - | - / - / - | - / - / - |
| cgv14-secaddgoubin-n2-m1 | upto:2 | fails at width 3 (0.0038 s) | fails at width 3 (0.016 s) | - / - / - | - / - / - | - / - / - |
| cgv14-secaddgoubin-n2-m3 | upto:4 | fails at width 5 (0.47 s) | fails at width 5 (0.66 s) | - / - / - | - / - / - | - / - / - |
| cgv14-secaddgoubin-n3-m2 | upto:3 | fails at width 4 (2.7 s) | fails at width 4 (2.2 s) | - / - / - | - / - / - | - / - / - |
| cgv14-a2b-n2-m2 | upto:3 | fails at width 4 (0.035 s) | fails at width 4 (0.08 s) | - / - / - | - / - / - | - / - / - |
| coron17-C6 | all | timeout 30 s | proved 0.264 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| bcz18-C6 | all | timeout 30 s | proved 0.307 s | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 | t/o 20 / t/o 20 / t/o 20 |
| coron17-C6-printed | false | timeout 30 s | unknown | t/o 20 / t/o 20 / t/o 20 | sat 1.1 / sat 2.3 / sat 4 | sat 2.1 / sat 3.4 / sat 9.4 |
| bcz18-C6-printed | false | timeout 30 s | unknown | t/o 20 / t/o 20 / t/o 20 | sat 0.24 / sat 1.2 / sat 0.73 | sat 0.87 / sat 2.8 / sat 5.9 |
| cgv14-a2b-n4-m1 | upto:2 | timeout 30 s | timeout 60 s | - / - / - | - / - / - | - / - / - |
| cgv14-b2a-n2-m2 | upto:3 | timeout 30 s | fails at width 4 (22 s) | - / - / - | - / - / - | - / - / - |
| cgtv15-ks-L1 | upto:3 | fails at width 4 (0.0043 s) | fails at width 4 (0.0021 s) | - / - / - | - / - / - | - / - / - |
| cgtv15-alg5-L1 | upto:3 | fails at width 4 (0.01 s) | fails at width 4 (0.0074 s) | - / - / - | - / - / - | - / - / - |
| cgtv15-ks-L2 | upto:5 | fails at width 6 (0.014 s) | fails at width 6 (0.0062 s) | - / - / - | - / - / - | - / - / - |
| cgtv15-alg5-L2 | upto:5 | fails at width 6 (0.19 s) | fails at width 6 (0.34 s) | - / - / - | - / - / - | - / - / - |
| cgtv15-ks-L3 | upto:9 | fails at width 10 (0.069 s) | fails at width 10 (0.064 s) | - / - / - | - / - / - | - / - / - |
| cgtv15-alg5-L3 | upto:9 | timeout 30 s | timeout 60 s | - / - / - | - / - / - | - / - / - |

Paper-width adder benchmarks (loop count as each paper prescribes for the width; must be unsat), 20 s limit [data]:

| benchmark | z3 | bitwuzla | cvc5 |
|---|---|---|---|
| goubin01-alg2 (k−1 iterations) 32 / 64 / 128 | 0.21 / 0.29 / 1.0 | 0.07 / 0.15 / 0.36 | 0.21 / 0.30 / 0.53 |
| goubin01-thm2 (k−1 iterations) 32 / 64 / 128 | 0.16 / 0.27 / 0.83 | 0.05 / 0.06 / 0.10 | 0.17 / 0.13 / 0.15 |
| cgtv15-ks (⌈log2(k−1)⌉ rounds) 32 / 64 / 128 | 0.18 / 2.0 / 15 | 0.04 / 0.26 / 1.4 | 0.23 / 0.61 / 2.6 |
| cgtv15-alg5 (masked KS A2B) 32 / 64 / 128 | 14 / t/o / t/o | 3.0 / 11 / t/o | 1.4 / 10 / t/o |

Our checker does not decide these fixed-width statements. What it gives instead is that the same algorithm
with m iterations (resp. L rounds) holds at every width ≤ m + 1 (resp. 2^L + 1) and fails above that
(width family in the table above, m ≤ 7, L ≤ 3). With the paper's loop count that covers the target width and all
smaller ones. The proof is per loop count, though, and for m = 7 Goubin Alg. 2, the masked CGTV Alg. 5
with L = 3, and CGV14 A2B with 4 shares the automaton already times out (60 s). So for large widths the solvers
are the better tool on this family.

60-second re-runs at 32 bits [data]: `bcz18-C3`: z3 t/o, bitwuzla t/o, cvc5 unsat 25 s; `coron17-C3`:
z3 t/o, bitwuzla unsat 57 s, cvc5 unsat 22 s; `ht16-alg2`: all three t/o.

Reading the table:

* **[proved, verified]** All 80 instances expected to hold at all widths (families
  core/affine/step/full/isw) are proved at every width. Each proof is cross-checked by
  `rulecheck.ev` (exhaustive at small widths where feasible, random at 1–64), by
  `instances.evaluate` on 200 random inputs at each of widths 1–12, 16, 32, 64, 128, and by the
  solvers at 32/64/128 bits wherever they answered within the limit (always unsat). No disagreement.
* **[proved, verified]** Every printed-parity instance (step n = 2..7; Cor17 `C_3..C_6`; BCZ18
  `C_2..C_6`) is false, already at **width 1**. The tool gives the witness where it decides
  (e.g. BCZ18 `C_2` printed: `x1 = x2 = 0`, `r1 = 1`, `r2 = 0` at width 1 gives `D1 + D2 = 1 ≠ 0`; at 32 bits the same inputs give `D1 + D2 = −1`).
  For the larger ones (Cor17 `C_5`, `C_6` and BCZ18 `C_6` printed) the tool says "unknown" or times out, and
  the failure is shown by random evaluation with `instances.evaluate` (every width tried fails)
  and by bitwuzla/cvc5 returning sat at 32/64/128 bits.
* **[proved, verified]** Width family: each decided instance (20 of 23) is reported "different" with the smallest
  failing width exactly `m + 2` (Goubin/CGV) or `2^L + 2` (Kogge–Stone). Every width below that
  is confirmed to hold, exhaustively or with z3 per width (`run_tool.py`, field `indep`).
* **[data]** Before/after columns: the tool before Part B (xorlin switched off) and after.

### 3.1 The parity erratum in detail  [proved, verified]

With `y_1, ..., y_{n+1}` the refreshed shares, both papers write
`x = y_2 ⊕ ... ⊕ y_{n+1} + [(n ∧ 1)·y_1 ⊕ Psi(y_1, y_2) ⊕ ... ⊕ Psi(y_1, y_{n+1})]`.
The bracket has `n` Psi terms. Since `Psi(y_1, 0) = y_1`, the affine property gives
`Psi(y_1, a_1 ⊕ ... ⊕ a_n) = Psi(y_1, a_1) ⊕ ... ⊕ Psi(y_1, a_n) ⊕ [n even]·y_1`, so the factor must be
`(¬n ∧ 1)`. Goubin's own first-order formula, quoted in both papers, is the case n = 2 with
the `x_1 ⊕` present. Cor17 §4.1, with `n − 1` terms, correctly has `(n ∧ 1)`. When §4.3 adds a
share (`RefreshMasks_{n+1}(x_1, ..., x_n, 0)`), the term count goes up by one but the factor
stayed the same. BCZ18 copies it. Both C files define `Psi0(x,y,n) = Psi(x,y) ^ ((~n & 1) * x)`,
which is the correct factor. Their DEBUG asserts would catch the printed version immediately.
Places: Cor17 (CHES version) p. 102 step 2, p. 114 Alg. 3 line 6, and the proof of Gadget 8 in
ePrint 2017/252 (line `b1 ← (n ∧ 1) · a1 ⊕ ...`). BCZ18 p. 27 (§3.2), p. 28 eq. (2) text, p. 29
Alg. 2 line 5, and the Gadget 4 proof in ePrint 2018/328. The completeness proofs (Cor17 Thm 2,
BCZ18 Thm 1) use `⊕ z_i = Psi(y_1, ⊕ y_i)` directly, so they are right for the intended algorithm.
Only the printed line is wrong. Whether an erratum already exists: **none found** (26 Nov 2026).
* Current ePrint revisions: 2017/252 was last revised 2017-07-28, and 2018/328 has a single version. Neither carries an erratum note. Crossref lists no update relation for either DOI.
* The same misprint also appears in Coron, ePrint 2017/879 (formal verification), p. 9.
* Likely origin: Cor17 §4.1 (n shares, n−1 Ψ terms) correctly prints (n ∧ 1). §4.3 moved to n+1 shares but kept the factor.
* Later papers citing Cor17/BCZ18 (ePrint 2021/1314, 2021/1615, 2022/1188, 2021/483) never reprint the formula.
* Every public implementation found on GitHub uses (~n & 1). These are KU Leuven COSIC Saber, masked comparison and one-hot masking; masked Dilithium; MAGNET; masked Falcon; and the author's own `checkmasks` Lisp script. None remarks on the difference.
* So the correction exists only in code; it is not stated in any text. Source PDFs were fetched as Wayback 2025 snapshots.

## 4. Part B: why the old check scaled badly, and the fix

**Profile [data].** On `psi-affine-k`, `nested.py` creates one opaque atom per `Psi(x, a_i)` and cannot
cancel them (the XOR of atoms is not linear in its basis), so the remainder goes to the carry
automaton. That automaton has one adder per atom. Instrumented run (`NormalMachine.step` counted):

| k | reachable carry states | input letters | automaton time |
|---|---|---|---|
| 5 | 32 | 2^6 | 0.012 s |
| 7 | 128 | 2^8 | 0.34 s |
| 8 | 256 | 2^9 | 1.6 s |
| 9 | 512 | 2^10 | 8.6 s (loaded machine) |
| 10 | – | 2^11 | 36 s (whole check, this round) |
| 11 | – | 2^12 | 124 s (TANGIBLE.md); > 150 s this round |
| 12, 13 | – | > 2^12 | > 150 s (timeout) |

All 2^k borrow combinations are reachable. The borrow of `(x^a_i) − a_i` into bit j+1 is
`x_j ? a_{i,j} : b_{i,j}`, and these evolve independently given x. So the state space is not an
artefact of variable order, and neither reordering nor caching can shrink it. On the full
conversions the second bottleneck is `nested.py` itself: the XOR of k independent words has
2^k − 1 terms in its integer multilinear basis, and the `MAX_SUPPORT` cap (`TooLarge`) is hit
from about 9 XORed words on.

**Fix: `lib/xorlin.py` [proved sound; tested].** This is a word-level normal form that keeps XOR as a symmetric
difference of "elements", AND/OR as the Boolean ring (algebraic normal form, with a size cap),
and `+ − *` as integer polynomials over "words". The two views convert canonically, and
`L − R` / `L + R` of bitwise values are read as `Psi(L⊕R, R)` / `~Psi(~L⊕R, R)`. The one
non-obvious rule is Goubin's affine property used as a merge: all Psi elements with the same
`x` in one XOR-set become one, `Psi(x,a_1) ⊕ ... ⊕ Psi(x,a_m) = Psi(x, ⊕a_i) ⊕ [m even]·x`. Every rule is an
identity of words at every width, so equal normal forms mean an all-width proof. The module
only ever answers "proved" or "not proved". It runs first in `bitserial.check` and
`tools/rulecheck.decide` (switch: `xor_linear=False`). The rule itself is proved by the automaton
with xorlin off in `tests/test_xorlin.py`, which also checks 337 random proved pairs (random
XOR/Psi/Phi-heavy expressions with value-preserving rewrites and mutants) against the
independent interpreter at widths 1–3 exhaustively and 5, 8, 13, 64, 65 at random, with no false proof.

I first tried the merge inside `nested.py` (Psi atoms grouped by `x`). It proved affine k ≤ 8 and
Cor17/BCZ18 `C_2`, but it hit `TooLarge` from k = 9, because the XOR blow-up is in nested's basis
itself. It was reverted, and `nested.py` is unchanged.

**Effect [data]** (same machine, one run each, other jobs running): affine k = 9: 6.8 s → 1.3 ms;
k = 10: 36 s → 1.9 ms; k = 11: > 150 s (124 s in round 1) → 1.4 ms; k = 12, 13: > 150 s → 1.4–1.7 ms.
Cor17/BCZ18 `C_3`: 1.3 s / 0.6 s → 6 / 3 ms; `C_4`: timeout (30 s) → 15 / 21 ms; `C_5`: unknown →
0.12 / 0.11 s; `C_6`: timeout → 0.26 / 0.31 s. HT16 Alg. 2: 0.54 s → 1.8 ms; Alg. 3: timeout (30 s) → 10 ms. ISW SecAnd with 5–6 shares: timeout (30 s) → 2–4 ms.
The width family is untouched (xorlin does not prove false things, so it falls through to the
automaton as before).

## 5. Part C: is a solver rewrite worth proposing?

**What the solvers already do [verified by reading source].** z3 (`src/ast/rewriter/bv_rewriter.cpp`,
commit a2cc0c7), bitwuzla (`src/rewrite/rewrites_bv*.cpp`, `src/preprocess/pass/normalize.cpp`,
commit 376c6c0) and cvc5 (`src/theory/bv/theory_bv_rewrite_rules_*.h` and the RARE files
`src/theory/bv/rewrites*`, commit 23caf9a) flatten n-ary XOR and cancel duplicates. They normalise sums
and products, and they handle `x ^ ~x` and similar. None has a rule that relates `bvxor`
to `bvadd`/`bvsub` of a shared operand, so nothing like the affine property of `(x ^ a) − a`.
(Bitwuzla also has an XOR-elimination rewrite, `BV_XOR_ELIM`.)

**The candidate rewrite.** Inside an n-ary `bvxor`, read each argument of the form
`(bvsub (bvxor X...) R)` as `Psi(x, a)` with `x = X ⊕ R` and `a = R` (canonical XOR-sets), group by `x`, and
replace each group by one Psi with `a = ⊕a_i`, plus `x` if the group size is even. `bvadd` gives the
complemented form. It is local to one XOR node, linear-time after flattening, sound at every fixed
width, and needs nothing but the XOR-set canonicalisation that solvers already do.
Prototype: `upstream/psi_merge.py` (Python, works on our SMT-LIB files). `upstream/make_merged.py`
writes `upstream/benchmarks_merged/` (preprocessing ≤ 0.06 s per file).

Solvers on the original vs. the merged benchmarks, all 303 files, 20 s limit; "solved" = answered
sat/unsat within the limit (no answer ever contradicted the expected status) [data]:

| group (files × 3 widths) | became `(assert false)` | z3 solved before → after | bitwuzla | cvc5 | total seconds z3 / bitwuzla / cvc5, before → after |
|---|---|---|---|---|---|
| psi-affine k = 2..13 (36) | 36 | 11 → 36 | 30 → 36 | 20 → 36 | 607 → 4 / 283 → 1 / 472 → 3 |
| phi-affine k = 2..9 (24) | 0 | 24 → 24 | 24 → 24 | 24 → 24 | 63 → 4 / 30 → 0 / 21 → 6 |
| core + step identities (126) | 30 | 66 → 126 | 121 → 126 | 110 → 126 | 1564 → 43 / 430 → 3 / 712 → 49 |
| HT16 Alg. 1–3 (9) | 0 | 3 → 6 | 3 → 9 | 3 → 7 | 121 → 67 / 120 → 0 / 121 → 69 |
| Cor17/BCZ18 C2–C3 (12) | 0 | 6 → 6 | 6 → 6 | 6 → 6 | 141 → 121 / 140 → 120 / 154 → 121 |
| Cor17/BCZ18 C4–C6 (18) | 0 | 0 → 0 | 0 → 0 | 0 → 0 | 360 → 360 (all timeouts) |
| ISW SecAnd n = 2..6 (15) | 0 | 15 → 15 | 9 → 15 | 9 → 15 | 13 → 12 / 144 → 20 / 143 → 22 |
| paper-width adders (12) | 0 | 10 → 10 | 11 → 11 | 11 → 11 | unchanged |
| printed parity / mutants, sat (51) | 0 | 38 → 39 | 51 → 51 | 51 → 51 | about unchanged |

(The ISW and Phi gains come from the flattening and sorting of XOR that the pass also does, not from
the merge: there is nothing to merge there.)

**Verdict.**
* For the **k-term affine identities** the rewrite removes the hardness completely: both sides
  become the same term, and every solver answers instantly at any width. That is the
  case where today's solvers degrade with k and width (§3).
* For the **full conversions** the merge alone does not finish the job, see the table. What
  remains needs the "XOR-set ↔ word" bookkeeping of xorlin (`[A] − [B]` read back as a Psi after
  arithmetic normalisation, and Psi expansion under `+`). That is a small normal-form procedure
  rather than a local rewrite, and it is the kind of thing solver maintainers are reluctant to
  add for one application. The speed-up we see is **not** all-width magic: xorlin's proofs are
  width-independent, but the same normal form used at a fixed width would give the solver the
  same answer just as fast. `psi_merge.py --mode normal` turns all 240 unsat benchmarks of the
  core/affine/step/full/isw families (3 widths each) into `(assert false)`, at most 0.15 s per file, and
  none of the 51 sat ones [data]. It does not help the paper-width adder benchmarks
  (`goubin01-*-k*`, `cgtv15-*-k*`), whose truth depends on the width.
* **Narrowness.** The pattern occurs in Boolean→arithmetic masking conversions and in nothing
  else we know of. We did not search other benchmark sets for it systematically [open]. People
  who verify masked implementations use dedicated tools (maskVerif, SILVER, etc.) for security,
  and functional correctness at 32 bits is usually tested, not proved.
* **Recommendation:** not a pull request. At most an issue, or a benchmark contribution
  (SMT-LIB QF_BV, with the k-term affine family and the full BCZ18/Cor17 conversions, which are
  small, crafted and hard for all three solvers today), with the rewrite as a suggestion. The
  draft is in `upstream/ISSUE_DRAFT.md`. **Nothing has been sent, opened or pushed.** The user decides.

## 6. Tests

All run after the changes (some while solver jobs were running):

| test | result |
|---|---|
| `tests/test_mbatool.py` | all ok (1 s) |
| `tests/test_bitserial.py` | all ok (17 s) |
| `tests/test_hygiene.py` | all ok (11 s) |
| `tests/test_simplify.py` | all ok (34 s) |
| `tests/test_nested.py` (slow set) | all ok (110 s) |
| `tests/test_xorlin.py` (new) | all ok (60 s): affine rule proved by the automaton with xorlin off; 337 random proved pairs, no false proof; 72 masking identities |
| `../../check.sh` (fast set) | 23 passed, 0 failed (91 s) |

`check.sh` lives in the workspace root, outside the folder I may edit, so it does not run `test_xorlin.py`
yet. Suggested line for its owner: `py 120 programs/bit-arithmetic/tests/test_xorlin.py`.

## 7. Reproduce

All commands run from `programs/bit-arithmetic/`, with `P=/home/ubuntu/workspace/fresh/.venv/bin/python`. bitwuzla 0.11.0
and cvc5 1.4.2 were installed into the `.venv` with `pip install bitwuzla cvc5`; z3 is 5.4.1.

    $P -I experiments/masking/instances.py                        # list the 120 instances
    $P -I experiments/masking/run_tool.py --timeout 240           # -> out/masking_tool.jsonl (resumable)
    $P -I experiments/masking/run_tool.py --baseline --timeout 30 --out out/masking_tool_base.jsonl
    $P -I experiments/masking/run_solvers.py gen                  # -> upstream/benchmarks/*.smt2
    $P -I experiments/masking/run_solvers.py run --timeout 20 --jobs 3      # -> out/masking_solvers.jsonl
    $P -I upstream/make_merged.py                                 # -> upstream/benchmarks_merged/
    $P -I experiments/masking/run_solvers.py run --dir upstream/benchmarks_merged --out out/masking_solvers_merged.jsonl
    $P -I experiments/masking/tables.py                           # the tables above
    $P tests/test_xorlin.py

`upstream/benchmarks/` and `upstream/benchmarks_merged/` are not stored: the `gen` and
`make_merged.py` lines above recreate all 303 + 303 files byte for byte (checked on 3 December).
`make_merged.py` also rewrites `upstream/merge_stats.jsonl`, whose timings are the ones quoted
above, so keep a copy of that file before running it. The papers in `external/masking/` are kept,
because there is no reliable script to fetch them again.

Timings are single runs, with 3–5 jobs sharing 6 cores, so they are indicative only [data].

New or changed files: `lib/xorlin.py` (new), `lib/bitserial.py` (`check` tries xorlin first; switch
`xor_linear`), `tools/rulecheck.py` (same), `tests/test_xorlin.py` (new),
`experiments/masking/*.py` (new), `external/masking/` (data), `upstream/` (benchmarks,
prototype, issue draft), `out/masking_*.jsonl`, this file.

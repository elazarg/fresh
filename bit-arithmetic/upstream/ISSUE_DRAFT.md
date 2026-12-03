# DRAFT, not sent. For the user to review. Nothing has been opened, posted or pushed.

Target (if the user approves): an issue, not a PR, on one solver's tracker (bitwuzla is the most
natural, since it is already the strongest on these). Alternatively, a crafted QF_BV benchmark
family for SMT-LIB. The text below is written so it can go to any of z3 / bitwuzla / cvc5 with the
first line changed.

---

**Title:** QF_BV: masking-conversion identities with `(x ^ a) - a` are hard at 32–128 bits; a cheap sound rewrite fixes the simplest family

**Summary.** Boolean-to-arithmetic masking conversions (side-channel countermeasures: Goubin
CHES 2001, Coron CHES 2017, Bettale–Coron–Zeitoun TCHES 2018, Hutter–Tunstall 2016) rely on the
fact that `Psi(x, a) = (x ^ a) - a` is affine in `a` over GF(2):

    Psi(x, a1 ^ ... ^ ak) = Psi(x, a1) ^ ... ^ Psi(x, ak) ^ (k even ? x : 0)

Functional-correctness checks of these conversions are small QF_BV problems. Many of them seem hard
for current solvers. Attached are 303 crafted benchmarks (32, 64 and 128 bits; generated from
the published pseudocode; expected status in `:status`):

* `psi-affine-k` (the identity above, k = 2..13): with a 20 s limit, z3 5.4.1 times out from about
  k = 5 at 64 bits; bitwuzla 0.11.0 solves up to k = 13 at 32 bits but times out at 128 bits from
  k = 8; cvc5 1.4.2 is in between. (The same identity with `(x ^ a) + a` is easy for all three.)
* `bcz18-C3` .. `bcz18-C6`, `coron17-C3` .. `coron17-C6` (whole conversions, 3 to 6 shares,
  10 to 176 variables): all three solvers time out at 20 s at every width tried, already with
  3 shares. With 60 s at 32 bits, cvc5 proves the 3-share ones in 22–25 s.

**Possible rewrite (sound at every width).** Inside an n-ary `bvxor`, read each argument
`(bvsub (bvxor X1 .. Xm) R)` as `Psi(x, a)` with `x = X1 ^ .. ^ Xm ^ R` and `a = R` (as canonical
xor-sets, after the usual flattening and cancellation). Group these arguments by `x` and
replace every group of two or more by one `Psi(x, a_1 ^ .. ^ a_g)`, xored with `x` when g is
even. `(bvadd (bvxor ..) R)` is the complemented form, since `(x ^ a) + a = ~Psi(~x, a)`.
Proof of the rule: the borrow into bit j+1 of `(x ^ a) - a` is `x_j ? a_j : b_j`, so the borrow word is
linear in `a` for fixed `x`, and `Psi(x, a) = x ^ borrow`. A Python prototype on SMT-LIB is
attached (`psi_merge.py`, about 150 lines; mode `merge`). It turns every `psi-affine-k` benchmark
into `(assert false)` in under 0.1 s. On the whole conversions it is not enough by itself; there
one also needs to read `[A] - [B]` back as a Psi after the arithmetic normalisation (mode
`normal`, which uses a small xor-set/polynomial normal form).

**Measured before/after** (20 s limit, 32/64/128 bits): on the 36 `psi-affine-k` files, solved
11 → 36 (z3), 30 → 36 (bitwuzla), 20 → 36 (cvc5), total time 607 → 4 s, 283 → 1 s, 472 → 3 s.
On the 18 whole-conversion files with 4–6 shares: 0 → 0 for all three (the merge alone is not
enough there). Full per-file data: `out/masking_solvers.jsonl`, `out/masking_solvers_merged.jsonl`.

**Caveats.** The pattern is specific to masking conversions; we do not know of other
sources. We are not asking for the rewrite to be added. The benchmarks may be more useful
as a hard crafted family. This is about functional correctness only, nothing about side-channel
security.

Side note found while generating the benchmarks: the pseudocode of Coron 2017 (Alg. 3 line 6) and
of Bettale–Coron–Zeitoun 2018 (Alg. 2 line 5) prints the parity factor as `(n ∧ 1)`. It should be
`(¬n ∧ 1)`, which is what the authors' C code uses. The `*-printed` benchmarks are sat for that
reason. (That part is for the paper authors, not for a solver tracker.)

---

Separate short note to the paper authors (also a draft, also not sent):

> In CHES 2017 Alg. 3 line 6 (and §4.3 step 2), and in TCHES 2018 Alg. 2 line 5 (and §3.2,
> eq. (2)), `b_1 ← (n ∧ 1)·a_1 ⊕ Psi(a_1, a_2)` combines n Psi terms (a_2..a_{n+1}). By the affine
> property the correction is needed when n is even, i.e. `(¬n ∧ 1)`, as in `Psi0` of the linked C
> code. Example (TCHES 2018 Alg. 1, n = 2, as printed): x1 = x2 = 0, RefreshMasks randoms
> r2 = 1, r3 = 0 gives D1 + D2 = −1 instead of 0. The completeness proofs are unaffected.

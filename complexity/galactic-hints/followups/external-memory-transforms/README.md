# External-memory transposition, permuting, FFT and permutation networks once records may be coded

3 December 2026. Candidate 1 of `../../SURVEY.md`, section 6.

Everything below that goes beyond Aggarwal and Vitter's paper is **conditional**: on Li, Li and
Liu (arXiv:2610.20079v4, "LLL"), and for exponents near ½ also on OpenAI's two preprints of
24 November ("Tapes" = integer multiplication on tapes, "Fourier" = finite Fourier transforms).
I verified none of those proofs and built no Lean code. Tags: **read** (source and theorem
number given), **proved here** (argument in this file; where it rests on a preprint it says so),
**computed** (`check.py`), **recalled**, **conjecture**.

Notation. N records of w = Θ(log N) bits, memory M records, block B records, 2B ≤ M ≤ N;
n = log N, b = log B, h = log M, a = log(M/B) = h − b, all logarithms to base 2. One "pass" is
N/B block transfers. α is any fixed number in (½, 1); constants depend on α.

## 1. Statement

Aggarwal and Vitter (1988, "AV") prove five bounds under one assumption (AV §3, **read**): "We
assume that the records are indivisible; that is, records are transferred in their entirety, and
bit manipulations like exclusive-oring are not allowed." With that assumption dropped, and
granted the preprints, **all five bounds fall in the range where memory holds few blocks**
(log B / log(M/B) → ∞). None is protected by a count of outcomes. How far each falls differs:

| problem | AV bound, passes | with coded transport, passes | status |
|---|---|---|---|
| Transposing a p × q matrix | Thm 3.3: Θ(log min{M, 1+min{p,q}, 1+N/B} / log(1+M/B)), i.e. about 1 + ρ/a, ρ = min{b, log p, log q, n−b} | O(1 + (ρ/a)^α) | square, power of two: LLL Lemma 6.1 as stated (**read**). General: S2 (**proved here**) |
| Bit reversal; any map y = Ax ⊕ c of the address bits, A invertible over F₂ | Θ(1 + ρ/a), ρ = rank of the block of A taking in-block bits to block-number bits (Cormen, Sundquist, Wisniewski 1998; **recalled**) | O(1 + (ρ/a)^α); one interchange of width exactly ρ and four passes | S2 (**proved here**, **computed**) |
| Permuting, permutation given with the records or fixed and known | Thm 3.2: Θ(min{B, log(1+N/B)/log(1+M/B)}) | O(min{B, 1 + n/(a^α h^(1−α))}) | S3: LLL Cor. E.1 as stated (**read**) |
| FFT digraph; permutation networks | Thm 3.1: Θ(log(1+N/B)/log(1+M/B)) for the FFT digraph, Ω of the same for every N-input permutation network | O(1 + (n/h)(1 + (min{b,n−b}/a)^α)) for the FFT digraph and for the Beneš network, same form as the line above; one fixed schedule for all N! permutations | S4 (**proved here**, **computed**) |
| Walsh–Hadamard transform as a function (2 invertible) | none (AV bound the digraph, not the function) | O(1 + (log(N/B)/log(M/B))^α): the AV expression raised to the power α | S5 (**proved here** as a recurrence over Fourier Prop. 5.2; not implemented) |
| Cyclic FFT as a function, fixed precision | — | O((log N)^α) for every M ≥ 2B, by simulating the tape multiplier | S5 (**read** + standard reductions) |

At the benchmark M = 2B, N = B² every AV bound is Θ(B log B) transfers and every entry of the
third column is O(B (log B)^α).

* **S1 (read).** A 2^u × 2^u matrix of records is transposed in O(1 + (N/B)[1 + (u/a)^τ])
  transfers with τ = 1 − 1.5·10⁻⁵ (LLL Lemma 6.1 with P = G = 1; LLL say the sorting theorem
  built on this lemma is formalised in Lean at this τ), and with any τ = α > ½ by the routine
  Q_α in the proof of LLL Corollary E.1, which rests on Tapes Theorem 2.1. The schedule of
  transfers does not depend on the data (stated in Lemma 6.1; for Q_α see Limits). LLL use the
  lemma for sorting only and do not compare it with AV's Theorem 3.3.
* **S2 (proved here, given S1).** Every invertible F₂-linear map of the address bits, with
  complement, costs 4N/B transfers plus one interchange of two fields of width ρ, where ρ is the
  rank above; no narrower interchange can be used in this way. So the cost is
  O((N/B)(1 + (ρ/a)^α)). For transposition ρ = min{b, r, c, n−b} (p = 2^r, q = 2^c), for bit
  reversal ρ = min{b, n−b}. Other p, q: pad to powers of two, at most 4 times the volume.
* **S3 (read, plus one line).** AV's permuting problem is integer sorting with keys 1..N, so LLL
  Theorem 3.1 and Corollary E.1 apply to it as stated: Theorem 3.2 of AV is not a bound for
  divisible records. LLL do not say this.
* **S4 (proved here, given S2).** The FFT digraph and the Beneš network are pebbled exactly as AV
  require (both predecessors of a node in memory, in the clear) in ⌈n/(h−1)⌉, respectively
  ⌈(2n−1)/(h−1)⌉, memory rounds; between rounds the records are moved by one map of S2 with
  ρ ≤ min{b, n−b}. Only the transport is coded.
* **S5 (proved here, given Fourier Proposition 5.2 and S2).** The two ingredients save in two
  different places and the savings multiply. The Fourier circuit replaces the n/h rounds by
  (n/h)^α rounds; this needs no coding. The coded interchange replaces the b/a passes per round by
  (b/a)^α. Together: (n/a)^α.
* **S6 (proved here, given Tapes Theorem 8.1 and Weak ETH).** If block and memory are both at
  most D·s bits, transposing an s × s bit matrix takes Ω_D(s √log s) transfers, also for programs
  whose accesses depend on the data. With block = one row and memory = O(1) rows the three
  figures are: s log s (bits indivisible, AV), O(s (log s)^α) (S1), Ω(s √log s). In that regime,
  granted both sides, the exponent is ½. The same lower bound holds for the Walsh–Hadamard
  transform over F₃, because (D·F)³ = |G|³ · swap: three transforms and three sign passes
  transpose (**proved here**, **computed**; a variant of Fourier Lemma 2.3).
* **S7 (proved here).** Rule R3 of the survey protects none of the five bounds. AV's counts for
  permuting and for permutation networks allow C(M, B) outcomes per transfer, which is the
  indivisibility assumption; with 2^(Bw) outcomes per transfer the same count gives one pass.
  What R3 does protect is log₂ N! switches in a network and one pass over the data.

Not found in the searches listed at the end: S2 in the coded setting, S4, S5, S6 and the
remark S7. S1 and S3 are specialisations of statements in LLL, which mentions transposition
only as an illustration and as a step of Columnsort. LLL's last sentence (**read**, §9):
"Whether similar coding techniques can accelerate other external-memory algorithms remains
open."

## 2. Argument

### 2.1 Linear address maps (S2)

Write an address as x = (x_blk, x_off): n−b block-number bits, b in-block bits. A map y = Ax ⊕ c
has blocks y_blk = A₁₁x_blk + A₁₂x_off, y_off = A₂₁x_blk + A₂₂x_off. Put ρ = rank A₁₂.

*One-pass maps.* If A₁₂ = 0 then A₁₁ is invertible and all records of a source block go to one
target block, so the map is done by reading and writing each block once: 2N/B transfers, memory
B. Such maps form a group (block triangular matrices).

*Normal form.* Every A is L·S_ρ·R with L, R one-pass and S_ρ the interchange of the ρ lowest
block-number bits with the ρ highest in-block bits. Proof: left and right multiplication by
one-pass maps changes (A₁₁, A₁₂) to (P(A₁₁P′ + A₁₂Q′), P·A₁₂·R′) with P, P′, R′ invertible and
Q′ arbitrary. Choose P, R′ so that P·A₁₂·R′ is a partial identity onto the last ρ rows; choose
Q′ to clear those rows of A₁₁; its other n−b−ρ rows then have full rank, and P′ makes them a
partial identity. The result maps (x_blk, x_off) to a block number made of n−b−ρ block bits and
ρ in-block bits, which is what S_ρ does; multiplying by S_ρ leaves A₁₂ = 0. Conversely one-pass
factors do not change rank A₁₂, and S_k has rank k there, so k ≥ ρ. ∎ (**computed**: all 168 matrices of GL₃(F₂) at
both block sizes, 360 random ones up to n = 14, and the three passes executed on arrays with
block accounting.)

*Cost.* S_ρ is an address-field interchange in the layout of LLL Lemma 6.1 (prefix, field,
field, suffix; G = 1), so the total is 4N/B + O(1 + (N/B)[1 + (ρ/a)^α]). If B is not a power of
two, use logical blocks of 2^⌊log B⌋ records (LLL Lemma A.2).

*Cross-ranks* (**computed** for all shapes up to 2⁶ × 2⁶ and n ≤ 12): transposition
min{b, r, c, n−b}; bit reversal min{b, n−b}; rotation of the address by k places
min{b, n−b, k, n−k}. AV's (3.5) is Θ(1 + ρ/a) passes with this ρ whenever it exceeds one pass
(**proved here**: log min{M, p, q, N/B} = min{h, r, c, n−b} and h = a + b).

No gain when M ≥ B²: then ρ ≤ b ≤ a and the classical algorithm already takes O(1) passes.

### 2.2 Permuting (S3)

AV (§2, **read**): permuting is "the same as for sorting, except the key values of the N records
are required to form a permutation of {1, 2, …, N}". Read each record as the integer
key·2^w + payload; LLL Theorem 3.1 sorts N integers of Θ(log N) bits. Hence
O((N/B)[1 + n/(a^α h^(1−α))]) transfers, against AV's Θ(min{N, (N/B) log(1+N/B)/log(1+M/B)}).
A fixed, known permutation is the same problem with the keys written by the program in one pass
(a program that depends on the permutation, as AV's lower bound allows).
Two remarks. With divisible records the problem needs payloads, otherwise the output is known
in advance. And for M = 2B, B = log N the classical optimum is to move one record per transfer
(N transfers); the coded sort uses O(N/(log log N)^(1−α)) (**computed** as formulas only).

*Obstacle to more.* For N ≤ M^c the bound is O((N/B)(1 + (h/a)^α)), the same as for linear maps.
Beyond that the factor n/h is the number of radix or Columnsort levels (LLL §7–8, **read**), and
I found nothing in the preprints that reduces it for data-dependent movement.

### 2.3 FFT digraph and permutation networks (S4)

AV's FFT problem (§2, **read**) is a pebble game: a node may be pebbled "if its two predecessors
have already been pebbled and if the records corresponding to those two predecessors both
reside in internal memory"; the permutation-network problem is the same game on a network that
realises all N! permutations by switch settings.

Stage j of the FFT digraph pairs addresses that differ in bit j; the Beneš network has 2n−1
stages on bits n−1, …, 1, 0, 1, …, n−1. Any h′ = h−1 consecutive stages involve at most h′
distinct bits. Move those bits to the low end of the address (a bit permutation, S2 with
ρ ≤ min{b, n−b}); then every set of 2^h′ consecutive records is closed under those stages and is
processed in memory during one pass. Rounds: ⌈n/h′⌉ and ⌈(2n−1)/h′⌉. (**computed**: Walsh
transform and random permutations through the Beneš network, n ≤ 10; every butterfly and switch
finds both operands in the current load; the sequence of loads and layout changes is the same
for all permutations.) Total

    O( (N/B) · (1 + (n/h) · (1 + (min{b, n−b}/a)^α)) ).

Switch settings are not charged by AV. If they are data (N·n bits), they are one more array
moved by the same layout changes, a constant factor. The same bound holds for any computation on
the butterfly graph with arbitrary two-input gates: cyclic FFT over any ring, exactly; subset-sum
(zeta) and Möbius transforms; Reed–Muller encoding over F₂.

*Obstacle to fewer rounds.* The Fourier circuit (section 2.5) needs the stages to be commuting
operators with eigenvalues ±1 in a common basis (Fourier §1, **read**: "a product of m commuting
operators. In their common frequency basis each operator multiplies by a sign"). Stages of a
switching network are permutations controlled by the other address bits and by the settings;
they do not commute. Whether another route gives fewer rounds is open.

### 2.4 Rule R3 (S7)

`SURVEY.md` R3 says a bound that counts outcomes is a true price. AV's lower bounds for
permuting and for permutation networks are counts, but of outcomes *per indivisible transfer*.
AV (§4, **read**): "the I/O sequence is fixed … Each output can at most double the number of
permutations generated", and T is the least number with

    (B!)^(N/B) · C(M, B)^T ≥ N!        (AV 4.9; 4.3 for permuting has a further factor N(1 + log N) per transfer).

C(M, B) is the number of ways to choose which B whole records leave a memory of M. If a block
may hold any function of the memory, one transfer has up to 2^(Bw) outcomes and the same count
gives only T ≥ log N! / (Bw) ≤ N/B: the cost of reading the input (**computed** on five
parameter sets: 1.75 to 15 passes for the indivisible count, 0.93 to 0.96 of a pass for the
other).
Reading the N log N address bits of a permutation given as input is likewise one pass.

What survives, as R3 says: log₂ N! two-state switches in any permutation network (a count of
settings, no statement about transfers), and one pass. So R3 separates nothing among the five
problems. What separates them is whether the movement is a fixed linear address map (one
interchange, exponent α on the whole AV expression) or is controlled by data (n/h rounds remain).
AV's closing question (§7, **read**): "Can we remove our assumption that the records are
indivisible …? Intuitively, the lower bound should still hold in this more general model". LLL
answer it for sorting; S2–S4 give the same answer for the other four.

### 2.5 Fourier transforms as functions (S5)

*Black box (**read**, composition standard).* Tapes Theorem 1.1: a multitape machine multiplies
n-bit integers in time n(1 + log n)^(½+o(1)). LLL Lemma A.1: T steps of a multitape machine cost
O(1 + T/(Bw)) transfers with O(B) memory. A cyclic transform of length N on fixed-point numbers
of Θ(log N) bits is one convolution with a chirp (Bluestein), and that is a bounded number of
integer products of Θ(N log N) bits (Kronecker substitution); packing and unpacking are passes.
Hence O((N/B)(log N)^α) transfers for every M ≥ 2B. This beats AV's digraph bound when
log(M/B) < (log N)^(1−α), and does not use the memory beyond a few blocks.

*With memory (**proved here**, recurrence only).* Fourier Theorem 5.1 and Proposition 5.2
(**read**): for ℓ = 2 and every θ > ½ there are fixed A, W, σ with σ/W < A^θ such that a transform
on Af address bits of W streams is done by σ calls, each a transform on one f-bit field of one
stream, and outside the calls only "pointwise linear maps on a fixed number of row entries, row
rewirings, and invertible F₂-linear reindexings of the A bits within each column"; the
coefficient identities hold in every ring where 2 is invertible. Tapes Lemma 4.1 runs this on
tapes. In external memory: pointwise maps and rewirings are passes over O(1) aligned streams;
each reindexing is a map of S2 with ρ ≤ min{b, n−b}; a call whose field has at most h′ = h−1
bits is finished in memory after one bit permutation. Per unit of volume,

    T(k) ≤ c₀ + β·T(⌊(k−r)/A⌋),  β < A^θ,  T(k) ≤ c₀ for k ≤ h′,  c₀ = C(1 + (min{b, n−b}/a)^α),

so T(k) ≤ c₀ (1+β)/(1 − βA^(−θ)) · max(1, k/h′)^θ (**proved here** by induction; **computed** for
48 176 values). For M < N ≤ M² the O(1) rounds of S4 suffice. In all cases the result is at most
4C(N/B)(1 + (log(N/B)/log(M/B))^α) with α = θ (**computed** on a grid of 4·10⁵ parameter points).

With indivisible records and the classical routine for the reindexings (1 + ρ/a passes,
**recalled**) the same recurrence gives O((N/B)(1 + b/a)(n/h)^θ): the AV bound for the FFT
digraph is not a bound for computing the transform even without coding, because the circuit is
another graph. At B = 1, M = O(1) this is the upper bound of Fourier Theorem 1.1.

By `../zeta-transfer/` (Z = D·H·D·H·D·H·D with D diagonal), the subset-sum transform in odd
characteristic costs three Walsh–Hadamard transforms and four passes, so it inherits the bound.

*Not done (**conjecture**).* The cyclic FFT with log(M/B) in the denominator. It needs the
external-memory versions of Tapes Lemma 3.3 and Lemma 5.2 (residue layouts, controlled
permutations of short fields); each looks like one more map costing 1 + (b/a)^α passes, but I did
not go through §5 of Tapes.

### 2.6 A lower bound, and transposition against transforms (S6)

*Three transforms make a swap.* Let G be Z_s or Z₂^u with pairing ⟨·,·⟩ and character ω, F the
transform on G × G (kernel ω^(⟨t,t′⟩+⟨d,d′⟩)) and D the diagonal ω^⟨t,d⟩. Then (D·F)³ = |G|³·P,
P the exchange of the two coordinates. Proof: with Q(x) = ⟨x₁,x₂⟩ and x̃ = (x₂,x₁) one has
x·c = Q(x + c̃) − Q(x) − Q(c), so the innermost sum over z of ω^(Q(z) + z·(y+v)) equals
|G|·ω^(−Q(y+v)); the sum over y then gives |G|²·[x = ṽ]·ω^(−Q(v)), and the outer factor ω^Q(x)
cancels it. ∎ (**computed** exactly: u = 1, 2, 3 over the integers, constant 8^u; s = 2, …, 9, 12
in prime fields.) D is applied in one pass, since the sign depends on the address only. So

    transpose ≤ 3 · (two-dimensional transform) + 3 passes,   and for a row that fits in memory
    two-dimensional transform ≤ 2 · transpose + 2 passes.

For N ≤ M² the two problems have the same cost up to constants and passes.

*Lower bound.* Tapes Theorem 8.1 (**read**): under Weak ETH, a tensor network of bounded degree
D with edge bundles of at most D·s bits, which transposes s × s bit matrices on at least a
2^(−ρs²) fraction of inputs (ρ < 1 − 1/√2), has Ω(s √log s) vertices. Tapes Theorem 8.4 derives
the tape bound by cutting time into epochs. The same derivation with one vertex per block
transfer: take a deterministic program with blocks and memory of at most D·s bits, polynomial
disk, and at most T ≤ s √log s transfers on every input. The sequence of (read or write, block
address) takes at most 2^(O(T log s)) = 2^(o(s²)) values, so one sequence is followed by a
2^(−o(s²)) fraction of inputs. For that sequence build the network: the vertex for transfer t
receives the memory from t−1 and the block from the previous access to it, and sends the memory
to t+1 and the block to its next access; its table is the indicator that the program's step is
consistent and requests the next transfer of the sequence. Degree at most 6, widths at most
D·s, T + O(s) vertices, value 1 exactly at the correct output. Theorem 8.1 gives
T = Ω(s √log s). ∎ Through the identity above (bits embedded in F₃, block Θ(s) elements) the
Walsh–Hadamard transform on s² elements needs Ω(s √log s) transfers in the same regime.

The bound says nothing when a block is much shorter or longer than a row. For β < s/√log s the
scan s²/β already exceeds it. For blocks of g rows Theorem 8.1 does not apply as stated; its
proof would give about s √log s / g − O(s), which is empty for g > √log s.

## 3. Limits

* No preprint proof was checked. S1, S3 are quotations; S2, S4 add elementary arguments to S1;
  S5 adds a recurrence to Fourier Proposition 5.2 as stated, and I did not check that every
  operation of the template is one of the three kinds the proposition lists beyond reading the
  proposition and the proof of Tapes Lemma 4.1; S6 depends on Weak ETH and on Tapes Theorem 8.1.
* Nothing was implemented in an external-memory machine. `check.py` charges the interchange as
  a black box.
* Exponents: with LLL's own circuit α = 1 − 1.5·10⁻⁵ and the gains are (log B/log(M/B))^(1.5·10⁻⁵).
  α near ½ needs Tapes Theorem 2.1, whose constants are described there as extremely large.
* "One fixed schedule for all permutations" in S4 uses data-independence of the interchange.
  LLL state it for Lemma 6.1. For Q_α it is an inference made in `../oblivious-sorting/` from the
  construction, not a statement in a source.
* All gains vanish for M ≥ B² (tall cache), where AV's bounds are already O(1) passes per round.
* S6 is stated for bit matrices. For matrices of w-bit records the proof of Tapes Theorem 8.1
  appears to go through with all widths multiplied by w (Lemma 8.2 is stated for a general
  width); I did not write that out.
* The Cormen–Sundquist–Wisniewski bound and its matching lower bound for indivisible records are
  recalled. AV was read from a scan (pp. 1117–1122, 1126).
* Unconditional lower bounds above one pass for divisible records: I know none for any of the
  five problems. The conditional ones of Adler et al. (2006, oblivious transposition) and Farhadi
  et al. (2019) assumed the multiple-unicast conjecture (LLL §2, **read**).

## 4. Searches run (3 December 2026)

arXiv API, all fields: "external memory" AND "network coding" (3 hits: LLL, Farhadi et al., one
unrelated); "address-field interchange" (LLL only); "matrix transposition" AND "external memory"
(0); BMMC (3, unrelated or pre-2026); "external-memory" AND Fourier AND "block transfers" (0);
"I/O complexity" AND indivisib* (0); "bit reversal" AND external (0); since 1 October 2026:
"multiple-unicast" (7, none on these problems), "block transfers" (4, LLL only relevant),
Aggarwal AND Vitter (LLL only), "permutation network" (0), "matrix transposition" (0). Three web
searches on external-memory FFT, permutation networks and coded transposition returned only
pre-2026 material. LLL v4 was read for follow-up statements; it has S1 and S3 and leaves the rest
open in its conclusion.

## 5. Reproduce

    .venv/bin/python -B complexity/galactic-hints/followups/external-memory-transforms/check.py

About 3 seconds, numpy only, ends with `ALL PASS`. It checks: the normal form L·S_ρ·R and its
minimality; the three-pass execution on arrays; the cross-rank formulas; (D·F)³ = |G|³·swap; the
round schedules for the FFT digraph and the Beneš network; the recurrence of 2.5; AV's count with
and without indivisible records; the comparison of bound shapes.

## 6. Sources

* Aggarwal, Vitter, "The input/output complexity of sorting and related problems", CACM 31(9),
  1988: §2 (problems), §3 (assumption, Theorems 3.1–3.3), §4 (proofs, 4.1–4.9), §7.
* Li, Li, Liu, arXiv:2610.20079v4: Theorem 3.1, Lemma 6.1, Proposition 7.1, Lemma 7.2,
  Lemmas A.1, A.2, Corollary E.1 and its proof, §2, §9.
* OpenAI, "The logarithmic exponent of integer multiplication on tapes", 24 November 2026
  (github.com/openai/math, `preprints/`): Theorems 1.1, 2.1, Lemma 3.1, Corollary 3.2, Lemma 4.1
  and its proof, Theorems 8.1, 8.4 and their proofs.
* OpenAI, "The logarithmic exponent of finite Fourier transforms", 24 November 2026 (same
  repository): Theorem 1.1, Lemma 2.3, Theorem 5.1 and its proof, Proposition 5.2.
* Recalled: Cormen, Sundquist, Wisniewski, SIAM J. Comput. 28 (1998); Beneš networks; Bluestein;
  Kronecker substitution; Adler, Harvey, Jain, Kleinberg, Lehman (SODA 2006); Farhadi,
  Hajiaghayi, Larsen, Shi (STOC 2019).

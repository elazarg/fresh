# Prices for memory held over time (candidate 5 of `SURVEY.md`)

3 December 2026. Follow-up to `complexity/galactic-hints/SURVEY.md`, sections 4.4 and 6.

Tags: **proved here** (argument given in this file), **computed here** (`check.py` or `search.py`),
**read** (in the source, place cited), **searched** (a search summary, source not opened),
**recalled** (from memory), **conjecture**.

Nothing below depends on the unverified proofs of autumn 2026. Anthropic's ETH paper is used only
for one finite identity (its equation (74), equivalently (12)), which is rechecked here, and for
its count of bits per term (quoted, section 2.3). The September 2026 preprint of Vinciguerra is
cited as a precedent only. Sections 3 and 5 use the theorems of Robere–Zuiddam, Potechin,
Cook–Mertz and Williams as their authors state them; their proofs were not checked here.

## Statement

The question was whether memory held over time has a theory of consistent prices, as wires
between sites do. For deterministic programs that may read their input again the answer is no,
for three separate reasons, and what is paid instead can be said exactly.

1. **A time cut is not a cut.** (proved here; the bound itself is the standard one for
   oblivious programs) In the network of a program each input variable is a site joined to every
   step that reads it. A cut in time separates a variable from nothing unless all its reads are
   on one side. What a split of the variables gives is `log rank <= (number of times the
   reading changes side) x log(width)`. No bound of this kind, for any function of n bits,
   excludes the program that reads x_1, …, x_n in turn k times once `k x log2(width) >= n/2`,
   that is, once `length x log2(width) >= n^2/2`. In a clean program the one thing a time cut
   does force across is the initial content of the memory.
2. **Additive prices exist, are characterised by a duality theorem, and are worthless.** (read)
   Robere and Zuiddam prove "a bound valid for every price is attained for many copies" for
   branching-program size, by linear programming. The prices are the branching-program complexity
   measures. Potechin had shown that the many-copies cost of every function is at most 64n, so
   every such price is O(n) on every function. The theorem is about size (a count of nodes that
   adds over copies), not about width or registers, and the authors say it does not cover
   catalytic space.
3. **The Ben-Or–Cleve step is the exchange relation of the crossing identity, used the other
   way round.** (proved here, computed here) Both say that two operators taken in the two orders
   differ by a central factor that is the answer: `X_a Y_b = Z_ab Y_b X_a` for register steps,
   `L_x L_v = (-1)^[x != v] L_v L_x` for the octonion operators of the ETH paper. The ETH paper
   adds the two orders, as two separately contracted terms, and so removes a crossing of two
   summation wires. A register program multiplies them, reading a, b, a, b, and so creates a
   crossing of two input wires, which costs nothing because inputs can be copied. One
   Ben-Or–Cleve step saves no bits against reading a once and then b once (q^3 − q^2 + q states
   against q^3). Its gain is closure: a value being held does not block the registers that hold it.
4. **What is paid instead is clock.** (read, plus a lemma proved here) In a clean recursion the
   registers are shared by all levels and each level multiplies the running time by the number
   m of evaluation points of its rule. Space is `registers + sum over levels of log m`. A rule
   that is exact for polynomials of degree d needs m >= d + 1 points (Lemma 2 below; Cook and
   Mertz attain it). So, with rules of this kind, holding b bits across one level costs about
   log b bits, not b. This
   single price gives the known bounds for tree evaluation and, through Williams's reduction,
   `sqrt(t log t)` space for time t.
5. **Small programs, by exhaustive search.** (computed here) Instructions `r_i += c r_j x_k` and
   `r_i += c x_k` over F_2 and F_3, clean computation into r_0.

   | function | registers | least length | reversible pebbling, for comparison |
   |---|---|---|---|
   | x1·x2 | 2 or 3 | 4 | 2 registers, 3 steps |
   | x1·x2·x3 | 2, 3 or 4 | 8 | 3 registers, 5 steps |
   | x1·x2 + x3·x4, (x1+x2)(x3+x4) | any number >= 2 | 8 | 2 registers, 6 steps |
   | x1·x2·x3·x4 (F_2) | 2 | 14 | 3 registers, 9 steps |
   | x1·x2·x3·x4 (F_2) | 3 | 12 | |
   | x1²·x2 (F_3) | 2 or 3 | 8 | 3 registers, 5 steps |
   | every f of at most 3 variables (F_2) | 2 and 3 | the same for 2 and 3 registers; at most 13 (OR) | |

   Registers first beat the pebbling count in degree 3: two registers where reversible pebbling
   needs three. With distinct variables the first instance is x1·x2·x3; over F_3, x1²·x2 already
   has two variables. Over F_2, a third register does not shorten any function of at most three
   variables (census of all 127 that vanish at 0; no program computes the others), and it does
   shorten x1·x2·x3·x4 (14 to 12), so four is the least number of variables at which a register
   buys time over F_2. For sums of products of two variables the obvious cost is exact and
   additive whatever the number of registers (Lemma 3: every such variable must be read twice).

**Verdict.** Parts B, C and D of the method have no useful counterpart for memory over time:
B collapses because reading is free, C is a theorem whose value is trivial, and D has nothing to
describe. Part E is present but is not what saves memory. The quantity that does behave like a
price is the clock cost per level of nesting, and the open question about it is a known one
(is tree evaluation in logarithmic space). For programs that cannot read again (sums over
internal indices, guessed bits, streams) time is an ordinary line of sites: for programs that
are products of matrices, width equals rank for a fixed order, the crossing identity applies as
it stands, and the candidate coincides with the tensor case.

## 1. Wires, face value, and what a time cut forces

**Programs.** A program of length ℓ over a finite state set Q, |Q| = w, reads one variable
x_{i_t} at step t and applies a map M_t(x_{i_t}) of Q. A register program with s registers
over a finite field K is the case Q = K^s with affine maps; a *clean* program for f is one whose
total effect is `tau -> tau + f(x) e_0` for every initial content tau.

**Wires and face value.** Fix a formula (or a circuit) for f. A *pebbling program* keeps, in
every register at every time, either nothing or the value of one node. A node computed at time
s and last used at time t is then a wire from s to t carrying its b bits. The memory in use at a
time cut is the total number of bits on the wires that cross it, and the cumulative memory is
the sum of bits × duration. Minimised over schedules, the first is the pebbling number of the
formula: for a balanced binary tree of depth h with b-bit values it is about h·b, one held
sibling per level (recalled). When every step must be invertible the relevant game is
reversible pebbling, where a pebble may be removed only while its predecessors are pebbled; a
chain of d nodes then needs 1 + ⌈log2 d⌉ pebbles (computed here for d <= 9; Bennett's bound,
recalled).

**The network.** Draw the program as a line of ℓ sites joined by bonds of dimension w. Add one
site per input variable, joined to every step that reads the variable by a wire carrying a copy
of it. The function is the contraction of this network.

**Proposition 1** (proved here). Let (A, B) be a split of the variables.

(a) If every variable read before step c is in A and every variable read after it is in B, then
the 0/1 function computed has rank at most w as a matrix (x_A, x_B). Here the cut does force
log rank bits across.

(b) In general, assign each step to a side. Then
`log2 rank <= (changes of side along the line) · log2 w + (reads of a variable from the other side)`
for Boolean variables. With every step on the side of the variable it reads, the second term
vanishes and the first counts the alternations of the reading order.

(c) Let the program read x_1, …, x_n in this order k times. If k · log2 w >= n/2, the right side
of (b) is at least min(|A|, |B|) for every split and every assignment. Since no function has
larger rank, no bound of type (b), and no nonnegative combination of such bounds, excludes this
reading order at this width for any function.

*Proof.* (b) Fix the values of the reads made from the other side; there are 2^(their number)
choices. For each choice the program is a product of blocks that depend alternately on x_A and
x_B, so its rank is at most w^(changes), and multiplying by the indicator that the chosen values
are the true ones (a product of a function of x_A and a function of x_B) does not increase the
rank. Sum over the choices. (a) is the case of one change. (c) If some period of n steps lies on
one side, all reads of the other side's variables in it are misassigned, at least min(|A|, |B|)
of them. Otherwise each of the k periods contains a change, and k log2 w >= n/2 >= min(|A|, |B|). ∎

`check.py` tests (b) with exact ranks on 40 random programs with every step on the side of its
variable, and on 40 more with steps assigned to sides at random.

So a time cut prices nothing by itself. Part A of the method survives as (b): a wire is charged
only when the reading order alternates, and reading again buys alternations at the cost of
length. The classical lower bounds for length at small width are of this kind, some with
several parties in place of two (Alon and Maass 1988; Babai, Nisan and Szegedy 1992; recalled),
and they reach n log n or n log² n, far inside the limit n² of (c).

Stated as prices: let d be a distance on the sites (steps and variables) that obeys the
triangle inequality and charges nothing for a read, in a model where any step may read any
variable. Then every step is at distance 0 from every variable, so all steps are at distance 0
from each other. A price that makes reading free makes holding free. (proved here, one line)

**What a time cut does force.** In a clean program every prefix is an invertible map of the
contents, so the initial content crosses every cut whole: s · log|K| bits, exactly. Information
about the input does not have to cross as state. It crosses as the *permutation* the contents
have undergone. In the least program for x1·x2·x3 on two one-bit registers (4 states) the
contents have undergone 2, 4, 3, 6, 8, 5, 3, 2 different affine maps over the 8 inputs after
steps 1 to 8: at step 5 all eight inputs are told apart by a memory of two bits. (computed here)

**Contrast with a network of sites** (rule R1 of the survey). There the open legs of the tensor
sit at the sites, a cut of the sites splits the legs, and the rank across the split is a lower
bound. Here the open legs are the input variables and the initial and final contents. The
contents sit at the two ends of the line. The variables sit on hubs.

## 2. The steps as relations between two orders of a product

All identities in this section are checked in `check.py`, section 2.

### 2.1 Ben-Or and Cleve

Registers i, k, j. Let `X_a = 1 + a E_ik` (the step r_i += a r_k), `Y_b = 1 + b E_kj`
(r_k += b r_j), `Z_c = 1 + c E_ij`. Then, over any commutative ring (proved here, three lines:
E_ik E_kj = E_ij and E_kj E_ik = 0):

    X_a Y_b − Y_b X_a = ab · E_ij                         (additive form)
    X_a Y_b = Z_ab · Y_b X_a,   Z_ab commutes with all X, Y   (exchange relation)
    X_a Y_b X_a^-1 Y_b^-1 = Z_ab                          (group form: the four register steps)

In the notation of equation (75) of the ETH paper, `<e_u, X_a Y_b e_y>` is a sum over the basis
vector e_tau through which the product passes. Here the difference of the two orders passes
through the single coordinate k, and in the other order the product of the two nilpotent parts
is zero.

### 2.2 The crossing identity in the same form

Let L_x be left multiplication by the basis octonion e_x (the 8 × 8 signed permutation matrices
of the ETH paper's Appendix H). Then

    L_v^T L_x + L_x^T L_v = 2 [x = v] · Id                 (additive form; the paper's (74))
    L_x L_v = (−1)^[x != v] · L_v L_x     for x, v != 000   (exchange relation)
    L_x^-1 L_v^-1 L_x L_v = (2 [x = v] − 1) · Id   for x, v != 000   (group form)

The first line is read in the source and recomputed; the other two are computed here and follow
from it, because L_x^T = −L_x for x != 000 (read in the source). L_000 = Id commutes with
everything, so the group form tests equality of 7 symbols where the additive form tests 8.

Read in time, with e_y the initial state, x and v two symbols read in turn and e_u the final
state, the first line says: the function 2 [x = v][y = u], "test two symbols for equality
and return the state", is the sum of two products of matrices of size 8, one reading x then v
and one reading v then x. A single product reading x once and then v once needs size 64, the
rank of the crossing across that cut. Each term has rank 8 across its own cut and 64 across the
other (computed here; also in `complexity/galactic-hints/tests/test_crossing_identity.py`). The third line says that a program
allowed to read again gets the same answer, as a sign, by reading x, v, x, v on 8 signed states
(16 states), for symbols from an alphabet of 7.

### 2.3 Where the analogy holds and where it breaks

Holds:

* Both are exchange relations `XY = (central factor) · YX` in which the central factor is the
  answer: the product ab in the Heisenberg group of unitriangular matrices, the sign of [x = v]
  in the group generated by the L_x. In both, the state that the operators act on is returned
  unchanged, for every state. That is exactly cleanness: the group form of the octonion
  identity is a clean computation of [x = v], for x, v != 000, on an 8-dimensional catalyst.
* In both, the middle state superposes what is held and what was read: `tau_i + a tau_k` in a
  register, `± e_(x xor y)` in the octonion term. A second pass, or a second term, cancels the
  cross terms by sign.

Breaks:

* **Sum against product.** The ETH paper adds the two orders as two terms, each contracted in
  its own order, and counts for each term the bits in both directions. A register program
  multiplies the two orders in one pass. The additive form of the Ben-Or–Cleve relation is
  trivial: one order is zero, the other has rank one.
* **Opposite moves on the wires.** In the reading order a, b, a, b the two copies of a and the
  two copies of b are interleaved: two crossing wires that were not there in the order a, b.
  The register step buys a narrow memory with a crossing of input wires, which is free because
  inputs can be copied. The ETH identity pays a signed sum to remove a crossing of summation
  wires, which cannot be copied.
* **No gain at one step.** The step acts on the two registers i, j by
  `(tau_i, tau_j) -> (tau_i + ab tau_j, tau_j)`. As a matrix with rows (a, tau) and columns
  (b, tau') this map has q^3 − q^2 + q distinct rows over F_q (6, 21, 105 for q = 2, 3, 5;
  computed here), and that is the number of states a program needs if it reads a once and then
  b once. The four-step program has q^3 states: it needs the third register k. So a single
  Ben-Or–Cleve step is slightly worse than reading once. The octonion term, by contrast, passes
  a single crossing through 3 + 6 = 9 bits against 12 (11 against 12 when the two bits naming
  the term are counted, which is the count of the ETH paper's Lemma 2; read there, Appendix H).
* **Where the gain is.** If a and b are values of subprograms, the face value holds a in a
  register that the subprogram for b may not touch: registers add along the recursion. The
  four-step program lets the subprogram for b use every register, including the one that holds
  a, because that subprogram is clean. Registers stay at three for every depth and the length
  is multiplied by 4 per level of a balanced formula (two calls to each child). Iteration is by
  nesting commutators in a fixed space; in the ETH paper it is by tensoring blocks and recursing
  on the grid.
* **What can be read again.** The symbols x, v of the ETH identity are summation indices. They
  are internal wires and cannot be read twice, so the crossing has a real cost and the identity
  a real saving. In a deterministic program a function of the input can always be read again or
  recomputed. Equality of two input strings of λ bits costs O(log λ) bits of memory with no
  algebra at all. So the crossing identity says something about memory over time only where
  re-reading is impossible: programs that sum over paths or guess, and one-pass streams. For
  products of matrices that read each index once, width equals rank for a fixed order (Nisan
  1991, recalled), and "sums of such programs in different orders" is the setting of Hrubeš, Wigderson
  and Yehudayoff, which the ETH paper already cites.

### 2.4 Cook and Mertz

Registers R ∈ K^n and an output register O. Let `D: R -> ωR` with ω a primitive m-th root of
unity, `T_x: R -> R + x` (the children's clean programs), `A_p: O -> O + p(R)/m`. Lemma 12 of
Cook and Mertz (read: ECCC TR23-174, section 4) is, as a product of operators,

    prod over j = 1..m of   D^-j · T_x^-1 · A_p · T_x · D^j   =   ( O -> O + p(x) )     for deg p < m,

that is, `sum_j p(ω^j tau + x)/m = p(x)`. Each factor is A_p conjugated by T_x D^j, the factors
commute, and the product does not depend on tau. Ben-Or and Cleve is the same shape with two
conjugates and signs: `p(tau + x) − p(tau) = p(x)` for p linear without constant term. In both
the catalyst-dependent operator is averaged, with weights, over a finite set of reversible
changes of the catalyst, and the average is exact on polynomials up to some degree. Call this a
*clean rule* with m nodes.

**Lemma 2** (node bound; proved here). Let g_1, …, g_m : K^n × K^n -> K^n be such that
tau -> g_j(tau, x) is a bijection for every x, and let c_1, …, c_m ∈ K. Suppose
`sum_j c_j p(g_j(tau, x)) = p(x)` for all tau, x and all polynomials p of degree at most d.
If |K|^n > m, then m >= d + 1.

*Proof.* Fix x. Each g_j(·, x) takes the value x once, so some tau has g_j(tau, x) != x for all
j. Let u_1, …, u_r be the distinct points among the g_j(tau, x), r <= m. The hypothesis is a
linear relation among the evaluations at x, u_1, …, u_r on polynomials of degree at most d, with
coefficient 1 at x. Evaluations at d + 1 or fewer distinct points are independent on such
polynomials: for each point take the product of at most d affine forms, each vanishing at one of
the other points and not at this one. Hence r + 1 >= d + 2. ∎

Cook and Mertz use m = |K| − 1 > d, and m = d + 1 works whenever K has a primitive (d+1)-th
root of unity, so the bound is attained. A preprint of September 2026 proves the same count,
d + 1 input accesses for one given polynomial of degree d, in a different model (two registers,
output register never read, one variable, characteristic 0, nodes tau + ax, a different
polynomial allowed at each node), and that with any number of registers such a program needs
four accesses for degree at least 3 (read: Vinciguerra, arXiv:2609.18692, Lemma 3.4,
Theorem 3.5, Corollary 3.3.1; not verified by me). Lemma 2 covers any number of registers, any
field and arbitrary bijective node maps, but only rules that evaluate the same polynomial at all
nodes and are exact for every polynomial of degree at most d, which is how Cook and Mertz use
the rule.

## 3. Robere and Zuiddam

Source read: ECCC TR21-035, sections 1, 2.2, 2.4, 3 and 4.2; Potechin, arXiv:1611.06632,
sections 2, 3 and 6.

**What plays the role of a price.** A function μ from Boolean functions on n bits to the
nonnegative reals, extended additively to multisets of functions, monotone under the moves of
the model, at most 1 on literals. For branching programs (their section 2.2):

    μ(literal) <= 1,   μ(f ∨ g) <= μ(f) + μ(g),   μ(f ∧ x_i) + μ(f ∧ ¬x_i) <= μ(f) + 2.

These are the "branching program measures"; for comparator circuits the same role is played by
Razborov's submodular measures. They correspond to Strassen's spectral points with the direct
sum only: the structure is a semigroup of multisets, not a semiring, and there is no product.

**The theorem.** Theorem 3.1: for every f, `max over μ of μ(f) = lim R(m · f)/m`, where R is
the cost of the model and m · f is m copies of f *on the same input*. It holds for every
non-negative, finitely generated, bounded semigroup preorder on multisets over a finite set
(their "good preorders"), and is proved by linear programming duality in finitely many
variables, not by compactness. Theorem 3.2: the cost with a borrowed and returned multiset of
functions is the best integer solution of the dual program.

**For space or for size?** For size. The cost is a count of unit resources that adds over
copies: literals and query nodes. For branching programs log(size) is non-uniform space, so the
theorem does speak about space, in this form: the number of nodes per copy of a program with m
start nodes that computes f from each. But:

* It does not concern width or the number of registers. Those are maxima over time; they do
  not add over copies and are not ranks of any preorder in the paper.
* Copies share the input. In a model that can copy a result the limit is 0 (their remark on
  Boolean circuits, end of section 2).
* It does not cover catalytic branching programs, where the i-th start node must end at the
  i-th accept or reject node. The paper says so in section 4.2 ("our duality theorem
  (Theorem 3.1) does not apply to catalytic branching programs (only standard branching
  programs)"; in section 1.1, "does not apply to catalytic branching programs directly"), and in
  section 2.4 that the authors "do as of yet not know how to model catalytic space computation"
  with their notion of catalyst.

**Its value.** Potechin, Theorem 3.1: every f on n bits has a program computing it from
m = 2^(2^n − 1) start nodes with at most 64n nodes per copy, even with paired ends.
Corollary 6.4: every branching complexity measure is at most 130n. Robere and Zuiddam reduce m
to 2^(number of monomials of degree at most deg f) (their Theorem 4.13). Cook and Mertz,
Theorem 3 of TR23-174 (read): polynomial size per copy already at m = 2^O(n), for every
function.

So for memory, part C of the method is a theorem, and the theorem says that every consistent
additive price is O(n) for every function: an additive price cannot certify more than
log n + O(1) bits of space. A program with m start nodes is also m programs with one, so
(size per copy) × m is at least the ordinary size (proved here, one line). All the content of
space complexity therefore lies between m = 1 and m = 2^O(n), where the duality theorem says
nothing. This is the opposite of the tensor case, where the limit of many copies is the
interesting quantity and compactness is what hides the size.

## 4. Exhaustive search over small register programs

**Model.** s registers over F_q (q = 2, 3), inputs in F_q, instructions `r_i += c r_j x_k`
(i != j) and `r_i += c x_k`, c != 0. For a fixed input a program is an affine map of F_q^s, so a
program is a tuple of affine maps indexed by the q^n inputs. Clean programs of length L for f
are the walks of length L from the identity to "translation by f(x) e_0" in the Cayley graph of
the group these instructions generate. The generating set is closed under inverses, so the
least length is found by breadth-first search from both ends, with exact comparison of states.
Every program reported is run again by a separate interpreter on every input and every initial
content.

**Results** (computed here; "check" = `check.py`, "search" = `search.py`).

| function | field | registers | least length | where |
|---|---|---|---|---|
| x1·x2 | F_2, F_3 | 2, 3 | 4 | check |
| any nonlinear f | F_2 | 1 | impossible: only translations exist | check |
| x1·x2·x3 | F_2 | 2, 3 | 8 | check |
| x1·x2·x3 | F_2 | 4 | 8 | search |
| x1·x2·x3 | F_3 | 2 | 8 | check |
| x1·x2·x3 | F_3 | 3 | 8 | search: nothing of length <= 7 even when only Boolean inputs must be right |
| x1·x2 + x3·x4 | F_2 (s = 2, 3), F_3 (s = 2) | | 8 | check, search; every s and every ring by Lemma 3 |
| (x1 + x2)(x3 + x4) | F_2 | 2, 3 | 8 | check, search; every s and every ring by Lemma 3 |
| x1·x2·x3·x4 | F_2 | 2 | 14 | search (7.1 million states per side at radius 7) |
| x1·x2·x3·x4 | F_2 | 3 | 12 | search: nothing of length <= 11; the chain program below has 12 |
| x1²·x2 | F_3 | 2, 3 | 8 | check (2 registers), search (3 registers) |
| each of the 127 functions of 3 variables with f(0) = 0 | F_2 | 2 | 1 to 12, and 13 for OR(x1, x2, x3) | check (2 registers); search, census |
| the same | F_2 | 3 | the same as with 2, for every one of them | search, census |

**The census** (`search.py census`, about 2 minutes, 0.9 GB). Number of functions of three
variables over F_2 with least clean length 1, 2, …, 13, with two registers:
3, 3, 1, 3, 9, 12, 12, 17, 16, 19, 21, 10, 1. With three registers the least length is the same
for every function. Method: with two registers, balls of radius 6 around the identity and
around T_f (the second is the first times T_f, a symmetry of the Cayley graph), and a
two-sided search for OR, the one function beyond 12. With three registers, balls of radius 5
decide every length up to 10 and show that the other 32 functions need at least 11. A
three-register program can run any two-register one, which settles the 21 functions of
two-register length 11. For the 10 of length 12 (4 classes under permutations of the
variables) and for OR, length 11 is excluded by streaming the 43 million states one step
beyond the outer layer around the identity against the ball of radius 5 around T_f. Length 12
is then tested against the fingerprints of the ball of radius 6 around the identity, every
match confirmed exactly through a neighbour in the stored ball of radius 5. The length-12
classes are found at 12, as they must be, and a class of length 11 added as a control is found
at 11; OR is not found at 12, so it needs 13 steps with three registers as with two. All 32
functions of length 11 or more contain the monomial x1x2x3. Over F_3 no census was run.

The least number of registers is 2 for every nonlinear polynomial without constant term: one
register gives only the functions sum of c_k x_k, and two registers compute every monomial
(programs below; a variable may repeat) and sums by concatenation. (proved here)

A least program for x1·x2·x3 on two registers, valid over every commutative ring:

    r1 −= r0·x3;  r0 += x2;  r1 += r0·x3;     (r1 gains x2·x3; r0 is left shifted by x2)
    r0 += r1·x1;
    r1 −= r0·x3;  r0 −= x2;  r1 += r0·x3;     (r1 loses x2·x3, whatever r0 holds)
    r0 −= r1·x1.

**Lemma 3** (two reads; proved here). Let K be a commutative ring and P a clean program, with
any number of registers, in which x_i occurs in exactly one instruction. Then
`δ_i = f(x_i = 1) − f(x_i = 0)`, a function of the other variables, is either identically zero
or has no zero.

*Proof.* Write P = Q ∘ g(x_i) ∘ P', where P' and Q do not read x_i. At x_i = 0 the instruction
is the identity, so Q ∘ P' is the translation by f(x_i = 0) e_0. Substituting at x_i = 1 gives
`g(1) = P' ∘ (translation by δ_i e_0) ∘ P'^-1`, which is the translation by `δ_i · A e_0` with
A the invertible linear part of P'. A step `r_a += c r_b` is not a translation unless c = 0. A
step `r_a += c` is the translation by c e_a, and c e_a = δ_i A e_0 must hold for all values of
the other variables. If δ_i vanishes somewhere, then c = 0, hence δ_i A e_0 = 0 everywhere,
hence δ_i = 0. ∎

Consequences (proved here). A product x_1 ⋯ x_d needs at least 2d instructions. A sum of m
products of two variables on disjoint variables needs exactly 4m, with any number of registers
over any ring: each variable is read twice by the lemma, and 4 steps per product suffice with
two registers. The same holds for (x1 + x2)(x3 + x4). So for these functions the obvious cost
adds exactly over independent copies, and there is no finite win of the kind that `TRANSFER.md`
(P2) suggests looking for. The lemma is not sharp in degree 3: x1·x2·x3 needs 8, not 6.
`check.py` confirms the lemma on all clean programs among the words of length at most 3 to 6 in
four small models.

**Programs over every commutative ring** (proved here; the identities are checked over
Z[x, tau] for d <= 7).

* Two registers: x_1 ⋯ x_d in T_d steps, T_1 = 1, T_2 = 4, T_d = 2 T_(d−2) + 6, that is
  4, 8, 14, 22, 34, 50 for d = 2..7, of order 2^(d/2). The plain nesting of commutators gives
  3 · 2^(d−1) − 2. The saving is the "half-clean" block in the program displayed above: it adds
  a product of e variables to one register and leaves the other shifted by an amount that does
  not depend on the contents. It costs T_(e−1) + 2 where a clean block costs T_e, and a
  commutator needs only that.
* d − 1 registers (d >= 3): 4d − 4 steps. Translate the registers r_0, …, r_(d−2) by
  (x_1, x_1x_2, …, x_1⋯x_(d−1)) in 2d − 3 steps; do r_0 += r_(d−2)·x_d; undo the translation;
  do r_0 −= r_(d−2)·x_d.

For d = 2, 3, 4 over F_2 the two-register values 4, 8, 14 are least (computed here), and for
d = 3 no number of registers up to 4 does better than 8.

**Comparison with pebbling.** The values of the formula x_1 ⋯ x_d form a chain x_1, x_1x_2, ….

| | registers | steps |
|---|---|---|
| reversible pebbling of the chain, empty registers, clean end | 1 + ⌈log2 d⌉ (2, 3, 3, 4 for d = 2..5) | 3, 5, 9, 11 with that many; 2d − 1 with d |
| any program from empty registers, F_2 (computed here) | x1·x2: 2; x1·x2·x3: 2 | 3; 6 (5 with three registers) |
| clean, any contents | 2 for every d | 4, 8, 14 (least over F_2); 4d − 4 with d − 1 registers |

* Among products of variables, registers first beat the pebbling count in degree 3 (a product
  of two is a chain of two nodes, and two pebbles do). With distinct variables the instance is
  x1·x2·x3. Reversible pebbling needs three registers. Two suffice: 6 steps from empty registers
  (the program above without its first and last instruction, which do nothing on empty
  registers) and 8 from arbitrary contents. In both, the registers hold things that are not
  values of the formula. Over F_3 the same happens with two variables: x1²·x2 is a chain of
  three nodes, and two registers compute it in 8 steps cleanly and in 5 from empty registers
  (computed here; 8 is least for two and for three registers).
* Against pebbling with free erasure there is no gap in this instruction set: a chain can be
  pebbled with two registers for every d. What a clean program saves there is the empty
  register, not the count.
* The price of full memory in time is small at these sizes: 4 against 3, 8 against 5 or 6,
  8 against 6.
* Over F_2 a third register first buys time with four variables: it shortens no function of
  three variables (the census above), and it takes x1·x2·x3·x4 from 14 steps to 12. Other
  functions of four variables, and F_3 beyond the listed functions, were not searched.

**Two registers and a known open problem.** The affine group of F_2^2 is S_4, so a clean
two-register program over F_2 for x_1 ⋯ x_d is a program over the group S_4 computing AND of d
bits, of the same length (proved here, by definition). Barrington, Straubing and Thérien
conjectured that AND needs exponential length over every solvable group; S_4 is the smallest
group their 2^Ω(n) bound does not reach, and programs over S_4 of length 2^O(√n) exist (searched:
Weiß, arXiv:2002.10145). So the growth of the row "2 registers" in the table, beyond the three
values computed, is an open problem with a name. If the cited length is right, the recursion
T_d, of order 2^(d/2), is not the true growth over F_2 for large d: a program over S_4 for AND
turns into a clean two-register program at the cost of a constant factor (argued here in
outline: constants are moved to the end by conjugation, and the normal closure of any
non-identity element of S_4 contains the translations; not computed).

In the linear model without a constant register (steps r_i += c r_j x_k only) two registers cannot compute a product over F_2 or F_3,
because the image of the program in the abelianisation of SL_2 is a linear function of the
input (proved here, that one line). Over F_4 they can for Boolean inputs, since SL_2(F_4) is the
alternating group A_5 and Barrington's theorem applies (recalled; not computed).

## 5. The price that exists

**Proposition 4** (the tariff; read, with Lemma 2). Let a function be computed by a recursion
of depth h in which every level applies a clean rule with m nodes to clean programs for its
children. Then:

* the registers are those of one level, W bits in all, shared by all levels;
* the length is the product over the levels of (number of calls per level), about (c·m)^h with
  a small constant c;
* the space of the resulting algorithm is `W + log(length) + (space to produce one instruction)`
  (Cook and Mertz, Proposition 4, read), that is `W + h · log m + O(h)`;
* m >= d + 1, where d is the degree of the node function in the registers (Lemma 2).

Against this, the face value is one held value per level and one call per level: `h · b` bits.

| | held memory per level | calls per level | space for height h, b-bit values |
|---|---|---|---|
| pebbling | b | 1 | h · b |
| Ben-Or–Cleve, ring formulas | 0 | 4 | 3 registers + 2h |
| Cook–Mertz (Theorem 10, read) | 0 | 4(|K| − 1), |K| about 2b | O((b + h) log b): O(b) registers of log b bits |
| Cook–Mertz, values packed into fewer registers (Theorem 15, read) | 0 | 2(|K| − 1), |K| polynomial in b | O(b + h log b) |
| the same with t levels merged into one (derived from Theorems 15 and 18; not found stated) | 0 | polynomial in 2^t b | O(2^t b + (h/t)(t + log b)) |
| logarithmic space, if true | 0 | O(1) | O(b + h) |

With h = b the last-but-one row is least at 2^t ≈ log b / log log b, giving
b log b / log log b. This agrees in form with the improvement of the Cook–Mertz bound to
O(log n log log n / log log log n) (searched: Goldreich's note; Stoeckl, ECCC TR24-124; I did not
open them, so whether this is their route is not checked). Within clean rules that evaluate one
polynomial per node and keep one counter per level, Lemma 2 says the charge log(d + 1) per
level cannot be lowered without lowering the degree d of the node functions. (derived; this
is a statement about one family of methods, not a lower bound for the problem)

Williams's theorem is this price applied to a tree of height t/b with b-bit values and
constant fan-in: `S(t) = min over b of [ b + (t/b) · π(b) ]` with π(b) the cost of one level.
π(b) = log b, which is Theorem 15, gives sqrt(t log t) (searched: abstract of arXiv:2502.17779;
the derivation is recalled). π = O(1) would give sqrt(t) (searched: remark in Shalunov,
arXiv:2504.20950).

So the consistent price of memory held over nested time is not a price per bit held. Holding is
free once the subcomputation is clean. The charge is per level, it is the logarithm of the
number of calls, and the number of calls is bounded below by the degree in which the level
depends on what is held.

## Limits

* Proposition 1(c) limits bounds obtained from splits of the variables into two sides. It says
  nothing about counting arguments (Nechiporuk) or about bounds for programs with many outputs.
* Lemma 2 is about rules that evaluate one polynomial at all nodes with fixed weights. It does
  not cover nested commutators, rules that use a different polynomial at each node (for two
  registers Vinciguerra's theorem does), or anything that is not a rule. "Cannot be improved"
  in section 5 is relative to that family and to one counter per level.
* The searches are exhaustive only where stated: F_2 and F_3, at most 4 registers, at most 4
  variables, lengths up to 14. "8 for every number of registers" is proved for the two sums of
  products and only computed, for s <= 4, for x1·x2·x3. Whether 12 is least for x1·x2·x3·x4 with
  four or more registers is not known to me; the two-read bound gives 8. The census covers F_2,
  three variables, two and three registers; it says nothing about four registers or about F_3.
* The lower bound 12 for three registers, and the census, used a 64-bit fingerprint only to
  discard states that cannot be in a set (equal states have equal fingerprints); matches are
  compared exactly.
* All lower bounds from the searches rest on the correctness of `search.py` (a breadth-first
  search, read through again when this folder was refereed, and tested in `check.py` on cases
  with known answers); every upper bound is a program that an independent interpreter runs on
  every input and every initial content.
* The statement about F_4 and the equivalence with programs over S_4 are argued, not computed.
  The direction "a clean program is an S_4-program for AND" is by definition; the converse is
  used only for the conditional remark on the growth of T_d.
* Section 3 reports theorems of others. I read the statements and the surrounding text, not
  the proofs.
* I did not obtain the texts of Ben-Or and Cleve (1992), Barrington (1989), Cleve (1991),
  Alon and Maass, Babai, Nisan and Szegedy, Nisan, or Williams; what is said about them is
  recalled or from search summaries, as tagged.
* Novelty: I claim none beyond "not found in the searches below" for the table of least
  lengths, the two-register recursion T_d = 2T_(d−2) + 6, Lemma 3 and its additivity corollary,
  and the reading of the crossing identity as a clean computation. Lemma 2 has the precedent
  cited. Proposition 1 is standard.

## Referee pass (3 December, second agent)

* Every argument tagged "proved here" was read again: Proposition 1, the one-line remark on
  prices, the identities of sections 2.1 and 2.2, the one-pass count q³ − q² + q, Lemma 2,
  Lemma 3 and its corollaries, the ring programs and their lengths, the two-register minimum,
  the S_4 equivalence and the outline of its converse, the abelianisation argument. No error
  found in the proofs. Hypotheses made explicit: triangle inequality and free choice of the
  variable read in the remark on prices; x, v != 000 in the group form of the octonion identity
  (checked: L_000 commutes with everything).
* Corrected: "saves 3 of 12 bits" is for the octonion term alone (11 of 12 with the bits that
  name the term, the ETH paper's own count); a quotation from Robere and Zuiddam had lost words;
  "two registers for every polynomial" now says nonlinear; the smallest instance where
  registers beat pebbling is stated by degree (x1²·x2 over F_3 has two variables); "the smallest
  instance where a register buys time is x1·x2·x3·x4" rested on four functions only and now
  rests on the census of all functions of three variables over F_2.
* The census in `search.py`, left unfinished, compared "not found within the radius" as a
  length, and so listed 31 functions as shorter with three registers. It now keeps lower and
  upper bounds and decides the remaining lengths 11 and 12; none is shorter.
* "Read" claims spot-checked against the downloaded texts: Robere–Zuiddam Theorems 3.1, 3.2,
  the passages of sections 1.1, 2.4, 4.2 and the remark on circuits; Potechin Theorem 3.1 and
  Corollary 6.4; Cook–Mertz Proposition 4, Lemmas 12 and 13, Theorems 3, 10, 15; Vinciguerra
  Corollary 3.3.1, Lemma 3.4, Theorem 3.5. They agree with what is reported.

## Searches I ran

Web searches, 3 December 2026:

* programs over solvable groups, AND, Barrington–Straubing–Thérien conjecture, S_4;
* Williams, "Simulating Time With Square-Root Space", and the form of the Cook–Mertz bound;
* shortest register program, Ben-Or–Cleve, clean computation of x1·x2·x3, exhaustive search,
  two registers (this found arXiv:2609.18692 and arXiv:2504.17412, no table of least lengths);
* Tree Evaluation, space bound, results of 2026 (a claim of April 2026, arXiv:2604.02606, is
  recorded on ECCC as withdrawn);
* Cleve, "Towards optimal simulations of formulas by bounded-width programs" (length s^(1+ε)
  with a constant number of registers depending on ε; abstract only).

Papers opened: Robere–Zuiddam; Potechin; Cook–Mertz TR23-174; Vinciguerra arXiv:2609.18692
(sections 1 to 3).

## Reproduce

    .venv/bin/python -B complexity/galactic-hints/followups/memory-over-time/check.py                    (about 25 s; ends with ALL PASS)
    .venv/bin/python -B complexity/galactic-hints/followups/memory-over-time/search.py                   (4.5 minutes, 0.9 GB)
    .venv/bin/python -B complexity/galactic-hints/followups/memory-over-time/search.py x1x2x3x4/F2/s3    (6.5 minutes, 0.9 GB)
    .venv/bin/python -B complexity/galactic-hints/followups/memory-over-time/search.py census            (2 minutes, 0.9 GB)

`check.py` checks: Proposition 1(b) on random programs, with and without misread steps; every
identity of section 2, the restriction of the group form to 7 symbols, and the one-pass state
counts; the Cook–Mertz rule over F_7 and its failure at degree m; the independence statement
behind Lemma 2 and the absence of two-node rules in degree 2; the least lengths marked "check"
in section 4, including the two-register half of the census and OR = 13; that the streamed test
of the long run agrees with the stored one on small cases; the recorded 14-step program; the
number of maps of the contents at each time cut; the ring programs symbolically; Lemma 3 on all
short clean programs; reversible pebbling numbers; least lengths from empty registers, including
x1²·x2 over F_3. It does not rerun the two searches for x1·x2·x3·x4, the three-register half of
the census, or the other cases marked "search".

## Sources

* Robere, Zuiddam, "Amortized circuit complexity, formal complexity measures, and catalytic algorithms", ECCC TR21-035
* Potechin, "A note on amortized branching program complexity", arXiv:1611.06632
* Cook, Mertz, "Tree Evaluation is in space O(log n · log log n)", ECCC TR23-174
* Vinciguerra, "An operator approach to register programs for catalytic computing", arXiv:2609.18692
* Anthropic, "A 2^o(n) time algorithm for 3-SAT", Appendix H (excerpts supplied by the coordinator)
* Weiß, "Hardness of equations over finite solvable groups under the exponential time hypothesis", arXiv:2002.10145 (search summary)
* Williams, "Simulating time with square-root space", arXiv:2502.17779 (abstract)
* Shalunov, "Improved bounds on the space complexity of circuit evaluation", arXiv:2504.20950 (search summary)
* Goldreich's note and Stoeckl, ECCC TR24-124 (search summary)
* Alekseev, Filmus, Mertz, Smal, Vinciguerra, "Catalytic computing and register programs beyond log-depth", arXiv:2504.17412 (abstract)
* Recalled, not looked up: Barrington (1989); Ben-Or, Cleve (1992); Cleve (1991); Buhrman, Cleve, Koucký, Loff, Speelman (2014); Bennett (1989); Alon, Maass (1988); Babai, Nisan, Szegedy (1992); Nisan (1991); Hrubeš, Wigderson, Yehudayoff (2011); Nechiporuk (1966); Barrington, Straubing, Thérien (1990)

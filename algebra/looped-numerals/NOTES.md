# Looped numerals: binary numbers that may contain themselves

30 November 2026. Owner: Claude. Status tags: **proved** (argument written below),
**verified** (a script checks it on many cases), **data** (computed, no proof), **open**.
Nothing here has been read by a human expert. "Not found" in section 8 means a web search
did not turn it up.

## 0. The object in plain words

A natural number written in binary is a finite set of positions: the places of its 1 bits.
Each position is again a number, so it is again a set of positions, and so on. Ackermann
(1937) used this to match the natural numbers with the hereditarily finite sets:

    13 = 2^3 + 2^2 + 2^0 = {3, 2, 0},   3 = {1, 0},   2 = {1},   1 = {0},   0 = {}.

The unwinding always stops at 0. A **looped numeral** is the same kind of description
without the requirement that it stops: a finite list of names, each defined as a set of
names on the list. For instance

    T = {T}            "one 1 bit, at position T"                 T = 2^T
    M = {0, M}         "1 bits at position 0 and at position M"   M = 1 + 2^M
    a = {a, b}, b = {a}                                           a = 2^a + 2^b, b = 2^a

No natural number satisfies T = 2^T, and no real number does either. The **profinite
integers** do contain such numbers. A profinite integer is known through its remainder
modulo every m (equivalently its last digits in every base), with no size. In that setting:

1. every looped numeral names exactly one number, and all its remainders can be computed
   (Theorem 1). T ends in ...8696872600159853338098615075353432948736 in base ten;
2. binary expansions stay unique when positions are allowed to be such numbers (Theorem 2);
3. two different-looking numerals can name the same number, there is an exact test for when
   (a partition refinement, as for lumping Markov chains), and the smallest example has
   four names (Theorem 3);
4. the whole collection has a simple description: an ordinary number plus a square table of
   natural numbers taken up to merging rows that behave alike (Theorem 4). It is closed under
   +, × and 2^x, and is a polynomial semiring whose variables are indexed by its own monomials;
5. read as sets, the looped numbers form a universe of finite sets in which a set can be a
   member of itself, and which differs from the four standard non-well-founded set theories:
   some pictures depict nothing (section 5).

Run the checks: `.venv/bin/python algebra/looped-numerals/tests/test_looped.py` (4 s).

## 1. Setting and Theorem 1

**Numbers.** Ẑ is the ring of profinite integers: families (r_m), r_m ∈ Z/m, with
r_n ≡ r_m (mod m) whenever m | n. A *number* is either an ordinary natural number or a
*nonstandard number*, which is an element of Ẑ thought of as infinitely large. (This is the
profinite completion of the semiring ℕ; a sequence of ordinary numbers converges to a
nonstandard z when it tends to infinity and is eventually ≡ z modulo each m.) Sums and
products are taken residue-wise. A sum with a nonstandard term is nonstandard; a product of
a nonstandard number with a nonzero number is nonstandard, and 0·z = 0 (the ordinary zero).

Write Ẑ = Z_2 × Ẑ′ (2-adic part, odd part). For nonstandard z the power 2^z is the
nonstandard number with 2-adic part 0 and with residue 2^(z mod e) modulo each odd m′, where
e = ord_{m′}(2) is the order of 2 modulo m′. This is the limit of 2^n along ordinary n → z.
The 2-adic part of a nonstandard z is called its **standard part** st(z). In general it is
a 2-adic integer; for the numbers studied here it is an ordinary natural number, and for an
ordinary n we put st(n) = n.

**Fact 1.0.** z ↦ 2^z is injective on Ẑ: the order of 2 modulo 2^n − 1 is n, so 2^z modulo
2^n − 1 determines z modulo n, for every n.

**Systems.** A system is a finite set V with constants c_v ∈ ℕ and multiplicities
μ_vw ∈ ℕ. It stands for the equations

    x_v = c_v + Σ_w μ_vw · 2^(x_w)        (v ∈ V).

A looped numeral is the case c = 0, μ ∈ {0,1}. A node is *grounded* if no cycle can be
reached from it along edges v → w (μ_vw > 0).

**Theorem 1 (proved; verified).** Every system has exactly one solution in numbers. Grounded
nodes get ordinary numbers and all other nodes get nonstandard numbers. For each m the
residues x_v mod m are computed by a recursion from m to ord(odd part of m), which reaches 1.

*Proof.* Grounded nodes: by induction on height their values are forced and ordinary.
Nodes on a cycle v_0 → v_1 → … → v_k = v_0 cannot all be ordinary, since x_v ≥ 2^(x_w) > x_w
along each edge; a sum with a nonstandard term is nonstandard and 2^(nonstandard) is
nonstandard, so every node that reaches a cycle is nonstandard in any solution.
Let m = 2^a·m′ with m′ odd, and let x be a solution. Modulo 2^a,

    x_v ≡ c_v + Σ { μ_vw 2^(x_w) : w grounded, x_w < a },

because all other powers vanish modulo 2^a. Modulo m′ (if m′ > 1), with e = ord_{m′}(2) < m′,

    x_v ≡ c_v + Σ_w μ_vw 2^(x_w mod e).

So the residues modulo m are determined by the residues modulo e < m: uniqueness, by
induction on m. For existence define r_v(m) by this recursion. If m | n then the 2-parts
are reductions of the same ordinary sum, and e = ord_{m′}(2) divides f = ord_{n′}(2) < n; by induction r_w(f) ≡ r_w(e) (mod e), so
2^(r_w(f)) ≡ 2^(r_w(e)) (mod m′). Hence (r_v(m))_m is an element of Ẑ, and it satisfies the
equations by the definition of the nonstandard power. ∎

**Corollary 1.1 (proved; verified).** Start from any ordinary values and iterate the
equations in ordinary integers. Then for each m the residues modulo m become constant and
equal those of the solution. (Ungrounded values tend to infinity because x_v > x_w along
edges; then apply the same induction on m.) Check A in the test compares the recursion with
exact big-integer iteration in 16,853 (system, modulus) cases.

**Corollary 1.2 (proved; verified for six moduli).** The same proof allows constants
c_v ∈ Ẑ. In particular for every c ∈ Ẑ there is exactly one z ∈ Ẑ with z − 2^z = c, so
z ↦ z − 2^z is a bijection of Ẑ (2^z nonstandard). Concretely it permutes the residues
modulo L whenever ord(odd part of L) divides L. Since the ordinary c are dense in Ẑ, the
nonstandard looped numbers c + 2^(…) are dense in Ẑ.

**Remark 1.3 (proved; verified).** Put d(x, y) = 1/min{m : x ≢ y (mod m)} on Ẑ, an
ultrametric for the usual topology. If x ≡ y modulo every m < M then 2^x ≡ 2^y modulo every
m ≤ M (the order of 2 modulo the odd part of m is below M). So z ↦ 2^z, and the right-hand
side of every system, strictly decreases the distance between any two different points.
On a compact metric space such a map has exactly one fixed point, to which all orbits
converge (Edelstein); this gives Theorem 1 again. (The referee's computation suggests that
2^z is even 4/5-Lipschitz for d; not proved here.) Shapiro and Shapiro (2007, end of §5) asked for a metric of this kind and
whether the tower is the only fixed point of x ↦ n^x on Ẑ; for one equation the answer also
follows from Gotou (2022). See section 8.

`lib/looped.py`: `System.residues(m)`. Examples (last decimal digits):

    T = 2^T            …8696872600159853338098615075353432948736
    M = 1 + 2^M        …3151204278682718987244605110580823457793
    a = 2^a + 2^b      …79554776519784005632        b = 2^a   …45129766590974263296

T is the common value of the tall power towers 2^2^…^2 modulo every m. That number, and
single equations of this kind, are known (section 8); systems of several equations were
not found in the literature.

## 2. Theorem 2: powers of two with different exponents are independent

**Theorem 2 (proved; verified through Theorem 3).** Let α_1, …, α_k ∈ Ẑ be pairwise
incongruent modulo ℤ (no difference α_i − α_j is an ordinary integer). Then
2^(α_1), …, 2^(α_k) are linearly independent over ℤ in Ẑ′.

*Proof.* Suppose Σ c_i 2^(α_i) = 0 with all c_i ≠ 0, and let |c_i| < 2^L. For each pair
i ≠ j and each integer s with |s| ≤ L there is a modulus n_ijs with α_i − α_j ≢ s. Let n be
a common multiple of all of them with n > k(L + 1), and put r_i = α_i mod n. The cyclic
distances between the r_i exceed L. Reduce modulo 2^n − 1, where 2^(α_i) ≡ 2^(r_i) and
2^n ≡ 1. The terms with c_i > 0 add up to a number whose n-digit cyclic binary pattern is
the union of the patterns of the c_i placed at positions r_i: the blocks do not overlap, so
there are no carries, and the pattern is not all ones. The same holds for the terms with
c_i < 0. Two n-digit patterns that are not all ones represent the same residue modulo
2^n − 1 only if they are equal; these two occupy disjoint positions and are not both empty.
Contradiction. ∎

This resembles the Lindemann–Weierstrass theorem (e^α for distinct algebraic α are linearly
independent over the algebraic numbers); here the coefficients are integers only, and the
proof is elementary.

**Corollary 2.1 (proved).** If A and B are finite sets of numbers and
Σ_{a∈A} 2^a = Σ_{b∈B} 2^b, then A = B.

*Proof.* If one side has only ordinary exponents its value is ordinary, so the other side
has only ordinary exponents too, and this is ordinary binary uniqueness. Otherwise compare
2-adic parts: a nonstandard exponent contributes 0 there, so the ordinary exponents on the
two sides give the same ordinary number and hence coincide. Cancel them. (This must be done
first: in the odd part an ordinary n and a nonstandard exponent with the residues of n
contribute the same 2^n.) What remains is an equality in Ẑ′ between sums of 2^α over two
finite sets of elements α of Ẑ. Group the exponents by cosets of ℤ and let ρ be the least
exponent of a coset; the coset contributes (Σ 2^(a−ρ) − Σ 2^(b−ρ))·2^ρ with ordinary
integer sums of distinct powers. By Theorem 2 each such coefficient is 0, and then the two
sums have the same exponents by ordinary binary uniqueness. ∎

The same proof with b^n − 1 in place of 2^n − 1 gives Theorem 2 for any base b ≥ 2.

**Proposition 2.2 (proved; verified for eventually periodic sequences).** Fix b ≥ 2 and let
a_i = b^(k_i), a′_i = b^(k′_i) with all k_i, k′_i ≥ 1. If the infinite towers
a_1^a_2^a_3^… and a′_1^a′_2^a′_3^… are equal in Ẑ, then a_i = a′_i for every i.

*Proof.* Let X_i be the tower starting at a_i: the limit in Ẑ of the finite towers, which
exists for any sequence (Shapiro and Shapiro 2007, Lemma 5.1; for eventually periodic
sequences also by Theorem 1). By continuity X_i = b^(k_i X_(i+1)); here a^z for a = b^k
means b^(kz), and the residue of X_i modulo m involves only finitely many levels of the
tower, as in the recursion of Theorem 1. X_i has p-adic part 0 for p | b. Injectivity of
z ↦ b^z turns X_1 = X′_1 into k_1 X_2 = k′_1 X′_2, that is
k_1 b^(α) = k′_1 b^(α′) with α = k_2 X_3, α′ = k′_2 X′_3. If α − α′ were not an ordinary
integer, Theorem 2 would give k_1 = 0. So α − α′ ∈ ℤ, and it is 0 because both have p-adic
part 0 for p | b. Then k_1 = k′_1, and α = α′ is the same statement one level up. ∎

This settles a special case of Problem 6.7 of Shapiro and Shapiro (2007), which asks the
same for arbitrary entries ≥ 2. Mixed bases are not covered.

**Definition.** A number N is *finitely binary* if N = Σ_{a∈A} 2^a for a finite set A of
numbers; A is then unique, its members are the **elements** of N, written a ∈̂ N.
A **looped number** is a number N for which the smallest set tc(N) containing N and closed
under taking elements exists and is finite. H denotes the set of looped numbers. Ordinary
numbers are looped numbers, and ∈̂ restricted to them is Ackermann's membership.

A finitely binary nonstandard number has an ordinary 2-adic part, so most profinite integers
are not finitely binary; and H is countable. The nonstandard zero is not finitely binary
either: its 2-adic part is 0, so it would have no ordinary exponents, and a nonempty sum of
powers 2^α, α ∈ Ẑ, is not 0 by Theorem 2 (group the exponents by cosets of ℤ; the
coefficients are positive).

## 3. Theorem 3: when two numerals name the same number

Let U be the set of ungrounded nodes of a system. For a ∈ U put

    st(a) = c_a + Σ { μ_aw 2^(x_w) : w grounded }  ∈ ℕ          (the standard part of x_a)
    Y_a   = x_a − st(a) = Σ_{w∈U} μ_aw 2^(st(w)) · 2^(Y_w)       (the infinite part).

For a partition π of U, a node a and a block C, the **weight** of a into C is the ordinary
number ω_a(C) = Σ_{w∈C} μ_aw 2^(st(w)). The partition is **stable** if nodes of one block
have the same weight into every block. Stable partitions are closed under joins, so there is
a coarsest one, π*; it is found by partition refinement starting from the single block U.

**Theorem 3 (proved; verified).** For ungrounded nodes a, b:

    a and b lie in the same block of π*   ⟺   Y_a = Y_b   ⟺   x_a − x_b is an ordinary integer,

and then x_a − x_b = st(a) − st(b). So x_a = x_b exactly when a, b share a block and
st(a) = st(b). (A grounded and an ungrounded node are never equal; grounded nodes are
compared as ordinary numbers.)

*Proof.* Soundness: let π be stable, with common weights ω_C(C′). The system
Y_C = Σ_{C′} ω_C(C′) 2^(Y_C′) has a solution by Theorem 1. Then x_a := st(a) + Y_[a] solves
the original system, so by uniqueness it is the solution, and Y_a = Y_[a] is constant on
blocks. Completeness: let ρ be the partition of U by the value of Y. Different blocks have
different Y, both with 2-adic part 0, so their difference is not an ordinary integer.
Then Y_a = Σ_{C∈ρ} ω_a(C) 2^(Y_C), and by Theorem 2 the equality Y_a = Y_b forces
ω_a(C) = ω_b(C) for all C. So ρ is stable, hence finer than π*, and by soundness also
coarser. Finally x_a − x_b = t ∈ ℤ gives t = st(a) − st(b) on the 2-adic side, so Y_a = Y_b. ∎

The stability condition is the lumping condition for weighted graphs (weighted
bisimulation); the weight of an edge a → w is 2^(st(w)), which is how a binary carry
enters: two copies of 2^y equal one copy of 2^(y+1).

Check B: on 400 random systems, 969 planted coincidences (a carry or a duplicated child) are
all detected; 4,050 pairs in one block agree modulo six large moduli; 12,205 pairs in
different blocks are each separated by one of 2^n − 1, n ∈ {2520, 5040, 27720, 55440}.
These four n are not enough in general (the proof chooses n for the pair): the referee
found x = 33 + 2^x, y = 2·2^x, z = 2·2^y, where x and z lie in different blocks and first
differ modulo 47. That example is part of the test.

**Example 3.1 (the smallest coincidence; proved, and found by exhaustive search).**
A *coincidence* is a pair of nodes that are not bisimilar and get the same number.
Let M = {0, M} and u = {u, {M}}. Then u = {M}: indeed if u = 2^M then
2^u + 2^(2^M) = 2·2^(2^M) = 2^(2^M + 1) = 2^M. The pictures of u and of {M} are not bisimilar:
the only element of {M} is M, which has the element 0, while the elements of u are u and
{M}, and neither of them has the element 0. The second example on four
names is u = {u, v}, v = {w}, w = {0, u, v}, where u = v = 2^M and w = M. A picture whose nodes
are pairwise different numbers is the membership graph of its root, so two different
hypersets can share a number only if one of them has a picture with a coincidence inside.
By the census (section 7) that needs four names: the 20 hypersets with at most three names
get 20 different numbers. The referee checked all graphs, pointed or not: none on at most
three nodes has a coincidence, and of the 65,536 on four nodes only these two do
(`referee/check3.py`).

**Example 3.2 (verified).** a = {a, b}, b = {a} gives a ≠ b, and both differ from T, although
all three pictures are bisimilar to Ω = {Ω}.

## 4. Theorem 4: what the looped numbers are

Call a looped number *pure* if it is nonstandard with standard part 0; 𝕐 is the set of pure
looped numbers and E = {2^Y : Y ∈ 𝕐}.

**Theorem 4 (proved).**

(a) H is exactly the set of values of nodes of systems. H is closed under +, × and N ↦ 2^N.
    st : H → ℕ is a homomorphism of semirings that fixes ℕ.

(b) Every nonstandard looped number is s + Y for a unique ordinary s and a unique Y ∈ 𝕐.
    Every Y ∈ 𝕐 is Σ_i w_i·2^(Y_i) for a unique finite nonempty set of Y_i ∈ 𝕐 and unique
    ordinary w_i ≥ 1, and every such sum lies in 𝕐. So (𝕐, +) is the free commutative
    semigroup on E, and Y ↦ 2^Y is an isomorphism from (𝕐, +) onto (E, ×).

(c) **Matrix form.** The nonstandard looped numbers correspond to pairs (s, W): s ordinary
    and W a square matrix of natural numbers without zero rows, read as
    Y_k = Σ_l W_kl 2^(Y_l), number = s + Y_0. Two matrices give the same Y_0 exactly when
    they have the same minimal lumping; the minimal matrix reachable from row 0 is unique up
    to renumbering the other rows.

(d) **Polynomial form.** Put x_e = 2^e for e ∈ E. The non-empty products of the x_e are
    exactly the elements of E, each in one way, and

        H  =  ℕ[ x_e : e ∈ E ],

    the semiring of polynomials with natural coefficients, in which the variables are
    indexed by the non-constant monomials of the same semiring. The standard part is the
    constant term, and 2^(s + Σ w_e·e) = 2^s · Π x_e^(w_e). In particular H has no zero
    divisors and is cancellative. As an abstract semiring this is ℕ[countably many
    variables]; the content is the indexing e ↦ x_e = 2^e and that it happens inside Ẑ.

(e) The x_e are algebraically independent over ℤ inside Ẑ: no nonzero integer polynomial
    in finitely many of them vanishes. For instance P(T) ≠ 0 for every nonzero P ∈ ℤ[x].

*Proof.* Let x_a be a node value, x_a = st(a) + Y_a, and take the blocks of π*. Then
Y_a = Σ_C ω_a(C) 2^(Y_C) with distinct pure Y_C. Writing each weight in binary gives
x_a = Σ_{i ∈ bits(st a)} 2^i + Σ_C Σ_{e ∈ bits(ω_a(C))} 2^(e + Y_C), a sum of distinct powers
whose exponents are again node values of a (slightly larger) system; the exponents that can
occur hereditarily are ordinary numbers and the finitely many e + Y_C. So node values are
looped numbers. Conversely tc(N) with its membership relation is a system. Closure: a sum or
product of node values is a node value of a larger system (for products use
2^x · 2^y = 2^(x+y)). This is (a). In (b) existence is the displayed formula; uniqueness of
s is the 2-adic part; uniqueness of the Y_i and w_i is Theorem 2, since distinct pure numbers
are incongruent modulo ℤ; any such sum is a node value. (c) restates (b) with Theorem 3.
(d): by (b) every e ∈ E is 2^(Σ w_i e_i) = Π x_(e_i)^(w_i) uniquely, every pure number is a
unique ℕ-combination of elements of E, and products multiply as polynomials.
(e): a polynomial relation is a ℤ-linear relation among 1 and finitely many elements of E.
Its 2-adic part says the constant coefficient is 0; the rest contradicts Theorem 2. ∎

(e) is a statement about Ẑ as a whole: P(T) is nonzero at some prime. It does not say that
the p-adic part of T is transcendental for a given p, which is Problem 6.6 of Shapiro and
Shapiro (2007) and stays open.

In this description: T = x_T is the variable indexed by itself. Let e = 2^(2^M), a monomial, and
g = x_e = 2^e its variable. Then e = g², 2^M = 2e, and M = 1 + 2·g². The number a of Example 3.2 has matrix
[[1,1],[1,0]]. `System.matrix_form` computes (s, W); `experiments/garden.py` lists the
numbers with matrices of size 1 and 2 and entries below 3, with their digits and elements.

*Remark (sketch, not written out).* This is the pattern of iterative algebras and rational
fixed points (Adámek, Milius, Velebil). Call a commutative semiring with a map exp satisfying
exp(x + y) = exp(x)·exp(y), exp(0) = 1, exp(1) = 2 *iterative* if every system has a unique
solution in it. The soundness half of Theorem 3 uses nothing else, so H maps to every
iterative semiring; Theorems 1–3 say that the numbers form an iterative semiring into which
H embeds.

## 5. The looped numbers as a universe of sets

**Proposition 5.1 (proved).** Every finite subset A of H is the set of elements of exactly
one looped number, namely Σ_{a∈A} 2^a, and every looped number has finitely many elements.
Hence (H, ∈̂) satisfies extensionality, empty set, pairing, union, power set, separation,
replacement and choice: all axioms of ZFC except infinity and foundation. It extends
Ackermann's model (ℕ, ∈). Foundation fails: T ∈̂ T.

A *decoration* of a picture (a graph, node → set of children) assigns to each node a looped
number whose elements are exactly the numbers assigned to its children.

**Proposition 5.2 (proved).** A picture has a decoration iff some
quotient of it by a bisimulation equivalence gets pairwise different numbers from
Theorem 1. (Nodes with the same number must have the same set of element-numbers, so
"same number" is a bisimulation equivalence; the quotient is then a system with distinct
values.) In particular a picture in which no two nodes are bisimilar has a decoration iff
its nodes are different numbers.

Consequences, compared with the four axioms in Aczel's book (as stated there, ch. 1 and 4–5;
not rechecked beyond the definitions):

* x = {x} has exactly one decoration, T. Boffa's axiom would give many.
* a = {a, b}, b = {a} has two decorations: an injective one (Example 3.2) and a = b = T.
  Aczel's axiom AFA allows only a = b = Ω.
* u = {u, v}, v = {M}, M = {0, M} (Example 3.1) has **no decoration**. It is extensional,
  no two of its nodes are bisimilar, and their unfoldings are pairwise non-isomorphic, so it
  is an exact picture under AFA and under Scott's and Finsler's axioms.
  `experiments/pictures.py` applies the criterion of Proposition 5.2 to the four pointed
  pictures on four nodes of the "clash" column below: none has a decoration.

So in this universe whether a picture depicts a set is an arithmetical question, decided by
Theorem 3.

## 6. Where looped numbers vanish

For a looped number N and a prime p, the p-adic part N_p ∈ Z_p is computable to any
precision. For odd p, once the residues modulo p − 1 are known, it is the fixed point of a
contraction of Z_p, since 2^x on Z_p is ω^(x mod (p−1)) · ⟨2⟩^(x_p) with ⟨2⟩ ≡ 1 mod p.

**6.1 T = 2^T (proved; verified for p < 200000).** T is a unit at every odd prime and its
2-adic part is 0. T ≡ 1 (mod p) exactly when ord_p(2) is a power of two, that is when p
divides a Fermat number 2^(2^j) + 1; the exact power of p in T − 1 is the power of p in that
Fermat number. (p | T − 1 iff ord_p(2) | T; T is divisible by every power of 2 and by no
odd prime.) Below 200000: 3, 5, 17, 257, 641, 65537, 114689, each to the first power. Known: OEIS
A245970 (tower of 2's modulo n), comment by J. Song, 2024.

**6.2 M = 1 + 2^M (proved; verified for p < 20000).** Let D be the set of odd primes defined
by recursion on p:

    p ∈ D   ⟺   ord_p(2) = 2d with d odd and every prime factor of d in D.

Then M_p = 0 for p ∈ D, and M_p is a unit for every other odd prime; M_2 = 1.
D = {3, 19, 163, 571, 1459, 8803, 9137, 17497, 41113, 52489, …}, 25 primes below 10^6;
D is infinite (the primitive prime factors of 2^(3^k) + 1 belong to it). So n divides M
exactly when all prime factors of n lie in D. The set D is OEIS A057719 (prime factors of
numbers k with k | 2^k + 1), where M. Alekseyev (2006) gives this recursive description; the
residues of M are OEIS A254411. The statement that M is exactly zero on D and a unit
elsewhere was not found written, and is a short step from those.

*Proof.* M is odd. p | M iff 2^M ≡ −1 (mod p) iff e = ord_p(2) is even and M ≡ e/2 (mod e).
As M ≡ 1 modulo every power of 2, this holds iff e = 2d with d odd and d | M.
Induction on p: assume that every prime q < p in D divides M to all powers and that no
other odd prime q < p divides M. The prime factors of d are below p, so d | M iff they all
lie in D; hence p | M iff p ∈ D. Now let p ∈ D and suppose p^j | M for some j ≥ 0. Then
M = d·p^j·u with u odd, and lifting the exponent gives
v_p((2^d)^(p^j u) + 1) = v_p(2^d + 1) + j + v_p(u) ≥ j + 1 (applied to ordinary integers
congruent to M modulo the order of 2 modulo p^(j+1)). So p^(j+1) divides 2^M + 1 = M. ∎

**6.3 One-node numbers (proved; verified for c, k < 6, p < 200).** If N = c + k·2^N and
N_p = 0 for an odd prime p, then c = k. (With N_p = 0 the p-adic part of 2^N is a root of
unity, and it equals the rational number −c/k, so it is −1.) For c = k the script finds the
zeros p < 200: k = 1: 3, 19, 163; k = 2: 5, 41, 101; k = 3: 3, 19, 163; k = 4: 17;
k = 5: 3, 11, 19, 67, 163.

`experiments/primes.py [bound]`.

## 7. Census (data)

Pointed pictures in which every node is reachable from the root, counted up to isomorphism,
by number n of nodes. `experiments/census.py 5` (2^25 graphs, about 4 minutes on 6 cores).

| n | well-founded | exact under AFA (hypersets) | exact as numbers | both | AFA-exact, not numbers ("clash") | numbers, not AFA-exact |
|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 2 | 2 | 0 | 0 |
| 2 | 1 | 2 | 5 | 2 | 0 | 3 |
| 3 | 2 | 16 | 74 | 16 | 0 | 58 |
| 4 | 8 | 504 | 3,837 | 500 | 4 | 3,337 |
| 5 | 68 | 52,944 | 641,385 | 52,688 | 256 | 588,697 |

"Exact as numbers" is the number of looped numbers N with |tc(N)| = n. The four clashes at
n = 4 are the two graphs of Example 3.1 with their possible roots.

Hypersets grouped by the number of their root (`experiments/hypersets.py`):

| names at most | hypersets | different numbers | numbers shared | hypersets sharing |
|---|---|---|---|---|
| 3 | 20 | 20 | 0 | 0 |
| 4 | 524 | 520 | 2 | 6 |
| 5 | 53,468 | 53,219 | 61 | 310 |

With at most four names the shared numbers are M (2 hypersets) and 2^M (4 hypersets).

## 8. What is known, and what was not found

Two searches on 30 November 2026 (the second by a separate agent, which read the full text
of the items marked †; the others were seen as abstracts, OEIS entries or search results).

Known:

* Ackermann 1937: the coding N(x) = Σ_{y∈x} 2^N(y) of hereditarily finite sets.
* The semiring of numbers used here, ℕ together with a copy of Ẑ, is the profinite
  completion of ℕ: Almeida and Klíma, *Towards a pseudoequational proof theory* (2017)†;
  Gotou, *Arithmetic convergence of double-iterated polynomials* (Integers 22, 2022)†.
* T: the towers 2^2^…^2 converge in Ẑ, with a limit independent of the top entry. Lenstra,
  *Profinite groups*, Exercise 1.4†; Shapiro and Shapiro, *Iterated exponents in number
  theory* (Integers 7, 2007)†, who prove uniqueness of the fixed point in each Z_p and leave
  Ẑ, a suitable metric, p-adic transcendence (Problem 6.6) and equality of towers
  (Problem 6.7) open. Gotou's theorem covers single equations x = c + k·2^x.
  Lenstra, *Profinite Fibonacci numbers* (2005) studies fixed points in Ẑ of another map.
* OEIS A245970 (T modulo n, with the Fermat-number comment of 6.1), A254411 (M modulo n),
  A057719 (the set D); Kalmynin, *On Novák numbers* (2018)†.
* Real-valued codings of hypersets with a negative exponent, R(x) = Σ 2^(−R(y)):
  D'Agostino, Omodeo, Policriti, Tomescu (Fundam. Inform. 2015); Cantone and Policriti,
  *Encoding sets as real numbers* (arXiv 1806.09329)†, who prove that every code system has a
  unique real solution and state injectivity as open; Cantone and Policriti (Rend. Istit.
  Mat. Univ. Trieste 53, 2021)†; Boscaratto, Omodeo, Policriti, *On generalised Ackermann
  encodings – the basis issue* (CILC 2024, CEUR vol. 3733)†, with the journal version
  Boscaratto, Cantone, Omodeo, Policriti, *The Ackermann encoding and its siblings*
  (J. Logic Comput. 36, 2026). The 2024 paper gives the first collision for base 1/2
  (x = {x, {∅}} has code 1, like {∅}) and sets natural bases aside because the codes of
  hypersets do not converge. That collision is of the carry kind of Theorem 3. Which
  collisions exist in the reals is not known; it is a transcendence question.
* Aczel, *Non-well-founded sets* (1988) for AFA and Scott's, Finsler's and Boffa's axioms.
* Lumping, weighted bisimulation and partition refinement are standard; so is the pattern
  "unique solutions of guarded systems" (iterative algebras).

Not found: a coding of hypersets by profinite or p-adic integers; Theorem 1 for systems of
several equations; Theorem 2 and Corollary 2.1; Theorem 3 and its examples; Theorem 4; the
universe (H, ∈̂) and Proposition 5.2; Proposition 2.2. Not checked: the full citation lists
of the papers above (the indexes were rate-limited), the paywalled 2026 journal paper beyond
its abstract, zbMATH and MathSciNet.

## 9. Open

1. For which looped N and primes p is N_p = 0? All examples found come from 2^N = −1.
2. Other bases b (digits below b, carry b·b^y = b^(y+1)): the proofs go through with
   b^n − 1 in place of 2^n − 1, and `experiments/base_b.py` checks Theorems 1 and 3 and
   Proposition 2.2 for b = 3, 6, 10 with separate code. Not written out: Theorem 4 for
   general b. Is H_2 ∩ H_3 = ℕ? (T ∉ H_3: its 3-adic part is not an ordinary number.)
3. Is there a preferred linear order on H that makes 2^x increasing? For T and the number a
   of Example 3.2 both T < a and a < T look consistent with comparing leading monomials
   (checked by hand only).
4. Systems with products, such as x = 2^x · 3^y: Theorem 1 still holds (every unknown sits
   in an exponent). Equality would need an independence statement for several bases.
5. Is every collision of the real-valued coding R explained by lumping with integer shifts?
6. Problem 6.7 of Shapiro and Shapiro for towers with entries in several bases. A sketch,
   not written out and not refereed: by Chevalley's theorem on congruence subgroups of
   S-units (1951) the map (u_p) ↦ Π p^(u_p) is injective on Ẑ^r, and then at the first
   place where two equal towers differ the two entries are powers of one integer.

## 10. Referee

A second agent refereed sections 0–7 and 9 on 30 November 2026, with its own implementation
(`referee/ref.py`, which does not import `lib/looped.py`). It reported no false statement and
no failing proof step in Theorems 1–4, Corollaries 1.1–2.1, Remark 1.3, Propositions 2.2,
5.1, 5.2 or 6.1–6.3. Its corrections are applied above: a missing line in the 6.3 list, the
description of check B, the convention 0·z = 0, a fuller proof of Corollary 2.1, and wording.
Its computations, as reported: residues against exact iteration in 270,507 cases; Theorem 3
on all 2,304 two-node and 157,464 three-node systems with small entries and about 65,000
others (about 101,000 pairs in one block, 993,000 in different blocks, no disagreement); the
census table reproduced for n ≤ 5; 6.1 and 6.2 for p < 200000 and p < 5000; Corollary 1.2
for all 181 suitable L ≤ 3000. The referee did not check section 8, and saw the notes before
the second table of section 7, open items 2 and 6, and `experiments/base_b.py` were added.

## 11. Files

    lib/looped.py            systems, residues, blocks, equality, canonical graph, matrix form, + × 2^
    tests/test_looped.py     checks A–F (4 s)
    experiments/census.py    section 7            experiments/garden.py   table of small numbers
    experiments/primes.py    section 6            experiments/pictures.py Proposition 5.2, Corollary 1.2
    experiments/hypersets.py section 7 (second table)   experiments/base_b.py   other bases (open 2)
    out/                     saved outputs of the experiments
    referee/                 the referee's independent implementation and checks (check1–7, census5)

# Which distances are prices for network coding, and the 4 × 4 grid instance (3 December 2026)

Follow-up to candidate 3 of [`SURVEY.md`](../../SURVEY.md), section 6: "the smallest physical
network on which coding gains", with the 4 × 4 instance of its section 5 as the first test.

Tags: **proved here** = a complete argument is in this file; **computed here** = `check.py`;
**read** = read in the source, place given; **searched** = from a search summary, source not
opened; **recalled** = from memory; **reading** = my interpretation. No 2026 preprint was
verified here. Statements that depend on one say so.

## Statement

1. **The 4 × 4 instance is closed: the coded rate is exactly 11/24, the routing rate. Combining
   messages gains nothing on it.** (proved here, from instance data computed here; no 2026
   preprint is used.) The routing linear program has a unique optimal dual. It gives length 0 to
   13 links and length 1 to 11, which collapses the grid onto the complete bipartite graph
   K₂,₃, the graph of the Okamura–Seymour example:

       site numbers        image in K₂,₃ (sides {A, C} and {B, D, E})
        0  1  2  3          A  A  A  A
        4  5  6  7          A  A  B  B
        8  9 10 11          A  D  C  C
       12 13 14 15          E  C  C  C

   Every distance pulled back from a complete bipartite graph is a price for coding
   (Theorem A below). So the room between 11/24 and the least cut 1/2 is not room for coding.
2. **What is known about the set of prices** is in section 4. In short: it is a cone, closed
   under merging nodes (proved here), that contains all sums of cut distances, so all tree
   distances and all Euclidean distances (read), all pullbacks of complete multipartite graphs
   (proved here), and every distance on at most six points (read: Yin et al. 2018, as reported
   in arXiv:2608.06070; up to five points Theorem A is enough). It is not everything: the graph distance of a 182-vertex bipartite
   graph is not a price (read: Braverman and He, October 2026; not verified). Let n* be the
   least number of points carrying a distance that is not a price. Then 7 ≤ n* ≤ 182, given
   those two sources, and I found nothing sharper. This is candidate 3 of the survey in one
   number.
3. **No room found on the 4 × 4 grid.** Of 6000 random permutations, 3 have routing below every
   cut. Four searches around these and around the survey instance examined 3100 permutations
   and met 484, 273, 129 and 113 with routing below every cut. In every one the optimal dual is
   again a pullback of K₂,₃, so the coded rate equals the routing rate. (computed here)
4. **Smallest known instance where coding beats routing:** 182 vertices, 735 links, 157 demands
   (read). It is not planar (computed here). I found no planar instance with a gain, and no
   theorem that excludes one on a grid; what is excluded is listed in section 6.

## 1. Setting

A network is an undirected graph on a node set V; each link has a capacity shared by its two
directions. Demand i asks to send an independent message X_i from s_i to t_i at rate r_i. A code
is causal (what a node sends is a function of the messages that start there and of what it has
received earlier), has finitely many transmissions, and decodes without error. Y_uv denotes
everything sent from u to v. Entropies are measured in units of the block length, so
H(X_i) = r_i and the use of a link is f(uv) = H(Y_uv) + H(Y_vu) ≤ capacity. This is the model
of Braverman and He, section 2, and of Liu, Que, Li, Li, section III-A (read).

**Definition.** A distance d on V (symmetric, zero on the diagonal, triangle inequality, zero
allowed between different nodes) is a *price for coding* if for every network on V, every list of
demands and every code

    Σ_links d(u,v) · f(uv)  ≥  Σ_i r_i · d(s_i, t_i).                                   (P)

With capacities c and a common rate r this gives r ≤ Σ c(e) d(e) / Σ_i d(s_i, t_i). For routing,
(P) holds for every distance, and the best such bound equals the best routing rate (Iri; Onaga
and Kakusho; see `SURVEY.md` section 3).

Five elementary facts. (proved here)

* (a) Prices form a convex cone: (P) is linear in d.
* (b) *Merging.* If d is a price on W and φ maps V to W, then d(φ(u), φ(v)) is a price on V.
  Given a code on V, let each point x of W play all the nodes of φ⁻¹(x). Links inside one fibre
  become internal; a link uv becomes a link φ(u)φ(v) with the same use. This is a code on W for
  the demands (φ(s_i), φ(t_i)), and (P) for it is (P) for the original.
* (c) A cut distance is the pullback of the distance on two points. On two points (P) says that
  what crosses the one link is at least the sum of the rates, which is (CR) below. So by (a)
  and (b) every sum of cut distances is a price.
* (d) *One price must do the whole job.* For any distance, Σ c(e) d(e) / Σ_i d(s_i, t_i) is at
  least the routing rate ρ. If a sum d = Σ λ_a d_a (λ_a > 0) attains ρ, every d_a that separates
  some demand attains ρ, because Σ c d_a ≥ ρ Σ_i d_a(s_i, t_i) for each a and the sum of these
  inequalities is an equality. So a family of known prices closes an instance exactly when one
  member of the family is itself an optimal dual of the routing program.
* (e) If every distance on n points is a price, the same holds on fewer points (restrict), and if
  some distance on n points is not a price, the same holds on more points (add points at
  distance zero from an old one). So the number n* of the Statement is well defined.

Two facts about codes, both due to Jain, Vazirani and Yuval 2006 (the input–output and the
crypto inequality; read as restated in Harvey, Kleinberg, Lehman 2006, Corollary 8 and Lemma 9,
and in Thakor and Qureshi, Definitions 3 and 4). Short proofs are included because the model
matters. For a set U of nodes write In(U), Out(U) for the
transmissions entering and leaving U, S(U) for the messages that start in U and T(U) for those
that end in U.

* (IO) In(U) and S(U) together determine Out(U) and T(U). Induction on time: everything a node
  of U sends, to nodes inside or outside U, is a function of S(U) and In(U).
* (CR) In(U) and Out(U) together determine every message with exactly one end in U. Proof: put
  a = S(U), b = S(V∖U); they are independent. The pairs (a, b) that produce a given value p of
  (In(U), Out(U)) form a product set A_p × B_p, as for the transcript of any two-party protocol.
  If s_i ∈ U and t_i ∉ U, then X_i is a function of a, and by (IO) for V∖U also a function of b
  and p. A function of a that equals a function of b on all of A_p × B_p is constant there.

## 2. Theorem A: complete multipartite pullbacks are prices

**Theorem A.** Let φ map V to the vertices of a complete multipartite graph K (any number of
parts, of any sizes; two parts is the complete bipartite case). Put ρ(u,v) = 0 if
φ(u) = φ(v), 1 if φ(u) and φ(v) lie in different parts, 2 if they are different vertices of one
part. Then ρ is a price for coding. (proved here)

This is not new in substance. The case of a bipartite graph with every demand between two
nodes of one side is Adler, Harvey, Jain, Kleinberg, Lehman, SODA 2006, section 5, by the same
argument (read). The case where every node is its own vertex of K and no link joins two nodes of
one part is the partition bound of Thakor and Qureshi, arXiv:2005.10530, Theorem 1 (read). For a
bipartite K the statement follows from Yin, Li, Liu, Wang 2018, Corollary 1, together with the
Transfer Lemma of Liu, Que, Li, Li, arXiv:2608.06070, Lemma 2 and Corollary 1 (read in the
latter; Yin et al. not opened). The proof below is direct and uses none of these.

**Proof.** The universe is the finite set of all Y_uv and all X_i. For a subset Z let Dom(Z) be
the set of elements that are functions of Z; then H(Dom(Z)) = H(Z). Two standard tools:

* *Chain lemma* (n-way submodularity; Lemma 2.5 of the SODA paper, read). For subsets
  A_1, …, A_m let B_k be the set of elements lying in at least k of them. Then
  Σ_j H(A_j) ≥ Σ_k H(B_k). (Induction on m with H(A) + H(B) ≥ H(A ∪ B) + H(A ∩ B).)
* *Independence.* H(Z) ≥ Σ H(X_i) over the messages X_i in Dom(Z).

For a vertex x of K let U_x = φ⁻¹(x), G_x = In(U_x) ∪ S(U_x) and A_x = Dom(G_x). By (IO), A_x
contains Out(U_x) and T(U_x). For a part j of K let E_j be the set of transmissions between two
different vertices of part j.

*Cost.* Every transmission between two different fibres enters exactly one fibre, and every
message starts in exactly one. So

    Σ_x H(G_x) + Σ_j H(E_j)  ≤  Σ_links ρ(u,v) f(uv) + Σ_i H(X_i).                        (1)

(A transmission inside a fibre is not charged; one between parts is charged once; one inside a
part is charged once in some G_x and once in E_j.)

*First chain, inside each part j.* Apply the chain lemma to {A_x : x in part j}; call the
results B^j_1 ⊇ B^j_2 ⊇ …. *Second chain, across the parts.* Apply it to the sets B^j_1 and E_j
for all j; call the results D_1 ⊇ D_2 ⊇ …. Together with (1),

    Σ_links ρ f + Σ_i H(X_i)  ≥  Σ_j Σ_{k≥2} H(B^j_k) + Σ_{k≥1} H(D_k).                   (2)

*Count.* By independence the right side of (2) is at least Σ_i n_i H(X_i), where n_i is the
number of sets on the right whose Dom contains X_i.

* D_1 contains every G_x, hence X_i. This gives 1 for every message.
* If φ(s_i) ≠ φ(t_i): D_2 contains every transmission between different fibres. (One between
  parts j ≠ j' lies in B^j_1 and in B^j'_1, as an output of one fibre and an input of another;
  one inside part j lies in B^j_1 and in E_j.) In particular D_2 contains In(U) and Out(U) for
  U = U_φ(s_i), so by (CR) its Dom contains X_i. This gives 1 more.
* If moreover φ(s_i) and φ(t_i) lie in one part j: X_i is in A_φ(s_i) as a message starting
  there and in A_φ(t_i) as a message ending there, so X_i ∈ B^j_2. This gives 1 more.

So n_i ≥ ρ(s_i, t_i) + 1, and (2) becomes Σ_links ρ f ≥ Σ_i ρ(s_i, t_i) H(X_i), which is (P). ∎

`check.py` carries out this bookkeeping mechanically (sets as bit masks, Dom replaced by closure
under (IO) and (CR)) on the instance and on 400 random maps of random small networks, and
confirms the charges and the counts. As a test of soundness it also checks that the bound the
bookkeeping implies is never exceeded by the best routing, which is a code. (computed here)

On K₂,₃ itself with the four Okamura–Seymour demands the theorem gives 6 ≥ 8r, the known
value 3/4 (Harvey, Kleinberg, Lehman 2006, section X-B, read; recomputed here).

## 3. The instance

Sites 0..15 row by row, 24 unit links, site s sends to perm[s] with
perm = [13, 0, 15, 6, 14, 1, 9, 4, 10, 12, 8, 3, 7, 2, 5, 11].

* A routing of rate 11/24 exists; the flow found by z3 is re-verified in exact arithmetic
  without z3. The least cut bound is 1/2. (computed here; agrees with `survey_probes.py`)
* With the map φ of the Statement, 11 links join different vertices of K₂,₃, always vertices on
  opposite sides, and the 16 demands have total distance 24. A distance bounds routing, so no
  routing exceeds 11/24, and this ρ is an optimal dual. (computed here)
* The optimal dual length function is unique up to scale. (computed here, z3)
* The collapsed network is K₂,₃ with capacities AB 3, AD 2, AE 1, CB 2, CD 2, CE 1 (total 11).
  The demands become: four from A to C and four from C to A (distance 2), one from A to B and
  one from B to A (distance 1), B to D, D to E, E to B (distance 2), and three inside a vertex
  (1→0, 5→1, 15→11; distance 0). Total 8·2 + 2·1 + 3·2 = 24. (computed here)
* Theorem A with unit capacities: 11 ≥ Σ ρ f ≥ 24 r. Hence the coded rate is at most 11/24, and
  routing attains it. (proved here)

It is the Okamura–Seymour pattern (a heavy demand between the two vertices of the small side, a
triangle of demands on the large side) with one extra pair of demands across. The same-side
result of 2006 alone gives only 11 ≥ 22 r; the two demands across are what Theorem A adds.

By fact (d) and the uniqueness of the dual, any proof through a price had to use a distance that
agrees with this one on every link and every demand.

## 4. What is known about the set of prices

| distances, in the generality of the source | price for coding? | source |
|---|---|---|
| Cut distances | yes | "For undirected graphs, sparsity is an upper bound on the network coding rate": Harvey, Kleinberg, Lehman, IEEE Trans. IT 2006, section X-A; SODA 2006 version, (5.11). (read) Also Theorem A with K = K₁,₁. |
| Sums of cut distances (the distances that embed in ℓ₁) | yes | Fact (a). Contains every tree distance (one cut per tree edge), and the distances of ℓ_p^n for 1 ≤ p ≤ 2, in particular Euclidean ones: Liu and Li, ISIT 2025, as described in arXiv:2608.06070, section II-D (read there); that ℓ₂ embeds isometrically in ℓ₁ is classical (recalled). |
| K₂,₃ with the Okamura–Seymour demands | yes, rate 3/4 against cut 1 | Jain, Vazirani, Yuval 2006; Harvey, Kleinberg, Lehman 2006, section X-B (read); Kramer and Savari 2006 by a bound that removes edges step by step (searched; not a statement about distances). |
| Bipartite graph, unit lengths, every demand between two nodes of one side | yes | SODA 2006, section 5: Σ c(e) ≥ 2 Σ r d_i; Theorem 5.1 there and Theorem 28 of the journal version state the consequence for "special bipartite graphs". (read) |
| Complete multipartite graph, each node its own vertex, links only between parts | yes | Thakor and Qureshi, arXiv:2005.10530, Theorem 1 (partition bound). (read) |
| All pullbacks of complete multipartite graphs | yes | Theorem A. (proved here) |
| Bipartite graph Q with unit lengths, all demands at distance ≤ 2 except one ordered pair | yes, for such demands | Yin, Li, Liu, Wang, IEEE Trans. IT 2018, Corollary 1, as quoted in arXiv:2608.06070, section IV-A. (read there; original not opened) |
| The same with both orientations of the one long pair | yes, for such demands | arXiv:2608.06070, Lemma 1 and Appendix A. (read; preprint) |
| Pullback of the distance of a graph Q on which coding costs at least routing | yes | arXiv:2608.06070, Lemma 2 (Transfer Lemma), using an edge-to-path replacement lemma of Langberg and Effros 2021. (read; preprint) When "price" is defined over all networks on the points of Q, as here, this is fact (b). |
| Every distance on at most 5 points | yes | Fact (a) and Theorem A, given that the extreme five-point distances are the cut distances and the K₂,₃ distances (classical; recalled). |
| Every distance on at most 6 points | yes | Yin et al. 2018 with a computer search; arXiv:2608.06070, Theorem 7, from Grishukhin's list of the extreme six-point distances: pullbacks of K₂, K₂,₃, K₂,₄, K₃,₃ and K₃,₃ minus an edge. (read) Theorem A covers the first four. Only K₃,₃ minus an edge, which has one pair at distance 3, needs the result of Yin et al. and Lemma 1 of the preprint. (reading) |
| Every distance with at most 6 distinct points on any number of nodes | yes | Fact (b) applied to the row above. (reading) |
| The distance of Γ₃,₃ (16 vertices: K₃,₃ with every edge subdivided, and a hub joined to the nine new vertices) | open | arXiv:2608.06070, Theorem 8 and section VII. (read) |
| Graph distance of the 182-vertex graph of Braverman and He | **no** | 735 unit links, 157 demands each at distance ≥ 5, a code of rate 1: (P) would need 735 ≥ 785. arXiv:2610.10108, section 4. (read; not verified) |
| All distances | **no** | The same; also Zhang, Li, Li, arXiv:2610.09367, Theorem III.1. (read; not verified) |

Results for particular demand patterns: demands with at most five terminal locations; planar
networks with every demand on one of at most three chosen faces; demand graph inside a triangle
plus a star (arXiv:2608.06070, Theorems 4, 5, 6; read). Each is proved there from a theorem of
Karzanov that writes the routing dual as a sum of cut and K₂,₃ distances (Theorem 2 there),
followed by the coding step for those two kinds of distance. Theorem A is that coding step, so
the three results follow from Karzanov's theorems and Theorem A alone, for the codes of
section 1. (reading) The older cases, where cuts alone decide: two demands (Hu 1963), four
terminal locations (Seymour 1980), demand graph inside two stars, all terminals on one face of
a planar network (Okamura and Seymour 1981), two faces (Okamura 1983). (read as cited there)

Three remarks.

* **The first obstruction is always K₂,₃, and it is harmless.** A network has all its distances
  in ℓ₁ for every choice of link lengths exactly when it has no K₂,₃ minor (Gupta, Newman,
  Rabinovich, Sinclair 2004; recalled). So a gap between routing and cuts needs a K₂,₃ minor,
  and the simplest such gaps are closed by Theorem A.
* **The geometry differs from the tensor case.** In the tensor theory prices satisfy "squared
  diagonals at most squared sides" (`NOTES.md`, hint 2; unverified). The unit 4-cycle has squared
  diagonals 8 and squared sides 4, and it is a sum of two cut distances, hence a price for
  coding. (computed here) Euclidean distances are prices on both sides. So the answer to
  "which distances" for coding is not a curvature condition of that kind. (reading)
* **The dual object for coding is a pair, not a distance.** Fix V and the demand pairs. The
  closure of the set of (capacities, rates) reached by codes is a convex cone (run two codes
  side by side), so it is cut out by inequalities Σ ℓ(e) c(e) ≥ Σ w_i r_i with ℓ, w ≥ 0. (proved
  here; standard) A distance d is a price when the rewards w_i = d(s_i, t_i) are valid for
  ℓ = d. Braverman and He's instance shows that with unit lengths on their graph the valid
  rewards sum to at most 735, while the distances sum to at least 785. What `SURVEY.md` section
  3 calls part C therefore holds for coding in this weaker form, without a method.

## 5. A census on the 4 × 4 grid

(computed here; the commands are under "Reproduce")

| sample | permutations examined | routing below every cut | optimal dual is a K₂,₃ pullback |
|---|---|---|---|
| random, seed 101 | 3000 | 1 | 1 |
| random, seed 102 | 3000 | 2 | 2 |
| search around the survey instance | 1500 | 484 | 484 |
| search around the instance of seed 101 | 800 | 273 | 273 |
| search around the first instance of seed 102 | 400 | 129 | 129 |
| search around the second instance of seed 102 | 400 | 113 | 113 |

A search exchanges two destinations of a permutation, keeps the results that still have a gap,
and continues from the one with the largest ratio of least cut to routing rate. Two searches can
meet the same permutation, so the rows are not added up. The largest ratio met is 9/8; the
survey instance has 12/11.

For the three random instances the default run of `check.py` verifies the cut bound, a map to
K₂,₃ whose ratio equals the routing rate, and a routing that attains it. For the instances met
by a search, the optimal dual returned by z3 is tested to be a multiple of a pullback of K₂,₃;
its ratio then equals the routing rate by duality. By Theorem A the coded rate equals the
routing rate in every one. I found no permutation of the 4 × 4 grid whose gap is of another
kind.

On the 5 × 5 grid the first 60 random permutations of seed 201 have a cut distance as optimal
dual, so no gap at all. (computed here)

## 6. The smallest known instance, and planar grids

* Braverman and He: 182 vertices, 735 links, 157 demands, a linear code over F₉ of rate at
  least 1, routing at most 147/157 (arXiv:2610.10108, abstract and section 4; read). Zhang, Li
  and Li do not state the size of their final network; the auxiliary instance it is compiled
  from has at least 390 625 demands (arXiv:2610.09367, (9); read), and they list "whether a
  small counterexample exists" as open (section VII; read). The instance of Li, Li and Liu has
  24 432 543 demands (arXiv:2610.20079, proof of Theorem 3.2; read). MathWorld's entry "Li–Li
  Conjecture" lists only the first two (read). So 182 vertices is the smallest I found.
* From the other side, a gain needs at least 7 nodes that do more than forward (Yin et al. 2018;
  arXiv:2608.06070, Theorem 7) and at least 6 terminal locations (same preprint, Theorem 4).
  (read)
* Braverman and He's graph is not planar: it is bipartite with 735 > 2·182 − 4 links. (computed
  here) Zhang, Li and Li do not discuss planarity; their networks have maximum degree three.
  (read: the word occurs only in their review of earlier work)
* On a planar network the gain is at most the gap between routing and cuts for planar graphs,
  which is O(√log n) (Rao 1999) and conjectured to be bounded (Gupta, Newman, Rabinovich,
  Sinclair). (recalled)
* Excluded on a grid: every instance with all terminals on the outer face, or with each demand
  on one of at most three faces (above); every instance with at most five terminal locations;
  the transposition for k ≤ 6 (`SURVEY.md`, by cuts); the instance of section 3 and those of
  section 5 (here).
* Not excluded: general demands on the 4 × 4 or any larger grid. I found neither a planar
  instance with a gain nor a statement that none exists.
* What an instance needs in order not to be closed by section 4: at least 7 nodes that do more
  than forward; three demands with six distinct ends, or demands forming two disjoint triangles
  (every other demand pattern is one of the cases above: arXiv:2608.06070, section VI-A, read);
  if planar, a demand whose two ends share none of three chosen faces; and no optimal dual of
  its routing program among the known prices (fact (d)). For two disjoint triangles of demands
  the dual is a sum of cut, K₂,₃, K₃,₃ and Γ₃,₃ distances (Hirai 2010, as cited there), and
  Theorem A covers the first three, so only Γ₃,₃ is missing (Theorem 8 there; read). The open
  cases that preprint names are Γ₃,₃, which is not planar (it contains a subdivided K₃,₃), and
  planar networks with four holes (section VII; read).

## Limits

* Theorem A is proved for codes that decode without error. I did not treat codes with a
  vanishing error probability.
* (CR) is proved above in five lines. It is the crypto inequality of Jain, Vazirani and Yuval,
  whose paper I could not open; I read it as restated by Harvey, Kleinberg, Lehman and by Thakor
  and Qureshi.
* The uniqueness of the dual and the flows come from z3 used as an exact solver. The flow of
  the main instance is re-verified without it; uniqueness is not.
* In the census and the search, an instance is closed by testing the one optimal dual that z3
  returns. The optimal dual is not always unique (it is not for the second of the three random
  instances), so another solver could return a dual that is not a K₂,₃ pullback; the script
  would then print the instance as not certified instead of looking further.
* The census is a sample of permutation demands on one grid. It says nothing about demands that
  are not permutations, about unequal capacities, or about larger grids. Gaps are rare among
  random permutations (3 in 6000), and a search around them stays near them: every gap found
  has the same shape as the survey instance. It is evidence, not a proof that the 4 × 4 grid
  has no other kind of gap.
* The table in section 4 is what I found in one session. Yin et al. 2018, Jain et al. 2006 and
  Kramer and Savari 2006 were not opened. "Open" means the source says so or I found nothing.
* No claim of novelty. Theorem A as stated (all pullbacks, any number of parts, direct proof) I
  did not find in the searches below, but it is a small extension of the 2006 and 2020 arguments
  and, for two parts, a consequence of results in arXiv:2608.06070.

## Searches run

Web searches (3 December 2026): the title of Yin et al. 2018 with "arXiv"; the same with
"Corollary 1", "bipartite", "at most 6 nodes"; "smallest counterexample undirected multiple
unicast conjecture network coding beats routing fewer vertices November 2026"; "undirected
multiple-unicast network coding counterexample planar … small instance"; Thakor Qureshi
"partition bound" complete multipartite; Jain Vazirani Yuval "input-output inequality" "crypto
inequality"; Harvey Kleinberg Lehman "On the capacity of information networks" sparsity
Okamura–Seymour; Kramer Savari "Edge-cut bounds on network coding rates". In the texts of the
five 2026 preprints: the words planar, grid, smallest, small counterexample, vertices.

## Reproduce

From the workspace root; about 15 seconds, one core, under 200 MB:

    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py

Section 5, not part of the default run (each command one core, under 10 minutes on this machine
when it is busy):

    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py --census 4 101 500
    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py --census 4 101 1000 500
    ... and so on in steps of 500 up to 3000, for seeds 101 and 102
    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py --around 0 1500
    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py --around 1 800
    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py --around 2 400
    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py --around 3 400
    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py --census 5 201 60

## Sources

Read (PDF text, outside the workspace):

* Liu, Que, Li, Li, "On the Multiple-Unicast Conjecture: Beyond Cut Metrics", arXiv:2608.06070 (whole paper)
* Braverman, He, "The Multiple Unicast Conjecture is False", arXiv:2610.10108 (sections 1–4)
* Zhang, Li, Li, "Network Coding Can Beat Routing in Undirected Multiple-Unicast Networks", arXiv:2610.09367 (introduction, Theorem III.1 and its proof, section VII)
* Li, Li, Liu, "Undirected Multiple-Unicast Network Coding and Faster External-Memory Integer Sorting", arXiv:2610.20079 (abstract, introduction; searched for sizes)
* Liu, Li, Li, "When Multiple-Unicast Feasibility Is Equivalent to Single-Sink Routability", arXiv:2610.33655 (abstract, introduction)
* Thakor, Qureshi, "Undirected Unicast Network Capacity: A Partition Bound", arXiv:2005.10530 (sections II, III)
* Harvey, Kleinberg, Lehman, "On the Capacity of Information Networks", IEEE Trans. Inf. Theory 52(6), 2006 (sections V, X); Adler, Harvey, Jain, Kleinberg, Lehman, same title, SODA 2006 (sections 2, 5); Harvey, Kleinberg, Lehman, MIT-LCS-TR-964, 2004 (Conjecture 1) — https://www.cs.ubc.ca/~nickhar/papers/
* MathWorld, "Li–Li Conjecture", https://mathworld.wolfram.com/Li-LiConjecture.html

Cited through the above, not opened: Li and Li 2004; Jain, Vazirani, Yuval 2006; Kramer and
Savari 2006; Yin, Li, Liu, Wang 2018; Karzanov (packing of cut and K₂,₃ distances); Hirai 2010;
Grishukhin 1992; Langberg and Effros 2021; Liu and Li 2025; Hu 1963; Seymour 1980; Okamura and
Seymour 1981; Okamura 1983.

Recalled: Gupta, Newman, Rabinovich, Sinclair, "Cuts, trees and ℓ₁-embeddings of graphs" (2004);
Rao (1999); Iri (1971); Onaga and Kakusho (1971).

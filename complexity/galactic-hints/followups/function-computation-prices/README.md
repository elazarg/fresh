# Computing a function over a network, with the link prices as the variable

Follow-up to candidate 4 of `complexity/galactic-hints/SURVEY.md` (Chattopadhyay, Radhakrishnan, Rudra,
ECCC TR14-074, "CRR"; Chattopadhyay, Rudra, arXiv:1504.06602, "CR").

Status: a mostly negative answer to the candidate, plus four elementary theorems that say exactly
where cut arguments stop. The reformulation the candidate proposes is already in CR, Appendix B-C.
No claim of priority; section 8 lists the searches.

Tags: **[P]** proved here, **[C]** computed here by `check.py`, **[R: source, place]** read in the
source, **[M]** recalled from memory and not re-read, **[?]** open or conjecture.

Model for everything tagged [P] or [C]: deterministic, zero error, every input, **static**
schedule. A protocol is a fixed sequence of slots; a slot carries one bit over one link in one
direction, and the bit is a function of the sender's own input and of the bits the sender received
in earlier slots. One designated terminal o must be able to output f (the variant "every terminal
outputs" is named when used). The traffic t_e of a link is the number of slots on it, the same for
every input. Section 7 says what changes for adaptive and randomized protocols.

## 0. Statements

Network: connected undirected graph G = (V, E); terminals K in V; terminal v holds x_v; prices
l_e >= 0 on the links.

**S0. The proposed redo exists.** CR, Appendix B writes the cut bound as a linear program in the
link traffic (LP_ST, LP_MDN, LP_MTCH) and Appendix C compares each with a graph parameter:
LP_ST <= ST <= 2 LP_ST (Theorem 6, no logarithm), LP_MDN >= Omega(sigma_K / log k) (Theorem 7, via
Bourgain) [R: CR, App. B-C]; their Theorem 4 (Section 3.1) is itself a comparison of two such
LPs. For equality on all nodes, Alon, Efremenko, Sudakov (arXiv:1605.01658, "AES") have the dual
form, a fractional packing of cuts (Definition 2.1, Theorem 2.3), and ask
whether it is tight (Section 4) [R]. CRR already remark that their cut-family method cannot avoid
the factor log k, because of expanders [R: CRR, end of Section 3].

**S1. Region and price** [P]. The set T(f) of traffic vectors of correct protocols is an up-closed
subset of N^E with finitely many minimal points. The cost C_l(f) = min { l.t : t in T(f) } is its
support function. A lower bound at price l is a nonnegative combination of valid inequalities whose
left-hand sides add up to at most l; for cut inequalities this is a weighted family of cuts with
total weight at most l_e through each link e, that is, a cut metric lying below the price.

**S2. When combining cut constraints loses nothing.**
* At one price [P, Theorem A]: exactly when some protocol and some cut family below the price
  satisfy complementary slackness: the protocol is two-party optimal across every cut of the family
  and uses only links that the family saturates.
* Two terminals [P, Theorem B]: always. T(f) = { t : every cut separating the terminals carries at
  least D(f) }, so C_l(f) = D(f) d_l(s, t). This is in link coordinates; per direction, the
  directional constraints can fail as soon as there is one relay [P, C; remark after Theorem B].
* XOR of n-bit inputs, every node a terminal [P, Theorem C]: T = { t : the multigraph t contains n
  edge-disjoint spanning trees }, C_l = n MST_l. The undirected cut constraints give
  { t : n-edge-connected }, so they are exact iff G is a tree and lose a factor 2(1 - 1/k) on the
  k-cycle. The directional cut constraints are exact on every graph.
* XOR, any terminal set [P, Theorem D]: the undirected cut bound equals the cost at every price iff
  (G, K) has no terminal-K3 minor (three disjoint connected node sets, each containing a terminal,
  pairwise adjacent), iff every block of G has at most two gates. Otherwise there is a price where
  cuts give 3n/2 and the cost is at least 2n. The flow counterpart is: the cut condition suffices
  for all multiflows iff there is no terminal-K_{2,3} minor [R: Naves, Shepherd, arXiv:1807.07331,
  abstract].
* No theorem in terms of the graph, the terminals and the two-party demands across cuts can be
  exact beyond that [P + R, Corollary G]: on every (G, K) with a terminal-K3 minor there is a
  price at which equality and XOR have the same demand n + O(1) across every cut, XOR costs at
  least 2n and equality at most (3/2 + o(1)) n. On the triangle at unit prices equality costs
  (3/2 + o(1)) n [R: AES, abstract (kn/2 + o(n) on Hamiltonian graphs) and Section 1, crediting
  Brody].

**S3. Smallest cases where cuts are not tight** [C], triangle with three terminals, unit prices:

| who outputs | inputs | function | cut bound | cost | which cut constraints |
|---|---|---|---|---|---|
| all three | 1 bit each | AND (one-element set intersection); 218 of the 256 functions | 3 | 4 | full two-party regions |
| one node | 2 bits each | XOR, zero-sum, disjointness, sum mod 4, max | 3 | 4 | D across each cut only; the full regions give 4 |
| one node | sizes 3, 3, 2 | index-XOR: x0[x2] xor x1[x2] | 3 | 4 | full two-party regions |

On the path and on the star (three leaves, relay centre) with 1-bit inputs there is no gap for any
of the 256 functions, with the output at any one node or at all terminals: (D) admits exactly the
achievable arc traffics of total at most 5, and (U) has the same minimal link traffics [C]. With
one output node and unit prices there is no Boolean function with a gap on fewer than 18 input
points, and none on 18 points when the output node is one of the two ternary ones [C; the last
shape needs `--full`; a node with a one-point alphabet leaves two terminals, covered by Theorem B].
Liang and Vaidya (arXiv:1010.5497) have an earlier example of the same kind in a "some node
detects" model: equality of three 2-bit inputs, cut bound 3, cost 4 [R: their Section 5 and
Appendix A].

**S4. The logarithm.** It is not produced by the embedding step in the Steiner-type bounds: the LP
needs no embedding and loses at most 2 [R: CR Theorem 6], and by Theorems C and D that constant is
a real property of cuts (present for XOR, absent in the limit for equality on small graphs). In
the median-type bounds it is intrinsic to cut bounds: LP_MDN <= |E| / h(G) [P], which is O(k) on a
bounded-degree expander, against k log k for the median; Bourgain's embedding is not the lossy
step there. So redoing CRR with the price as the variable returns nothing they did not have, and
on expanders nothing any cut argument could have. Whether the true cost of a median-type function
on an expander is nearer k n or k n log k is not settled by anything here [?].

## 1. Region, price, certificate

Definitions as in the model paragraph. T(f) is the set of t in N^E for which a correct static
protocol with exactly t_e slots on each link e exists; tau in N^A is the same per direction.

1.1 [P] T(f) is up-closed (add slots carrying a constant). An up-closed subset of N^E has finitely
many minimal points (Dickson), so P(f) = conv T(f) is a polyhedron with recession cone R_+^E.

1.2 [P] C_l(f) = min { l.t : t in T(f) } is concave, positively homogeneous, nondecreasing and
piecewise linear in l; P(f) = { t : l.t >= C_l(f) for all l >= 0 }. The price function therefore
carries exactly P(f): integer points of P(f) that are not in T(f) are invisible to prices.

1.3 [P] Amortised version. Let f^(m) be m independent instances. Running protocols one after
another gives T(f^(m)) + T(f^(m')) inside T(f^(m+m')), so the closure of the union of T(f^(m))/m
is convex (time sharing) and its support function is lim C_l(f^(m))/m (Fekete).

1.4 [P] Certificates. If w_i.t >= c_i (w_i >= 0) are valid for T(f), then for every l

    C_l(f) >= max { sum y_i c_i : y >= 0, sum y_i w_i <= l } = min { l.t : t >= 0, w_i.t >= c_i }.

For cut inequalities w = indicator of delta(S), c = D_S, so y is a family of cuts with weights,
loading each link e by at most l_e. CRR and CR produce such a family from the shortest-path metric
of the network by Bourgain's embedding, which fits under l only after division by O(log k); the LP
picks the best family directly. That is the whole content of "price as the variable" here.

## 2. The constraints

For S in V let f_S be f with the inputs in S given to Alice and the others to Bob; the party on
whose side o lies must output. A static two-party protocol has a fixed order of speakers. R2(f_S)
is the set of (a, b) such that some order with a bits from Alice and b from Bob works, and D_S is
the least a + b. (D_S is at most twice the usual adaptive complexity.)

2.1 [P] Cut constraints. Let Alice simulate the nodes of S and Bob the rest. Then

    (U)  t(delta(S)) >= D_S          (D)  ( tau(out of S), tau(into S) ) in R2(f_S).

(U) is the form used by CRR, CR and AES. (D) is everything two-party complexity says about the
numbers of bits; it ignores their order.

2.2 [P] Partition constraints. For a partition of V into parts V_1..V_p, the inputs that produce a
given transcript on the links between parts form a box B_1 x ... x B_p (each crossing bit depends
on one part's inputs and earlier crossing bits), and on a box the output depends only on the
inputs of o's part. With N the least number of such boxes that partition the input space,
t(links between parts) >= log2 N. This is not a two-party statement. For XOR, N >= 2^(n(q-1)),
q the number of parts that contain a terminal: the XOR of each part other than o's is constant
on a box. Arguments of this kind are standard (number-in-hand fooling sets; "partition arguments",
Draisma, Kushilevitz, Weinreb, arXiv:0909.5684, abstract only), and CR prove their disjointness
bound through multi-cuts rather than cuts [R: CR, Section 3.2.1].

## 3. Theorems and proofs

**Theorem A [P].** Let LB(l) be the common value in 1.4 for the constraints (U). Then
C_l(f) = LB(l) iff there are t in T(f) and a cut family y, feasible for l, with
(i) y_S > 0 implies t(delta(S)) = D_S, and (ii) t_e > 0 implies the family loads e by exactly l_e.
*Proof.* If C_l = LB, an optimal t in T(f) is optimal for the minimisation, and (i), (ii) are
complementary slackness with an optimal y. Conversely (i), (ii) give
l.t = sum_S y_S t(delta(S)) = sum y_S D_S <= LB(l) <= C_l(f) <= l.t.

**Theorem B [P].** K = {s, t}, o in K, D = least a + b in R2(f). Then T(f) is the set of t whose
multigraph has D edge-disjoint s-t paths, and C_l(f) = D d_l(s, t).
*Proof.* Route the i-th bit of an optimal two-party protocol along the i-th path, in the direction
it travels; relays forward. Conversely (U) at every s-t cut and Menger. The certificate is the
family of distance levels { v : d_l(s, v) <= r }, 0 <= r < d_l(s, t).
*Remark [P, C]: in arc coordinates (D) at every cut is not sufficient once there is a relay.* Path
s - m - t, m a relay, equality of n-bit strings with n >= 2, output at t, arc traffic s->m 1,
m->s n, m->t n, t->m 0. Both cuts pass (D): (1, n) and (n, 0) lie in the equality region of
Proposition E. But t sends nothing, so m's bits are functions of the one bit g(x) that s sends,
and t cannot tell (x, x) from (x', x) when g(x) = g(x'). The link traffic (n + 1, n) is
achievable, as the theorem says. For n = 2 the script confirms this by search and by SAT, and with
`--full` finds no other such arc traffic of total at most 5.

**Theorem C [P].** f = XOR of n-bit strings, K = V, o any node.
(a) T(f) = { t : the multigraph t contains n edge-disjoint spanning trees }; C_l = n MST_l.
(b) (U) describes { t : every cut has at least n links }; it equals T(f) for all n iff G is a tree;
on the k-cycle with unit prices it gives kn/2 against (k-1)n.
(c) (D) is exact: an arc traffic tau is achievable iff tau(out of S) >= n for every S avoiding o.
*Proof.* (a) Tree j, oriented to o, computes coordinate j with one bit per link. Conversely 2.2
gives t(links between parts) >= n(p-1) for every partition into p parts, which is the
Nash-Williams-Tutte condition for n edge-disjoint spanning trees [M; brute-forced on 1650 small
cases, C]. (b) D_S = n. If G has a cycle of length k >= 3, put 1 on the cycle and 2 on the other
links of a spanning tree that contains all but one cycle link: 2-edge-connected with fewer than
2(|V|-1) links. (c) With Bob's input fixed, the transcript is determined by Alice's bits, and Bob
must tell 2^n values apart, so a >= n. Edmonds' branching theorem [M] turns "at least n arcs
leave every S avoiding o" into n arc-disjoint spanning trees oriented to o.

**Theorem D [P].** For a block B of G and a node w of B, let H_w be the component of w after the
links of B are deleted; w is a *gate* of B if H_w contains a terminal. The following are equivalent.
(1) (G, K) has no terminal-K3 minor.
(2) Every block has at most two gates.
(3) For every l >= 0 the undirected cut relaxation min { l.t : t >= 0, t(delta(S)) >= 1 for all S
separating two terminals } equals the cost ST_l of a cheapest tree joining K.
Consequently, with o in K: the cut bound (U) for XOR equals C_l(XOR) = n ST_l at every price
iff (1); if (1) fails, some price has cut bound 3n/2 and cost at least 2n.
*Proof.* (2) fails => (1) fails: a block with three gates w1, w2, w3 is 2-connected; take a cycle
through w1, w2 and, if w3 is off it, two paths from w3 to the cycle that share only w3 (fan lemma).
Cut the cycle into two arcs separating w1 from w2 and the two feet from each other; the arcs and
the open fan are three connected, pairwise adjacent sets; replace each node w by H_w.
(1) fails => (2) fails: the three sets and three joining links contain a cycle, which lies in one
block B; a terminal of each set lies in some H_w, and the set, being connected and meeting B, must
contain that w; disjointness gives three gates.
(2) => (3): a simple path between two terminals crosses each block it uses from one gate to
another, so the union over blocks with two gates u_B, v_B of a shortest u_B-v_B path inside B joins
K: ST_l <= sum_B d_B(u_B, v_B). For the other direction use, for each such block, the cuts
S_r = union of H_w over w in B with d_B(u_B, w) <= r, 0 <= r < d_B(u_B, v_B), with weight dr. Each
separates two terminals, cuts only links of B, and loads a link by at most its price. Their total
weight is the same sum.
(3) => (1): if there is a minor, extend the three sets to a partition of V into connected parts,
price 0 on a spanning tree of each part, 1 on one link between each pair of parts, large elsewhere.
t = 1 on the trees and 1/2 on the three links is feasible and costs 3/2; a tree joining K uses two
links between parts and costs 2.
For XOR: (U) has D_S = n; a tree joining K computes XOR with n bits per link; and 2.2 for the
three parts gives 2n at that price, for every protocol (relays may code).
Checked on all 620 pairs (connected graph on at most 5 nodes, terminal set) [C].

**Proposition E [P].** Zero-sum, ZS_n = [x0 xor x1 xor x2 = 0], n-bit inputs, triangle, output at
node 2. The cost is exactly 2n. All three cuts are two-party equality, whose region (Bob outputs)
is { a >= n } or { a >= 1 and a + b >= n + 1 }. The least total passing (D) at all three cuts is
floor(3n/2) + 1; (U) gives ceil(3n/2). So even with full two-party regions the loss tends to 4/3.
*Proof.* Cost: nodes 0 and 1 can send their inputs. Conversely the 4^n accepting inputs have
distinct transcripts: if two shared one, their box (2.2 with singletons) would contain an input
that agrees with one of them at node 2 and is rejecting.
Region: Bob sends b bits of his string, Alice the other n - b and one bit for the comparison.
Conversely a + b >= n by the box argument on the diagonal; if a + b = n every transcript is used
by exactly one diagonal input, its box is a single row, so the transcript does not depend on Bob's
input, there are at most 2^a of them, and a = n.
Minimum: each test forces at least n bits across its cut, and exactly n only if nothing flows
back. Every arc lies in two of the three cuts. If all three cuts carried exactly n, nothing would
enter node 0 or node 1 and the total would be 2n. So twice the total is at least 3n + 1. With
a, b, c bits on 1->0, 1->2, 0->2 the tests read a + b >= n, b + c >= n, a + c >= n + 1, c >= 1,
which total floor(3n/2) + 1 can meet.
Region checked for n <= 3, minimum for n <= 8, and no 5-bit protocol for n = 3 by SAT [C; the
last needs `--full`].

**Proposition F.** Equality of three inputs from a set of size N on the triangle. Let A(x), B(x),
C(x) be the transcripts on links 01, 02, 12 when all three inputs equal x.
(a) [P] There are no x, y, z, not all equal, with A(x) = A(y), B(x) = B(z), C(y) = C(z): on input
(x, y, z) every node sees what it sees on its own constant input. In other words the N triangles
(A(x), B(x), C(x)) are edge-disjoint and their union has no other triangle.
(b) [P] Conversely such maps give a protocol with |A| + |B| + |C| + 1 bits (lengths of the three
transcripts plus one verdict bit).
(c) By the triangle removal lemma [M], N = o(m^2) when each map has at most m values, so the cost
exceeds the cut bound 3n/2 by a term that tends to infinity with n; by [R: AES, Section 1] it is
3n/2 + o(n). (The last step: if the total were at most 3n/2 + c, the pairwise cut constraints
would put every transcript length at most n/2 + c, so 2^n triangles would sit on
O(2^(n/2)) vertices, against the removal lemma.)
(d) [P] N = m^2 values with at most m symbols per link are impossible for every m >= 2. By (a)
each of x -> (A, B), (A, C), (B, C) is injective (if A(x) = A(y) and B(x) = B(y), take z = y;
the other two alike), so C is a Latin square indexed by (A, B); then the cells (i, j), (i, j')
with j' != j, and the cell in column j holding the symbol of (i, j'), violate (a). With one
designated output this adds nothing to the cut bound (the cut at o already needs n + 1). In the
"some node detects" model of Liang and Vaidya, where every cut demands only n, it gives
3n/2 + 1 against the cut bound 3n/2 for every even n; their example is n = 2 (I did not check
whether they state the general case). Checked for m = 2, 3, 4 [C].
Liang and Vaidya state (a)-(b) as an induced-matching colouring of a bipartite graph
[R: arXiv:1010.5497, Theorem 1].

**Corollary G [P + R].** On the triangle with K = V, XOR has D_S = n across every cut and
equality has n, n and n + 1 (the cut that isolates o). At a metric price (a, b, c) the cut LP is
n (a + b + c)/2 up to O(1); XOR costs n (a + b + c - max) (Theorem C), equality costs
n (a + b + c)/2 + o(n) (AES protocol on the triangle). So two functions with the same cut demands
per input bit have different costs per input bit. The triangle with all nodes terminals is an
Okamura-Seymour instance, so that theorem has no analogue in terms of cut demands.
The same holds on every (G, K), o in K, with a terminal-K3 minor. At the price used in Theorem D,
(3) => (1), XOR costs at least 2n. Equality costs at most 3n/2 + o(n): each part gathers its
inputs over links of price 0 and checks them, the three parts run the AES triangle protocol over
the three links of price 1, and O(1) more bits report a part whose inputs differ and bring the
verdict to o. Across a cut that separates terminals XOR demands n and equality n or n + 1 (the
side without o checks its inputs, then sends one of them and a verdict bit; n is forced by the
2^n constant inputs); across the other cuts both demand 0.

**Equality at every price on small graphs [C + R].** For K_3, K_4, K_5 every vertex of
{ t >= 0 : t(delta(S)) >= 1 for all S } is half of a 2-edge-connected spanning multigraph (4, 31,
362 vertices; K_5 needs `--full`). AES's protocol sends (1/2 + o(1)) n bits on every link of such
a multigraph [R: AES, proof of Theorem 2.2]. Hence on every graph with at most 5 nodes, all
terminals, lim C_l(EQ_n)/n equals the cut LP at every price (a graph on k nodes gives the face
{ t_e = 0 off its links } of the polyhedron of K_k, and the vertices of a face are vertices of
the whole; two nodes is Theorem B). On six nodes this argument stops: for the prism with price 2
on triangle links and 1 on rungs the cut LP is 9/2 and the cheapest 2-edge-connected multigraph
gives 5 [C]. Which is right is a priced six-node instance of AES's
open problem (they give the Petersen graph, 5 against 5.5) [?].

## 4. Small cases (what was enumerated)

All in the static model, by exhaustive search over knowledge states, with a SAT encoding as an
independent check on samples and on every named example.

* 1-bit inputs, all 256 Boolean functions. Path and star: the set of arc traffics passing (D) at
  every cut equals the achievable set, for totals up to 5, with output at an end, the middle, a
  leaf, the centre, or everywhere; (U) gives the same minimal link traffics. Triangle, one output
  node, totals up to 4: 448 pairs (function, arc traffic) pass (D) without being achievable, but
  the minimal link traffics coincide for every function, under (D) and under (U).
  [P] This holds at every total, so there is no gap at any price: with links (01, 12, 02) and
  output at 2, the traffics (0, 1, 1), (1, 0, 2), (1, 2, 0) compute every f. A traffic that passes
  (U) and dominates none of them has t12 = 0 or t02 = 0, say t12 = 0. If t02 = 0 or t01 = 0 a node
  hears nothing or says nothing, and f ignores the inputs that cannot reach node 2; otherwise
  t02 = 1, the cut {0, 1} | {2} allows one bit, so f = h(g(x0, x1), x2), and (1, 0, 1) is
  achievable. Triangle, all output: 218 functions have a gap at unit prices, all of them cut
  bound 3 against cost 4. For AND, link traffic (1, 1, 1) passes every cut and the cost is 4.
  Reason [P]: with three slots every node receives exactly one bit, and the receiver of the first
  slot has then heard from one other node only.
* 2-bit inputs, triangle, one output node: the table in S3; equality and distinctness have cut
  bound 4 = cost. For XOR this is Theorem C with n = 2.
* Every Boolean function on the triangle with input alphabets (2,2,2), (3,2,2), (4,2,2), either
  kind of output node, and (3,3,2) with output at a ternary node: no function has (U) or (D) below
  the cost at unit prices.
* Index-XOR, alphabets (3, 3, 2), output at the binary node 2: x0, x1 in {00, 01, 10}, x2 a
  position, f = x0[x2] xor x1[x2]. Every cut passes with one bit each way (the output side sends
  x2, the other side answers), realised by one bit around the cycle 2 -> 1 -> 0 -> 2. None of the
  216 three-slot sequences works; four bits do. The cut argument lets node 1 forward x2 and add
  its own answer in the same bit, because inside a merged side relaying is free.

## 5. The logarithm, by kind of demand

* Steiner type (demand n across every cut that separates terminals: XOR, equality,
  disjointness). Cut LP within 2 of n ST [R: CR Theorem 6]. Exact iff no terminal-K3 minor
  (Theorem D); the factor is attained in the limit by XOR on long cycles (Theorem C) and is absent
  for equality on graphs with at most 5 nodes. No logarithm at any point. CR's log^2 k loss for
  disjointness has another source: O(log k) different hard distributions, and the bound on the
  star they start from [R: CR, Section 3.2.1].
* Median type (demand n min(|S|, |K \ S|)). [P] t_e = 1/h(G) on every link is feasible, h the
  edge expansion, so LP_MDN <= |E| / h(G); on bounded-degree expanders this is O(k) while the
  median is of order k log k. So CR's Theorem 7 is tight there and no family of cuts does better,
  as CRR say. Small cases [C]: cut LP = median on C6, the cube, K4, Petersen, the 3x3 grid;
  3/2 against 2 on C3, 21/2 against 12 on C7, 10/3 against 4 on K5, 27/5 against 7 on K_{3,3}.
* Pair type (independent two-terminal problems). Cut bound against routing is the multiflow
  question itself: K_{2,3} with four pairs gives 6 against 8 [C]. The cost lies between them and is
  an undirected network coding question, outside this note.

## 6. Comparison with multicommodity flow

* Same dual object: a cut metric below the price (1.4).
* Trees: for flows the cut condition is trivially sufficient. For Steiner-type functions trees are
  exact (Theorem D). For arbitrary f on a tree, exactness needs one protocol that is two-party
  optimal across every link at once; no counterexample among the 256 one-bit functions on the
  path and the star (totals up to 5) [C], no proof [?]. In arc coordinates it already fails with
  two terminals and one relay (remark after Theorem B). Kowshik and Kumar (arXiv:1105.0240)
  treat trees in an amortised model (abstract only).
* Okamura-Seymour: fails for function computation already on the triangle (Corollary G). The
  class that survives for XOR is "no terminal-K3 minor", against "no terminal-K_{2,3} minor" for
  flows. The reason is that one function ties three or more terminals at once.
* With relays the cost of XOR can be below n ST: directed cuts then describe the amortised region
  exactly, via multicast network codes run backwards, and the price is the bidirected cut
  relaxation [M; not checked here].

## 7. Limits

* Static protocols only. For adaptive protocols the traffic depends on the input. If t_e means
  the largest traffic over inputs (capacity to be bought), section 1 and the constraint (U), with
  the adaptive two-party complexity in place of D_S, should keep their meaning, provided the
  model lets every node tell from what it has received when a link carries a bit; I did not
  write this out [?]. If the cost is the worst case of the total, cut bounds no longer add up,
  even for two terminals on a path: Kushilevitz, Linial, Ostrovsky give f with total about
  0.75 k D(f) on k links, and Dietzfelbinger proves at least 0.146 k D(f) for every f [R: abstract of ECCC TR96-063
  only; the factor k in the first bound is my reading]. CRR and CR work with randomized protocols
  and use one hard distribution for all cuts, so that expected traffic adds up over cuts
  [R: CR, Section 3.1, for the method; the connection is my reading].
* Nothing here is randomized or distributional; the logarithm statement for median-type functions
  is about the LP, not about the true cost.
* Enumerations: Boolean-valued functions only for the "no smaller example" claim, unit prices,
  triangle only, budgets as stated. The SAT cross-check of the engine is on samples.
* Theorem D is about XOR-like functions; for equality the right graph class is unknown (AES).
* Disjointness on the triangle: between n log2(3) (2.2 with a fooling set of 3^n inputs, [P]) and
  2n; not determined. Every cut demands at most n (one side sends its set, or the AND of its
  sets), so the lower bound already exceeds the cut bound 3n/2, by the factor
  log2(3)/1.5 = 1.06 [P].
* Tree packing, Edmonds' theorem, the removal lemma and the network-coding statement are quoted
  from memory.

## 8. Searches run (nothing below is claimed new beyond "not found in these")

1. Follow-ups to AES; value of f(Petersen): none found.
2. "function computation network rate region cut-set bound tree": Kowshik, Kumar arXiv:1105.0240.
3. "cut condition sufficient multiflow terminal minor": Naves, Shepherd arXiv:1807.07331.
4. "undirected cut relaxation Steiner tree integral characterization blocks terminals": no
   statement of Theorem D found; it is elementary and may be folklore.
5. "2-edge-connected spanning multigraph polyhedron series-parallel": Cornuejols, Fonlupt, Naddef
   1985 (title only).
6. "partition arguments multiparty communication complexity": Draisma, Kushilevitz, Weinreb
   arXiv:0909.5684.
7. "sum network / XOR / spanning tree packing / communication complexity topology exact":
   no statement of Theorem C found.
8. "linear array conjecture communication complexity": KLO; Dietzfelbinger ECCC TR96-063.
9. "three-party equality triangle Ruzsa-Szemeredi additive term": AES; nothing on the
   additive term.
10. Liang, Vaidya arXiv:1010.5497 (read in full).
11. Referee, 3 December: abstracts of arXiv:1807.07331 and arXiv:1605.01658 re-read. They confirm
    "cut-sufficient iff terminal-K_{2,3} free" and kn/2 + o(n) on Hamiltonian graphs.

## 9. What `check.py` verifies

Default run (about 25 s, ends with `ALL PASS`): the one-bit enumerations on path, star and
triangle, under (D) and (U), with the counts 448 and 218 of section 4; agreement of the search
engine with the SAT encoding on 30 random cases and on the AND example; the 2-bit table with a
SAT confirmation for XOR; all Boolean functions on shapes (2,2,2), (3,2,2), (4,2,2); index-XOR
by search and by SAT over the 72 three-slot sequences that end at the output node (a last slot
elsewhere is useless to it); the equality region for n <= 3 and the zero-sum minima for n <= 8;
the arc-coordinate example after Theorem B (search and SAT); tree packing by brute force;
Theorem D on 620 pairs with explicit certificates on both sides; vertices of the cut polyhedron
of K_3, K_4 and the prism instance; the LP values of section 5; Proposition F(d) for m <= 4 and
the Liang-Vaidya table.
`--full` (about 2 minutes in all, under 0.6 GB resident): adds shape (3,3,2) with output at a
ternary node (262144 functions), SAT over all 216 sequences for index-XOR, the SAT refutation for
zero-sum with n = 3, uniqueness of the arc-coordinate example among totals up to 5, and K_5.
Not checked by the script: the proofs marked [P], and statements marked [R] or [M].

## 10. Referee notes (3 December, second agent)

Every [P] proof in sections 1-7 was read and found correct; every [C] number was compared
with the script's output (default and `--full`). Changes: the open question after Theorem B is
answered (negatively, in arc coordinates); "no gap at any price" for one-bit inputs on the
triangle with one output now has a proof for all totals, not only within the search budget;
Proposition F(d) is proved for every m (it was computed for m <= 4) and its relation to the cut
bound stated; Corollary G is extended from the triangle to every graph with a terminal-K3 minor,
which the claim "no exact theorem beyond that" in S2 needs; the "any output convention" wording
of S3 is narrowed to what was enumerated; the adaptive-protocol remark of section 7 is marked
open; the disjointness bound of section 7 is compared with the cut bound. No claim was retracted.

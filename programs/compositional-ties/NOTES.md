# When does "the set of all optimal answers" compose?

25 November 2026, corrected after review 26 November (§7a). Seed: "Rational Owned Choice" (`~/workspace/KFOL/overleaf`), whose first
observation is that the set of winners over all subgame-perfect equilibria of a win/lose game
tree is computed bottom-up by a one-line rule, while refinements are not. Same shape: Fitch's
rule in phylogenetics. This note treats the question as one about tree algebras.

Tags: **[proved]** proof given here · **[verified, range]** exhaustive machine check on the stated
range · **[data]** computed, no proof and no exhaustive range · **[known, ref]** in the literature ·
**[open]**. Nothing here is claimed to be new; "not found" means the searches of §6 found nothing.
Every script named is in this folder; run with `/home/ubuntu/workspace/fresh/.venv/bin/python X.py`.

## 0. Results at a glance

| question | answer | status |
|---|---|---|
| Minimal statistic for weighted parsimony (binary trees, cost matrix c) | a quotient of the *relaxed slack* `u_t = M v_t − min`, not the cost vector mod constant; finite for commensurable costs, infinite for k=2 with irrational cost ratio | proved (P1, P2) |
| Is the relaxed slack exactly minimal? | yes for all 2820 k=3 matrices with entries 1..4 that satisfy the triangle inequality; can be coarser without it | verified (P6) |
| When does the bare set of optimal root states compose? | sufficient: *sharpness* / optimum-supportedness (P3). Holds for tree metrics (algebra of paths), complete graphs (Fitch), l1-products of these. k=2 (zero diagonal, positive costs): iff the two costs are equal | proved (P2–P4) |
| Classification beyond that | finite-range data only: k=3 with costs ≤ 3 (≤ 6 if symmetric): iff unit or collinear; graph metrics: 1, 2, 6, 15, 57, 223 graphs on 2..7 vertices | verified on the stated ranges (P5), no general theorem |
| General criterion | tie sets compose if every state's optimum is reached through optimal child states (C2); in particular for integer weight tables that are unit-Lipschitz in the child states (C3). Not necessary in general (maximum independent set). Slack clamped at a positive bound ≥ the swing is a finite homomorphic statistic for complete integer tables (C1) | proved |
| SPE outcome sets, arbitrary payoffs | compose: `S *_r T = {x∈S : u_r(x) ≥ min u_r(T)} ∪ {y∈T : u_r(y) ≥ min u_r(S)}` | proved (G1) |
| Nash winners, one-winner payoffs | equal the SPE winners for every finite tree and every K | proved + verified (G3) |
| Trembling-hand perfect outcomes (pure, agent form) | not compositional alone; minimal statistic = (outcome set T, leaf set L); index exactly 3^K − 2^K for every K ≥ 3 | proved (G4; minimality proof due to the Codex review); closure check K = 3, 4, 5 |
| Pure SPE in weakly undominated strategies (normal form) | K=3: same outcome sets and same 19 classes as trembling-hand; K=4..6: agreement on random trees only; general K open | verified at K=3, data beyond (G5); the recursion is proved only in outline |
| Further instance | maximum independent sets on rooted trees: 3-element algebra {all, some, none}; maximum matchings: the win/lose rule of a token game | proved (I1, I2); known in other language |

## 1. Framework

A *tree algebra* has constructors (constants and operations); terms are trees. An *observation*
is a map Obs from terms to a set. Obs is *compositional* iff its kernel is a congruence. The
*syntactic congruence* of Obs is `t ≡ t'` iff `Obs(C[t]) = Obs(C[t'])` for every one-hole context C;
it is the coarsest congruence refining ker Obs, and its quotient is the minimal compositional
statistic refining Obs (Myhill–Nerode for trees) [known].

Method used throughout [proved, elementary]: if `h` is a homomorphism from terms onto a *finite*
algebra H and Obs factors through h, then the syntactic congruence of Obs is the pullback of the
coarsest congruence on the reachable part of H refining Obs, which Moore partition refinement
computes exactly. `alg.py` implements reachable closure (with a witness term per state), Moore
refinement, and the direct test "is ker Obs a congruence" with an explicit witness. So each
result below has two parts: a finite homomorphic statistic (proved by hand), and its exact
minimisation (computed).

## 2. Weighted parsimony

States X, |X| = k. Cost `c(i,j) ≥ 0` for an edge from parent state i to child state j.
Terms: rooted binary trees with leaves labelled by states. `v_a = 0 at a, ∞ elsewhere`;
`v_{N(t1,t2)} = M v_{t1} + M v_{t2}` with `(M v)(i) = min_j c(i,j) + v(j)` (Sankoff). Write
`m_t = min v_t`, slack `Δ_t = v_t − m_t`, tie set `A_t = argmin v_t = Obs(t)`, and the
**relaxed slack** `u_t = M v_t − min(M v_t)`.

**P1 [proved].** `σ(t) = (A_t, u_t)` is a homomorphism: `Δ_{N(t1,t2)} = norm(u_{t1} + u_{t2})`,
and `(A, u)` of a vector is a function of its slack. Moreover `(M v)(i) − min v ∈ [min_j c(i,j),
max_j c(i,j)]` (upper bound: use an optimal j; lower bound: `Δ ≥ 0`). Hence if all costs are
multiples of g, `u_t` takes at most `(C/g + 1)^k` values, C the largest cost: **for every rational
cost matrix the set of optimal root states is a recognisable tree function**, and the minimal
statistic is a quotient of σ. The cost vector modulo an additive constant is also a finite
homomorphic statistic, but it is *not* minimal: with unit costs, k = 2, the leaf `0`, `N(0,0)` and
`N(0,N(0,1))` have slack (0,∞), (0,2), (0,1) and the same σ = ({0}, (0,1)).

**P2 [proved; verified p ≤ q ≤ 7 in `checks.py` (b)].** k = 2, **zero diagonal `c(1,1) = c(2,2) = 0`
and positive off-diagonal costs** `c(1,2) = a > 0`, `c(2,1) = b > 0` (both hypotheses are needed: with
a = 0 the leaf 2 has z = 0 but tie set {2}; with a nonzero diagonal the leaf values of z change). Put
`z_t = u_t(2) − u_t(1)`. Then `z_leaf1 = b`, `z_leaf2 = −a`, `z_{N(t,t')} = clamp(z_t + z_{t'}, −a, b)`
and `A_t = sign z_t`. Reachable values are exactly the `mb − na` (m, n ≥ 0, not both 0) in [−a, b]
(add leaves one at a time, a `b` when the running value is ≤ 0, an `a` otherwise). Any two
reachable values are separated by a context (subtract a's until one is ≤ a, then add a reachable
value in the gap). So: if `a = pg, b = qg` with p, q coprime the syntactic congruence has exactly
**p + q + 1** classes (the clamped integers −p..q); the bare set {1}, {1,2}, {2} suffices iff a = b;
if a/b is irrational the index is **infinite**.

**P3 [proved]. Sharpness suffices.** Say t is *optimum-supported* if for every i the minimum in
`(M v_t)(i)` is attained at some `j ∈ A_t`. If every tree is, then `u_t = norm(c(·, A_t))` with
`c(i,S) = min_{j∈S} c(i,j)`, so `Δ_{N(t1,t2)}` is a function of `(A_{t1}, A_{t2})` and the bare
set composes with rule `S∘T = argmin_i [c(i,S) + c(i,T)]`. For a metric d this condition reads
`Δ_t(y) ≥ d(y, A_t)` for all y ("the cost grows at least as fast as the distance from the
optimum"): indeed `min_j d(i,j) + Δ(j) = d(i,A)` for all i iff `Δ(y) ≥ max_i [d(i,A) − d(i,y)] = d(y,A)`.

**P4 [proved]. Families where it holds.**
- *Complete graph (unit costs).* Slacks are integers, nonzero slack ≥ 1 = d(y,A). Rule:
  S∩T if nonempty else S∪T (Fitch) [known].
- *Tree metrics* (states = all vertices of a tree with positive edge lengths). Reachable tie sets
  are exactly the **paths** of the tree; `P∘Q = P∩Q` if nonempty, else the path joining them.
  Proof: for subtrees S, T with common points, `d(y, S∩T) = max(d(y,S), d(y,T)) ≤ d(y,S)+d(y,T)`
  (the gates of y in S and T lie on the path from y to S∩T and the farther one is in both). For
  disjoint S, T with closest points p, q and bridge P, `d(y,S)+d(y,T) − d(p,q) ≥ d(y,P)`, with
  equality to 0 exactly on P. Paths are closed under both cases. For a path with unit edges this
  is Farris's interval rule for Wagner parsimony [known]. Checked on 60 random weighted trees
  (`checks.py` (c)): n + C(n,2) classes.
- *l1-products.* If `c = c1 ⊕ c2` on X1 × X2 then `v_t = v¹_t ⊕ v²_t`, so tie sets are products
  and the bare set composes for the product iff it does for both factors. Hence Hamming graphs,
  grids, hypercubes.

**P5 [verified, ranges below]. Classification data** (`matrices.py`, `graphs.py`, `graphs_fast.py`).
Every statement in this item is an exhaustive check on the stated finite range and nothing more;
none of the "iff" or "every" statements is proved beyond it. (The unrestricted results are P2–P4.)
- k = 3, off-diagonal costs in 1..3 (all 136 matrices up to relabelling, gcd 1) and symmetric with
  costs in 1..6 (42): within these ranges the bare set composes iff the matrix is the unit metric or a *collinear*
  metric `d(1,3) = d(1,2) + d(2,3)` (3 resp. 7 matrices). No asymmetric matrix in the range qualifies.
- k = 4, symmetric, costs 1..4 (264 matrices): 17 qualify — weighted trees, the unit metric,
  rectangles (l1-products of two edges), an equilateral triangle with a pendant edge, and
  K4 minus an edge (`out/out_matrices_k4_sym4.txt`).
- Path metrics of connected graphs on n = 2..7 vertices: 1, 2, 6, 15, 57, 223 graphs qualify (of
  1, 2, 6, 21, 112, 853). Among these graphs (the atlas through 7 vertices): every quasi-median
  graph qualifies; every qualifying graph is weakly
  modular; neither inclusion is an equality (K4 − e qualifies; K_{2,3} is weakly modular and
  fails). The class is not closed under induced subgraphs: the triangular prism qualifies, the
  house (prism minus a vertex) does not; the 6-wheel qualifies, C6 does not. Induced-minimal
  failures found: C5, house, K_{2,3}, the 4-wheel, the 4-wheel minus a spoke, K5 − e, C6, C7
  (K_{1,1,3} qualifies).
- In **every** matrix above and every graph above with n ≤ 6 (the 7-vertex graphs were only
  tested for compositionality), "bare set composes" ⇔ optimum-supported ⇔
  "u_t is a function of A_t". Whether this equivalence holds for all finite cost matrices is [open].

**P6 [verified, k = 3, costs 1..4, all 4096 matrices; `matrices_minimality.py`].** When c satisfies
the triangle inequality (2820 matrices, symmetric or not) the syntactic congruence is exactly
equality of `(A_t, u_t)`: the relaxed slack is the minimal statistic. Without the triangle
inequality it is strictly coarser in 93 cases (e.g. rows (0,1,1),(1,0,1),(1,4,0): 10 values, 9
classes). Largest index seen: 113 for the symmetric costs (5,6,6); 319 for k = 4, costs (3,4,4,4,4,4).

**P7 [proved]. The signature matters.** If internal vertices are built by adding one child at a
time (`graft`), a star with m leaves 0 and n leaves 1 is a majority vote and the syntactic
congruence is infinite already for unit costs (`treedp.py`, last block). With one constructor per
arity, P1 still applies.

**Explicit counterexamples [verified by exhaustive search over all internal labelings,
`checks.py` (e)].** Transition/transversion costs 1:2 on (A,G,C,T) = (0,1,2,3): the leaf `0` and
`N(N(3,0),N(2,0))` both have optimal root set {0}, but `N(0,2)` has {0,2} and
`N(N(N(3,0),N(2,0)),2)` has {2}; 15 sets, 33 classes. k = 2 with costs 1, 2: `0` and `N(1,0)` both
give {0}; adding leaf 1 gives {0} resp. {0,1}; 4 classes. C5 (51 classes), K_{2,3} (21), K5 − e (33):
terms in `out/out_checks.txt`.

## 3. A general criterion

Setting: a *tropical tree DP* (weighted tree automaton over (ℤ∪{∞}, min, +)). Finite state set Q;
each constructor f of arity n has a weight table `w_f(q; q_1..q_n)`; `v_{f(t_1..t_n)}(q) =
min_{q_1..q_n} w_f(q; q⃗) + Σ_j v_{t_j}(q_j)`. Slack `Δ_t = v_t − min v_t`, tie set `A_t = Δ_t^{-1}(0)`.

**C0 [proved, immediate].** Δ is a homomorphism (constructors commute with adding constants).
A ties-only rule exists iff, for reachable slacks, the zero set of `f(Δ_1..Δ_n)` depends only on
the zero sets of the Δ_j; this is the definition, and changing one argument at a time suffices.

**C1 [proved]. Clamped slack; finite index.** Suppose every table is finite and changing one child
state changes a weight by at most B, where **B ≥ 1** (if the swing is 0 take B = 1: with B = 0
every slack clamps to the zero vector and the tie set can no longer be read off). Then `f(Δ⃗) = f(min(Δ⃗, B))`: a child state with slack > B
can be replaced by an optimal one at extra weight ≤ B. So `min(Δ_t, B)` is a homomorphism into
`{0..B}^Q` and every observation of the tie set has a finite syntactic congruence. For tables with
∞ entries the index can be infinite: P7, and minimum independent dominating set (index grows
with the clamp: 7, 9, 11, 15 at clamps 2, 3, 4, 6 [data]). (Precedent: "finite integer index",
"g-confined tables", §6.)

**C2 [proved]. Optimum-supported ⇒ ties compose, by the Boolean run.** Call f
*optimum-supported* at `(v_1..v_n)` if for every q the minimum defining `f(v⃗)(q)` is attained
with all `q_j ∈ A_j`; equivalently `Σ_j Δ_j(q_j) ≥ w_f^♭(q; A⃗) − w_f(q; q⃗)` for all q, q⃗, where
`w_f^♭(q; S⃗) = min_{q_j∈S_j} w_f(q; q⃗)`: *using a suboptimal sub-solution never saves more than
it costs*. If this holds at all reachable arguments, then `f(v⃗) = Σ m_j + w_f^♭(·; A⃗)`, so
`A_{f(t⃗)} = argmin_q w_f^♭(q; A_{t_1}..A_{t_n})`: the tie-set algebra is the same DP run on
indicator vectors. Conversely optimum-supportedness at an argument is *equivalent* to the
**unnormalised** identity `f(v⃗) − Σ m_j = w_f^♭(·; A⃗)` (≤ always holds). Equality of the normalised
slacks alone is strictly weaker: unary f with `w(q;0) = 2, w(q;1) = 0` for both parent states and
child slack (0,1) gives (1,1), the Boolean run gives (2,2), both normalise to (0,0), and neither
parent optimum uses the optimal child state (example from the review). This strengthens Bellman's principle:
Bellman says an optimal solution with root state q uses sub-solutions optimal *for their own
root state*; here the root state of each sub-solution may also be taken globally optimal.

**C3 [proved; checked on 300 random tables, `checks.py` (d)]. Unit-Lipschitz tables.** If weights
are integers and `w_f(q; q⃗)` changes by at most 1 when one child state changes, C2 holds at *all*
integer arguments: `Σ_j Δ_j(q_j) ≥ #{j : q_j ∉ A_j} ≥ w^♭ − w`. This is the precise form of "all
cost differences that matter are 0 or 1": gap (smallest nonzero slack) ≥ swing (largest saving
from a suboptimal child). Fitch is the case `w = [q≠q_1] + [q≠q_2]`. On strings it gives the
greedy rule for "fewest switches through a sequence of allowed sets": `S' = S∩A` if nonempty,
else A. With swing 2 it fails generically (263 of 300 random 3-state tables, `checks.py` (d')).

**C4. Boundary.**
- Not necessary [proved]: maximum independent set on trees (§5) composes on tie sets, yet at an
  edge the root state "in" needs the child's non-optimal state "out". What saves it is that the
  slack that matters is *determined by* the tie set (it is exactly 1) — the general sufficient
  condition is "each constructor reads its arguments only through a relaxation of the slack, and
  on reachable values that relaxation is a function of the tie set"; P3 and I1 are its two modes.
- Necessary within finite-cost Sankoff algebras in all cases checked (P5) [verified]; [open] in general.
- Costs {1,2}, asymmetric costs, non-tree-like metrics, irrational ratios, a graft signature,
  vertex weights {1,2} for independent sets (4 classes instead of 3): all break it (P2, P5, P7, §5).

**C5. Relation to known notions.**
- *Abstract interpretation.* The tie-set map is an abstraction; "compositional" is (forward)
  completeness of the partition, and the syntactic congruence is its complete shell; Moore /
  Paige–Tarjan refinement computes it (Ranzato–Tapparo [known, §6]). C2 names the abstract
  operation: the best one is the concrete DP over the Boolean sub-semiring {0, ∞}.
- *Algebraic dynamic programming.* Bellman's principle there is monotonicity of the scoring
  algebra, with strictness needed for co-optimal enumeration (Steffen–Giegerich [known, §6]).
  That keeps scores. The question here is when the score can be dropped; no statement found.
- *k-best / derivation-forest semirings* keep the cost and are always compositional; the tie set
  is their image under forgetting the cost, and C0–C2 say when that image is a quotient algebra.
- *Tree automata.* P1 and C1 say the tie-set function is recognisable; the minimal statistic is
  the minimal deterministic bottom-up automaton with output.

## 4. Games

Trees: leaf = outcome; node `G *_r H` owned by player r. Profiles choose at every node.

**G1 [proved; checked on 4000 random games, `ranked.py`]. SPE outcome sets compose for arbitrary
payoffs.** Let outcomes lie in a finite set O with utilities u_r. By the one-deviation principle
[known] a profile is an SPE iff its restrictions to both subtrees are SPE and the owner's choice
is optimal against their two outcomes. The two sub-profiles are chosen independently, so
`O(G *_r H) = {x∈O(G) : ∃y∈O(H), u_r(x) ≥ u_r(y)} ∪ (sym) = {x∈O(G) : u_r(x) ≥ min u_r(O(H))} ∪ (sym)`.
With one-winner payoffs this is owned choice. The structural reason differs from §3: optimality
is *local* (each choice is judged on the selected outcomes of the children only), so the set of
outcomes is the powerset lift of a multi-valued algebra, which is always a homomorphism. (Bolt,
Hedges and Zahn state that no non-deterministic *selection function* computes all SPE plays
[§6, abstract only]; that concerns a different compositional interface.)

**G2 [verified by closure, `ranked.py`]. Coarser observations do not compose.**
| game class | outcome sets reachable | observation | classes |
|---|---|---|---|
| 3 players, leaves = strict rankings (6) | 63 of 63 | possible first-place players | 63 (nothing can be forgotten) |
| same | | possible ranks of player 0 | 63 |
| 3 players, leaves = nonempty winner sets (shared wins, 7) | 121 of 127 | players who win in some SPE | 42 |
| 2 players, payoffs in {0,1,2}² (9) | 352 of 511 | SPE payoffs of player 0 | 202 |
| 2 players, zero-sum win/draw/loss | 3 singletons | — | 3 |

**G3 [proved; verified on all trees with ≤ 5 leaves for K = 2, 3 and ≤ 4 leaves for K = 4,
`games.py check`]. Nash winners = SPE winners (one-winner payoffs, any K, any tree).**
For a profile σ let D(σ) be the set of players who can reach one of their own leaves by changing
only their own choices; σ is Nash iff D(σ) = {winner}. At a node of r where σ goes left,
`D(σ) = D(σ_G) ∪ (D(σ_H) ∩ {r})`. So the Nash winners coming from the left are the Nash winners w
of G with w = r, or such that H has a profile against which r cannot win, i.e. r cannot force a
win in H (determinacy of r against the rest). *Lemma: r forces a win in H iff SPE(H) = {r}.*
Induction with the owned-choice rule: at a leaf both say the leaf is r's; at a node of r,
`S *_r T = {r}` iff S = {r} or T = {r}; at a node of s ≠ r, `S *_s T = {r}` iff S = T = {r} (if either
is {s} the value is {s}, otherwise it is S ∪ T). This is the forcing recursion of r against the
others acting as one coalition. Now induct on the tree with hypothesis Nash = SPE on subtrees:
Nash(H) = {r} iff SPE(H) = {r} iff r forces H, so the Nash sets satisfy
the owned-choice recursion with the same leaves, hence equal the SPE sets. The seed paper proves this when no owner
repeats on a play and leaves the general case unstated; a statement in the literature was not
found. Consequence: for Nash the syntactic congruence is the winner algebra itself (2^K − 1
classes for K ≥ 3, 2 for K = 2).

**G4. Trembling-hand perfection (pure profiles, agent form; one-winner payoffs).**
*Characterisation [proved; the constructive half machine-checked by exact rational tremble
certificates for every qualifying profile of every tree with ≤ 4 leaves, K ≤ 4].* Let L(G) be the
set of players owning a leaf of G. A pure profile is a limit of completely mixed profiles against
which every prescribed choice is a best reply iff at every node (owner r, chosen child A with
selected outcome x_A, other child B with x_B): `x_A = r ≠ x_B`; or `x_A ≠ r ≠ x_B` and (r ∈ L(A)
or r ∉ L(B)); or `x_A = r = x_B` and (L(A) = {r} or L(B) ≠ {r}). Necessity: otherwise the win
probabilities are ordered the wrong way for all trembles near the profile (0 against positive,
or below 1 against 1). Sufficiency: the trembles of A and of B are disjoint, so one side can be
reparametrised to tend to 0 faster; induct on the tree.
*Statistic [proved].* `(T(G), L(G))`, T the set of perfect outcomes, is a homomorphism.
*Minimality [proved for every K ≥ 3; proof supplied by the Codex review, checked here line by line
against the node rule; closure check for K = 3, 4, 5 in `games_nerode.py`].* Every pair ∅ ≠ T ⊆ L
is realised and no two are equivalent, so the syntactic congruence has exactly **3^K − 2^K**
classes (19, 65, 211, ...) against 2^K − 1 observations.
(1) *(T, T), T proper.* Fold the leaves of T under an owner r ∉ T: all outcomes differ from r and
r has no leaf on either side, so every choice is allowed.
(2) *(I, I), I the full player set.* Fix r, a ≠ r and put S1 = I∖{a}, S2 = {r, a}: both are proper
(K ≥ 3), contain r and another player. Join trees for (S1, S1) and (S2, S2) at a node of r. An
r-outcome is kept against a non-r outcome of the other side; a non-r outcome is kept against a
non-r outcome of the other side because its own side has an r-leaf.
(3) *Adding z ∉ L.* Join the tree with the leaf z at a node of some t ∈ T. Every outcome of T
survives (outcome t against z; any other because the tree has a t-leaf). The leaf z is never
chosen: against outcome t it loses outright, against any other outcome the owner t has no leaf
at z but has one in the tree. This gives (T, L ∪ {z}), hence every pair.
(4) *Separation.* Different T: the observation. Same T, L1 ≠ L2: take r ∈ L1 △ L2 (so r ∉ T),
t ∈ T, s ∉ {t, r}. The context `(X *_t t) *_r s` first turns (T, L_i) into ({t}, L_i) (the leaf t is
always allowed and no other outcome is), then keeps t (r has no leaf at s) and keeps s exactly
when r ∉ L_i. So the two states give {t} and {t, s}.
The premise is the pure agent-form characterisation above; nothing is claimed for mixed or
normal-form perfection. For K = 2 there are 2 classes [verified by closure]. Smallest witness
(K = 3): leaf `1` and `1 *_1 0` both have T = {1}, but under `· *_0 2` they give {1,2} and {1} —
the seed paper's example.

**G5. Pure SPE in weakly undominated strategies (normal-form weak domination; G4 by contrast is
agent-form perfection).** *Recursion [proved in outline only,
validated against normal-form brute force on the same trees as G3].* A strategy of r at its own
node going left is undominated iff its left part is undominated in G, not (r ∉ L(G) and r ∈ L(H)),
and not (r forces H but not G); at another player's node iff both parts are. So
`(Ω(G), L(G))`, with Ω the set of pairs (outcome, set of players whose strategy is undominated)
over SPE profiles, is a finite homomorphic statistic. *Result [verified].* For K = 3 the syntactic
congruence has 19 classes and is again equality of (T, L); the admissible outcome set **equals**
the trembling-hand set on all 115 reachable states of the product algebra (`games_adm.py`,
`games_adm_vs_thp.py`). For K = 4, 5, 6 the two sets agree on 124036 + 46380 + 55774 trees
(`games_adm_vs_thp_random.py`) [data]; equality for all K is [open], and so is the statement that
the leaf set is all the extra information admissible SPE needs when K ≥ 4.

So the syntactic congruence is finite for both refinements (each has a finite homomorphic
statistic). The missing information is exactly one set, who owns a leaf, for trembling-hand
perfection at every K ≥ 3 [proved] and for admissible SPE at K = 3 [verified].

## 5. A further instance: independent sets and matchings on rooted trees

Signature: a single vertex `•` and `graft(t, s)` (attach the root of s as a new child of the root
of t). Observation: the set of optimal root states.

**I1 [proved; DP validated against exhaustive search on 300 random trees; closure in
`treedp.py`]. Maximum independent set.** Let a, b be the largest independent sets with / without
the root and δ = a − b. Then δ(•) = 1 and `δ(graft(t,s)) = δ(t) − max(δ(s), 0)`. Hence δ ≤ 1
always, `max(δ(s),0) = 1` iff the root of s is in *every* maximum independent set of s, and the
class of δ in {1, 0, negative} = {**all**, **some**, **none**} composes:

| host \ new child | all | some | none |
|---|---|---|---|
| all | some | all | all |
| some | none | some | some |
| none | none | none | none |

In words: a root is in all maximum independent sets of its subtree iff no child is, in some but
not all iff exactly one child is, in none iff at least two are. The syntactic congruence is this
3-element algebra, a saturating down-counter. Structural reason: the only slack a parent ever
reads is that of a child whose optimum is "in", and that slack is exactly 1. It is *not*
optimum-supported (C4). With vertex weights {1,2} or {2,3} the tie set no longer composes (4
resp. 5 classes).

**I2 [proved; same checks]. Maximum matching.** With e = (best matching covering the root) − (best
matching missing it) ∈ {−∞, 0, 1}: `e(graft(t,s)) = 1` if the root of s can be missed by a maximum
matching of s, else `max(e(t), 0)`. The tie set composes (3 classes). The Boolean quotient
"missable" obeys: *missable iff no child is missable* — the losing-position rule of the game in
which a token is moved from a vertex to a child and the player who cannot move loses. This is the
tree case of: the first player wins undirected vertex geography iff every maximum matching covers
the start vertex [known, Fraenkel–Scheinerman–Ullman]. So one tie-set algebra *is* a game algebra.

**I3 [known, §6].** The three-valued labelling of I1 is the fixed point of *warning propagation*
for vertex cover (Weigt–Zhou): a binary message "this child is never covered", and a vertex is
never / sometimes / always covered with 0 / 1 / ≥ 2 incoming warnings.

**I4 [data, `out/out_treedp.txt`]. Other tree problems, same signature.**
| problem | observations | syntactic classes | tie set composes |
|---|---|---|---|
| maximum independent set | 3 | 3 | yes |
| maximum matching | 3 | 3 | yes |
| minimum dominating set (root in / not in) | 3 | 5 (stable for clamps 2..6) | no |
| minimum independent dominating set | 3 | ≥ 15, growing with the clamp | no; apparently infinite |
| max-weight independent set, weights {1,2} / {2,3} | 3 | 4 / 5 | no |

## 6. Literature (searched 25 November 2026; access level in brackets)

Opened = primary text read by the search agent; abstract = abstract or catalogue entry only.
- **Step matrices for which a Fitch-like set rule is exact: not found.** Sankoff parsimony as a
  finite tree automaton: not found. (Queries: "generalized Fitch algorithm step matrix", "Sankoff
  parsimony tree automaton / recognizable", "parsimony median graphs Fitch", "bounded differences
  Sankoff", "MPR sets weighted parsimony".)
- Erdős, Székely, Math. Programming 65 (1994) [opened] https://www.renyi.hu/~elp/Multi/ErdosSzekely-MP94.pdf —
  penalty-vector DP for arbitrary weights; a set-based version only for colour-independent weights.
- Clemente et al. 2009 [opened] https://pmc.ncbi.nlm.nih.gov/articles/PMC2677398/ — Sankoff speed-ups
  for ultrametric/additive matrices; says no correct reduction of the number of states is known.
- Swofford, Maddison 1987 [abstract] https://portal.mardi4nfdi.de/wiki/Item:Q1121196 — correctness of
  Farris's interval algorithm. Hanazawa, Narushima, Minaka 1995 [abstract]
  https://portal.mardi4nfdi.de/wiki/Item:Q1842656 — median-interval recursion, all reconstructions.
- Bandelt, Chepoi, "Graphs with connected medians" [abstract]
  https://epubs.siam.org/doi/10.1137/S089548019936360X — graphs where local medians are global;
  related to P3–P5, link not established.
- Bodlaender, van Antwerpen-de Fluiter, finite integer index, as presented in
  https://ar5iv.labs.arxiv.org/html/1312.6585 [opened] — tables up to an additive constant with
  bounded spread are finitely many. Closest precedent for P1 / C1.
- Hekstra 1989, bounded metric differences in Viterbi decoders [abstract, no URL opened].
- Steffen, Giegerich, BMC Bioinformatics 2005 [opened] https://pmc.ncbi.nlm.nih.gov/articles/PMC1261154 —
  Bellman's principle = monotonicity; strictness for co-optimal candidates. **A criterion of the
  form C2 ("argmin sets compose iff ..."): not found.**
- Borchardt, DLT 2003 [abstract] https://link.springer.com/doi/10.1007/3-540-45007-6_11 — Myhill–Nerode
  for weighted tree automata over semifields (tree series; our observation is finite-valued).
- Ranzato, Tapparo [opened] https://ar5iv.labs.arxiv.org/html/cs/0612120 — Paige–Tarjan computes an
  abstraction of a forward complete shell. Giacobazzi, Ranzato, Scozzari, JACM 47(2) 2000
  [title only] doi:10.1145/333979.333989.
- Osborne, Rubinstein, ch. 6 (one-deviation property, Kuhn) [secondary]
  https://arielrubinstein.tau.ac.il/econt2/lectures/G06.pdf. Bolt, Hedges, Zahn [abstract]
  https://arxiv.org/abs/1811.06810. Abramsky, Winschel [abstract] https://arxiv.org/abs/1210.4537.
- **Nash winners = SPE winners for one-winner payoffs: not found. Characterisation of pure
  trembling-hand perfect profiles of perfect-information games with ties: not found.**
- Weigt, Zhou, Phys. Rev. E 74, 046110 [opened] https://arxiv.org/abs/cond-mat/0605190 — I3.
  Zito 1991 [secondary] doi:10.1002/jgt.3190150208 — structure of maximum independent sets in trees.
  Fraenkel, Scheinerman, Ullman 1993 [secondary]
  https://www.math.cmu.edu/~af1p/Teaching/Combinatorics/F03/Class32.pdf — I2.
- Lang, Pini, Rossi, Salvagnin, Venable, Walsh, JAAMAS 2012 [opened]
  https://cgi.cse.unsw.edu.au/~tw/lprsvwjaamas12.pdf — possible winners of voting trees computed
  recursively when each candidate appears once; only a superset otherwise.
- Myhill–Nerode for tree automata is classical (e.g. Kozen 1992); cited from memory, not re-fetched.

## 7. Open

1. Is "bare tie set composes ⇔ optimum-supported" true for every finite cost matrix (P5)?
2. Which graphs have compositional tie sets (P5)? Between quasi-median and weakly modular; not
   hereditary. The counts 1, 2, 6, 15, 57, 223 were not looked up.
3. Is the relaxed slack exactly minimal for every integer (quasi-)metric (P6)?
4. THP set = admissible set for all K ≥ 4, and the admissible index for K ≥ 4 (G5). (The THP
   index for all K ≥ 3 is now proved, G4.)
5. Is the index for minimum independent dominating set infinite (I4)?
6. The recursion of G5 is validated by brute force but its proof here is only an outline.
7. The unrestricted form of the k = 3 classification (unit or collinear) is not proved (P5).

## 7a. Corrections after review (26 November 2026)

An independent review (Codex) was checked point by point; all of its points were right.
- **P2** now states its hypotheses: zero diagonal and positive off-diagonal costs. (Weakened.)
- **C2 converse** corrected: optimum-supportedness is equivalent to the *unnormalised* identity
  `f(v⃗) − Σ m_j = w^♭`; equality of normalised slacks is strictly weaker (unary counterexample
  added). (Weakened.)
- **C1** now requires a clamp B ≥ 1. (Weakened.)
- **P5 and the summary table**: the k = 3 "unit or collinear" classification and the graph-class
  inclusions are labelled as exhaustive finite-range data, not theorems; the ⇔ with
  optimum-supportedness was checked for graphs through 6 vertices only. (Weakened.)
- **G3**: the induction behind "r forces a win iff SPE = {r}" is written out. (Gap closed; the
  statement is unchanged.)
- **G5**: equality with the trembling-hand sets is K = 3 only, random data for K = 4..6; the
  closing sentence of §4 no longer claims it for all K. (Weakened.)
- **G4 minimality**: 3^K − 2^K classes is now [proved] for every K ≥ 3, by the realisation and
  separation argument given in the review, verified here against the node rule. (Strengthened;
  credit: Codex review.)

## 8. Files

| file | content |
|---|---|
| `alg.py` | closure, Moore refinement, congruence test with witness |
| `parsimony.py` | Sankoff algebra, statistic σ, exhaustive checker; `out/out_parsimony_demo.txt` |
| `matrices.py`, `matrices_minimality.py` | P5, P6; `out/out_matrices_k23.txt`, `out/out_matrices_k4_sym4.txt` |
| `graphs.py`, `graphs_fast.py` | P5 graph metrics; `out/out_graphs6_full.txt`, `out/out_graphs6.txt`, `out/out_graphs7.txt` |
| `checks.py` | P2, P4, C3, counterexamples; `out/out_checks.txt` |
| `games.py` | brute-force SPE / Nash / THP / admissible and the recursions; `out/out_games_check.txt` (7 min) |
| `games_nerode.py`, `games_adm.py`, `games_adm_vs_thp*.py` | G4, G5; `out_games_*.txt` |
| `ranked.py` | G1, G2; `out/out_ranked.txt` |
| `treedp.py` | §5; `out/out_treedp.txt` |

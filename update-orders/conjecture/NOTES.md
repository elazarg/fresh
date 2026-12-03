# The commutative weighted representation of `HK_Γ` is faithful iff every strong component is a vertex or a cycle

Front: the conjecture of `../NOTES.md`, item 5. Conventions as there: words are schedules applied
left to right, letter `a` recomputes its state from its out-neighbours; `T(w)` is the term tuple;
`M(w) = E_{a_n}⋯E_{a_1}` for `w = a_1…a_n`, where `E_a` is the identity matrix with row `a` replaced
by `Σ_{a→b} w_ab e_b` (one commuting indeterminate per arrow). A **collision** is a pair of words
with `T(u) ≠ T(v)` (so `u ≠ v` in `HK_Γ`, by the term theorem of `../NOTES.md`) and `M(u) = M(v)`.

Tags: **[proved]** written out below · **[proved, computer-assisted]** proof complete except for a
finite exact computation that is named · **[verified, range]** machine-checked only · **[data]** · **[open]**.

Call an oriented graph **good** if every strongly connected component induces a single vertex or a
single directed cycle, **bad** otherwise, and **minimal bad** if it is bad and every vertex-deleted
subgraph is good.

## Result

**Theorem 1 [proved, computer-assisted in two finite steps].** For a finite simple oriented graph
`Γ`, the commutative weighted representation `HK_Γ → Mat_V(Z[w_e])` is injective iff `Γ` is good.

"If" is in `../NOTES.md`. "Only if" is new: every bad graph has a collision, and `collide.py`
constructs one. The two computer steps are (i) the list of minimal bad graphs on 4 and 5 vertices
in which every vertex lies on a directed triangle (exhaustive enumeration of all oriented graphs on
≤ 5 vertices, `minimal_bad.py`, `irreducible.py`) and (ii) three explicit word identities, on the
graphs `T4`, `I5a`, `I5b` below (exact polynomial arithmetic, two independent implementations).
Everything else is proved by hand in this file.

Shape of the proof:

    bad graph  --R1-->  minimal bad induced subgraph H
       H has a vertex v on no triangle, H/v not a cycle   --R3-->   H/v  (bad, one vertex fewer)
       H has a vertex v on no triangle, H/v a cycle        ==>      H = θ(n−2,0,1)         Theorem A
       every vertex of H on a triangle, n ≤ 5              ==>      θ(1,1,1), θ(0,2,2)     Theorem A
                                                                    T4, I5a, I5b           explicit words
       every vertex of H on a triangle, n ≥ 6              ==>      necklace N_k           Theorem B

## 1. Three lemmas

**R1 (induced subgraphs) [proved in `../NOTES.md`].** If `H` is an induced subgraph of `Γ`, a
collision of `H` is a collision of `Γ` (same words).

**R2 (reversal) [proved; not used below].** With `W = (w_ab)` and `K = 1 − W`:
`E_a = 1 − e_a e_aᵀ K`, hence `E_aᵀ = 1 − Kᵀ e_a e_aᵀ = Kᵀ (1 − e_a e_aᵀ Kᵀ) K^{-ᵀ} = Kᵀ E_a^{op} K^{-ᵀ}`,
where `E^{op}` belongs to the opposite graph (`det K` has constant term 1). So
`M_Γ(w)ᵀ = Kᵀ · M_{Γ^op}(reversed w) · K^{-ᵀ}`, and since reversal of words is an anti-isomorphism
`HK_Γ → HK_{Γ^op}`, `Γ` has a collision iff `Γ^op` has one. (Checked on random words in `certify.py`.)
The conjugated representation `d ↦ (1 − K e_a e_aᵀ) d` acts on *defects* `d = −Kx`: firing `a`
records the defect at `a` and passes `w_ea·d_a` to every in-neighbour `e`. This "token" picture is
how the families below were found.

**R3 (contraction) [proved].** Let `v` be a vertex of `Γ` that lies on no directed triangle, `I` its
in-neighbours, `O` its out-neighbours. Let `Γ/v` be `Γ − v` with the arrows `I × O` added (those
already present are kept once). Then `Γ/v` is a simple oriented graph, and every collision of `Γ/v`
gives a collision of `Γ`: replace each letter `u ∈ I` by `v u`, and append a final `v`.

*Proof.* For `u ∈ I`, `w ∈ O`: `u ≠ w` (no 2-cycles), there is no arrow `w → u` (no triangle through
`v`), and `I ∩ O = ∅`, so no loop or 2-cycle is created. Let `φ` be the substitution `u ↦ v u`
(`u ∈ I`), `x ↦ x` otherwise. Define `ι` from terms of `Γ/v` to terms of `Γ` by `ι(X_x) = X_x` and

    ι(N'_x(t_y : x→y in Γ/v)) = N_x(c_y : x→y in Γ),   c_y = ι(t_y) (y ≠ v),   c_v = N_v(ι(t_w) : w ∈ O).

This is well defined because the out-neighbours of `x` in `Γ/v` are those in `Γ` other than `v`,
together with `O` when `x ∈ I`; and `ι` is injective (read the children back). *Claim:* for every word
`w'` over `V∖{v}` and every `x ≠ v`, `T_Γ(φ(w'))_x = ι(T_{Γ/v}(w')_x)`. Induction on `|w'|`: a letter
`x ∉ I` reads only vertices `≠ v`; a letter `u ∈ I` becomes `v u`, where `v` first reads the current
states `ι(t_w)` of `O` (note `v ∉ O`), and then `u` reads `N_v(ι(t_w))` and its other out-neighbours
(`u ∉ O`, so `u`'s own update is the only thing that changed), which is `ι` of the new `Γ/v`-term.
The same induction on matrices gives, for `x ≠ v`: row `x` of `M_Γ(φ(w'))` is `σ(` row `x` of
`M_{Γ/v}(w'))`, with a zero in column `v`, where `σ` is the ring homomorphism
`w'_{xy} ↦ [x→y in Γ]·w_xy + [x ∈ I, y ∈ O]·w_xv w_vy`. After the final letter `v`, row `v` equals
`Σ_{w∈O} w_vw·(row w)`, a function of the other rows, and the coordinates `x ≠ v` of `T` are
unchanged. So if `T'(u') ≠ T'(v')` and `M'(u') = M'(v')` (an identity of polynomials in independent
indeterminates, hence preserved by `σ`), then `φ(u')v`, `φ(v')v` is a collision of `Γ`. ∎

*Remark [proved]: the lemma cannot be pushed through triangles.* The same statement and proof hold
for the *term monoids* of arbitrary digraphs (loops and 2-cycles allowed) and any loopless `v`, but
there the analogue of Theorem 1 is false: for `L_2` (two vertices, arrows `0→0, 0→1, 1→1, 1→0`) the
term monoid is free on `{0,1}` (the last letter of a word is the unique `a` whose state has the
other vertex's current state as a child), and at `λ = 1, α = 2` the matrices are Sanov's
`[[1,2],[0,1]]`, `[[1,0],[2,1]]`, which generate a free group. So `L_2` is "bad" with a faithful
commutative representation. The necklace `N_2` below contracts (in the digraph sense) to `L_2`,
which is why necklaces need their own argument. [data, `loops_remark.py`]: the 2-vertex digraph
`0⇄1` with one loop has a collision of length 6; the necklace of two 2-cycles has none among 41 000
elements.

## 2. Which graphs are left

**Proposition 2 [proved; the list for `n ≤ 5` by exhaustive enumeration].** Let `Γ` be minimal bad.
Then `Γ` is strongly connected and not a cycle, and one of the following holds.

1. Some vertex `v` lies on no triangle and `Γ/v` is bad.
2. `Γ = θ(n−2, 0, 1)`: a directed cycle of length `n−1 ≥ 3` plus a vertex `v` with `u → v → w`
   for one arrow `u → w` of the cycle.
3. Every vertex lies on a triangle, `n ≤ 5`, and `Γ` is one of
   `θ(1,1,1)` (two triangles sharing an arrow), `θ(0,2,2)` (two triangles sharing a vertex),
   `T4` (the strong tournament on 4 vertices),
   `I5a` = `0→1, 0→2, 1→2, 1→3, 2→4, 3→0, 4→1`, `I5b` = `I5a` plus `4→3`.
4. Every vertex lies on a triangle, `n = 3k ≥ 6`, and `Γ` is the **necklace** `N_k`: triangles
   `y_i → m_i → x_i → y_i` (`i ∈ Z/k`) and the `k` arrows `x_i → y_{i+1}`.

*Proof.* A bad component is an induced bad subgraph, so `Γ` is strongly connected; it is not a cycle.

*A vertex `v` on no triangle.* `Γ/v` is strongly connected (replace `u → v → w` by `u → w` in any
walk). If it is not a cycle it is bad: case 1. If it is a cycle, every vertex has in- and out-degree
1 in `Γ/v`; as each `u ∈ I` points to all of `O` there, `|O| = |I| = 1`, say `u → v → w`. If
`u → w` were not an arrow of `Γ`, `Γ` would be `Γ/v` with one arrow subdivided, a cycle. So
`Γ − v = Γ/v` is a cycle through the arrow `u → w`: case 2.

*Every vertex on a triangle.* (a) If two distinct directed cycles share a vertex, the subgraph
induced on their union is strongly connected and not a cycle, hence bad, hence all of `Γ`. So if two
triangles meet, `n ≤ 5`; the minimal bad graphs on 4 and 5 vertices with every vertex on a triangle
are exactly the five listed [verified, exhaustive: `minimal_bad.py 4`, `5`, then `irreducible.py`;
there are 3, 10, 19 minimal bad graphs on 4, 5, 6 vertices, of which 2, 3, 1 have all vertices on
triangles].
(b) Otherwise the triangles are pairwise disjoint and partition `V`, `n = 3k`, `k ≥ 2`. Let `Q` be
the digraph on the triangles (`T → T'` if some arrow goes from `T` to `T'`); it is strongly
connected. Take a shortest cycle `T_1 → … → T_r → T_1` of `Q` (`r ≥ 2`) and *any* arrows
`e_i = (x_i → y_{i+1})` from `T_i` to `T_{i+1}`. With `P_i` the path inside `T_i` from `y_i` to
`x_i`, `C = P_1 e_1 P_2 e_2 … P_r e_r` is a directed cycle that is not a triangle (it would be a
second triangle through `y_1`). By (a) applied to `C` and `T_1`, and to `C` and `T_2`:
`V = V(C) ∪ V(T_1) = V(C) ∪ V(T_2)`, so `V = V(C)`. Hence `r = k` and every `P_i` has length 2,
i.e. `T_i` is `y_i → m_i → x_i → y_i`: `Γ ⊇ N_k`. A further arrow between different triangles
`T_i → T_j` with `j ≠ i+1` would give a cycle of `Q` shorter than `k`; one with `j = i+1` can be used
in place of `e_i` in the argument, which forces its tail to be `x_i` and its head `y_{i+1}`. So
`Γ = N_k`. ∎

(`N_k` is indeed minimal bad: its only cycles are the `k` triangles and the Hamiltonian cycle. In
case 2 with `n ≥ 5` case 1 also applies, to a cycle vertex other than `u, w`; `collide.py` uses that.)

## 3. The collisions

Notation: for a row vector `f`, "row`(x) = f`" refers to the current row of the matrix.

### Theorem A (theta graphs and figure-eights) [proved; verified for `s,p,q ≤ 6`, 171 graphs]

`θ(s,p,q)`: a shared path `c_0 → c_1 → … → c_s =: h` (`s ≥ 0`), an A-branch
`h → a_1 → … → a_p → c_0` and a B-branch `h → b_1 → … → b_q → c_0` (`p, q ≥ 0`, not both 0; cycle
lengths `s+p+1, s+q+1 ≥ 3`). `s = 0` is two cycles sharing the vertex `h`; `p = 0` is a cycle with
a chord. Let `A = a_p … a_1`, `B = b_q … b_1`, `C = c_{s−1} … c_0` (as words). Then

    u = A B h · C A h · C B h · C A B        v = A B h · C B h · C A h · C A B

(length `3n`, `n = s+p+q+1`) is a collision. For `θ(1,1,1)` and `θ(0,2,2)` these are the two words of
`../NOTES.md`.

*Proof, `p, q ≥ 1`.* Let `γ` be the weight of the path `c_0 → … → h` (`γ = 1` if `s = 0`), `α'`, `β'`
the weights of the two branches from `h` to `c_0`, `a = α'γ`, `b = β'γ` the cycle weights, and
`ε = e_{c_0}`. Three facts: after a block `C`, row`(c_0) = γ·`row`(h)`; after a block `A`, the
contribution of `a_1` to an update of `h` is `α'·`row`(c_0)` (as it was when `A` was run), likewise
`B`; and the vertices of `A` and of `B` read nothing else. Write `f_i` for the successive rows of `h`.

    u:  f1 = (α'+β')ε,   f2 = a f1 + β'ε,    f3  = a f1 + b f2
    v:  f1 = (α'+β')ε,   f2' = α'ε + b f1,   f3' = a f2' + b f1

After the last block `C A B` every row other than `h`'s is a fixed monomial times the last row of
`h`. So `M(u) = M(v)` iff `f3 = f3'`, and

    f3 − f3' = (a − b) f1 + (bβ' − aα') ε = (aβ' − bα') ε = (α'γβ' − β'γα') ε = 0.

Terms: the last update of `h` produces `N_h(·, 𝔅(t2))` in `u` and `N_h(·, 𝔅(t1))` in `v`, where `t_i` is
the term of `f_i` and `𝔅` the (injective) chain `t ↦ N_{b_1}(…N_{b_q}(N_{c_0}(…N_{c_{s−1}}(t))))`;
`t1` is a proper subterm of `t2`, so `T(u) ≠ T(v)`.

*Proof, `p = 0` (so `s ≥ 2`, `q ≥ 1`).* Now `h` reads `c_0` directly, with weight `α'`:

    u = B h · C h · C B h · C B:   f1 = (α'+β')ε,  f2 = a f1 + β'ε,   f3  = (a+b) f2
    v = B h · C B h · C h · C B:   f1 = (α'+β')ε,  f2' = (a+b) f1,    f3' = a f2' + b f1

and `f3 − f3' = (a+b)β'ε − b(α'+β')ε = (aβ' − bα')ε = 0`. The `b_1`-children of the last `h`-terms are
built on `t2` (in `u`) and `t1` (in `v`). ∎

*What happens to the walks.* The entry of `h` is the generating function of the root-to-leaf walks
of its term. In `u` these are `aα', aβ', baα', baβ', bβ'` (read as: cycles walked, then the branch
taken to the leaf `X_{c_0}`), in `v` they are `aα', bα', abα', abβ', bβ'`. The bijection fixes `aα'`
and `bβ'`, exchanges the order of the two cycles (`ba· ↔ ab·`), and sends `aβ' ↔ bα'` (cycle A then
branch B, versus cycle B then branch A: the same arrows). In `u` the hub is refreshed along A, then
along B; in `v` in the other order; the prefix makes all rows multiples of one vector and the suffix
makes every state a function of the hub's, so nothing else is left to compare.

### Theorem B (necklaces) [proved; verified for `k ≤ 12`]

In `N_k` (`k ≥ 2`) put `D_i = m_i y_i` and `Π = Π_{j=k−1,…,2} ( y_{j+1} x_j m_j D_{j+1} x_j )`
(empty for `k = 2`). Then

    u = x_1 D_1 x_1 · x_k m_k D_1 x_k · Π · y_2 x_1 D_1 x_1 D_1 D_2
    v = x_k m_k · x_1 D_1 x_1 D_1 · x_k · Π · y_2 x_1 D_1 D_2 x_1 D_1

(length `6k+6`) is a collision. For `k = 2` it is, up to commutations, the shortest collision found
by breadth-first search (length 18; none shorter among 325 808 elements).

*Proof.* Weights: `κ_i = w(x_i y_i)`, `λ_i = w(x_i y_{i+1})`, `θ_i = w(y_i m_i) w(m_i x_i)`,
`a = κ_1θ_1` (the first triangle). Write `X_i, M_i, Y_i` for the rows of `x_i, m_i, y_i`. The letters
act by `m_i: M_i ← w(m_i x_i) X_i`, `y_i: Y_i ← w(y_i m_i) M_i`, `x_i: X_i ← κ_i Y_i + λ_i Y_{i+1}`; so
`D_i` sets `Y_i = θ_i X_i`.

*Bead 1.* In both words `y_2` does not occur before the last block, so `Y_2 = ζ := e_{y_2}` until
then, and the first two updates of `x_1` are separated by `D_1`. Hence `Y_1` takes the values

    η0 = e_{y_1},   η1 = θ_1(κ_1 η0 + λ_1 ζ),   η2 = θ_1(κ_1 η1 + λ_1 ζ),   so   η2 − η1 = a (η1 − η0).   (∗)

*Transport.* Define affine maps `F_k(η) = κ_k e_{y_k} + λ_k η` and
`F_j(η) = κ_j e_{y_j} + λ_j θ_{j+1} F_{j+1}(η)` for `2 ≤ j < k`; `F_j(η) − F_j(η') = B_j (η − η')` with a
monomial `B_j`. In `u` the vertex `x_k` is updated when `Y_1 = η1`, then (after `m_k D_1`) when
`Y_1 = η2`; in `v` when `Y_1 = η0`, then (after `m_k` and the bead-1 block) when `Y_1 = η2`; both times
`Y_k = e_{y_k}`. Call the two values `(η', η'')`: `(η1, η2)` in `u`, `(η0, η2)` in `v`. So bead `k` is in
the state `(X, M, Y) = (F_k(η''), w(m_k x_k)F_k(η'), e_{y_k})`. Inductively, before the factor of `Π`
with index `j`, bead `j+1` is in the state `(F_{j+1}(η''), w·F_{j+1}(η'), e_{y_{j+1}})` and bead `j` is
untouched; the factor does: `y_{j+1}` (now `Y_{j+1} = θ_{j+1}F_{j+1}(η')`), `x_j` (`X_j = F_j(η')`),
`m_j`, `D_{j+1}` (bead `j+1` is now `(1, w, θ)·F_{j+1}(η'')`, its final state), `x_j`
(`X_j = F_j(η'')`, since `Y_j` is still `e_{y_j}`). After `Π`, bead 2 is
`(F_2(η''), w·F_2(η'), ζ)`, the beads `3..k` are in the same final state in `u` and in `v`, and bead 1
is `(X_1, M_1, Y_1) = (·, ·, η2)` in both. Put `Q(η) = θ_2 F_2(η)`.

*Last block.*

    u:  y_2: Y_2 = Q(η1);  x_1: p3 = κ_1η2 + λ_1Q(η1);  D_1;  x_1: p4 = a p3 + λ_1Q(η1);  D_1;  D_2
    v:  y_2: Y_2 = Q(η0);  x_1: p3' = κ_1η2 + λ_1Q(η0); D_1;  D_2: Y_2 = Q(η2);  x_1: p4' = a p3' + λ_1Q(η2);  D_1

At the end bead 2 is `(1, w, θ_2)·F_2(η2)` in both, bead 1 is `(1, w, θ_1)·p4` resp. `p4'`, and

    p4 − p4' = λ_1 [ a (Q(η1) − Q(η0)) − (Q(η2) − Q(η1)) ] = λ_1 θ_2 B_2 [ a (η1 − η0) − (η2 − η1) ] = 0   by (∗).

So `M(u) = M(v)`. Terms: the last `x_1`-term has `y_2`-child `N_{y_2}N_{m_2}(G(E_1))` in `u` and
`N_{y_2}N_{m_2}(G(E_2))` in `v`, where `E_i` is the term of `Y_1` when its row was `η_i` and `G` is the
term context realising `F_2` (injective). `E_2 = N_{y_1}N_{m_1}(N_{x_1}(E_1, X_{y_2})) ≠ E_1`. ∎

*Mechanism.* Both families are one identity: a difference `δ = η1 − η0` at the hub is carried once
round cycle `α` and once round cycle `β`, in the two possible orders, and `αβδ = βαδ` for commuting
weights. In `θ` the hub's vertex is a feedback vertex, so a prefix can make the matrix rank one and
the computation is a scalar one. `N_k` has no feedback vertex and no rank-one sandwich; what makes
it work is that each triangle is a two-stage delay line (`m_i`, `y_i`), so `x_j` can be evaluated at
two inputs *before* its own chord `x_j → y_j` sees a new value. That keeps the transport affine with
the same constant. With one-stage or zero-stage delays (2-cycles, loops) the trick is unavailable,
consistent with the `L_2` remark.

### The three sporadic graphs [verified: exact computation, two independent implementations]

| graph | arrows | `u` | `v` | length |
|---|---|---|---|---|
| `T4` | `01 02 12 13 23 30` | `102130231201` | `120130231021` | 12 |
| `I5a` | `01 02 12 13 24 30 41` | `1021301341241201` | `1201301341241021` | 16 |
| `I5b` | `01 02 12 13 24 30 41 43` | `10213042341201` | `12013042341021` | 14 |

Found by breadth-first search (`base_search.py`; these are shortest). Checked by
`commutative_big.verify` (term semantics + dictionary polynomials) and by `certify.py` (sympy matrix
products + Aragona–D'Andrea normal forms). All three have the shape `1·02·z·20·1` vs `1·20·z·02·1`
(a swap in the prefix undone by the reverse swap in the suffix). I have no conceptual proof for
them, and no uniform family containing them; none is needed for Theorem 1. **[open]** whether the
"difference round two cycles" mechanism also produces collisions on these three.

## 4. Proof of Theorem 1, "only if"

Induction on the number of vertices of a bad graph `Γ`. If `Γ` is not minimal bad, a proper induced
subgraph is bad, has a collision by induction, and R1 lifts it. If `Γ` is minimal bad, Proposition 2
applies: in case 1 use induction and R3; in case 2 Theorem A (`p = 0, q = 1`); in case 3 Theorem A
or the table; in case 4 Theorem B. ∎

`collide.collision(n, arrows)` is this proof as a program. It asserts the classification at every
step and its output is never trusted, only verified.

**[verified]** (all outputs re-verified from scratch; no failure, no assertion violated)

* every labelled bad graph on 4 vertices (60) and on 5 vertices (17 274);
* every labelled bad graph on 6 vertices with at most 8 arrows (606 690);
* the 3 + 10 + 19 minimal bad graphs on 4, 5, 6 vertices;
* 1 460 random bad graphs on 6–12 vertices, 54 sparse ones on 10–24 vertices, 400 randomly
  subdivided and decorated copies of `N_2 … N_5` and of the six small graphs (words up to length 58).

## 5. Side question: numeric weights **[partly proved, partly open]**

Let `Γ` be good, so that the polynomial representation `ρ` is faithful, and let `ρ_c` be its
specialisation at `c ∈ C^E`.

* **[proved; statement corrected after Codex's review]** For `u ≠ v` let `Z_{uv}` be the common
  zero set of *all* entries of `ρ(u) − ρ(v)`. Then `ρ_c` is faithful iff `c` lies in no `Z_{uv}`:
  the bad set is a union over pairs of intersections over entries. Avoiding the zero set of every
  individual nonzero entry is sufficient but not necessary (on the DAG `0→1, 0→2, 1→2` with all
  weights 1, the `(0,2)` entries of the schedules `0` and `120` coincide although the matrices
  differ elsewhere, and that specialisation is faithful). Each `Z_{uv}` is a proper subvariety, a
  *countable* family, so `ρ_c` is faithful whenever the coordinates of `c` are algebraically
  independent over `Q`, and the bad `c ∈ R^E` form a Lebesgue-null, meagre set. In that sense
  "generic numeric weights" are always faithful.
* **[proved]** If `HK_Γ` is finite (`Γ` acyclic) the family is finite, the good set is Zariski open and
  contains integer points (`../NOTES.md`, item 3).
* **[proved]** `Γ` a single directed cycle: rows are monomials, an element is the tuple of chain
  lengths, and `ρ_c` is faithful as soon as no weight is 0 and the product of the weights round the
  cycle is not a root of unity (e.g. all weights 2; all weights 1 fails at length 3).
* **[data, `numeric_weights.py`]** Small integers fail on infinite good graphs: with all weights 2,
  two triangles joined by one arrow have the numeric collision `21320154320` vs `53210453243`
  (length 11). With weights `2, 3, 5, 7, …` or `2^{2^k}`: none among 322 367 elements (length ≤ 23).
* **[open]** Does every good graph with a cycle admit a faithful *integer* (or rational) weight
  assignment? The countable-union argument says nothing about a countable set of candidates.
  *Partial answer elsewhere, not yet checked here:* `../../update-order-weights/NOTES.md` states
  faithful positive integer weights when no walk meets two cyclic components, and dyadic rational
  weights for some two-layer configurations of cycles, including the two triangles above
  (`1/4`, `4`, connecting arrow `2`). It assumes every cyclic component is a simple cycle.

## 6. What is and is not established

* Theorem 1 is proved for all finite simple oriented graphs, with the two finite computer steps
  named above. The reductions R1, R3, Proposition 2 (b) and Theorems A, B are proved by hand.
* Not proved by hand: the list in Proposition 2, case 3 (finite enumeration), and the three sporadic
  identities.
* No bound on the length of a shortest collision is claimed. Observed shortest lengths: 12 on all
  three bad 4-vertex graphs, 15 on `θ(0,2,2)`, 14 and 16 on `I5b`, `I5a`, 18 on `N_2`.
* Graphs with unoriented edges, and digraphs with loops or 2-cycles (where the statement is false as
  it stands, `L_2`), are outside the theorem.

## Files (run from this directory with `/home/ubuntu/workspace/fresh/.venv/bin/python`; nothing outside this directory was edited)

| file | content | time |
|---|---|---|
| `collide.py` | `necklace(k)`, base table, `collision(n, arrows)` = the proof as an algorithm; self-test | 1 s |
| `family.py [N]` | `theta(s,p,q)` words of Theorem A; verifies `s,p,q ≤ N` (default 6) | 1 s |
| `stress.py` | exhaustive and random tests of `collision` listed in §4 | 5 min |
| `certify.py` | independent sympy / normal-form check of the explicit words; duality R2 | 3 s |
| `minimal_bad.py n` | all minimal bad graphs on `n` vertices → `minimal_bad_n.pkl` (pickles included) | `n=5`: 1 s, `n=6`: about 10 min |
| `irreducible.py 4 5 6` | which of them have every vertex on a triangle; feedback vertices | 1 s |
| `base_search.py` | shortest collisions on the six small graphs | 1 min |
| `numeric_weights.py` | integer weights on good graphs (§5) | a few min |
| `loops_remark.py` | digraphs with loops / 2-cycles (remark after R3); run under `ulimit -v 1500000` | 1 min |

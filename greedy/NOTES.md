# Greedy ("simplest value not excluded") constructions

Question: which lexicographically-first / mex-defined combinatorial objects carry algebraic
structure, beyond the classical cases (nim addition = greedy Latin square; lexicodes are linear
over nim-fields, Conway–Sloane 1986)?

## Result 1 — greedy MOLS are the nim multiplication table.  REDUCES TO KNOWN.

Take `L_1(i,j) = i ⊕ j`, and let `L_c` be the row-major lexicographically first array that is
Latin and orthogonal to `L_1..L_{c-1}`, with an **unbounded** alphabet (the mex is over all
naturals). Then `L_c(i,j) = (c ⊗ i) ⊕ j` (nim product), checked for `c ≤ 4` on 16×16
(`greedy_mols.py`; Codex checked all 15 squares of order 16).

Two different statements are involved (distinction pressed by Codex's second review). The
*theorem* is about the infinite array: there, an earlier row can exclude a value through a
matching column arbitrarily far to the right. The *experiment* fills a finite `N×N` grid, which
has no such columns, so it agrees with the infinite array only when the grid is closed under
the operations: at order 8 the third square has `L_3(4,0) = 8` although `3 ⊗ 4 = 12`, and at
order 3, `L_2(2,0) = 1` although `2 ⊗ 2 = 3`.

Finite version: the greedy squares stay inside `{0..q−1}` and form a complete set of `q−1` MOLS
exactly when `q = 2^(2^a)`, where the first `q` nimbers are a field. At order 8 the script
produces `L_2(4,0) = 8`, outside the alphabet. (Qualification due to Codex's review, which also
writes out the proof for every cell, not just column 0.)

Why it is not new: the cells that exclude a value for `L_c(i,0)` are exactly
`{ c⊗i' ⊕ c'⊗i ⊕ c'⊗i' : i' < i, c' < c }` (the `c' = 0` term is the column constraint, the
others are the pair-collision constraints with `L_{c'}`), which is verbatim Conway's genetic
definition of `c ⊗ i`. So "lexicographically first complete set of MOLS = the field On_2" is a
restatement of ONAG ch. 6, and a pleasant way to remember it:
*orthogonality of `L_c` and `L_{c'}` is the statement `(c − c')(i − i') ≠ 0`.*

## Result 2 — scan of mex templates.  NOTHING NEW.

`mexscan.py` enumerates all 129 unions of ≤ 3 of nine excludent families for
`f(a,b) = mex(…)` over earlier cells (`f(a',b)`, `f(a,b')`, `f(a',b')`, and xor / sum
combinations of them) and classifies the 32×32 tables. Outcome: the recognisable ones are
`a`, `b`, `min`, `a ⊕ b`, `a ⊗ b`, `a + b` (families R+C+D: mex over the whole predecessor rectangle, row and column
included; family D alone, strict predecessors in both coordinates, gives `min`), shifted
copies such as `(a+1) ⊗ b`, `a + b − 1`, and the projection-with-zero `f(a,b) = a·[b>0]` and its
transpose (families `S`, `T`; associative and xor-linear in one argument — I had wrongly lumped
these with the unstructured ones; closed form due to Codex). The rest fail the tests the script
runs: associativity on triples below 8, xor-linearity on triples below 16, on a 32×32 grid.
The script has no general test for digit structure, so "no structure" means "none of these".

Verdict: within "exclusion-type" greedy definitions the Conway–Sloane lexicode theorem already
explains every structured case I could produce. Left alone.

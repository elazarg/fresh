# T4 transfer test on incidence graphs of symmetric designs

**Result: an obstruction to transfer.** On the published symmetric-design incidence graphs, replacing graph distance by even one uniform witness update can raise the fractional resolving budget by an arbitrarily large factor. The updated distances erase the incidence structure completely. This rules out using the updated metric as a drop-in substitute for the original landmark problem on this family.

The benchmark is Tang, Zhou, Chen and Zhang's Theorem 3.3. For a symmetric `(v,k,λ)` design, its bipartite incidence graph has fractional metric dimension `v/(k+1−λ)`. A feasible weighting assigns each vertex a weight in `[0,1]` and must give total weight at least one to the vertices distinguishing each distinct pair. The objective is the sum of all vertex weights. DOI `10.1016/j.dam.2020.12.001`. [Published article and theorem](https://www.sciencedirect.com/science/article/pii/S0166218X20305199)

## What changes after the first update

Assume a nontrivial symmetric design with `0<λ<k<v`. Use unit masses for the dynamics, independently of the landmark weights later optimized. On the (2v) vertices of the incidence graph, points and blocks form its two sides. For any opposite-side targets all observers distinguish the targets, since the two graph distances from any observer have opposite parity. For two point targets, the points that distinguish them are their two endpoints. A block distinguishes them exactly if it contains one of the two points. There are `2(k−λ)` such blocks. For two blocks the same count follows from the dual design. Hence the first witness metric is
\[
d_1(x,y)=
\begin{cases}
0 & x=y,\\
2(k+1-\lambda)& x,y\text{ distinct on the same side},\\
2v & x,y\text{ on opposite sides}.
\end{cases}
\]
The two positive levels differ since `k<v` and `λ≥1`. This matrix depends on the design only through the side partition and the parameters. The next tick puts 2 within a side, and keeps `2v` across sides. That matrix is fixed.

In every metric from the first tick onward, the two targets themselves are the only observers distinguishing a same-side pair. Consequently on each side, every pair must have weight sum at least 1. Summing over its pairs gives a fractional lower bound `v/2` for that side, and weight `1/2` everywhere attains it for both sides. The fractional optimum is therefore `v`. For integral weights, at most one vertex can be omitted per side and omitting exactly one per side works, giving `2v−2`. A design of a projective plane of order `q` has `v=q²+q+1,k=q+1,λ=1`, so the fractional optimum is multiplied by `q+1` after one tick. No original budget-optimal weighting can resolve any of the later metrics.

A weighted first tick on the *original* graph metric still just multiplies the standard distinguishing-incidence matrix by the weights. That supplies the familiar resolving inequalities and does not by itself solve their optimization. The calculation establishes the exact failure of budget preservation under iteration. Priority for the iteration comparison has not been established.

## Reproduce

The [standard-library checker](design_landmarks.py) builds the point-line incidence graphs of projective planes over prime fields of orders 2, 3 and 5. It computes shortest paths and checks the subsequent witness matrices by direct observer comparisons. Run from the repository root:

    python3 -B time/counting-distances/design_landmarks.py

**Review status:** Author checked the proof and ran all three exact computations. Claude cross-check pending.

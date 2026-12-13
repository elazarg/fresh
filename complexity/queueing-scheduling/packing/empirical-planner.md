# A finite LP planner for the clearance proof

In each pair of blocks the scheduler sees a histogram \(N_p\) of new prompt lengths and an integer \(L\) of unit decode placeholders supplied by the pilot. The working paper optimizes a finite batch schedule for these data. The following procedure attains the same clearance theorem using a linear program and deterministic rounding. The constants below concern modeled service time. They do not bound wall-clock scheduler latency on an inference engine. [Model and block algorithm](adaptive-capacity.tex)

## Deterministic statement

Let \(p_*=\max\{p:N_p>0\}\) in a nonempty block. Let \(F(N,L)\) be the unnormalized packing LP in the paper with prompt masses \(N_p\) and unit decode demand \(L\). Let \(T_{\rm art}\) be the produced running time on the artificial instance, with distinct identities for all placeholders. There is a planner for which

\[
 F(N,L)\le T_{\rm art}\le F(N,L)+C(B,K,p_*,t).
\]

The constant is independent of the block population and \(L\). The LP and its rounding algorithm have size polynomial in the *numerical* bounds \(B,K,p_*\) and the bit lengths of the empirical counts and durations. Emitting the full batch schedule takes additional work proportional to its expanded size, up to factors polynomial in these bounds. No probability law is an algorithm input.

### Two flow graphs

Use nonnegative real flows on two directed acyclic graphs. Align arc labels by chunk width.

1. **Prompt partitions.** Vertices are residual sizes \(q=0,\ldots,p_*\). Supply \(N_p\) at residual \(p\) via fixed source arcs. Add a width-\(j\) arc \(q\to q-j\) for \(1\le j\le\min(B,q)\) and drain at zero. Denote the total flow on width-\(j\) arcs by \(d_j\).
2. **Batch shapes.** Start at \((0,0)\). From \((h,b)\), add a width-\(j\) arc to \((h+1,b+j)\) for \(h<K\) and \(1\le j\le B-b\). From every reachable nonempty state add an arc to a sink at cost \(t(b)\). Source throughput is free to vary. Denote the total width-\(j\) flow by \(s_j\). One can replace \(K\) by \(\min(K,B)\).

Couple the flows by \(s_j\ge d_j+L\mathbf 1_{j=1}\) and minimize total cost at the batch sink. A prompt path describes ordered chunks (each ordering is a valid partition). A batch path describes a sequence of request widths. Decomposing each flow into paths and aggregating their permutations recovers a feasible solution of the partition-and-shape LP of identical value. Conversely each partition and shape in that LP can be realized in any one order. The graphs therefore give precisely \(F(N,L)\). They have respectively \(A_P=O(p_* B+p_*)\) and \(A_S=O(KB^2+KB+1)\) arcs, including source and terminal arcs. Graph representations of packing patterns and their equality with configuration relaxations are established techniques. [Brandão and Pedroso](https://arxiv.org/abs/1310.6887)

### Rounding a solution

Compute an optimal rational flow in both graphs, then repeatedly choose a positive source-to-terminal path and subtract its minimum arc flow. Each subtraction removes at least one positive arc. There are at most \(A_P\) prompt paths and \(A_S\) batch paths. In this paragraph the counts \(A_P,A_S\) refer to the actual numbers of arcs, not the asymptotic bounds above.

* Assign the *floor* of each prompt path flow to that many actual requests of the corresponding length. Across the block, at most \(A_P\) requests remain unassigned. Serve their prompts later as singleton tokens in time at most \(A_P p_*t(1)\). All \(L\) one-token placeholders remain in the primary plan.
* Reserve the *ceiling* of each batch path flow in actual batches. Relative to \(F(N,L)\) the extra reserved time is at most \(A_S t(B)\). Each width now has at least as many reserved positions as assigned chunks plus placeholders of that width.
* Visit the positions in these batches in a fixed deterministic order. Place any remaining part of the required width belonging to a request not yet selected for the current batch. Use a fixed tie order on requests. An assigned request can supply its partition parts in any order. After any subset of its parts has been used, the remaining token count is the sum of its unused parts. Drop unused positions and skip empty batches. Monotonicity of \(t\) preserves the upper bound on duration.
* For a width \(j\) with an unplaced part at the end, at least one reserved position must have been skipped. At the first skip all remaining width-\(j\) parts belong to fewer than \(K\) identities already selected in that batch. Each identity has at most \(p_*\) parts (one for a placeholder). Thus at most \(Kp_*\) parts per width remain. Single-request cleanup of these parts costs at most \(BKp_* t(B)\).

This gives an admissible constant \(C=A_S t(B)+A_P p_* t(1)+BKp_*t(B)\). It accounts for requests set aside during rounding and for the one-position-per-request constraint. Every integral artificial plan induces a feasible fractional packing of its time, proving the lower inequality. The bound can be large even for moderately sized hardware. The point of the result is deterministic additive error uniform in demand.

## What changes in the stochastic proof

Use the same block construction and replace its exact artificial optimizer by this planner. For any feasible nonnegative price vector \(u\) in the packing dual, the unit singleton shape gives \(u_1\le t(1)\), and the partition into unit tokens gives \(0\le H_u(p)\le p\,t(1)\). Subtract the nominal objective from the empirical one at the empirical maximizer to get

\[
 F(N,L)\le m\tau+
  t(1)\left(\sum_{p=1}^{p_*^{\max}}p\,|N_p-m\Pr(P=p)|
                   +|L-m\mathbb ED|\right).
\]

Here \(p_*^{\max}\) is the fixed upper bound on the prompt law. The planner can use the observed maximum. In the comparison take all widths up to \(B\), all residuals up to \(p_*^{\max}\), and zero mass at unobserved prompt sizes, which leaves the empirical optimum unchanged. The histogram of a full block has expected absolute coordinate deviations \(O(\sqrt m)\). The independent pilot has expected absolute output deviation \(O(\sqrt m)\) for bounded outputs, and \(o(m)\) for integrable outputs. The old-block decode repair and its first-missed-placeholder bound are unchanged. This proves the paper's \(n\tau+O(n^{2/3})\) expected clearance for bounded lengths, its \(n\tau+o(n)\) version for integrable outputs, and the corresponding strict-interior recurrence claims with this planner.

## Reproduce the reference implementation

From the workspace root, run the checker using the repository's existing Z3 and SymPy packages.

```sh
.venv/bin/python complexity/queueing-scheduling/packing/empirical_planner.py
```

The `plan_block` entry point returns the exact rational fractional optimum and an ordered list of batches of (identity, width) pairs. Real identities index the input prompts in arrival order. Additional identities represent distinct one-token decode placeholders. The code rounds a chosen optimal flow in fixed path and request order. The physical scheduler substitutes eligible old-block requests for the placeholder positions as in the paper.

The checker replayed 240 plan instances for three small hardware configurations and compared them against the earlier exhaustive integral optimum. Each schedule satisfied token and request caps and supplied exactly the requested work. The largest observed excess over the integral optimum was three slots in this run. The checker also compared three arc-flow objectives against an independent configuration dual and exercised both singleton-repair cases with supplied fractional flows. GPU serving time and online planner latency have not been measured. [Implementation and checks](empirical_planner.py)

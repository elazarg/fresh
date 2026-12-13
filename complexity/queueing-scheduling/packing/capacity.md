# The capacity of a server with token and request limits

**Status.** This is a mathematical derivation for the single-server model in §§3.1 and 6 of Dai, Deng, Li and Peng, v3. It gives a length-dependent replacement for the outer bound in their Theorem 10. The proof specializes established maximum-pressure and variable-frame scheduling arguments. The examples have independent rational certificates. Priority in the literature has not been established. [Model and outer bound](https://arxiv.org/html/2504.07347v3#S6) · [Dai and Lin on maximum pressure](https://doi.org/10.1287/opre.1040.0170) · [Neely on renewal frames](https://ee.usc.edu/stochastic-nets/docs/renewal-optimization.pdf)

**Model.** Each request has a bounded positive integer prompt length \(P\) and output length \(D\). The pair is i.i.d. across requests and independent of the i.i.d. number of arrivals per slot, of finite mean \(\lambda\). Prompt length is visible at arrival. A batch uses at most \(K\) distinct requests and \(B\) tokens. One selected prompt contributes a positive chunk no larger than its remaining length. One selected decoder contributes one token, starting only in a batch after prompt completion. Requests may sit out any iteration. Batch duration \(t(b)\) for \(b\) tokens is a positive, nondecreasing integer. Idling for a slot is allowed. The per-batch request cap here permits more than \(K\) unfinished requests to retain state between batches. A persistent KV-memory limit would require a different model.

A subsequent construction obtains the same capacity when the scheduler also lacks the length law. It gives a finite-cohort clearance bound, an extension to integrable unbounded outputs, and a comparison with persistent cache occupancy. [Standalone proof (TeX source)](adaptive-capacity.tex) · [TeX source](adaptive-capacity.tex)

## The linear program

Measure time in slots per arriving request. A prompt of size \(p\) has finitely many partitions \(\pi\) into chunk widths \(1,\ldots,B\). Let \(n_j(\pi)\) count width-\(j\) chunks. A batch shape \(m=(m_1,\ldots,m_B)\) reserves slots for \(m_j\) distinct requests contributing \(j\) tokens each. Enumerate nonempty shapes with \(\sum m_j\le K\) and \(b(m)=\sum j m_j\le B\). Unit slots can serve either phase.

Let \(z_{p\pi}\) be the fraction of all arrivals with prompt \(p\) assigned partition \(\pi\), and \(x_m\) the number of shape-\(m\) batches per arrival. Minimize

\[
 \tau=\sum_m t(b(m))x_m
\]

over nonnegative variables satisfying

\[
 \sum_\pi z_{p\pi}=\Pr(P=p),\qquad
 \sum_m x_m m_j\ \ge\ \mathbf1_{j=1}\,\mathbb E D+
                    \sum_{p,\pi}z_{p\pi} n_j(\pi)\quad(1\le j\le B).
\]

**Claim.** If \(\lambda\tau<1\), an online scheduler has positive recurrent accessible closed classes and reaches their union in finite expected time from each finite state. If a slot can have zero arrivals, this includes the communicating class of the empty system. Stability here concerns recurrence. Finite mean queue length would require additional moment analysis. If \(\lambda\tau>1\), the number of unfinished requests grows at least linearly almost surely. Thus \(1/\tau\) is the supremal arrival rate for a fixed length law. The lower bound on service time holds even for a scheduler that sees future lengths. For achievability an output length can stay hidden until its last token. The scheduler described below uses the conditional output-length law. It needs no arrival-rate estimate. Critical-load behavior is outside the claim.

In particular the capacity depends on the **distribution of prompt lengths and the mean output length**. Correlation between prompt and output lengths can affect the implementation through conditional completion probabilities. It does not add a constraint to this capacity formula.

## Necessity and a smaller dual

Give a slot of width \(j\) a nonnegative price \(u_j\). Require \(\sum_j m_j u_j\le t(b(m))\) for each shape. Define \(H(0)=0\) and

\[
 H(p)=\min_{1\le j\le\min(B,p)} [u_j+H(p-j)] .
\]

Any completed prompt has paid at least \(H(P)\), and its output has paid \(D u_1\). By finite linear programming duality, the maximum of \(\mathbb E H(P)+u_1\mathbb E D\) over these prices is \(\tau\). This follows by introducing a dual variable for each prompt-size mass equality and bounding it by the price of each permitted partition. The recurrence also lets one solve the dual using only \(O(B\max P)\) prompt inequalities, in addition to the batch inequalities.

From an empty start the price of all completed requests through time \(n\) is at most \(n\). The strong law gives total arriving price \(n\lambda\tau+o(n)\) at an optimal price. Since individual prices are bounded, if \(\lambda\tau>1\) the excess requires linearly many unfinished requests.

## Why the LP is attainable despite precedence

A static mixture of batch shapes alone does not establish achievability. Its slots could call for a request at a stage whose queue is empty. The following argument accounts for this effect.

1. **Observable stages.** Maintain a queue for each pair (initial prompt size, remaining prompt size), and a separate queue for each pair (initial prompt size, number of decode tokens emitted so far) in the decode phase. Keep only stages reachable with positive probability using any legal sequence of actions. In a prompt queue choose a legal chunk, then move the request to its next stage. In a decode queue emit one token. Conditional on observed prompt size \(p\) and decode age \(a\), departure has probability \(\Pr(D=a+1\mid P=p,D>a)\). Select among requests of a stage by a rule using only observed history, for example FIFO. The undisclosed outputs have precisely these conditional hazards. For an operation \(e\) write \(g_e\) for its expected vector of **departures minus entries** across stage queues. Its contribution to pressure is current source queue length minus expected successor queue length, taking length zero at exit. Distinct requests of one stage may be served in the same batch.
2. **A comparison mixture in a hypothetical fully stocked system.** Draw partitions at arrival with probabilities \(z_{p\pi}/\Pr(P=p)\) and order their chunks deterministically. For this argument follow a single typical request from entry to exit. Let \(h_e\) be the expected number of uses of each stage operation. Then \(\sum_e h_e g_e\) is the vector of entry-stage probabilities, by telescoping. For width \(j\), the sum of \(h_e\) for operations of that width equals the right side of the LP coverage constraint. At frequencies \(\lambda x_m\) per time slot take shape \(m\). Label each occurrence of width \(j\) by operation \(e\) of that width with probability \(h_e/(\sum_m x_m m_j)\). Leave surplus occurrences empty (an unused width requires no labels). The denominator is independent of the particular shape. Dropping empty slots never increases duration. This gives a finite collection of labeled batch frequencies with total time at most \(\lambda\tau\) and expected net removal exactly the vector \(\alpha\) of exogenous stage arrival rates.
3. **Strict slack at every stage.** In the remaining time, add a small frequency \(\epsilon>0\) of single-request clearance paths starting at *each* stage. One can use single-token prompts and then decode until departure. The paths have bounded length, and their expected net removal telescopes to one unit at their starting stage. Choose \(\epsilon\) small enough that all these paths fit in the spare time. Interpret their operations as singleton batch frequencies, and fill the leftover time with idling. The time fractions now sum to one, and the mean net removal per slot is \(\alpha+\epsilon\mathbf1\). This is only a comparison mixture. It can request service from empty queues.
4. **Real scheduler.** At each batch boundary observe the stage queue lengths \(Q\). Among actually feasible labeled batches \(a\), including one slot of idling, maximize \(Q\cdot g_a/t_a\) with a deterministic tie order depending only on stage counts, where \(g_a=\sum_{e\in a} g_e\). The maximum over unrestricted batches is at least \(Q\cdot(\alpha+\epsilon\mathbf1)\), by the time-fraction mixture. From an unrestricted maximizer delete excess requests of each undersupplied stage. Each deletion loses at most \(K\) units of numerator, since its source then has fewer than \(K\) jobs and successor lengths are nonnegative. At most \(K\) deletions are needed. Shortening a batch decreases or preserves its duration. For a nonnegative surviving numerator this can only improve its ratio. If the original numerator was at most \(K^2\), idling already attains the unrestricted ratio up to \(K^2\), since all durations are at least one slot. Consequently the actual maximizing ratio is at least \(Q\cdot(\alpha+\epsilon\mathbf1)-K^2\).
5. **Recurrence.** Over the chosen batch, \(\mathbb E[\Delta Q\mid Q]=t_a\alpha-g_a\). Thus
   \[
    Q\cdot\mathbb E[\Delta Q\mid Q]\le t_a (K^2-\epsilon\|Q\|_1).
   \]
   For bounded arrivals or finite second moments this directly gives negative quadratic drift outside a finite set. With only the assumed finite mean, use \(V=\|Q\|_2\). For \(Q\ne0\), the error in its first-order increment is between zero and \(\min(2\|\Delta Q\|_2,\|\Delta Q\|_2^2/(2V))\), by the triangle inequality and concavity of the square root. The norm of an increment is dominated by \(2K\) plus arrivals over a fixed maximum batch duration. This bound has finite mean independently of the current queues. Dominated convergence gives uniform expected error \(o(1)\) as \(V\to\infty\). The resulting drift is at most \(-\epsilon+o(1)\). Foster's criterion gives finite expected hitting time of a finite set and positive recurrence on the accessible closed irreducible classes. With a positive probability of a zero-arrival slot the empty system is accessible: along any route from an occupied stage to exit there is a positive-pressure singleton somewhere (sum the expected pressure decrements to exit). Every productive batch advances at least one request, so a sufficiently long arrival-free stretch clears the system. Batch durations are bounded, so the same stability conclusion holds in slot time.

## Three exact capacity values

Set \(K=2\), \(B=8\), \(t(b)=1+\lceil b/4\rceil\). A common dual certificate for all three rows is \(u_1=1\) and \(u_j=(j+1)/4\) for \(2\le j\le8\). Enumerating the legal width pairs verifies the batch price constraints. The following mixtures attain those lower bounds.

| Prompt law | Output length | Matching batches | Slots per request | Supremal rate |
|---|---:|---|---:|---:|
| \(P=1\) | 1 | One \((1,1)\) per request | 2 | \(1/2\) |
| \(P=3\) | 3 | One \((1,3)\) and one \((1,1)\) per request | 4 | \(1/4\) |
| \(P=1\) w.p. \(7/8\), \(P=17\) w.p. \(1/8\) | 3 | Per eight requests, fourteen \((1,1)\), one \((1,3)\), two \((1,7)\) | \(9/2\) | \(2/9\) |

For the last row split 17 as \(7+7+3\). Any partition of 17 uses at least three chunks, whose total price is at least \((17+3)/4=5\). Both of the last two rows have mean prompt and mean output length three. At \(\lambda=37/150\) the constant-prompt queue is stabilizable and the mixed-prompt queue grows linearly. The assumed rate lies strictly between \(2/9\) and \(1/4\). These are exact thresholds in the stated model, independent of a simulation horizon.

Run `python3 complexity/queueing-scheduling/packing/check_capacity.py` from the workspace root to verify all three primal and dual certificates. To also solve the finite dual from the law and batch constraints, run `.venv/bin/python complexity/queueing-scheduling/packing/check_capacity.py --solve`. The function `solve_slots_per_request` in that script accepts other small instances. [Independent sample-path counterexample and cohort schedule](NOTES.md)

**Computational limit.** Enumerating all batch shapes or maximizing the ratio by exhaustive search may cost too much per iteration at hardware-scale \(B,K\). A scheduler can precompute the decode hazards and use bounded knapsack over request count and tokens to maximize the pressure numerator for each token total, then compare the resulting ratios. The proof supplies a throughput objective. A bound on the 99th percentile of time between tokens would require a separate delay analysis.

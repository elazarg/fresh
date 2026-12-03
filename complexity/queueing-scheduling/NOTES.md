# Six scheduling problems and the results obtained

For known sizes and fixed interruption cost, a working proof gives the exact boundary where nonpreemptive shortest-job-first is globally optimal. For any fixed job-size distribution bounded above and away from zero, every positive pause cost makes this policy exactly optimal at sufficiently high load. Below the boundary a causal interruption policy strictly improves on all nonpreemptive schedulers. [Optimality theorem and certificates](scheduling/optimal-interruption-boundary.pdf)

One size-blind scheduling policy guarantees finite mean response for every Poisson load below one and every finite-mean service law under fixed interruption costs. It needs no load estimate. For independent unobserved random pauses, a finite mean is achievable exactly when the job size or the pause cost has finite second moment. The proof gives an exact existence criterion for every positive real moment order as well. This addresses the existence question posed by Scully in 2019. External mathematical review and literature priority are pending. [Working proof](scheduling/depth-quantum.pdf) · [Published question, p. 2](https://ziv.codes/scully_open_2019/scully_open_2019.pdf)

Two companion results concern approximation and inference memory. At a fixed load of 3/4, the best-tuned constant preemption gap has an unbounded mean-response ratio on two-size Poisson inputs. In a no-eviction inference server, the exact answer for a 24-token cache depends on when final tokens release memory. An arbitrarily small change in the output law at fixed mean can change capacity discontinuously. A finite-state program gives capacity for bounded lengths, and knowing the true possible maximum output for each prompt type suffices for a scheduler to learn the probabilities. [Three-page gap proof](scheduling/gap-ratio.pdf) · [Finite-cache theorems](packing/cache/finite-cache.pdf)

For per-batch caps without persistent memory, a different theorem gives a length-dependent packing LP and a scheduler needing no information about the length law. The clearance-to-stability implication has a direct antecedent in Georgiadis et al.; the prompt partition formula and legal schedule within each cohort carry the model-specific argument. [Per-batch paper](packing/adaptive-capacity.pdf) · [Referee notes and literature](packing/literature-and-review.md) · [Empirical LP planner](packing/empirical-planner.md)

An audit of two public Azure inference traces now connects the batching bounds to engineering decisions. Under a published one-A100 timing fit and a 65,536-token KV budget, a causal scheduler comes within 0.58% of the throughput ceiling on coding and 3.46% on conversation. On the recorded conversation arrivals, four replicas are necessary and sufficient to finish 99% of requests within 30 seconds. Three force at least 300 misses. A causal four-replica policy has 158 misses and a cold-start variant learning from completed requests has 176, both inside the allowance of 193. The audit gives a witness for each conclusion and quantifies sensitivity to hardware timing error. [Trace results, assumptions and reproduction](packing/headroom/NOTES.md)

On the separate 2024 Azure conversation week, even infinitely many ordinary replicas cannot reach the same deadline target under the fitted timing model. One two-A100 accelerated decode worker with a finite ordinary fleet suffices under the published tensor-parallel timing fit and 50 ms stage handoffs. A proof characterizes exactly when hidden output length costs nothing under a per-request fast allowance, and gives matching worst-case bounds for the extra fast work required under an average budget and a relaxed miss target. [Selective acceleration proof](packing/headroom/selective-acceleration.pdf) · [Fresh trace, assumptions and replay](packing/headroom/NOTES.md#transfer-to-a-later-release-and-selective-decode-acceleration)

A shared-link replay recovers different hardware decisions on the two 2024 services. Full private prompt-cache traffic rules out 100 Gbit/s for conversation and 200 Gbit/s for coding even with instantaneous compute. Schedules with 24 GB/s and one fast pair on conversation, and 40 GB/s and ordinary GPUs on coding, meet the 30-second aggregate p99. The results include maximum delays, an oldest-request priority experiment, and an exact predictor-information tradeoff for a synchronized cohort. [Proofs and experiment](packing/headroom/selective-acceleration.pdf) · [Assumptions and reproduction](packing/headroom/NOTES.md#shared-bandwidth-required-on-the-2024-workloads)

On the same 14,313,551 coding requests, keeping each KV cache on its original GPU meets p99 in every prompt-length group with 80 ordinary GPUs and zero interworker KV transfers. The earlier separate-stage construction used 149 GPUs. A 96-GPU colocated schedule comes within 81 misses of unlimited ordinary capacity and within 0.614 seconds of the best possible worst latency under the fitted timings. [Checked schedules, lower bounds and sensitivity](packing/headroom/NOTES.md#keeping-the-coding-cache-on-the-same-gpu)

| Problem | Result and scope | Next research question |
|---|---|---|
| 1. Costly interruptions | A single policy preserves all finite positive service moments across all loads below one under constant interruption cost. [Moment proof](scheduling/depth-quantum.pdf) At raw load 3/4, every stable constant gap has mean response at least $L/32$ in a two-size family; a causal quantum policy has mean response at most 238 for every $L$. [Ratio proof](scheduling/gap-ratio.pdf) · [Clearing and light traffic](scheduling/NOTES.md) | Can a state-dependent policy deliver a distribution-uniform approximation guarantee? A rule using only a tuned size difference cannot. |
| 2. Several identical processors | For two servers and two possible future release times, a causal policy attains the offline minimum on every branch. Its expected total response improves on SRPT by the probability that both arrivals occur. The example is a test for a policy evaluator. [Benchmark](scheduling/NOTES.md) | In a Poisson busy cycle, bound the cost of states beyond a finite lookahead and test the resulting policy against SEK-SMOD, the published improvement over SRPT. |
| 3. Slow servers | With arrival rate 1 and exponential server rates 6, 2 and 1, use the slowest only at total population 8 or more. The middle server's threshold depends on whether the slowest is busy. The optimal mean response is 0.197856 versus 0.223149 for immediate dispatch. A Bellman certificate covers the entire unbounded queue. [Proof and rates](allocation/NOTES.md) | Identify the first Bellman inequality to become tight as the slowest rate or arrival rate varies. This gives a boundary between optimal policies for unequal speeds. |
| 4. Packing | The per-batch LP gives exact capacities of 1/4 and 2/9 at equal mean token loads. With persistent cache, hidden outputs and no eviction, the 24-token mixed workload has exact capacity 11/43 under boundary release and 1/6 under advance reservation. [Per-batch proof](packing/adaptive-capacity.pdf) · [Finite-cache proof](packing/cache/finite-cache.pdf) · [Two-GPU backfill](packing/NOTES.md) | Quantify the tradeoff between eviction cost and capacity beyond the rare-output example, and find a small capacity formula for nontrivial supports below the cache-filling length. |
| 5. Parallelism | With two indivisible cores, two active jobs of unknown exponential work, and one future exponential release, the best initial allocation switches exactly at release rate 5. This finite-population result complements published mean-field limits. [Proof and comparison](allocation/NOTES.md) | Allow repeated arrivals of the third class and certify how the switching point changes. The one-release solution supplies a boundary case for the recursion. |
| 6. Fixed deadlines | For equal-size jobs on one processor, protecting a job if it can still finish on time is pathwise optimal. At unit size and deadline 2 it increases the 99%-compliant rate by 7.7131% over FCFS. For varying sizes, splitting the Poisson stream at deadline-length gaps yields two-sided bounds, with explicit error when only the first two feasible jobs per group count. [Equal sizes](deadlines/NOTES.md) · [Varying sizes](deadlines/mixed-sizes.md) | Solve the causal three-job group with two possible sizes. The truncation bound converts any rigorous solution of this finite problem into an error interval for the stationary system. |

## Research priorities and dependencies

1. **Seek external review of the existence theorem and both negative results.** The interruption paper gives explicit stationarity and comparison bounds. The cache paper distinguishes per-batch limits, persistent memory, and bounded-cost restarts; its discontinuity proof uses irrecoverable memory commitments. Finite witnesses have also been checked by a saturated occupancy LP with matching primal and dual certificates. [Interruption paper](scheduling/gap-ratio.pdf) · [Cache paper](packing/cache/finite-cache.pdf) · [Occupancy checker](packing/cache/occupancy.py)
2. **Use fixed deadlines to connect proofs to capacity.** For the equal-size case the checker takes an explicit deadline and evaluates the sustainable arrival rate. For mixed sizes the group bound gives an additive tolerance before choosing how many arrivals to retain. This gives a test of a proposed policy at a specified deadline and load.
3. **Use exact decisions as benchmarks for the remaining policy searches.** The single-server pause, unequal-server dispatch, and parallel-allocation examples specify where competing actions switch order. A candidate intended to cover each corresponding model must reproduce its benchmark or quantify the loss from picking another action. Evaluate steady-state response or deadline misses under the same job-arrival law before inferring any practical gain.

## Reproduce the checks

From the workspace root:

```sh
python3 complexity/queueing-scheduling/scheduling/check.py
python3 complexity/queueing-scheduling/scheduling/check_depth_quantum.py
python3 complexity/queueing-scheduling/scheduling/check_depth_heavy_tail.py
python3 complexity/queueing-scheduling/scheduling/check_optimal_boundary.py
python3 complexity/queueing-scheduling/scheduling/check_optimal_dyadic.py
python3 complexity/queueing-scheduling/allocation/slow_servers.py
python3 complexity/queueing-scheduling/allocation/parallel_jobs.py
python3 complexity/queueing-scheduling/packing/check.py
python3 complexity/queueing-scheduling/packing/check_capacity.py
python3 complexity/queueing-scheduling/packing/check_adaptive.py
python3 complexity/queueing-scheduling/packing/headroom/check.py
python3 complexity/queueing-scheduling/packing/cache/check.py
python3 complexity/queueing-scheduling/deadlines/check.py
```

The commands above use Python’s standard library. For the per-batch LP solve, finite-cache primal and dual certificates, and empirical block planner, use the repository’s existing SymPy and Z3 environment:

```sh
.venv/bin/python complexity/queueing-scheduling/packing/check_capacity.py --solve
.venv/bin/python complexity/queueing-scheduling/packing/cache/occupancy.py
.venv/bin/python complexity/queueing-scheduling/packing/empirical_planner.py
```

The scheduling checker exercises 1,008 single-server clearing states and 13,122 finite arrival paths. The slow-server checker verifies 297 finite Bellman inequalities and the symbolic condition for every higher queue length. The packing programs check a strict interior point, 202 legal batches in a constructive schedule, and matching lower and upper capacity certificates. The deadline checker compares the policy to an offline search on 210 trace/deadline combinations and checks its Poisson formulas against seeded simulations.

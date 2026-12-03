# How much can a better inference scheduler buy?

On the Azure conversation trace, with a modeled 65,536-token KV cache and 32 positions per batch, a causal policy drains the requests at 2.12605 requests/s. An oracle with unlimited cache and advance knowledge of every output can achieve at most 2.19943. That leaves at most 3.46% more throughput under the timing curve. The same calculation on the coding trace leaves at most 0.58%. On the original conversation arrival stream, exactly four replicas are necessary and sufficient for 99% of the requests to finish within 30 seconds. These claims concern the recorded requests and the model below.

## Inputs and assumptions

Microsoft's traces supply invocation timestamps and token counts. The coding trace has 8,819 requests, 18,059,974 prompt tokens and 245,896 generated tokens. The conversation trace has 19,366 requests, 22,361,870 prompt tokens and 4,088,665 generated tokens. The data are distributed under CC BY. Attribution goes to Pratyush Patel, Esha Choukse, Chaojie Zhang, Aashaka Shah, Íñigo Goiri, Saeed Maleki and Ricardo Bianchini, ISCA 2024. [Dataset and schema](https://github.com/Azure/AzurePublicDataset/blob/790921015d50dd6aae7f7e47f39ba0e235ad6b08/AzureLLMInferenceDataset2023.md) · [Splitwise paper](https://www.microsoft.com/en-us/research/publication/splitwise-efficient-generative-llm-inference-using-phase-splitting/)

A separate source fits CodeLlama-34B on one A100 80 GB with batch duration
\(t(b)=11.28+35.47\lceil b/128\rceil\) milliseconds for \(b>0\). Our chosen limits are 1,024 tokens and 32 distinct requests per synchronized batch, with one post-prefill decode token per request per batch. A prompt can be chunked. A partial prompt and a decode from that request cannot share a batch. The final prompt pass emits the first output token, so post-prefill steps are \(D=G-1\). The CLI can also charge \(D=G\). The model excludes prefix sharing, speculation, prefill/decode disaggregation and transfer time. One cached token is a unit of stored KV state. The budget represents usable KV space after other allocations. Physical pages, fragmentation, implementation overheads and attention costs that vary with context are outside the model. The published fit and the public Azure logs came from separate studies. [Dai et al., §2.3, Fig. 6 and Appendix A](https://arxiv.org/html/2504.07347v3#S2.SS3)

## Throughput and memory

All requests are initially waiting, in timestamp order. Rates divide the number of finished requests by the time to drain the entire list on one replica. They characterize saturated service on this list. The paired replays use the same ordering, output convention, limit of 2,048 post-prefill decode steps and 65,536-token usable KV budget. The limit of 2,048 is a hypothetical service contract covering every observed request. Online decisions use it and the observable end-of-sequence signal.

| Recorded workload | Best fixed target among eight, requests/s | Feedback, requests/s | Ceiling for every policy, requests/s | Possible gain over feedback | Peak live KV tokens under feedback |
|---|---:|---:|---:|---:|---:|
| Coding | 1.66329 (1,024 tokens) | 1.66329 | 1.67285 | ≤0.58% | 63,301 |
| Conversation | 1.98186 (128 tokens) | 2.12605 | 2.19943 | ≤3.46% | 62,972 |

Fixed targets were 128 through 1,024 in increments of 128. Feedback uses 1,024 while fewer than 32 requests can decode, then uses 128 while prompts are available and at least 32 requests can decode. The threshold was selected after exploring these traces. Both replays reserve up to two batch positions for prompts while they are pending and cycle through eligible decoders. Both use the same cache guard. The feedback gain on conversation is 7.28% over the best tested fixed target. The effect of reserving memory for every request's entire declared maximum is larger. With that alternate admission rule the best of the eight fixed targets achieves 1.69399 requests/s, giving a combined gain of 25.51% when changing both admission and batching.

The guard has a simple safety proof. Write \(C\) for cache tokens, \(B\) for the batch token cap, and \(U\) for the configured bound on decode steps. Every arriving request must individually satisfy \(P+U\le C\). Charge one new KV entry per processed token and release finished contexts at batch end, after allocating this batch's entries. If current occupancy plus \(B+U\) fits, allow an ordinary batch. This leaves at least \(U\) entries free. Otherwise finish one decode-eligible request alone, checking for end of sequence at each step. Its remaining requirement is at most \(U\), and on completion occupancy is no greater than before the drain. If no request can decode, FIFO chunking leaves at most one partially processed prompt. That request can finish alone under the individual fit condition. These facts prove safety by induction and guarantee progress on a finite backlog. There is no eviction or output-length prediction. The guard's worst-case speed can be poor. Closing admission early enough through feedback avoids spending most of the run in single-request recovery.

For comparison, removing the KV limit changes the apparent gain. On conversation at the 32-request cap, a fixed target of 1,024 gets 1.66391 requests/s and the two-scale policy with threshold 64 gets 2.17210, a 30.54% gain. Their peak KV footprints are respectively 19,938,782 and 121,671 tokens. Neither schedule fits the 65,536-token example. Tuning the fixed target in the unlimited-memory case gives 2.00133 requests/s at 128 tokens, reducing the gain to 8.53%. If the per-batch request cap rises to 100 with unlimited cache, the 1,024-target to feedback comparison falls to 1.39%. Benchmarking the baseline and checking residency both materially change the engineering decision.

### Why the ceiling covers every scheduler

Give an ordinary token a nonnegative time charge \(x\) and a decode token an additional charge \(y\). In a batch of \(b\) tokens, the number of decode steps is at most \(u_b=b\) for \(b\le K\) and at most \(K-1\) otherwise. In the latter case there must be a multi-token prompt occupying one position. Choose prices satisfying \(b x+u_b y\le t(b)\) for every batch size. Summing the inequalities gives the policy-independent lower bound on service time

\[
L=x\sum_i(P_i+D_i)+y\sum_iD_i.
\]

For a feasible replay taking time \(T\), the best possible throughput improvement is at most \(T/L-1\). The program maximizes this lower bound over two nonnegative prices, then checks all 1,024 inequalities with rational arithmetic. The coding charges in nanoseconds are \((288125,0)\), giving \(L=5271.83782\) seconds. Conversation uses \((2216875/8,11280000/31)\), giving \(L=8805.02449\) seconds. The relaxation gives the oracle unlimited cache and full output information. It therefore also bounds the memory-constrained causal policies. This price argument uses the same token/request geometry as the aggregate outer region in Dai et al. The separate replay supplies the feasible side of the comparison. [Dai et al., §6](https://arxiv.org/html/2504.07347v3#S6)

## Deadline and replica count

Here each request is released at its original timestamp. The service objective is end-to-end completion within 30 seconds for at least 99% of the requests. Each replica has the same timing curve and batch limits. A request's successive operations form a serial chain. The round-robin baseline routes at arrival and keeps each request on its assigned replica. A replica uses a 128-token target whenever it has a decode-ready request, otherwise 1,024. It reserves one position for pending prompts and serves eligible decoders in rotation. Every request eventually completes.

| Workload | 99th percentile of the time each request needs even alone | Inevitable misses with three replicas | Feasible replay | Minimum replicas on this trace |
|---|---:|---:|---|---|
| Coding | 12.31944 s | ≥181 of 8,819 (2.05%) | 8 replicas, 80 misses, p99 29.67753 s, peak 23,162 KV tokens per replica | 4 through 8 |
| Conversation | 28.34504 s | ≥300 of 19,366 (1.55%) | 4 replicas, 158 misses, p99 29.46213 s, peak 45,987 KV tokens per replica | **4** |

Both schedules fit the 65,536-token budget on the recorded inputs. The coding row uses round-robin routing. The conversation row uses the policy below. For comparison, round robin misses 2,341 conversation deadlines with four replicas. With five replicas it misses 138, with p99 28.99769 s and peak occupancy 33,211 tokens. At a 20-second conversation target the isolated p99 floor rules out every replica count, even with immediate service.

For an individual request, serial execution and the token cap give the isolated lower bound
\[
s(P,D)=11.28\lceil P/1024\rceil+35.47\lceil P/128\rceil+46.75D
\quad\text{milliseconds}.
\]
The two prompt lower bounds are simultaneously attained by full chunks followed by the remainder. Requests with \(s>d\) must miss regardless of dispatch, and are counted once.

For a time window \([a,b]\), consider other requests released inside it. A request due by \(b\) must spend its full time charge within the window to finish on time. For a later deadline \(h\), the prompt must finish by \(h-Dt(1)\). If this is at or before \(b\), charge the entire prompt and at least \(D-\lceil(h-b)/t(1)\rceil\) completed decode steps. These steps must finish by \(b\) because of serial decoding. Every charged operation of a timely request both starts and ends in the window. Thus the combined charges of timely requests are at most \(m(b-a)\) for \(m\) replicas. Remove the largest request charges first until the rest fit to obtain a lower bound on the number of misses, even if the oracle knows which requests to sacrifice. Summing over disjoint windows counts each request at most once. The code searches a grid of windows, so a larger family could strengthen the lower bound.

On conversation, 112 requests individually take more than 30 seconds. From 1,500 to 1,980 seconds after the first arrival, three replicas force at least another 188 misses among the other requests. This gives 300 misses against an allowance of 193. The proof is a single interval plus the individual lengths. The coding certificate uses four disjoint intervals in addition to its 20 individual misses. The CLI emits all intervals for inspection.

### A causal schedule on exactly four replicas

There are 193 allowed misses. At nominal timings, the schedule meets this budget with 158 misses, 35 to spare. Three replicas force at least 300, even with future knowledge and unlimited cache. The two certificates meet at four. Since the exhibited four-replica schedule peaks at 45,987 live KV tokens, the same minimum holds at every per-replica cache capacity at or above 45,987 tokens for this trace.

All four replicas use the same hardware. Two favor requests whose prompt lengths are 850 through 1,449 tokens inclusive. On this trace 8,073 requests fall in that band, and their median post-prefill output is 397 steps, compared with 92 for the other 11,293 requests. The band captures 613 of the 629 requests requiring at least 500 decode steps (97.46% recall). Its long-output rate is 613/8,073 = 7.59%, versus 629/19,366 = 3.25% overall and 16/11,293 = 0.142% outside the band. Its enrichment over the overall base rate is 2.34×. This prompted the following choices. The thresholds and routing weights were explored on the trace.

1. At arrival, give each replica a score in seconds by adding the time left in its current batch, queued prompt tokens divided by 2,000, the visible decode-ready count divided by eight, and a three-second penalty for assigning outside the preferred pair. Route to the lowest score. Break ties cyclically for each class. During a batch, the dispatcher uses the ready count visible at its start. New information about output completion becomes visible at the end.
2. On each replica, finish the current prompt chunk sequence first. Give waiting priority-class prompts precedence over ordinary prompts, with FIFO order within each class. When prompts are pending, reserve one of the 32 positions for them and rotate through eligible decoders. Fill remaining positions with prompt chunks up to the token target. A request stays on its assigned replica until completion.
3. Use a 1,024-token target when no decode is ready. Otherwise use 128. The two replicas favoring ordinary requests can raise that target to 384 when at least 4,000 local prompt tokens are pending.

The separate verifier consumes the proposed batches and the original trace. It checks arrival times, batch durations and non-overlap on each replica, unique IDs per batch, prompt completion before decode, a single decode per request per batch, permanent assignment, and peak KV occupancy *before* releasing completed contexts. It computes every completion time and requires every request to finish. No requests are dropped or removed from the denominator. [Generator and verifier](four_replicas.py)

| Four-replica policy and timing | Batches verified | Misses out of 19,366 | End-to-end p99 | Peak KV tokens on any replica |
|---|---:|---:|---:|---:|
| Fixed prompt band, nominal | 277,371 | 158 | 29.462127 s | 45,987 |
| Online classification, nominal | 273,946 | 176 | 29.634802 s | 46,609 |
| Fixed prompt band, 1% slower on every batch | 274,158 | 193 | 29.993723 s | 46,452 |

The online variant starts with an empty history. It groups prompt lengths into 256-token bins and updates a bin only after an output finishes. When a new request arrives, its bin receives priority if at least eight requests have completed in it and their mean post-prefill output was at least 320 steps. All routing weights and batch rules stay the same. This run tests whether the exact prompt band needs to be supplied in advance. Selection of the policy family and parameters used the trace, so generalization to a different traffic distribution remains an empirical question.

## What precision a hardware measurement would buy

For saturated throughput, suppose every relevant physical batch duration is between \((1-e)t(b)\) and \((1+e)t(b)\), uniformly over allowed batch mixes, context lengths and operating conditions, with the same token execution and cache assumptions. Upper-bound the elapsed time of the exhibited witness with the slow endpoint and price every candidate oracle batch with the fast endpoint. The physical throughput ratio is then at most \((T/L)(1+e)/(1-e)\). A paired predicted gain factor \(g\) between two witnesses is at least \(g(1-e)/(1+e)\); the witness batch sequences for the saturated replay are independent of clock time.

A uniform ±5% envelope would widen coding's nominal 0.58% residual ceiling to 11.17%, and conversation's 3.46% ceiling to 14.35%. It would still guarantee at least 13.5% for the combined 25.51% admission-and-batching improvement. The smaller 7.28% batching comparison has guaranteed positive sign under a symmetric error below 3.51%. These are sensitivities, not measured errors. The paper's reported fit quality does not supply a uniform timing envelope. For an existing system, a directly measured drain time for the same trace can replace the witness's upper time estimate. A valid fast-side envelope over all allowed batches is still needed for the oracle ceiling. Fleet replays need re-evaluation under changed timings because batch composition can depend on arrival times.

The earlier interval of four through five remains valid over a wider uniform ±3% batch-time envelope. Use the fast endpoint on every batch in the three-replica impossibility proof. Even then, 80 requests miss individually and another 152 must miss in the selected windows, for 232 misses against an allowance of 193. Use the slow endpoint for the five-replica replay. It misses 191 of 19,366, has p99 29.96134 seconds and peaks at 33,075 KV tokens per replica. An engine anywhere inside the envelope can emulate this schedule by waiting until each reserved batch end before making its next dispatch decision. Thus the four-or-five conclusion holds even if actual batch times vary by mix or context anywhere within that envelope. This requires a uniform timing envelope on the target system. The 3% figure quantifies the calibration accuracy sufficient for this decision. With a 4% slow endpoint the same five-replica witness misses 214, so it no longer proves sufficiency.

The **exact** four-replica result holds in the asymmetric envelope from 4% faster to 1% slower than the fit, for every allowed batch. At the fast endpoint, three replicas still force 212 misses (72 individually and 140 more in the same eight-minute window). At the slow endpoint, four replicas have 193 misses, exactly the allowance. On a faster physical execution the four-replica policy can retain its slow-endpoint dispatch times by padding each batch until its reserved end, so variable durations anywhere within these bounds give the same sufficiency guarantee. Peak cache occupancy in the padded execution is 46,452 tokens. There is no additional missed-request margin at this endpoint. The timing envelopes are conditions to validate on the intended engine, not measured uncertainty intervals.

## Transfer to a later release and selective decode acceleration

Microsoft released a separate week for each of two Azure services in its 2024 dataset. The 2023 four-replica code was frozen before inspecting these data (SHA-256 `8b2241d28ba8de618c1a3012342518d8ae89e509b252c7e60cbf65be2b089a66`). The original prompt band reverses direction on the later conversation release. Its long-output rate is 18,033/1,980,483 = 0.91% against 1,010,432/27,303,999 = 3.70% overall. Its recall drops to 1.78%. The four-replica policies at the original arrival times both exceed the KV limit in the first UTC hour of conversation. In the first coding hour, 65,100/77,540 requests miss for the fixed policy and 77,391 for the learner. Even a four-replica oracle must miss at least 32,487 on that hour. These are different workloads with different offered loads. Credit for the CC BY data goes to Jovan Stojkovic, Chaojie Zhang, Íñigo Goiri, Josep Torrellas and Esha Choukse, HPCA 2025. [Release and license](https://github.com/Azure/AzurePublicDataset/blob/77ed9f007086c68a9780a2091a1259523fef508d/AzureLLMInferenceDataset2024.md) · [DynamoLLM](https://arxiv.org/abs/2408.00741)

The isolated ordinary-service floor on conversation is 33.58756 seconds at p99, with 438,886 misses against a weekly allowance of 273,039. No number of ordinary replicas can meet this target under the fitted serial decoding model. On coding, the corresponding floor is 13.40936 seconds with 38,567 misses out of 16,803,695. This floor permits a 30-second target for coding in isolation.

The new theorem gives a policy for choosing which decode steps to accelerate without learning the future length. With an allowance of at most B fast steps per request, it covers every length a clairvoyant policy could cover under that same allowance, whenever the required service is available. With a constraint on mean fast work and an exact miss rate, the clairvoyant cost advantage can instead grow without bound. For an extra miss probability η, the achievable and necessary worst-case cost multipliers both have order 1/η. The paper also gives the optimal expected cost for a discrete conditional law. Late acceleration for unknown job sizes has antecedents in PACE and probabilistic voltage scheduling. Priority for the cost-versus-miss-slack result has not been established. [Proofs and related literature](selective-acceleration.pdf)

| 2024 conversation result | Fast allowance or policy | Outcome |
|---|---|---|
| Whole week, idealized 2× decode, immediate service, free switch | 153 fast steps maximum per request | At least 273,423 misses |
| Same assumptions | 154 fast steps maximum per request | 272,567 misses, 2.508% of all decode steps fast |
| Same empirical law, expected miss constraint | Mean-cost-optimal causal policy observing prefill-block count | 70.397 million expected fast steps, versus 11.552 million for a length oracle. The uniform-cap rule uses 71.569 million. |
| First-date calibration | 301 is the smallest isolated cap on May 12 | Used unchanged on May 13–18 |
| Next six dates at original arrival times, finite workers and 50 ms per handoff | 48 ordinary prefill, 38 ordinary decode, 1 fast decode | 167,945 misses of 24,823,330 (99.3234% on time). Zero fast workers force at least 378,697 misses against an allowance of 248,233. |
| All seven dates, same finite configuration and cap | 48 ordinary prefill, 38 ordinary decode, 1 fast decode | 193,501 misses of 27,303,999 (99.2913% on time) |

**Using a published premium hardware profile.** Dai et al., Fig. 6(a), fit a two-A100 CodeLlama-34B tensor-parallel worker with batch time `7.24 + 18.03 ceil(b/128)` ms. This gives a 25.27 ms small-batch tick alongside 46.75 ms on one A100. The same isolated analysis gives an exact cap of **168** over the later conversation week. Cap 167 forces 273,054 misses, 15 over the limit. Cap 168 gives 272,239 misses and uses 2.881% of all decode steps on the pair. For the empirical law restricted to prompt-block counts as side information, minimum expected fast work is 80.729 million steps versus 12.568 million with foresight. The uniform cap spends 82.205 million, 1.83% above this causal optimum. [Timing fit, §2.3 and Fig. 6(a)](https://arxiv.org/html/2504.07347v3#S2.SS3)

Day one selects cap 328 at the published premium speed. At this fixed cap for the following six dates, the same 48 ordinary prefill plus 38 ordinary decode workers, one two-A100 decode worker, and 50 ms handoffs yield **179,459 misses of 24,823,330 (99.2771% on time)**. The accelerated worker rejects 105,544 fast admissions and the requests finish on ordinary workers. Its high-water marks are 20 of 32 request slots and all 65,536 reserved KV tokens. The pair processes 6.034% of all decode steps. Applying the same cap and fleet to all seven days gives 205,760 misses out of 27,303,999. All-ordinary processing still forces 378,697 misses on the six evaluation dates. This is a sufficient configuration of 88 A100s, with an exact minimum of one tensor-parallel pair among configurations composed of these two worker types with enough ordinary capacity. The total GPU minimum and the economics of the 88-GPU construction are open.

The next hardware check is concrete. CodeLlama-34B's configuration has 48 layers, eight KV heads and 128 elements per head. In BF16, uncompressed keys and values occupy 196,608 bytes per context token. Moving an 8,000-token cache in 50 ms requires about **31.46 GB/s of payload bandwidth** for that copy alone. The replay assumes concurrent handoffs receive their required bandwidth and does not measure that property. [Model configuration](https://huggingface.co/codellama/CodeLlama-34b-hf/blob/main/config.json)

**What the finite construction pays for.** Ordinary prefills are FCFS and chunked up to 1,024 tokens. Each decoder has at most 32 live decode positions and 65,536 KV tokens. The accelerated decoder is assumed to emit one step for each of up to 32 distinct requests in 23.375 ms. The ordinary tick is 46.75 ms. Prefill-to-decode, ordinary-to-fast and fast-to-ordinary copies take 50 ms each under the selected profile, can overlap, and hold their source storage until completion. A permanently assigned ordinary slot reserves the prompt plus a configured upper bound of 2,048 post-prefill steps at arrival. Requests denied fast admission continue on the ordinary worker, and every request finishes. Under the idealized 2× timing, the six-date replay denies 43,499 fast admissions, reaches 18 concurrent fast slots and 65,536 reserved KV tokens, and runs 5.19% of decode steps on the fast worker. The 48-worker prefill choice and transfer profile were explored on this release. At 32 prefill workers the same six-date setup misses 9,007,884 requests. The exact result concerns the minimum number of accelerated workers with sufficient ordinary capacity. The ordinary fleet cost, physical speedup and copy-bandwidth assumptions remain to be established on an engine.

The finite replay groups consecutive identical operations into intervals, so it can certify 2.85 billion decode steps without emitting one record per token. Slot limits and synchronized ticks imply a legal batch at every occupied tick. A separate explicit, token-by-token implementation checks matching counters on synthetic traces with transfers, denial, contention, prompt-only jobs, late jobs and completion cleanup. [Interval replay](one_fast_worker.cpp) · [Independent tick replay](check_one_fast_worker.py) · [Exhaustive theorem checks](check_decode_budget.py)

## Shared bandwidth required on the 2024 workloads

The two Azure services make opposite demands on the hardware. The conversation workload requires a faster decode tier and can meet its aggregate 30-second p99 on a single shared link delivering 24 GB/s. The coding workload exceeds the capacity of a 25 GB/s shared link even with immediate, free compute. A 40 GB/s construction on ordinary GPUs serves it with no accelerated steps.

| Six evaluation dates | Miss budget | Pure traffic bound at the smaller link | Feasible causal replay |
|---|---:|---|---|
| Conversation, May 13–18, 24,823,330 requests | 248,233 | At 12.5 GB/s at least 1,764,104 must miss | 24 GB/s, 237,220 misses, 48 prefill GPUs, 36 ordinary decode GPUs, one dual-GPU decoder |
| Coding, May 11–16, 14,313,551 requests | 143,135 | At 25 GB/s at least 312,596 must miss | 40 GB/s, 32,851 misses, 96 prefill and 53 ordinary decode GPUs, no fast steps |

The dates are UTC. Every request finishes. [Final replay counters, including groups and maximum response times](shared-link-results.csv)

 Among ideal 100, 200 and 400 Gbit/s options the minimum link classes are therefore 200 Gbit/s for conversation and 400 Gbit/s for coding. They require sustained application payload rates and concurrently achievable compute times. At 200 Gbit/s, 24 GB/s consumes 96% of line rate before the per-transfer setup charge. Counts of ordinary GPUs are sufficient constructions. The conversation compute-only lower bound requires at least one accelerated worker even with unlimited ordinary GPUs. The coding construction uses only ordinary workers. The two cases were explored on the traces and do not estimate reliability on future traffic.

**Communication lower bound.** The architecture requires every request with post-prefill decode to transfer its full private prompt cache across a common cut. Each context token is 196,608 bytes in the assumed BF16 layout. In each arrival-time bin, give the oracle the whole link from the earliest arrival in the bin through its latest deadline. Keep the smallest payloads first until the interval's byte budget is exhausted. Each remaining request forces a distinct miss. Sum within a partition and take the maximum over seven UTC-aligned partitions with widths 30 seconds through 122,880 seconds. Membership partitions the requests, even when service windows overlap. The pure byte counts allow instantaneous compute, streaming, perfect forecasts and zero transfer setup. They allow 17.2 GB/s to be ruled out on conversation (256,393 forced misses), and 28.4 GB/s on coding (143,624). The 100/200/400 decision uses the wider-margin results in the table. The bound also tests uniform compression. If every cache shrinks by a factor of α, a link of rate R has the original byte budget at R/α. Even a 10% reduction in every cache leaves the 25 GB/s coding link below the ruled-out 28.4 GB/s rate (25/0.9 ≈ 27.78). Selectively compressing or keeping particular requests local requires a new per-request byte count. Full-cache movement across that cut is essential. Compression, colocation, cache sharing or alternate network paths can change the result. [Cut calculator](link_lower.hpp)

When the entire prompt computation precedes the copy and decoding follows it, narrow each request's window with the minimum prompt time and fastest possible decode. Charge the 9,015 individually impossible conversation requests first. At 17.3 GB/s, 239,745 more misses are necessary, for a total of 248,760. The independent calculation sorts payloads in the opposite order and directly counts the maximum number that fit.

**What the contended replay executes.** All forward and return copies share one nonpreemptive FIFO link. A copy occupies it for 100 microseconds plus its full payload divided by the selected decimal rate, rounded up to microseconds. The engine retains each source cache until completion. Two prefill buffers permit overlap with one ongoing prompt computation, subject to the same per-worker 65,536-token limit. Compute uses the published single- and dual-A100 profiles. A zero-decode request can finish on its prompt worker. The premium decision observes the actual completion time of the queued prompt transfer and reserves enough cache for the chosen fast block. It estimates the cost of entering fast service using an unloaded transfer and a full tick of grid slack. The replay charges the actual queued transfer. An arriving request can wait for a free prompt worker and an ordinary decode reservation. The coding trace contains 1,215 requests beyond the 2,048-step conversation contract, with a maximum of 4,999. All coding results use a declared 8,192-step bound. The 38-ordinary-decoder, 24 GB/s shortest-prompt policy with that bound misses 821,506 on coding. [Event replay](linked_fleet.hpp) · [Compute profiles](https://arxiv.org/html/2504.07347v3#S2.SS3) · [Model configuration](https://huggingface.co/codellama/CodeLlama-34b-hf/blob/main/config.json)

| Conversation admission at cap 328, two buffers | GB/s | Misses | Longest response |
|---|---:|---:|---:|
| Arrival order | 25 | 1,095,413 | 96.34 s |
| Shortest visible prompt first | 25 | 208,227 | 9,503.89 s |
| Shortest prompt, serve the oldest once it has waited 600 s | 25 | 239,584 | 658.65 s |
| Shortest visible prompt first | 24 | 237,220 | 13,982.88 s |
| Same at 250 µs per-copy setup | 24 | 248,409 | 15,351.53 s |

At 25 GB/s the oldest-request override retains the aggregate target. Its miss rate among prompts of at least 4,096 tokens is 171,196/2,175,191 = 7.87%. The 600-second threshold governs priority at the next opportunity, and the maximum in the table is observed on this trace. The coding witness uses arrival order and has a 239.55 s worst response. The greater-than-two-hour conversation waits under unrestricted shortest-prompt priority are part of its cost. All tuning of admission order, aging, buffering and rates was exploratory. The setup figures are assumptions, not device measurements. This VPS exposes no GPU. The outstanding hardware experiment is concurrent KV movement, layout conversion and single/dual-GPU compute on the target fabric.

**Why the earlier 50 ms requirement was expensive.** For a frozen sequence of transfer releases r_i, payloads b_i and a common allowed duration h, a single FIFO link preserves every handoff exactly when its rate is at least the largest sum of payloads from i to j divided by r_j − r_i + h. This follows from the FIFO workload recurrence, and the maximizing interval is a matching lower bound. On the original conversation replay, 45,853 cache tokens in an 81,688 µs interval force 110.359742 GB/s to reproduce *every* 50 ms window. Queuing the transfers allows a 24 GB/s link to meet the actual aggregate deadline objective. The density formula is a deterministic queueing calculation. [Implementation](fabric_audit.hpp) · [Network calculus background](https://leboudec.github.io/netcal/)

**Shared fast slots and predictor information.** A two-step synchronized cohort gives an exact decision problem. An oracle saves all m long requests with m fast slots. With k fast slots and no distinguishing signal at arrival, every causal scheduler misses at least m(1−k/n) in expectation and uniform selection attains equality. With a signal, the achievable improvement is its expected top-k overlap with the long set. The proof gives the exact minimum mutual information for any desired overlap. For ten unknown long requests among 100, ten fast slots and one expected miss require 33.146 bits of information before the first allocation. Ninety slots require none. For equal numbers of slots and long jobs, one scheduling miss gives Hamming distance two. The 33.146-bit value follows directly from Weidmann and Vetterli’s fixed-weight formula. A predictor that reveals the ten long labels only up to cyclic rotation carries at least 37.33 bits yet leaves every label equally likely and yields nine expected misses. The expected overlap of the chosen slots with the long jobs determines scheduling performance in this cohort. [Weidmann and Vetterli, 2012](https://doi.org/10.1109/TIT.2012.2201335) [Proof and applications](selective-acceleration.pdf) · [Information calculation](cohort_information.py)

The held-out release's SHA-256 digests, source and license appear below. To recreate the bounds and constructive schedules from the CSVs use the following additional commands. The full independent scans are optional for small fixture tests.

```sh
c++ -std=c++17 -O3 -Wall -Wextra one_fast_worker.cpp -o /var/tmp/one-fast-worker
conv=/var/tmp/fresh-azure-2024-conv.csv
coding=/var/tmp/fresh-azure-2024-code.csv
/var/tmp/one-fast-worker "$conv" --bytes-bound 2024-05-13
/var/tmp/one-fast-worker "$conv" --cut-bound 2024-05-13
/var/tmp/one-fast-worker "$coding" --bytes-bound 2024-05-11
/var/tmp/one-fast-worker "$conv" 328 2024-05-13 48 50000 25270 --fabric
/var/tmp/one-fast-worker "$conv" 328 2024-05-13 48 100 25270 --link 24000 38 2 short-ready
/var/tmp/one-fast-worker "$conv" 328 2024-05-13 48 100 25270 --link 25000 38 2 short-ready 600
/var/tmp/one-fast-worker "$coding" 0 2024-05-11 96 100 25270 --link 40000 64 2 fifo-ready --decode-bound=8192
python3 check_link.py /var/tmp/one-fast-worker --full-cut "$conv"
python3 check_link.py /var/tmp/one-fast-worker --full-bytes "$conv" 2024-05-13 12500 7680
python3 check_link.py /var/tmp/one-fast-worker --full-bytes "$coding" 2024-05-11 25000 1920
python3 cohort_information.py
```

## Keeping the coding cache on the same GPU

The 400 Gbit/s result above assumes that every coding request with decode work sends its private prompt cache across the same link. On the same 14,313,551 requests and the same 30-second deadline, keeping prompt and decode together meets the target on 80 ordinary A100s in the timing model. This uses 69 fewer GPUs than the earlier 149-GPU construction. It generates zero interworker KV transfers. Ordinary request traffic is outside this byte count. Colocating chunked prefill with decode has prior systems implementations. The contribution here is the comparison against explicit service and bandwidth bounds on this trace. [Sarathi](https://www.microsoft.com/en-us/research/wp-content/uploads/2023/09/sarathi_preprint-6507c9fc0ce1b.pdf) · [Batch timing fit](https://arxiv.org/html/2504.07347v3#S2.SS3)

| Configuration | Misses out of 14,313,551 | Misses per prompt-length group, shortest first | Longest response |
|---|---:|---:|---:|
| 149 ordinary GPUs, separate stages, 40 GB/s | 32,851 | — | 239.555 s |
| 80 ordinary GPUs, local KV | 33,207 | 8,097 / 17,821 / 7,289 | 244.835 s |
| 96 ordinary GPUs, local KV | 32,773 | 8,020 / 17,573 / 7,180 | 236.571 s |
| Unlimited ordinary GPUs, isolated lower bound at nominal timing | 32,692 | 8,016 / 17,528 / 7,148 | 235.957 s |
| 96 ordinary GPUs, local KV, all batches 20% slower | 48,187 | 11,155 / 25,048 / 11,984 | 291.880 s |

Group denominators are 3,912,089 for prompts below 1,024 tokens, 7,766,384 for 1,024–4,095 and 2,635,078 for 4,096 or more. All three groups pass individually in each local run shown. With 80 GPUs the largest group's miss rate is 0.277% at nominal timing. At 2.5% slower timing it reaches 27,825/2,635,078, exceeding 1% while the aggregate still passes. With 96 GPUs and 20% slower timing every group's miss rate is at most 0.455%. Faster batches can be paced to the slow-end schedule. These runs are exploratory CPU replays. A physical deployment still needs a timing envelope valid for its actual batch compositions and contexts.

An isolated request with prompt length \(P\) and \(D\) subsequent decode steps needs at least \(11.28\lceil P/1024\rceil +35.47\lceil P/128\rceil+46.75D\) milliseconds on ordinary GPUs. Its own phases are sequential, and all other requests can only increase each batch charge. This floor is attained with full prompt chunks, one possible remainder, and isolated decode. Under the nominal fit, the 96-GPU schedule therefore incurs at most **81 avoidable misses over the entire trace**. Even infinite ordinary capacity and full information can improve its worst response by at most **0.613837 seconds** (236.570997 − 235.957160). The 81 are the only extra late requests in any subgroup one might inspect, and the extra counts in the three predefined groups are 4, 45 and 32, respectively.

Two lower bounds survive optional local routing. First, at 25 GB/s no more than \(N-312{,}596\) requests can finish on time with all mandated bytes transferred, even if the others get a free bypass and compute is instantaneous. With 143,135 allowed misses, at least **169,461 on-time requests** must avoid some mandatory transfer bytes. Second, each ordinary GPU processes at most 1,024 tokens per 295.04 ms. Thus 41 GPUs supply prompt compute at most equivalent to 27.978 GB/s in the units of the pure-byte certificate (196,608 bytes per prompt token). Even 28.4 GB/s forces 143,624 misses. The same disjoint groups bound useful prompt work between release and deadline, regardless of cache placement. This gives **42 to 80** for the minimum ordinary GPU count at nominal timing, under private prompts and this batch model. The lower bound allows free decode and perfect future knowledge.

The policy takes waiting requests in FIFO order. The worker holding each cache decodes its ready requests once per batch, then fills the remaining space with chunks of resident or new prompts. It uses 1,024 tokens per prefill-only batch and up to 128 in mixed batches, reserving each prompt plus a declared 8,192 output steps on admission against the 65,536-token budget. Its only runtime output signal is completion. A separate streaming checker reads batch times, request IDs and token operations and verifies arrivals, sequencing, worker ownership, cache reservations, batch limits, fitted durations and completions. It checked 297,430,380 batches for the 80-GPU witness, 316,779,050 for 96 GPUs at nominal timing and 297,787,134 at the slow endpoint. [Policy](local_fleet.hpp) · [Batch checker](local_ledger.hpp)

To reproduce after compiling the driver and downloading the coding trace below, run from this directory.

```sh
coding=/var/tmp/fresh-azure-2024-code.csv
/var/tmp/one-fast-worker "$coding" --local-verify 2024-05-11 80 128 8192
/var/tmp/one-fast-worker "$coding" --local-verify 2024-05-11 96 128 8192
/var/tmp/one-fast-worker "$coding" --local-verify 2024-05-11 96 128 8192 12000
```

## Reproduce the 2024 results

Run these commands in this directory. The two downloads total approximately 1.83 GB. Date filters use the recorded UTC timestamps. The admission policy and calibration use no future output length.
 
```sh
base=https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024
for work in conv code; do
  curl -fLsS "$base/AzureLLMInferenceTrace_${work}_1week.csv" -o "/var/tmp/fresh-azure-2024-${work}.csv"
done
sha256sum /var/tmp/fresh-azure-2024-{conv,code}.csv
python3 check_decode_budget.py
python3 decode_budget.py /var/tmp/fresh-azure-2024-conv.csv --frontier --first-hour-csv /var/tmp/conv-first.csv
python3 decode_budget.py /var/tmp/fresh-azure-2024-code.csv --first-hour-csv /var/tmp/code-first.csv
python3 decode_budget.py /var/tmp/fresh-azure-2024-conv.csv --fast-us 25270 --frontier
c++ -std=c++17 -O3 -Wall -Wextra one_fast_worker.cpp -o /var/tmp/one-fast-worker
python3 check_one_fast_worker.py /var/tmp/one-fast-worker
/var/tmp/one-fast-worker /var/tmp/fresh-azure-2024-conv.csv 301 2024-05-13 48 50000
/var/tmp/one-fast-worker /var/tmp/fresh-azure-2024-conv.csv 301 - 48 50000
/var/tmp/one-fast-worker /var/tmp/fresh-azure-2024-conv.csv 328 2024-05-13 48 50000 25270
```

Expected SHA-256 values are `a0cc9b969a9bbf0fd811802cbf4323edd3a209ace791e3799ad4f9207f213941` for conversation and `71de5c55cbc35f8f1ed0b6b7806b4cd1e9764b0058469725a6aac98023a1448f` for coding. The first-hour files are accepted by the original `four_replicas.py` with and without `--learn`. A KV exception on either conversation replay is the recorded feasibility failure. The complete original data are used for the isolated and accelerated-worker calculations.

## Reproduce the 2023 results

From this directory, with Python 3.10 or newer and curl, fetch the two samples using the pinned source revision. No GPU or third-party Python libraries are required.

```sh
rev=790921015d50dd6aae7f7e47f39ba0e235ad6b08
for work in code conv; do
  curl -fsS "https://raw.githubusercontent.com/Azure/AzurePublicDataset/${rev}/data/AzureLLMInferenceTrace_${work}.csv" -o "/tmp/fresh-azure-2023-${work}.csv"
done
sha256sum /tmp/fresh-azure-2023-{code,conv}.csv
python3 check.py
for work in code conv; do
  python3 audit.py "/tmp/fresh-azure-2023-${work}.csv" --cache-tokens 65536 --decode-bound 2048 --admission drain --feedback-threshold 32 --fixed-sweep --show-windows
done
python3 audit.py /tmp/fresh-azure-2023-conv.csv --cache-tokens 65536 --decode-bound 2048 --admission reserve --feedback-threshold 32 --fixed-sweep
python3 four_replicas.py /tmp/fresh-azure-2023-conv.csv
python3 four_replicas.py /tmp/fresh-azure-2023-conv.csv --learn
python3 four_replicas.py /tmp/fresh-azure-2023-conv.csv --timing-bps 10100
python3 audit.py /tmp/fresh-azure-2023-conv.csv --fixed-ns 10828800 --block-ns 34051200 --test-servers 3 --show-windows
python3 fleet.py /tmp/fresh-azure-2023-conv.csv 5
python3 fleet.py /tmp/fresh-azure-2023-code.csv 8
python3 audit.py /tmp/fresh-azure-2023-conv.csv --fixed-ns 10941600 --block-ns 34405900 --test-servers 3
python3 fleet.py /tmp/fresh-azure-2023-conv.csv 5 --fixed-ns 11618400 --block-ns 36534100
```

The SHA-256 digests in order are `54e9a6d2a4bd06ba1e060304b900abbc74cbea53de96506e60fe5bb4f2277fb6` and `2f1e5b666d4e3055fdbba98598ce2ec307767b9064e03e2fa46676dbcc7d0bf8`. The checker independently enumerates legal batches and offline schedules for 60 makespan and 540 deadline comparisons. It also checks cache guards and multiple disjoint windows. These finite tests complement the inequalities above. [Audit program](audit.py) · [Causal fleet replay](fleet.py) · [Independent checks](check.py)

# Exact throughput when an unseen output can fill the cache

**Result.** On the 24-token machine in the preceding [capacity note](../adaptive-capacity.tex), assume the scheduler sees a request's prompt and each end-of-output signal. Eviction, recomputation and discarding are unavailable. With the boundary release rule below, the exact supremal stable rate of the variable-length workload is **11/43 requests per slot**. The earlier 8/9 cache-area upper bound applies even with advance knowledge of lengths. Uncertainty about which request will need the entire cache imposes a stronger bound on a causal scheduler. Reserving each final token before releasing completed requests gives a different exact rate, **1/6**. The two rules describe different accounting conventions.

[Standalone paper with the general capacity program, support-learning theorem and recovery example](finite-cache.pdf) · [Exact primal and dual solver](occupancy.py)

## Model and theorem

Take a cache of integer size $M\ge4$, a token cap $B\ge3$ and request cap $K\ge3$ per batch. All productive legal batches take two slots. A prompt of length one requires one batch operation, then a request needs $D$ separate decode operations. Independently for each request, $D=1$ with probability $1-p$ and $D=M-1$ with probability $p$, with $0<p<1$. Until the first decode finishes every request has the same observed prefix. A long output is identified at the end of its first decode. A request that has completed $h$ prompt and decode operations and has yet to depart stores $h$ tokens. Each batch operates on distinct requests, once per request. A waiting request uses zero cache. The marks are independent of the exogenous i.i.d. arrival counts per slot, with positive finite mean $\lambda$. The numerical example has $M=24$, $B=K=8$ and $p=1/22$. Bernoulli arrivals are enough to cross either variable-workload threshold.

* Under **boundary release**, all previous cache contents are retained for the full batch. At its end completed requests release their caches before surviving updates are stored. Capacity has to hold at both boundaries for every possible outcome. This permits reusing space freed by a completion in the same batch.
* Under **reserve before release**, the batch must additionally fit all new tokens simultaneously with all prebatch contents, including a token that ends a request. Release occurs after this reservation.

In both models a policy is causal, all arrivals count and length side information is absent. The stable-rate supremum is defined for unrestricted i.i.d. input counts of the specified rate. If counts are restricted to Bernoulli, attainable arrival rates also satisfy $\lambda\le1$. At strict interior loads the policies below serve every request and are positive recurrent on the accessible closed class for Bernoulli input. Above the stated rates, no policy keeps the queue stable from empty.

| Memory accounting | Supremal rate for general $p$ | At $M=24$, $p=1/22$ |
|---|---:|---:|
| Boundary release | $1/[2(1+p(M-3))]$ | $11/43$ |
| Reserve before release | $1/[2(2+p(M-2))]$ | $1/6$ |

### Converse under boundary release

Call the first decode of a job its **test**. Two jobs for which tests returned long each occupy at least two tokens. Neither can ever finish while the other remains, since one needs $M-1$ tokens resident before its terminal batch. Until that completion the other continues to occupy at least two. Every subsequent long job also lacks room to finish. This state causes growing backlog almost surely, by the positive rate of long arrivals. Deliberately withholding service from a trapped job does not release its cache.

Accordingly, a stabilizing scheduler cannot test two jobs in the same batch on an event of positive probability. They would both test long with probability $p^2$, producing this permanent obstruction. Equally, while a previous long job is in service, a new test is possible only in or after its terminal batch. Earlier overlap risks two tested longs with positive probability. The argument applies irrespective of other resident requests. Indeed, even three untested residents would have positive probability of all being long, and their three one-token prefixes would already exclude the first terminal decode of any of them.

After a short test, at least one batch separates its batch index from the next test's index. After a long test, at least $M-2$ batches separate those indices: the long job has $M-2$ decode steps left, and only its last step can coincide with the next test. The sequence of outcomes in test order has the same i.i.d. Bernoulli($p$) law as fresh unseen marks. This can be coupled by generating a fresh independent mark at each test, since scheduling sees no previous signal about that job. For any stabilizing policy there must be infinitely many tests. Their asymptotic frequency is at most
$$
1/[(1-p)+p(M-2)]
$$
per two-slot batch by the strong law. Each departing job requires a test, giving the first upper bound. A policy that does risk the irreversible state has a positive-probability divergent trajectory. The proof does not assume that a policy is obliged to complete any particular trapped job.

### A causal schedule that attains the bound

Gate $n$ jobs in arrival order. Begin by prefilling job 1. At each test of job $i$, also prefill job $i+1$ if it exists. After a short test, proceed to the next test immediately. After a long test of $i$, perform its next $M-3$ decodes alone. Combine its last decode with the test of $i+1$ and the prefill of $i+2$, when present. If the last job tests long, finish it. A cohort boundary discards no unfinished work.

Before the three-operation batch, the old long job has $M-1$ tokens and the job to be tested has one. At the next boundary the old job is gone, and the others use at most $2+1$ tokens. Other batches respect the same memory bound. This is exactly where release ordering matters. At most three operations per batch suffice, and each request starts decoding only after its prefill.

Writing $I_i=1$ for a long result, the index gap after test $i<n$ is $1+(M-3)I_i$. The first prefill and test require two batches. The final test requires $(M-2)I_n$ additional batches for its completion. Thus the number of batches is
$$
2+\sum_{i=1}^{n-1}[1+(M-3)I_i]+(M-2)I_n.
$$
The expected clearance in slots is $2[n(1+p(M-3))+1+p]$, which at the tabulated values equals $(43n+23)/11$. This is also the optimal expected makespan for an isolated cohort with finite expected completion time. Every such policy needs an initial prefill and first test, obeys each inter-test gap, and needs all the terminal job’s remaining operations if its test returns long. The i.i.d. marks in test order give the same expected lower bound for any causal choice of testing order. The attaining policy recognizes end-of-output and knows the two permitted lengths so it can identify a terminal long decode.

At cohort completion, gate all waiting requests. From empty advance one slot. No arrivals during service are consulted until the next cohort starts. Their length marks can be drawn at that next gate; conditional on cohort count they are fresh i.i.d. Consequently the expected next count given $n>0$ equals $\lambda$ times the displayed expected clearance. Strictly below the bound, the count has negative drift at least proportional to $n$ outside a finite set, giving positive recurrence. Summing this drift up to a return to the set controls the expected sum of the cohort counts during an excursion. Clearance times are bounded by a constant times $1+n$, so the return also has finite expected slot duration. With Bernoulli input of rate less than one the empty system is accessible. No behavior at the critical point is needed for the supremum.

### All output distributions that can fill the cache

The same result holds for an arbitrary hidden positive integer output length $D\le M-1$ with $q=\Pr(D=M-1)>0$. A job emits only an end-of-output signal. Its observed continuation at any earlier stage still gives positive conditional probability to the maximum. The boundary-release capacity is exactly
$$
\frac{1}{2(\mathbb E D-q)}.
$$
To see the sharper form of the test-gap bound, condition on the observable history before each prospective batch. If an older tested request is unfinished and has fewer than $M-1$ cached tokens, a simultaneous new test risks a permanent trap: on the positive-probability event that the older request and the newcomer both have maximum length, both will remain live with at least two tokens after that batch. Thus when a tested request actually has $D=d<M-1$, its successor may be tested only *after* the completion batch. The test index gap is at least $d$. When $d=M-1$, its final batch can coincide with the next test and the gap is at least $d-1$. This yields the upper bound by averaging the test sequence as above.

The policy still prefills one job ahead. After each test that does not finish, continue the job alone until it finishes or has accumulated $M-1$ tokens. In the latter case its next decode is known to finish and can share the batch with the next test and the subsequent prefill. Track age and EOS only. The construction attains each test gap $D_i-\mathbf1_{D_i=M-1}$ and needs $D_n-1$ cleanup batches after the final test of a cohort. The exact optimum expected clearance time is $2[n(\mathbb E D-q)+1+q]$ slots. This scheduler uses the physical maximum length and does not consult the output law.

Under reserve before release the same support condition gives capacity $1/[2(1+\mathbb E D)]$. The two-resident trap has positive conditional probability for any two surviving jobs. Their observed ages never exclude an output of maximum length. The argument in the next section then forces serial service, including when the distribution has intermediate lengths that could finish unexpectedly. More precisely a live request with fewer than $M-1$ tokens has a positive chance to survive its next operation; a simultaneous prefill would then result in two potentially maximum-length residents.

### Reserve before release

Under this rule one long job needs all $M$ positions during its final operation. If two residents are present at a boundary, each is either known long or as yet untested. With positive conditional probability both are long; on that event neither can ever finish. Each pins at least one token forever, excluding the completion of every other long. Thus two simultaneous residents after any batch must have probability zero in a stable system.

Testing an unresolved request alongside a new prefill would leave two residents if the test returns long, which occurs with probability $p$. A nonterminal operation on a known long also leaves that job live. A terminal operation on a known long already needs all $M$ capacity before release, ruling out a simultaneous prefill. There is no job known to be short with service still outstanding: its first test completes it. These exhaust possible overlaps, including batches consisting entirely of new prefills. Hence any stabilizing policy can use at most one productive token per batch. Each job requires an average of $2+p(M-2)$ such tokens, giving the second upper bound by the strong law and bounded unfinished work per job (if offered work exceeds service, backlog grows linearly). Serial FIFO service attains every strict interior rate by the ordinary workload drift.

## Consequences of the information restriction

* For $M=3K$, $B=K\ge3$ and $p=1/(M-2)$, the mean output is two. The boundary-release formula gives $(M-2)/[2(2M-5)]$ and the reserve-before-release formula gives $1/6$. At $M=24$ an arrival rate of $1/4$ lies strictly between the two suprema. On the same machine jobs with deterministic $D=2$ can be served in batches of $K$, yielding exact capacity $K/6$ for unrestricted arrival counts.
* At fixed $M=3K$ and $B=K\ge3$, the boundary-release capacity tends to $1/2$ as $p\downarrow0$, but equals $K/4$ at $p=0$: run $K$ short jobs together for two batches. The reserve-before-release limit is $1/4$, with the same value $K/4$ at zero. These compare systems with *known* support for their length law; the zero-probability endpoint removes a permanent deadlock risk. The discontinuity concerns infinite-horizon stability. A policy allowed to restart, evict, or drop jobs is a different model.
* Even on the **same** mixed workload, advance knowledge of output lengths can give an unbounded throughput factor across machines. A scheduler given lengths at arrival sorts each gated cohort into groups of up to $K$ short jobs for two batches each and single long jobs for $M$ batches each. Peak memory fits under either rule when $M=3K$. For $n$ jobs the expected time is at most $2n[2(1-p)/K+pM]+4$ slots. The same cohort argument gives a clairvoyant capacity of at least $1/\{2[2(1-p)/K+pM]\}$. With $p=M^{-2}$ this lower bound grows on the order of $M$, while the blind boundary-release optimum tends to $1/2$. The scaling comparison permits i.i.d. multiple-arrival counts so that the offered rate can grow. It follows from persistent KV, no eviction and indistinguishable prefixes. The earlier clairvoyant memory-time bound alone does not imply this separation.

Unknown demand and advance capacity checks are familiar in resource allocation and in LLM serving. AWS Neuron documents a scheduler deadlock under memory holdback and a deployment without preemption. Feng et al. allow eviction and discarded cache in a competitive-analysis model. These are useful distinctions for assessing the scope and novelty of the stochastic rates derived here. [AWS Neuron scheduler design](https://awsdocs-neuron.readthedocs-hosted.com/en/v2.33.1/vllm-neuron/docs/design/vllm/neuron-scheduler.html) · [Feng et al.](https://arxiv.org/abs/2607.09248)

**Reproduction.** From the workspace root run `python3 complexity/queueing-scheduling/packing/cache/check.py`. It executes the causal batch construction against every binary output string up to the stated finite horizon, checks token precedence, both cache boundaries, exact time and the claim that three simultaneous operations suffice. A second independent reachability search checks for permanent traps on small caches. The proofs above apply to all input lengths.

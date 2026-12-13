# Costly interruptions and two-server scheduling

## 1. The value of interrupting a job

Consider a unit-speed server. A pause consumes a fixed time $v>0$, work already done is retained, and dispatch after a completion and resumption are free. Scully poses the stochastic mean-response optimization problem and also asks whether finite mean response is achievable for arbitrary service distributions at every subcritical load. Ramakrishna, Peng and Scully analyze class-based priority with pause and resume overhead. The results below use the pause-only convention. Their novelty has not been established. [Scully (2019)](https://ziv.codes/scully_open_2019/scully_open_2019.pdf) · [Ramakrishna, Peng and Scully (2026)](https://arxiv.org/abs/2605.01522)

### The exact boundary for nonpreemptive optimality

For known i.i.d. positive sizes, Poisson arrivals and a fixed pause cost, let $\rho_x=\lambda\mathbb E[S\mathbf 1_{S\le x}]$ and $D(y)=\int_y^\infty dx/[x^2(1-\rho_x)]$. If $a,b$ are the essential endpoints and $b<\infty$, shortest-job-first with no interruptions minimizes stationary mean response over all causal policies exactly when $v\ge b(1-D(b)/D(a))$. A workload identity prices the consequences of each interruption and dispatch at every queue length. For lower costs, a policy interrupting at most once per busy period beats every nonpreemptive policy. An optimal policy below the boundary is still unknown. The proof includes idling, continuous sizes, and independent random pause durations with finite second moment. [Proof, near-boundary bounds and examples](optimal-interruption-boundary.tex) · [TeX](optimal-interruption-boundary.tex)

For a fixed law with $0<a<b<\infty$, any positive fixed pause cost makes uninterrupted shortest-job-first exactly optimal at all sufficiently high loads. If sizes approach zero the boundary is $b$ at every load. If they are unbounded above, some policy gains from interruption at every finite pause cost. For sizes 1 and 4 with equal probabilities and arrival rate $1/4$, the cost boundary is $9/4$ and the optimum above it is $397/84$. At unit pause cost for this same size mix, shortest-job-first is optimal precisely at loads of at least $10/11$. A separate workload with unbounded dyadic job sizes has known-size optimum between 3.8726025 and 5.5509290. The upper policy checkpoints only large jobs. [Finite-size calculation and paired replay](check_optimal_boundary.py) · [Dyadic bound with full tail](check_optimal_dyadic.py)

### Exact clearing decision

One job in service has residual $r$. There are $m$ waiting jobs with known sizes $w_1,\ldots,w_m$, and arrivals have stopped. The objective is the sum of completion times measured from now. Write $z_+=\max(z,0)$. The optimal decision is to interrupt immediately if

$$
\sum_{i=1}^m (r-w_i)_+ > (m+1)v.
$$

Keep serving the incumbent if the reverse inequality holds. Either decision is optimal at equality when at least one shorter job waits. After the first interruption or completion, drain in increasing size order.

**Proof.** Let $C$ be the cost of completing the incumbent first, then serving waiting jobs in increasing size order. Reordering a list by an adjacent exchange to put a shorter job first saves the size difference in summed completion times. If the incumbent is paused at time $t<r$, every job incurs $v$ delay. With the remaining work available together, shortest-first minimizes the cost even among freely preemptive schedules. On one server this follows by serving jobs to completion in their given completion order, which can only advance their completions, and then sorting by adjacent exchanges. Moving the incumbent of residual $r-t$ behind each shorter job saves $\sum_i(r-t-w_i)_+$. Thus the cost of a schedule making its first pause at $t$ is at least

$$
C+(m+1)v-\sum_i(r-t-w_i)_+.
$$

The bound is smallest at $t=0$. Whenever pausing strictly improves the cost, an available shorter job can be selected and the bound is attained.

With $v=2,r=6$, a sole waiting job of size 1 makes interruption better by one unit. Adding a waiting job of size 8 makes interruption worse by one unit. The additional job incurs the pause delay even though it runs last. This gives two exact boundary conditions for any stochastic value-function approximation.

The two signs also yield a [strict stationary counterexample to constant-gap optimality](constant-gap.md) on a single positive-rate M/G/1 instance. A separate [two-size family at load 3/4](gap-ratio.md) forces every stable constant gap to leave a long uninterrupted service segment, giving an unbounded approximation ratio even for the best-tuned gap.

### A numerical mean for an infinite-variance queue

For size $2^j$ with probability $2/3^{j+1}$, unit pause, unit base quantum and Poisson rate $3/8$, the offered load is $3/4$. The depth policy has stationary mean response in $[9.918587615564,9.918587615565]$ time units. FCFS has infinite mean on these same arrivals. The calculation encloses the contributions of all service sizes and all interruption depths using outward rational arithmetic. For every positive real $p$, response and service have finite $p$th moment exactly when $p<\log_2 3$. [Proof and error bounds](depth-quantum.tex) · [Reproduce the numerical certificate](check_depth_heavy_tail.py)

### The optimal first-order cost in light traffic

Let arrivals be Poisson of rate $\lambda$, with i.i.d. positive sizes bounded by $D$. Consider work-conserving policies that reset at empty, start promptly, may interrupt only at an arrival, and take at most one pause per arrival. Allow arbitrary state-dependent decisions in this class. With independent generic sizes $S,X$, put

$$
A=\mathbb E\int_0^S\min(S-u,X+2v)\,du=\tfrac12\mathbb E\big[S^2-(S-X-2v)_+^2\big].
$$

The infimum of stationary mean response over this class is $\mathbb E S+\lambda A+O(\lambda^2)$ as $\lambda\downarrow0$. Any policy in the class that, upon an arrival to just one incumbent in service, interrupts exactly when $r-x>2v$ achieves that expansion. Tie-breaking can be arbitrary. The result permits arbitrary bounded size distributions including atoms. Relative to first-come first-served, the saving per arrival through first order is $\tfrac{\lambda}{2}\mathbb E[(S-X-2v)_+^2]+O(\lambda^2)$. Higher-order terms matter at fixed load.

**Proof.** Start a busy cycle with one arrival. If an additional job of size $x$ arrives at time $u<S$ and the system receives no more arrivals before it empties, continuing the incumbent adds $S-u$ to the sum of response times above the two service demands. Interrupting adds $x+2v$. The first arrival time has density $\lambda e^{-\lambda u}$. Integrating the better of these penalties therefore gives $\lambda A+O(\lambda^2)$ before accounting for cycles with more arrivals.

For uniform control of that error, drive a comparison M/D/1 queue with the same arrivals and service time $B=D+v$ per job. Up to the end of the real busy cycle, total service and overhead consumed cannot exceed $B$ times its arrival count. Hence its job count is bounded by the comparison busy period's total progeny $K$. For a real busy cycle with $K\ge3$, its total response is at most $BK^2$. To check $\mathbb E[K^2;K\ge3]=O(\lambda^2)$, observe that $K\ge n$ requires at least $n-1$ Poisson arrivals by $(n-1)B$. The Poisson exponential-moment bound gives $\Pr(K\ge n)\le(e\lambda B)^{n-1}$ for $\lambda B<1$. Summing this geometric bound with the quadratic weight proves the claim for sufficiently small $\lambda$. The hypothetical two-job penalty on this exceptional event is bounded as well. This controls both upper and lower first-order estimates uniformly over the stated class.

The real busy cycle's expected job count is $1+O(\lambda)$ by the same bound. Its expected sum of service times equals its expected job count times $\mathbb E S$, since admission of the next arrival to the cycle is determined before its independent size is observed. Divide the expected cycle excess response by its expected count to get the stationary per-job coefficient.

### Finite mean response for unbounded job sizes at a known subcritical load

Suppose $\rho=\lambda\mathbb E S<1$, sizes are i.i.d., and no second moment is assumed. Fix $q>\rho v/(1-\rho)$. A known upper bound on $\rho$ strictly below one suffices to choose $q$. The dispatcher need not know a job's size in advance.

At dispatch, select the unfinished job with latest **original** arrival time. Run it until completion or until it has received a full $q$ units of uninterrupted service. On completion, dispatch immediately. At a quantum boundary, continue for a fresh quantum if the incumbent is still newest. Otherwise pause it, spend $v$ time, and dispatch the newest unfinished job **at the end** of the overhead, including arrivals during that interval. Process coincident completions and arrivals before selecting a job.

Set $B(x)=x+v\lfloor x/q\rfloor$, and $b=\mathbb E[B(S)]$. The stationary mean response satisfies

$$
\mathbb E[T]\le\frac{q+v+b}{1-\lambda b}
\le \frac{q+v+(1+v/q)\mathbb E S}{1-(1+v/q)\rho}<\infty .
$$

**Proof.** Charge each pause to the quantum just served by the paused job. All charged quanta are disjoint, so a job of size $x$ uses at most $B(x)$ processor time including overhead. Since $\lambda b<1$, a comparison M/G/1 queue with service marks $B(S)$ has a finite expected busy period. An actual busy period starting from empty ends no later than the comparison busy period starting at the same first arrival. Until the actual queue empties, elapsed time consists entirely of service and overhead chargeable to jobs that have already arrived. If the comparison queue exhausted the full budgets of these jobs first, the actual queue would have finished them too. This gives finite mean regeneration time.

Tag a new arrival of size $x$. Its initial blocking by an older job consists of at most the remainder of a quantum plus a pause, bounded by $q+v$. If it arrives during a pause, only that pause's residual is needed. Once the next dispatch occurs, the scheduler only serves the tag and jobs newer than the tag until it finishes. Every subsequent pause charged during this interval belongs to one of these jobs. Start a virtual busy period at the tagged arrival with $q+v+B(x)$ units and add $B(S_j)$ for each future arrival during this period. The same budget argument gives a sample-path upper bound on the tagged response, independent of all earlier workload. From initial work $z$, the expected total busy time is $z/(1-\lambda b)$. For example, expose arrivals generation by generation while processing each generation's assigned work. Their expected work forms a geometric series starting with $z$ and ratio $\lambda b$. Average the conditional bound over $x$.

This is a load-tuned guarantee for the finiteness question. A separate recursive policy removes load tuning and preserves every finite positive service moment under a fixed interruption cost. Its proof also gives an exact moment criterion with independent random pause and restore costs. It resolves the existence question under these conventions. Finding a mean-optimal rule or a uniform approximation ratio remains open. [Standalone moment proof](depth-quantum.tex) · [Exact recursion and simulation](check_depth_quantum.py) Scully and Harchol-Balter obtained the same sufficient quantum threshold in equation (5.1) for mandatory periodic checkpoints. Their augmented job size is the same budget used here. The tagged-job argument above gives an explicit response bound under latest-arrival dispatch, including for infinite-variance sizes. Ordinary instantaneous LCFS preempt-resume has a substantial prior literature. [Scully and Harchol-Balter, §5 and Appendix B](https://ziv.codes/scully_how_2021/scully_how_2021.pdf) · [Núñez Queija, GI/GI/1 LCFS preempt-resume](https://ir.cwi.nl/pub/4411/04411D.pdf)

## 2. An exact two-server benchmark with uncertain future arrivals

Grosof and Hurtado-Lange prove that SEK-SMOD improves on SRPT in the stochastic multiserver model. Their practical variant's peak measured improvement of about 0.9% is experiment-specific. The construction below isolates the role of two future arrivals using different arrival assumptions and gives an optimum against which a solver can be checked. [Grosof and Hurtado-Lange, Theorem 4.1 and §7](https://arxiv.org/html/2510.25963v2)

Two unit-speed servers start with jobs of sizes $1,1,4$ at time zero. Independently, size-4 jobs may arrive at times 2 and 3 with probabilities $p$ and $h$. Each job occupies at most one processor. Migration and interruption are free. The controller observes which arrivals occur only when they happen. All events at a given time are processed before service decisions for the following interval.

Serve one short job and the long job at time 0, then use SRPT from time 1 onward. This policy minimizes total response on *every realization*, with expected total response $7+4(p+h)+ph$. SRPT from time zero costs an additional $ph$.

| Later arrivals | Optimum | SRPT |
|---|---:|---:|
| Neither | 7 | 7 |
| Time 2 alone | 11 | 11 |
| Time 3 alone | 11 | 11 |
| Times 2 and 3 | 16 | 17 |

**Proof.** The initial jobs finish at $1,2,4$ under the claimed policy. Their summed completion times under any schedule are at least 7, the shortest-processing-time optimum for the initial batch. With one subsequent job, it requires four additional units of response, and a free server is available at its arrival. This proves the first three rows. With both arrivals, relax their release times to zero. Batch SPT on all five jobs then has completion times $1,1,5,5,9$, so every feasible schedule for the original arrivals has summed completion times at least 21. Restoring the original release-time sum 5 gives a response lower bound of 16. The claimed schedule completes all jobs at $1,2,4,6,8$, attaining it. SRPT completes them at $1,1,5,6,9$. The batch lower bound uses optimality of SPT on identical processors even with preemptive migration allowed. [McNaughton (1959)](https://pubsonline.informs.org/doi/10.1287/mnsc.6.1.1) · [Grosof and Hurtado-Lange, §2.1](https://arxiv.org/html/2510.25963v2#S2.SS1)

The general model has Poisson arrivals indefinitely. Replacing the two possible future arrivals by a Poisson process changes the value of the decision. An extension should bound the contribution of three or more arrivals and compare against SEK-SMOD as well as SRPT.

## Reproduction

From the workspace root, run `python3 complexity/queueing-scheduling/scheduling/check.py`. It compares the single-server formula to an independent unit-step Bellman search for 1,008 batch states, checks the tagged busy-period inequality on 13,122 finite event traces including arrivals during overhead, and solves all four two-server branches by exact integer dynamic programming. The proofs establish the continuous-time statements. The finite checks test implementation and arithmetic.

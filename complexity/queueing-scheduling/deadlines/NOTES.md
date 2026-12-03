# The best on-time fraction for equal-size jobs

**Proved special case.** A single unit-speed processor serves jobs of size $s>0$. A job released at $r_i$ meets its deadline if it completes by $r_i+d$. Preemption and resumption are free. The following online rule attains the maximum on-time count on every finite arrival sequence, even against a scheduler that knows all future arrivals. The survey calls the underlying admission rule Drop-If-Hopeless. Here every arrival still receives service. [Harchol-Balter, §7.2](https://www.cs.cmu.edu/~harchol/Papers/tmp/QUESTA21.pdf#page=24)

For $d\ge s$, set $h=d-s$. Maintain the remaining workload $W$ of jobs promised an on-time finish. At arrival, add the new job to this queue exactly when $W\le h$. Serve its members in arrival order, with priority over all background jobs. Place all other arrivals in a background FCFS queue, whose service can be interrupted for a promised job. Every promised job finishes on time. An unpromised job faces more than $h$ units of higher-priority work, so it misses. If $d<s$, no job can meet the deadline. Under Poisson arrivals with $\rho=\lambda s<1$, the work-conserving server has the ordinary stable total-workload process. Every busy period ends almost surely, so background jobs eventually finish as well.

Panwar, Towsley and Wolf studied deadlines to begin service and proved shortest-time-to-extinction optimality for a discrete-time queue with unit service requirements. With fixed service time $s$, an on-time nonpreemptive finish requires starting by $r_i+d-s$. This identifies substantial overlap in the protected service problem. Here the sample-path comparison allows continuous release times, and rejected jobs receive preemptible background service. Eventual service on an infinite stream uses the separate subcritical-load assumption. Literature priority for this specialization is unresolved. [Panwar, Towsley and Wolf (1988)](https://doi.org/10.1145/48014.48019)

## Proof of pathwise optimality

Fix a feasible on-time subset of $m$ jobs in increasing order of their release times $b_1,\dots,b_m$, breaking ties by input order. For any $i\le j$, all $j-i+1$ jobs in this block must receive their service inside $[b_i,b_j+d]$. Hence $b_i+(j-i+1)s\le b_j+d$. Serving the subset in release order as soon as possible yields finish time $f_j=\max_{i\le j}(b_i+(j-i+1)s)$, so this schedule is feasible. The argument allows the original schedule to use preemption or idle time.

Compare the $j$th promised job with the $j$th job of the feasible subset. Suppose the $(j-1)$st promised job has input index no greater than its counterpart and finishes by $f_{j-1}$. If a $j$th job has yet to be promised when the arrival at $b_j$ is considered, then the rule can promise this arrival since $\max(b_j,f_{j-1})+s=f_j\le b_j+d$. Thus it always promises a $j$th job by that index. Its finish is at most $f_j$ by the same bound applied to its own, possibly earlier, arrival. The first step starts from an empty system. Therefore the rule attains at least $m$ on-time jobs for every feasible subset. This comparison applies on each arrival prefix. Future arrivals preserve all earlier promises. Taking arrival-average limits gives the optimal stationary on-time fraction.

## Poisson arrivals and exact capacity at a fixed deadline

Write $q=\Pr(T\le d)$ and let $F$ be the stationary CDF of promised workload. Between arrivals this workload falls at speed one when positive. It jumps by $s$ exactly when an arrival sees $W\le h$. Stationarity exists because the workload is bounded by $h+s$, and a sufficiently long arrival gap empties it. Poisson arrivals see the time-stationary distribution, giving $q=F(h)$. Work balance gives $1-F(0)=\lambda s q$. For $0<x<h$, downward level crossings occur at rate $F'(x)$ almost everywhere. An arrival crosses $x$ from below if its pre-arrival workload is in $(x-s,x]$. All such points are admissible. Equating rates gives

$$
F'(x)=\lambda [F(x)-F(x-s)], \qquad F(y)=0\quad(y<0).
$$

The sole atom is at zero because the workload moves at constant nonzero speed whenever positive. Define $G(x)=F(x)/F(0)$ on $[0,h]$. With initial value one, solving the delay equation successively on intervals of length $s$ yields

$$
G(x)=\sum_{j=0}^{\lfloor x/s\rfloor}
  \frac{[-\lambda(x-js)]^j}{j!}\,e^{\lambda(x-js)} .
$$

The $j=0$ term is $e^{\lambda x}$, including at zero. Differentiating on each interval and matching endpoints verifies the expression. Combining $q=F(0)G(h)$ and work balance gives

$$
q_{\rm optimal}=\frac{G(h)}{1+\rho G(h)}, \qquad
q_{\rm FCFS}=(1-\rho)G(h).
$$

Ordinary FCFS has the same crossing equation on $[0,h]$ and idle probability $1-\rho$. Its expression agrees with the classical M/D/1 waiting-time law. Workload-barrier and waiting-limit queues have an established literature. These calculations serve as a reproducible specialization. [Hyytiä et al., equation (2)](https://doi.org/10.1016/j.peva.2017.04.003) · [Waiting limits and level crossings](https://doi.org/10.2307/1427557)

**Numerical evaluation.** Take $s=1,d=2$ and require at least 99% of all arrivals to finish on time. Then $G(1)=e^\lambda$. The two success probabilities are $1/(\lambda+e^{-\lambda})$ and $(1-\lambda)e^\lambda$, respectively. Each is strictly decreasing for $0<\lambda<1$, so the root at 0.99 is the largest allowed rate.

| Service discipline | Maximum arrival rate per unit time |
| --- | ---: |
| FCFS | 0.13515728436 |
| Promised jobs first | 0.14558209958 |

The relative capacity gain is **7.7131%** in this model. Background jobs may wait longer after missing their deadline. A tail objective at one deadline counts all these outcomes equally. The multiserver light-tailed results of Yu et al. address asymptotic performance, with empirical differences at lighter load. [Yu et al., *A Tale of Two Traffics*](https://ziv.codes/yu_tale_2025/yu_tale_2025.pdf)

**Where the proof stops.** Give all arrivals a relative deadline of 40. A size-40 job arrives at time 0. Three size-10 jobs arrive at times 1, 2 and 3. Extending the promise test to $W+s_i\le d$ makes the first job the only on-time job. A scheduler can preempt it at time 1, finish the three small jobs at 11, 21 and 31, then resume the large job. Equal service times were needed to compare the finish of the $j$th promised job with $f_j$. A first extension is to determine an optimal causal rule for two specified service sizes under Poisson arrivals.

**Verified.** From the repository root, run the checker below. It compares the rule with a slot-by-slot offline preemptive optimization on short traces, computes the 99% roots, and compares the stationary formula with a seeded Poisson simulation at three deadlines.

    python3 complexity/queueing-scheduling/deadlines/check.py

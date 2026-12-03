# Resource packing and LLM batches

## The LLM outer bound can contain unstable workloads

**Proved under the cited model.** A point strictly inside the token-rate outer bound of Dai, Deng, Li and Peng can be unstable under every scheduling policy. Two workloads at the same point can even have identical arrival rates and mean prompt and decode lengths, with one stable and one unstable. This answers the universal sufficiency question in §6.3 in the negative. The necessary condition in Theorem 10 continues to hold. This is a direct derivation from their model. Priority in the literature has not been established. [Model, equations (6a–d)](https://arxiv.org/html/2504.07347v3#S3.SS1) · [Theorem 10 and discussion](https://arxiv.org/html/2504.07347v3#S6)

Use a single server in discrete time, i.i.d. Bernoulli request arrivals, no discards, and independent i.i.d. bounded request lengths. A batch selects at most two distinct requests and at most eight tokens. A request contributes either part of its unfinished prompt or one decode token after the prompt completes. The nonempty batch time is $t_b=1+\lceil b/4\rceil$ slots. These parameters give $k_{\max}=2\le b_0=4\mid b_{\max}=8$ and satisfy the stepping assumptions of Theorem 10.

**Outer-bound certificate.** Three vertices of the published polygon are

$$
A=(8/3,0),\qquad C=(3/2,1/2),\qquad D=(0,1).
$$

The point $z=(37/50,37/50)$ equals $(3A+7C+15D)/25$. The three points are noncollinear and all weights are positive, so $z$ lies strictly inside their triangle, hence strictly inside the outer bound.

**A request-level necessary inequality.** Call a request's appearance in one batch a visit. A request of prompt length $P$ and decode length $D_r$ needs at least $\lceil P/8\rceil + D_r$ visits. A nonempty batch takes at least two slots and supplies at most two visits. Thus stability requires

$$
\lambda\,\mathbb E[\lceil P/8\rceil+D_r]\le 1.
$$

For a pathwise proof, count remaining mandatory visits in the backlog, using the ceiling of the remaining prompt length divided by eight. A batch can reduce this count by at most its number of requests. Up to time $t$ at most $t+2$ visits can have been scheduled, including a possible batch crossing the endpoint. If the left side exceeds one, the strong law gives positive linear growth of the count almost surely. The bounded lengths then give positive linear growth of the request count. The same argument gives the general right side $k_{\max}/\min_{b>0} t_b$, with $b_{\max}$ replacing eight in the ceiling. It also applies to a scheduler that knows every length.

**Shortest counterexample.** Take $P=D_r=1$ and $\lambda=37/50$, giving the token vector $z$. Every request needs two visits. Required visits arrive at rate $37/25>1$. The exact supremal stabilizable arrival rate for this length law is $1/2$. Take requests in pairs, prefill both, then decode both. The two batches consume four slots. Below $1/2$, pairs accumulate more slowly than this service rate.

**Holding both means and the arrival process fixed.** Now use Bernoulli arrivals of rate $37/150$, with $D_r=3$. Compare the following prompt laws. Both have mean three and both give $z$.

| Prompt law | Expected minimum visits per request | Conclusion |
| --- | ---: | --- |
| $P=1$ with probability $7/8$, $P=17$ with probability $1/8$ | $17/4$ | Required visit rate $629/600>1$, unstable for every policy |
| $P=3$ always | $4$ | A feasible policy stabilizes this load |

For the second row, take the oldest $n$ requests when that many are waiting. For each $i=1,\ldots,n$ in order, do the following two batches.

1. Process the full prompt of request $i$ and one decode token from request $i-1$, if present.
2. Decode one token each from requests $i$ and $i-1$, omitting the predecessor when $i=1$.

Finish with two single-token batches for request $n$. Each request's three decode tokens occur in its own second batch and then in the two batches for the following index, or the final two batches. Every batch has one to four tokens and at most two distinct requests. The cohort takes $4n+4$ slots.

For $n=100$ the service rate is $100/404>37/150$. More formally, at cohort completions the queue satisfies $Q'=(Q-n)^+ + X$ with independent $X\sim\mathrm{Binomial}(4n+4,\lambda)$. Under Bernoulli arrivals an undersized cohort fills to exactly $n$ after a finite-mean wait. For $Q\ge n$ the drift is $(4n+4)\lambda-n<0$, giving positive recurrence of the reachable class by the drift criterion. Cycle durations have bounded mean. The same proof with two requests and four slots justifies the pair policy above. By taking $n$ large, the construction stabilizes every $0<\lambda<1/4$ when $P=D_r=3$. Four visits per request give the matching upper bound on the supremum. The construction addresses throughput and may impose large cohort waiting times.

**Verified.** The checker below uses rational arithmetic for the interior certificate and the offered loads. It executes the 100-request schedule, checks per-request precedence and both batch limits at every step, and counts elapsed slots.

```sh
python3 complexity/queueing-scheduling/packing/check.py
```

## A backfill decision with an uncertain release time

**Proved for a clearing queue.** Two identical GPUs are available. One runs a job with independent exponential residual time $R$ of rate $\mu>0$. Head job $H$ needs both GPUs for a known time $h>0$. Job $S$ needs one GPU for a known time $s\ge h$. Both are waiting at time zero. Jobs run to completion after launch. There are no further arrivals or informative signals about $R$ before completion. The objective is the expected sum of the three completion times.

Starting $S$ immediately is optimal if

$$
\mu s+e^{-\mu s}\le 2+\mu h.
$$

Above that threshold, wait for the running job and then serve $H,S$ in order. Both actions minimize at equality. For $\mu=h=1$, serving a bypass job of duration 2 immediately helps, while reserving the idle GPU wins for duration 3.

**Proof.** Once the running job finishes with $H,S$ still waiting, they must run serially and the shorter job $H$ can go first. Reserving gives $H,S$ completion times $R+h,R+h+s$. Immediate backfill gives $\max(R,s)+h,s$. The running job's completion time agrees in both schedules. The difference of the expected sums (backfill minus reserve) is

$$
\mathbb E[(s-R)^+]-\mathbb E[R]-h
=s-\frac{2-e^{-\mu s}}{\mu}-h.
$$

Before $R$ expires, a causal randomized policy can choose a timer $\tau\in[0,\infty]$ to start $S$ if the running job is still busy. The timer on a path of continued survival depends only on external randomization. If $R>\tau$, memorylessness resets the comparison to the same expected difference. If $R\le\tau$, serving $H$ first is optimal. Consequently the best cost difference for that timer equals the displayed difference times $\mathbb E[e^{-\mu\tau}]$. The extreme timers $0$ and $\infty$ achieve the two optimal regimes.

**Connection to general packing.** This is an exact check for a single backfill choice under uncertain release. The published quickswap analysis treats stochastic arrivals, one-server and all-server job types, and different priority dynamics. The MSR paper gives stability and response-time results for several preemption models. A follow-on question for this benchmark is whether a threshold persists when new one- and two-GPU jobs arrive while the timer runs. Arrival events then change the value of waiting. [Chen et al., *Improving nonpreemptive multiserver job scheduling with quickswap*](https://doi.org/10.1016/j.peva.2025.102525) · [Chen, Grosof and Berg, *Improving Multiresource Job Scheduling with Markovian Service Rate Policies*](https://doi.org/10.1145/3727117)

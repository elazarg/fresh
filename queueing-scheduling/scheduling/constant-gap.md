# A fixed preemption gap can be suboptimal in the Poisson model

**Proposition.** There is a single stable M/G/1 instance in which every nonnegative constant-gap SRPT policy has strictly greater stationary mean response time than another causal policy. In particular, adjusting the scalar gap to the offered load does not suffice for exact optimality on this instance. The construction provides no lower bound of practical significance on the percentage improvement. A separate two-size family gives an [unbounded approximation ratio](gap-ratio.md) even after tuning the gap to each input. This is a derivation for the stated policy class. Its priority in the literature has not been established. [Scully's formulation of constant-gap SRPT](https://ziv.codes/scully_open_2019/scully_open_2019.pdf)

Use unit server speed, independent Poisson arrivals of rate $\lambda=1/100000$, and i.i.d. sizes 1 or 8 with probability one half each. A pause costs $v=2$, preserves all service already received and blocks the server. Dispatch after a completion and resumption are free. Define the baseline precisely. For a constant $g\ge0$, pause an unfinished incumbent when a waiting job is shorter by more than $g$. On completion or at the end of a pause, start the available job with least remaining work. At other times the incumbent's residual decreases, so an interruption can occur only on an arrival, and there is at most one pause per arrival. Strict versus weak comparisons at the positive margins below give the same examples. All comparisons use the same arrivals and job sizes.

### Two observable situations

Measure time from the first arrival of a cycle started from empty, as specified below. In both situations that first job has size 8.

| Gap | Subsequent arrivals, in order | Decision that improves the clearing cost |
|---|---|---|
| $0\le g\le5$ | Size 8 at $s\in[1/4,1/2]$, then size 1 at $t\in[7/5,8/5]$ | Continue the incumbent |
| $g>5$ | Size 1 at $t\in[12/5,13/5]$ | Pause and start the short job |

In the first row, neither earlier job has finished and the second 8 never interrupted the first. At time $t$ the incumbent has residual $8-t$ and the waiting sizes are 1 and 8. The difference between the incumbent and the short job is $7-t\in[5.4,5.6]$, so the gap policy switches. When no further arrivals occur, switching adds $3v-(7-t)\ge0.4$ to summed completion times. In the second row there is only one waiting job. The difference is $7-t\in[4.4,4.6]$, so the gap policy continues. Switching would save $(7-t)-2v\ge0.4$. Both events have strictly positive probability. The event used for each intervention is known when the size-1 job arrives. The [clearing calculation](NOTES.md) gives the two margins directly.

### Regenerative comparison

Run a comparison M/D/1 workload with one mark $B=10$ per real arrival and service rate one. A comparison cycle consists of an idle period followed by its busy period. In each cycle the proposed policy follows the gap rule until the designated row first occurs as the initial prefix of that cycle's arrivals. At that arrival it takes the alternative decision once. It then follows the baseline dispatch rule on its own state until the next comparison cycle. More explicitly, when the alternative decision is to continue, do so until the next arrival or completion. When it is to pause, pay the usual overhead and dispatch the shortest available job at the end. After this single intervention, a gap violation left over from the previous decision is reconsidered only upon a new arrival. This ensures the clearing schedule on a path with no further arrivals and keeps interruptions chargeable to distinct arrivals. The comparison workload is computable from past arrivals alone.

Both real queues are empty at the end of every comparison busy period. From any real busy-period start, the total raw service for arrivals up to time $s$ is at most 8 per arrival and each arrival can cause at most 2 units of overhead. Before the real queue empties its server is continuously serving or pausing. Consequently it empties by the time the comparison workload (which has at least the new arrival's budget at this start) next empties. This argument also applies to any real busy period that starts before the comparison busy period ends. All comparison cycles hence supply common regeneration points. Their mean durations, mean job counts, and expected area under either real queue are finite since $\lambda B<1$ and the comparison busy period has finite second moment.

Condition now on the intervention, including the arrival times and sizes observed so far. The remaining comparison workload is at most $3B$, and each real system has at most three existing jobs. Start a fresh auxiliary busy period with three full jobs of size $B$ at this time and drive it by the same future Poisson arrivals, each of size $B$. Let $J$ count its total jobs including the three initial ones. It lasts $BJ$ and contains all future arrivals through the end of the current comparison cycle. Until that cycle ends, each real system has at most $J$ jobs simultaneously present. Its residual queue area is therefore at most $BJ^2$. Queue-area differences prior to the triggering decision are zero. If $J=3$, no new arrivals occur in the following $3B$ time and both queues clear, so the new policy saves at least $2/5$. If $J>3$, its excess cost over the baseline is at most $BJ^2$.

Write $\mu=B\lambda=10^{-4}$. Each job in the auxiliary M/D/1 busy period produces an independent Poisson($\mu$) number of new jobs during its service. For one ancestor the branching recursion gives mean total progeny $1/(1-\mu)$ and variance $\mu/(1-\mu)^3$. Summing three independent family trees gives

$$
\mathbb E J^2=\frac{9}{(1-\mu)^2}+\frac{3\mu}{(1-\mu)^3},
\qquad \Pr(J=3)=e^{-3\mu}\ge 1-3\mu .
$$

The conditional expected saving in queue area is at least

$$
\frac25(1-3\mu)
-B\left[\frac{9}{(1-\mu)^2}+\frac{3\mu}{(1-\mu)^3}-9(1-3\mu)\right] > 0.35 .
$$

The future Poisson process is fresh at the trigger because the trigger is a stopping time. Without a trigger the schedules coincide. Each comparison cycle has strictly positive trigger probability and therefore strictly positive expected saving. Summed response times equal queue area in a cycle that starts and ends empty. Dividing the saving by the shared expected arrival count per cycle proves strict improvement in stationary mean response time.

One can also exchange the order of the policy quantifiers. Let $P_0,P_1>0$ be the two prefix probabilities per comparison cycle and let $k$ be the common expected number of arrivals per cycle. The improvement per arrival is at least $\eta=0.35\min(P_0,P_1)/k$ for every choice of gap. Choose a gap whose cost lies within $\eta/2$ of the infimum over gaps. Its modified policy strictly beats even that infimum. This argument establishes existence without requiring the infimum to be attained.

The bound of 0.35 is **conditional on the rare intervention**. Its frequency in the first row is of order $\lambda^2$ per cycle. Only the sign of the steady-state improvement is certified here.

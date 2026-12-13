# An unbounded approximation ratio for constant-gap SRPT

**Theorem (working proof).** A single-server Poisson queue with two known job sizes, raw load $3/4$, and a fixed four-unit interruption delay can have an arbitrarily large ratio between the mean response of its best-tuned constant-gap SRPT policy and the optimal causal mean response. Each member of the family has bounded service times. The gap may depend on the entire input law. This answers the distribution-uniform constant-factor interpretation of Scully’s competitive-gap question under the pause-only, preempt-resume convention. Literature priority and external expert review remain open. [Scully, *M/G/1 Scheduling with Preemption Delays* (2019)](https://ziv.codes/scully_open_2019/scully_open_2019.pdf)

The same family defeats tuning for a percentile objective. Among size-one arrivals alone, each stable gap has 99th percentile at least $0.46L$, while a single causal comparison policy has conditional and unconditional 99th percentiles at most 23,800 for all $L$. The proof uses the residual time in the final uninterrupted part of each long job.

[Standalone proof (TeX source)](gap-ratio.tex) · [TeX source](gap-ratio.tex)

## Model and workload

A pause blocks the unit-speed server for $v$ time units and retains all service already received. Dispatch at a completion is free. Under a constant gap $g\ge0$, an arrival that is more than $g$ shorter than the incumbent's remaining work forces an interruption. At completion or the end of a pause the shortest available job starts. Equivalently, compare against the shortest waiting job continuously, since the incumbent's residual decreases between arrivals. Ties at a single residual level have zero service-time measure. The benchmark can use any causal policy with the same pause cost. Give an unstable policy, or one with infinite stationary mean response, cost $+\infty$.

For $L>2$, let independent Poisson processes offer the following work.

| Size | Arrival rate | Raw load |
|---:|---:|---:|
| $1$ | $a=1/2$ | $1/2$ |
| $L$ | $b=1/(4L)$ | $1/4$ |

Their superposition is an M/G/1 input with i.i.d. two-point size marks. Write $\lambda=a+b$, $S$ for the generic size, and $\rho=\lambda\mathbb E S=3/4$. Set $v=4$ throughout.

## Forced overhead versus unavoidable blocking

Put $h=\min(L,1+g)$. Suppose the gap policy has finite stationary mean response. Each completed long job receives $L-h$ units of actual service with remaining work above $h$. The fraction of time in such service is $b(L-h)$, independent of how often that service is fragmented. To see the conservation rigorously, endow each arriving long job with $L-h$ units of high-residual service. Its unconsumed part in a stationary queue has finite mean, bounded by $L$ times the mean job count. Balancing its arrivals and consumption proves the fraction. The same argument gives total actual service fraction $\rho$.

Every short arrival during that high-residual service immediately forces a pause. The pre-arrival server state is predictable, so Poisson sampling gives a rate $a b(L-h)$ of such arrivals. Their disjoint pauses occupy a fraction $v a b(L-h)$ of time. In this two-size instance they account for all pauses. Thus
\[
   \rho+vab(L-h)\le1,\qquad\text{and hence}\qquad h\ge L/2 .
\]
This is a necessary condition even if one searches over all real gaps separately at each $L$.

Once a long job's residual reaches $h$, neither type of arrival can interrupt it. A paused waiting job also has residual greater than $h$, since pauses can occur only while serving a long job above that threshold. The last $h$ units of each long job consequently run in an uninterrupted interval. For an arrival during that interval, the time until the long job finishes lower bounds its own wait. Over one interval the integral of this residual is $h^2/2$. The intervals finish at the long-job departure rate $b$, producing a time mean $b h^2/2$. Poisson arrivals of either type see that time mean. Thus for every gap,
\[
              \mathbb E T_g\ \ge\ b h^2/2\ \ge\ L/32
\]
whenever the stationary mean is finite. The lower bound $L/32$ also holds trivially for every other gap under the stated cost convention. For each $L$, taking $g\ge L$ removes all interruptions and gives an ordinary M/G/1 workload with bounded marks. Its mean stationary workload is finite, and each tagged job must finish by the next empty epoch, whose expected distance from arrival is finite.

## A causal comparator with a uniform bound

At every dispatch select the unfinished job with the latest original arrival time. Serve until completion or a quantum boundary of $q=24$ units of uninterrupted service. At a boundary pause only if a newer job is waiting, otherwise continue into the next quantum. Select the newest job at the **end** of overhead. Each pause can be charged to a distinct $q$ units of the paused job's service. Thus the total time for a job of size $x$, including its own charged overhead, is at most $B(x)=(1+v/q)x$. The comparison load is $\lambda\mathbb E B(S)=(7/6)(3/4)=7/8$.

Busy periods from empty are dominated by those of the M/G/1 with arrival marks $B(S)$ on the same Poisson path. Until the real queue first empties, every unit of elapsed time is either service or a charge against previously arrived jobs' budgets. It cannot stay busy past the point where the comparison workload drains. Hence the real system has finite-mean regenerations.

Tag an arrival of size $x$. The server can spend at most $q+v$ further time on older work before dispatching the tag or a newer job. Until the tag completes it will thereafter select only the tag and newer jobs. Give a virtual workload $q+v+B(x)$ at the tagged arrival and add $B(S_i)$ at every future arrival. The budget argument bounds the tagged response by the time this virtual workload takes to empty. That time has conditional mean $(q+v+B(x))/(1-\lambda\mathbb E B(S))$, by the compound-Poisson busy-period identity. Since $\mathbb E S=\rho/\lambda\le3/2$, averaging gives
\[
     \mathbb E T_{\rm opt}\ \le\ \mathbb E T_{\rm quantum}
       \ \le\ \frac{24+4+(7/6)(3/2)}{1-7/8}=238 .
\]
Together the bounds give
\[
     \frac{\inf_{g\ge0}\mathbb E T_g}{\inf_{\pi\ {\rm causal}}\mathbb E T_\pi}
            \ \ge\ \frac{L}{7616}\ \longrightarrow\ \infty .
\]
The numerator bound captures the service-time scale of the long jobs; the denominator estimate is deliberately loose. The result neither specifies an optimal policy nor estimates production effects. Fixed-quantum service budgets and constant-gap analysis both have prior literature. [Companion finite-mean analysis and references](NOTES.md) · [Ramakrishna, Peng and Scully on prior overhead models](https://arxiv.org/abs/2605.01522)

## Variant with interruptions only at arrivals

The separation survives if both the comparator and the gap rule can initiate a pause only at an arrival. In the comparator, give each dispatched incumbent a protected initial $q$ units of continuous service. At the first arrival after that protection expires, pause, pay $v$, and dispatch the latest job when the overhead ends. Completions still dispatch immediately. Every pause is backed by $q$ disjoint units, so the same budgets and regeneration bound apply.

From a tagged arrival at time 0, let $U$ be the time from $q$ to the first later arrival. This has mean $1/\lambda$. If an older incumbent is still running without a dispatch at time $q$, it has become eligible and must yield by $q+U+v$. An older pause already in progress has residual at most $v$. Once a dispatch occurs only the tag and newer jobs can be selected while it is unfinished. Write $T$ for that response. For each $t>0$, elapsed time until $T\wedge t$ satisfies the pathwise bound
\[
 T\wedge t\ \le\ q+v+U+B(x)+\sum_{0<A_i\le T\wedge t} B(S_i).
\]
Compensating the marked Poisson sum at the bounded stopping time $T\wedge t$ and then taking $t\to\infty$ bounds the mean by $(q+v+1/\lambda+\mathbb E B(S))/(1-\lambda\mathbb E B(S))\le254$. This gives $L/8128$ as a lower bound on the approximation ratio even in that narrower decision class.

## Size of the pause

More generally, choose a fixed short size $s>0$, short arrival rate $a$, fixed long load $\beta>0$, and long arrival rate $\beta/L$, with $\rho=as+\beta<1$. The same balance gives, for $h=\min(L,s+g)$,
\[
 \frac{h}{L}\ \ge\ 1-\frac{1-\rho}{va\beta}.
\]
Whenever the right side is positive, the forced blocking is at least a positive constant times $L$. One fixed quantum $q>\rho v/(1-\rho)$ gives a comparator bound uniform in $L$. In particular for any positive $v/s$, however small, take $a=1/(2s)$ and choose $\beta<1/2$ sufficiently close to $1/2$. The load in the resulting family is fixed as $L\to\infty$. The constants in the numerical family above give one separation already at load $3/4$.

# Heterogeneous servers and parallel jobs

## 3. Three unequal servers, an exact steady-state benchmark

Independent Poisson arrivals have rate 1. The three servers have independent exponential service times with rates 6, 2, and 1. Dispatch is allowed at arrivals and completions. Jobs remain at the assigned server until completion. Let \(n\) count all jobs in the system. The following rule minimizes the stationary mean number of jobs, and hence mean response time. At each event visit the servers in decreasing speed order and assign an available queued job to each idle server meeting its condition.

| Server | Condition |
|---|---|
| Fast, rate 6 | Always |
| Middle, rate 2 | \(n\ge3\) if the slowest is idle, \(n\ge4\) if the slowest is busy |
| Slow, rate 1 | \(n\ge8\) |

The optimal mean population is \(35432846073717/179084108366824\), about 0.197856. Immediate dispatch to the fastest available idle servers gives \(27301/122344\), about 0.223149. Since the arrival rate is 1, these figures also give the mean response times by Little’s law. Waiting strategically reduces mean response time by 11.33% in this example. The numerical comparison concerns this particular load and these three rates.

**Verification.** Uniformize with a Poisson clock of rate \(R=\lambda+M\), where \(M=\sum_i\mu_i\). The state \((n,B)\) records the busy subset before dispatch. An action selects a superset \(C\supseteq B\) with \(|C|\le n\). The one-step transition \(P_C\) sends the state to \((n+1,C)\) on an arrival, to \((n-1,C\setminus\{i\})\) on a tick of busy server \(i\), and to \((n,C)\) on a tick of an idle server, with probabilities proportional to the corresponding rates. Allowing choices even at idle-server ticks enlarges the policy class. The displayed rule is idempotent, so it can be implemented at genuine events alone.

Seek a gain \(g\) and relative value \(h\) satisfying
\[
   n-g+R(P_C h-h)(n,B)\ge0
\]
for every action, with equality for the displayed policy. For \(n\ge K=12\) set \(h(n,B)=H(n)\). At these levels the policy uses all servers. Set \(d=M-\lambda\) and prescribe the increments
\[
   H(n)-H(n-1)=(n-g)/d+\lambda/d^2,\qquad n\ge K+1 .
\]
Substitution gives \(n-g+\lambda[H(n+1)-H(n)]-M[H(n)-H(n-1)]=0\). The implementation fixes \(h(0,\varnothing)=0\) and solves the policy equalities through level 12 using rational Gaussian elimination. It checks all 297 state/action inequalities at these levels, including actions that leave several idle servers, and checks that every level-12 value equals \(H(12)\). The smallest residual among competing actions is \(43941031883955/179084108366824>0\). Above level 12, any competing action with total service rate \(m\) has residual \((M-m)[H(n)-H(n-1)]\). The increment at level 13 is positive and increases thereafter. This proves the Bellman inequalities at every population without imposing a queue capacity.

For the steady-state lower bound, consider the invariant state/action occupation measure of any competitor with finite mean population. The absolute change of \(h\) across a transition is bounded by a constant times \(1+n\), by the tail formula and the finite number of lower states. The stationary expectation of the change is zero by first clipping \(h\) to a bounded interval and then applying dominated convergence to its increments. Integrating the inequalities gives \(E[n]\ge g\). A competitor with infinite mean cannot improve the bound. The proposed policy has a negative-drift birth/death tail and reaches the empty state from every state, so its recurrent class has a stationary distribution with finite mean. Integrating its equalities gives \(E[n]=g\). The same evaluation gives the immediate-dispatch comparator above, which also uses all servers in its tail.

The certificate extends to an open neighborhood of the four specified rates. The normalized finite system is nonsingular at this point (the elimination checks a nonzero pivot in every column). Its solution and residuals are continuous while \(d>0\) and the matrix remains nonsingular. The finite competing residuals and the first tail increment are strictly positive. The boundary equality across busy masks is automatic under the prescribed full action. The general rate region over which this policy stays optimal has yet to be determined here.

Wang et al. prove a threshold theorem at arbitrary admissible rates for one fast and two *identical* slow servers. De Véricourt and Zhou identify gaps in earlier proposed proofs for multiple heterogeneous servers. The local certificate above gives a test case with unequal speeds for any proposed general proof. A direct next problem is to enclose the connected region of rates around this point on which the finite inequalities and tail condition hold, then identify which alternative dispatch first ties on its boundary. [Wang et al., Theorem 1](https://www.cs.cmu.edu/~weinaw/pdf/One_fast_two_slow_conjecture.pdf) · [De Véricourt and Zhou](https://faculty.washington.edu/yongpin/Note_slow_server_revision2_long.pdf)

## 5. The next arrival can reverse the best allocation

There are two indivisible cores. Jobs A and B are present. C arrives after an independent exponential time of rate \(x>0\), and the input ends there. Each job has independent, unobserved, unit-exponential work. Its service hazard with zero cores is zero. With one and two cores, respectively, the hazards are \((1,2)\) for A, \((4,6)\) for B, and \((3,6)\) for C. These rates can equally be obtained from normalized speedup curves and different mean job sizes. Reallocation is immediate and free. Minimize the expected sum of response times, equivalently the expected integral of the number of released unfinished jobs.

**Result.** Up to the first arrival or completion, split the cores equally when \(0<x<5\). Give B both cores when \(x>5\). The two actions tie at 5. In particular, an imminent release can change the allocation while the two available jobs, their remaining-work distributions, and total capacity all stay fixed.

**Derivation.** For a live set \(S\) after C's release and with no future releases, let \(V(S)\) be the optimal expected outstanding cost. For an allocation giving job \(j\) hazard \(r_j\), the candidate value is \((|S|+\sum_j r_j V(S\setminus\{j\}))/\sum_j r_j\). Minimize over allocations with a positive total hazard. Before the release add \(x\) to the denominator and \(xV(S\cup\{C\})\) to the numerator, using pre-release continuation values on completion branches. Memorylessness justifies these first-event equations. They also cover time-varying choices between events. For the minimizing value \(v\), each action has nonnegative instantaneous expression \(|S|+\sum_k r_k(v_k-v)\) including the release branch. Integrating against first-event survival gives a lower bound for every control that exits the state, attained by holding a minimizing action. Remaining indefinitely in a nonempty state has infinite holding cost.

Backward substitution gives
\[
(V_A,V_B,V_C,V_{AB},V_{AC},V_{BC},V_{ABC})
=(1/2,1/6,1/6,5/6,5/6,19/42,53/42).
\]
When just A or just B is live with C still to come, the optimal values are
\[
 W_A=(5x+8)/(6(x+2)),\qquad W_B=(19x+84)/(42(x+6)).
\]
Serving the sole job at full speed until the release or completion is optimal: a faster completion leaves fewer jobs to serve after release and incurs less holding cost before release. Formally this also follows by evaluating the zero-, one- and two-core actions in the same recursion.

From the initial state the cost for hazards \((a,b)\) held to the first event, followed by optimal control, is
\[
 Q(a,b)=[2+x V_{ABC}+a W_B+b W_A]/(x+a+b).
\]
Subtract the candidate for both cores on B. For clarity the pair in the first column lists **cores**, while the formula for \(Q\) takes **hazards**.

| Cores on (A,B) | Excess over both cores on B |
|---|---|
| (1,1) | \(x(x-5)/[21(x+2)(x+5)(x+6)]\) |
| (2,0) | \(4(5x+21)/[21(x+2)(x+6)]\) |
| (1,0) | \((37x^2+263x+336)/[21(x+1)(x+2)(x+6)]\) |
| (0,1) | \(2(9x^2+67x+84)/[21(x+2)(x+4)(x+6)]\) |
| (0,0) | \(2(9x^2+67x+84)/[7x(x+2)(x+6)]\) |

Every row except the first is positive at positive \(x\). The first changes sign at 5, proving the switch.

SmartFill addresses known batch sizes and a common concave speedup curve. The 2026 CAM work of Li, Harchol-Balter and Berg also covers heterogeneous curves for random arrivals in a mean-field limit. Earlier work proves exact finite-system results for elastic and inelastic exponential classes with appropriate ordering of their mean sizes. The finite-population example above gives an exact check for policies that estimate future arrival pressure. A next comparison would allow successive releases of C-class jobs, stopping after the first \(m\) such arrivals, compute the first-decision boundaries in \(x\), and test whether the crossing stays unique with increasing \(m\). A stationary stream of multiple classes requires a separate recurrence and a stability argument. [SmartFill, §7](https://arxiv.org/html/2509.01811v1) · [Mean field optimal Core Allocation across Malleable jobs, v2](https://arxiv.org/abs/2602.01411v2) · [Berg et al., elastic and inelastic jobs](https://arxiv.org/abs/2005.09745)

## Reproduction

From this directory run `python3 slow_servers.py` and `python3 parallel_jobs.py`. Both use Python’s standard library and exact rational arithmetic. The second script independently enumerates every allocation in the finite stochastic model at release rates 1/10, 5, and 10. The table above covers the continuum of rates. Both examples are derived benchmarks, with no claim of priority.

# A finite-arrival approximation for a fixed deadline

**Derived bound.** A gap of length one relative deadline separates two independent scheduling decisions. Under Poisson arrivals this gives an explicit bound on the error made by protecting only a bounded number of jobs after each such gap. The comparison leaves the arrival rate, service requirements and deadline in continuous time. It applies to a single unit-speed processor with known service requirements, free preempt-resume service, a common relative deadline \(d>0\) and i.i.d. job sizes. Assume \(\lambda\mathbb E S<1\) so every job, including one that misses its deadline, can finish. [Fixed-deadline objective, §7.2](https://www.cs.cmu.edu/~harchol/Papers/tmp/QUESTA21.pdf)

Let \(f=\Pr(S\le d)\). Requests larger than \(d\) are certain misses. They can run in the background, preemptibly. The other requests form a marked Poisson process of rate \(r=\lambda f\). Take \(f>0\); for \(f=0\) all requests miss. Break this process into groups wherever consecutive arrivals are at least \(d\) apart. A group's size \(N\) is geometric on the positive integers with termination probability \(a=e^{-rd}\). When a new group begins, all earlier feasible-size deadlines have passed. Work conservation, including background service when needed, makes total workload the ordinary stable M/G/1 workload. Every job finishes by the end of its busy period.

**Truncation.** Consider the causal optimization that counts only the first \(m\) feasible-size requests of each group toward successful completions. Let \(L_m\) be its infimal miss fraction measured over *all arrivals*, counting every later request in the group as a miss. Let \(L^*\) be the original infimum. Then

\[
 L_m - f(1-a)^m\;\le\; L^*\;\le\; L_m .
\]

Indeed, serving the protected jobs and using leftover capacity for background work attains at least the protected reward, up to the approximation error of the chosen protected policy. In the other direction even a policy that optimizes the full objective earns at most one extra reward per omitted arrival. Its protected reward is bounded by the optimum for the truncated problem. Protected optimization may observe omitted arrivals, which carry no information about the next independent group. The omitted fraction among feasible arrivals is \(\mathbb E[(N-m)_+]/\mathbb E N=(1-a)^m\). The grouping depends only on arrivals and is the same for all controls. Each truncated group therefore has at most \(m\) jobs relevant to optimal decisions. Computing its optimal causal value for general \(m\) still requires a scheduling calculation.

**Closed form at two jobs.** Let \(X,Y\) be independent sizes drawn conditional on fitting the deadline. With two counted jobs in a group, start the first immediately. Both can finish on time exactly when the arrival gap \(U\) satisfies \(U\ge X+Y-d\). If the first has already finished the second starts immediately. Otherwise serving by arrival order achieves the bound, and the second deadline gives the matching work bound. On a conflict, completing the first earns the maximum available count of one. Thus every group suffers an unavoidable first-pair conflict with probability

\[
 c=\mathbb E[1-e^{-r(X+Y-d)_+}].
\]

Here \(U\sim\mathrm{Exp}(r)\) and the conflict event already implies \(U<d\). A fraction \(a\) of feasible arrivals start groups. Counting one loss per such conflict, and at most one per arrival after the second, gives

\[
 1-f+fa c\;\le\; L^*\;\le\;
 1-f+f\big[a c+(1-a)^2\big].
\]

At fixed \(d\) this identifies the optimal first-order expansion as \(\lambda\downarrow0\),

\[
 L^* = \Pr(S>d) + \lambda\,\mathbb E[(S_1+S_2-d)_+
                   \mathbf1_{S_1\le d,\,S_2\le d}] + O((\lambda d)^2),
\]

where \(S_1,S_2\) are independent draws from the original, unconditioned service law. The finite-rate bounds above also give an explicit error at the chosen operating point.

**Example.** For \(d=1\) and equally likely sizes \(0.2,0.9\), use \(f=1\) and \(c=(1-e^{-0.8\lambda})/4+(1-e^{-0.1\lambda})/2\). At \(\lambda=0.025\) the two-job policy certifies a miss fraction of at most 0.006656. At \(\lambda=0.05\) every policy misses at least 0.011696. These values illustrate a feasible point and an infeasible point for the same 1% target. At higher \(rd\), the error \(f(1-a)^m\) can decay slowly with \(m\).

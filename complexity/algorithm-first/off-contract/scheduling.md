# How much does a fixed due-date order lose when jobs arrive late?

On one nonpreemptive machine, Jackson's earliest-due-date order minimizes maximum lateness when all jobs are initially available. Keep that static order, and allow each job to have its own release time. How bad can it become if the releases and due dates are known but every processing time is free to vary? The sharp answer uses the release times and just **one** difference between due dates. [Jackson's 1955 report](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD152722.xhtml)

Number the jobs by their prescribed order. Job $i$ has release $r_i\ge0$, due date $d_i\in\mathbb R$, processing time $p_i\ge0$, and completion time $C_i$. Each job starts as soon as its release and its position in the order allow. The score is maximum lateness $\max_i(C_i-d_i)$, which may be negative. Compare with the best nonpreemptive order for the *same* durations. The fixed order can wait for its next job even if another job is ready. A scheduler that picks the earliest due date **among ready jobs** makes different decisions.

## Earliest due date

Fix $d_1\le\cdots\le d_n$, including a fixed ordering of ties. For $n\ge2$, the largest possible additive excess in maximum lateness over the optimal schedule is
$$
\max\left(
 0,\quad
 \max_{a<u<n}(r_a-r_u),\quad
 \max_{a<n}(r_a-r_n)-(d_n-d_{n-1})
\right).
$$
Omit an empty maximum. One job always has zero regret. Thus the prescribed order is optimal for **every** choice of durations precisely when
$$
 r_1\le\cdots\le r_{n-1}
 \quad\text{and}\quad
 r_{n-1}-r_n\le d_n-d_{n-1}.
$$
Any inversion in the first $n-1$ releases can hurt by its full size. An earlier release of the final job gets credit for its extra time before the due date. For instance, releases $(0,5,2)$ and due dates $(8,10,14)$ guarantee optimality in that order for every duration vector. Changing the last due date to 11 makes the worst possible loss exactly 2. If ties can be chosen, putting equal-due jobs in increasing release order minimizes this bound. For a tied final due date its last gap vanishes, and the formula reduces to the largest release inversion anywhere.

## Every prescribed order

Number jobs in the order being tested, now with arbitrary due dates. Let $L_{\mathrm{id}}(p)$ denote its score and $L_*(p)$ the best score over all permutations. For each interval $[a,b]$ of length at least two, consider all **distinct** $u,v$ in that interval. Then
$$
\max_{p\ge0}\big(L_{\mathrm{id}}(p)-L_*(p)\big)
=\max\big(\{0\}\cup
  \{r_a-d_b-r_u+d_v : a\le u,v\le b,\ u\ne v\}\big).
$$
The two reference jobs $u,v$ are the possible first and last jobs of the interval in a competing order. Allowing $u=v$ would overstate the loss when one job has both the best release and the best due date.

**Upper bound.** Unrolling $C_i=\max(C_{i-1},r_i)+p_i$ gives
$$
             L_{\mathrm{id}}(p)
             =\max_{a\le b}\left(r_a-d_b+\sum_{i=a}^b p_i\right).
$$
Select a maximizing interval $I$. For a singleton $I$ every order pays at least the corresponding term. Otherwise any competing order has a first job $u$ of $I$ and a last job $v$ of $I$. The interval between them in the competing order contains all of $I$ and has at least its processing time. The competitor therefore pays at least $r_u-d_v+\sum_{i\in I}p_i$. This holds for an optimal competitor as well.

**Attainment.** For any maximizing $I,u,v$, give every member of $I$ the same duration $M$ and set the other durations to zero. Choose a competitor with $u$ first overall and $v$ last overall. Its only interval containing all of $I$ is the full sequence. All other intervals miss at least $M$ processing time. Taking $M>\max r-\min r+\max d-\min d$ therefore gives it score $r_u-d_v+|I|M$. The tested order pays at least $r_a-d_b+|I|M$. The upper bound proves equality, including against an optimal schedule. For strictly positive real durations the same value is the supremum by continuity. The worst-case value for maximum tardiness $\max(0,L)$ is also the same, since truncation cannot increase a gap and these large-$M$ witnesses have positive lateness.

For the EDD formula, when $u<b$ one can choose $v=b$ to maximize $d_v$, giving all differences $r_a-r_u$ with $u<n$. When $u=b$ choose $v=b-1$. For $b<n$ its contribution is already covered by a release inversion before the final position. For $b=n$ it gives the displayed final term.

**Linear time for any order.** Put $H_i=\max_{j\le i}r_j$ and $D_i=\min_{j\ge i}d_j$. For $u<v$ the best endpoints contribute $(H_u-r_u)+(d_v-D_v)$. For $v<u$ they contribute $(H_v+d_v)-(r_u+D_u)$. Two scans maintaining the largest first summand among strictly earlier positions compute the bound in linear time after the suffix minima are available.

**All universally optimal orders.** For an arbitrary prescribed order the necessary and sufficient conditions are that each of these three lists is nondecreasing:
$$
(r_1,\ldots,r_{n-1}),\qquad(d_2,\ldots,d_n),\qquad
(r_1+d_1,\ldots,r_n+d_n).
$$
For necessity take $v=b$, $u=a$, or $(u,v)=(b,a)$ in the interval bound, respectively, choosing $b>u$ in the first case and $a<v$ in the second. For sufficiency the two individual orders give $r_a+d_v\le r_u+d_b$ immediately when $u<b$ and $v>a$. When $u=b$ and $a<v<b$, use $r_a+d_v\le r_v+d_v\le r_b+d_b$. When $v=a$ and $a<u<b$, use $r_a+d_a\le r_u+d_u\le r_u+d_b$. The remaining reversal uses the order on $r+d$ directly.

### Bounded durations

For a fixed order with independent duration intervals $p_i\in[\ell_i,h_i]$, it suffices to test at most $n(n+1)/2$ scenarios to obtain the exact worst-case regret. At a worst scenario take one interval $I$ attaining the prescribed order's score. Raise all its durations to their upper bounds. Its score term gains the entire increase, while the optimal score can rise by at most that amount, by evaluating its previous optimal order. Lower all other durations to their lower bounds. Its term is unchanged and the optimum can only improve. Thus there is a worst case with just one contiguous block at upper bounds. Computing the optimal nonpreemptive score inside a finite-box scenario remains a separate scheduling problem.

### Sources and checks

Erschler, Fontan, Mercé and Roubellat developed a processing-time-independent dominance theory using the order of releases and due dates to identify a **set** of sequences containing an optimal one. Kasperski studied maximum-lateness regret with interval processing times and due dates. Potts analyzed a release-date scheduling heuristic. The formulas here assess one predetermined sequence against all competing sequences with fixed numeric releases and due dates, across the entire nonnegative orthant of processing times. I did not locate the closed loss formula in this targeted search. The relationship to the broader dominance and robust scheduling literature warrants specialist review. [Erschler et al.](https://doi.org/10.1287/opre.31.1.114) · [Kasperski](https://doi.org/10.1016/j.orl.2004.07.004) · [Potts](https://doi.org/10.1287/opre.28.6.1436)

Run `python3 -B complexity/algorithm-first/off-contract/check_scheduling.py`. The checker compares against literal simulation of all competing permutations on 1,082 release/due-date lists and 55,248 duration scenarios. It exhausts releases and due dates from $\{0,1,2\}$ through three jobs and adds seeded instances through six. It checks the general interval formula, the linear scan, the three order conditions, and the EDD specialization. Eighty additional bounded boxes compare the high-block scenarios against every integer point. [Checker](check_scheduling.py)

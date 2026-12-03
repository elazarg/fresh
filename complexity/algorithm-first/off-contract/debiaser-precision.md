# How precisely do two output lengths measure a telegraph process?

A stationary binary Markov source supplies $N$ raw samples. The first von Neumann filter consumes disjoint pairs, keeps the first bit of each unequal pair and discards the equal pairs. Its emitted bits feed an identical second filter. The counters $C_1,C_2$ give total emissions through each stage. Write $r_i=\lim C_i/N$ and $z=r_2/r_1$. This note quantifies uncertainty in the [two-count inversion](debiaser.md) under ideal instantaneous observation. All asymptotic variance coefficients below refer to the corresponding central limit theorem. Finite records can yield ratios outside the invertible physical range or no emitted bits at all.

## A closed expression for precision

The first filter's emitted bits form a binary Markov chain with the same switching probability $\theta=2z$ from either state. Its successive change indicators are consequently independent Bernoulli variables of parameter $\theta$, even with an arbitrary initial bit. The second filter examines every other change indicator. After $m$ completed emitted pairs their sum $S_m$ is binomial if $m$ is fixed in advance. When the raw acquisition stops, the actual index is $m=\lfloor C_1/2\rfloor$ and $S_m=C_2$. This random index can depend on the changes.

Since $m/N\to r_1/2$ almost surely, random time change in the iid partial-sum CLT gives the same normal limit as replacing $m$ in the centered sum by $\lfloor Nr_1/2\rfloor$. Concretely the largest centered-sum fluctuation across $\epsilon N$ neighboring indices, divided by $\sqrt N$, vanishes in probability as $\epsilon\downarrow0$ by Kolmogorov's maximal inequality. The odd leftover emitted bit changes the ratio by $O(1/N)$ in probability. Hence
$$
\sqrt{N}(C_2/C_1-z)\quad\Longrightarrow\quad
\mathcal N\left(0,\frac{z(1-2z)}{r_1}\right).
$$

For a continuous-time two-state switch at cadence $\Delta$, let $\kappa=u+v$ be its sum of switch rates, $p=u/\kappa$ the stationary one probability, $w=p(1-p)$ and $x=e^{-\kappa\Delta}$. Then $r_1=w(1-x)$ and $z=(1+x)/(2(2+x))$. The derivative of $x$ with respect to $z$ is $2(2+x)^2$. The delta method gives the variance coefficient
$$
V_{\rm counts}=\lim_{\rm CLT} \operatorname{Var}\big[\sqrt N\,\Delta (\widehat\kappa-\kappa)\big]
=\frac{2(1+x)(2+x)^2}{w(1-x)x^2}.
$$
The notation denotes the variance of the limiting Gaussian. One may define the estimator arbitrarily outside the model range without changing this limit at interior parameters. The estimate of the two separate rates involves another square root. At equal rates the two roots coalesce. Their separate errors converge more slowly for this plug-in inverse. Set $h=(2p-1)^2=1-4r_1/(1-x)$. At $p=1/2,x=1/2$ the joint counter calculation gives $\sqrt N\hat h\Rightarrow G$ with $G\sim\mathcal N(0,618)$. Taking the nonnegative square root gives $N^{1/4}|2\hat p-1|\Rightarrow\sqrt{\max(0,G)}$. The imbalance estimate has fourth-root scaling and an asymptotic atom at zero, even though the relaxation-rate estimate still has ordinary square-root scaling.

## A reference device with the same number of transmitted totals

A readout allowed to change its counting logic can transmit the total number of adjacent raw switches and the absolute imbalance between the numbers of raw zeros and ones. These two integers are invariant under exchanging the state names. For labeled data the conditional maximum-likelihood estimates of $a=P(1\mid0)$ and $b=P(0\mid1)$ count each directed switch and divide by the number of transitions starting in its source state. Directed switch counts differ by at most one. Including the last bit in the occupancy count changes either denominator by at most one. Thus the two reference totals give the same estimates through $O(1/N)$ up to exchanging the labels, for fixed interior source parameters. This also yields the full-trace precision for $\kappa=-\log(1-a-b)/\Delta$.

The transition scores for the two rows are orthogonal martingale differences, with positive frequencies $1-p$ and $p$ of observing those rows. The asymptotic covariance matrix of $\sqrt N(\hat a-a,\hat b-b)$ is diagonal with entries $a(1-a)/(1-p)$ and $b(1-b)/p$. Propagation to $\kappa$ gives
$$
V_{\rm full}=\frac{(1-x)[x/w+1-3x]}{x^2},
\qquad
\frac{V_{\rm counts}}{V_{\rm full}}=
\frac{2(1+x)(2+x)^2}{(1-x)^2[x+w(1-3x)]}.
$$
The ratio is at least **32** for $0<x<1$. For $x\le1/3$, use $w\le1/4$ to get the bound $8(2+x)^2/(1-x)^2$. For $x\ge1/3$, the bracket is at most $x$ and $x(1-x)^2\le 4/27$. The limiting value 32 occurs as $x\downarrow0$ and $w\to1/4$. This compares the stated ratio estimator with the full-trace estimator at the same cadence. A protocol informed in advance that $p=1/2$ could estimate the rate from the first count alone. A two-filter device has a distinct deployment setting when the counters on its existing debiasers are the accessible outputs.

## Example and choice of sampling interval

At $p=1/4$, $x=1/2$, and $\Delta=1$ ms, the switching rates are about 173 and 520 per second. With $N=10^6$ samples, the asymptotic standard errors for their **sum** are 28.28 per second using the cascade and 2.08 per second using full-data transition and occupancy counts. The variance ratio is $2400/13\approx184.6$. These are model-based uncertainties for the same 1,000 seconds of ideal data.

There is a finite-time optimum for sampling. Fix a physical observation duration $T=N\Delta$ and write $y=\kappa\Delta$. The squared relative standard error is asymptotic to
$$
\frac{1}{w\kappa T}\frac{2(1+e^{-y})(2+e^{-y})^2}{(1-e^{-y})e^{-2y}y}.
$$
Its minimizer is $y=1.07231235\ldots$, independently of the occupancy. The log derivative is $2-x/(1+x)-2x/(2+x)-x/(1-x)-1/y$, strictly increasing from negative infinity to 2. For a fixed number of raw samples, replace $y$ in the denominator by $y^2$ and the minimizing value changes to $1.50233980\ldots$. These optima suppose data acquisition is ideal and the filter thresholds are fixed. At very slow sampling the relaxation information is exponentially suppressed. At very fast sampling $z$ approaches $1/3$ while the number of second-stage trials per raw bit decreases.

## Confidence from a finite record

There is a conservative interval requiring only the two totals and valid at any raw acquisition horizon. For $m=\lfloor C_1/2\rfloor$, $s=C_2$, retain each $\theta$ obeying
$$
\frac{B(s+1/2,m-s+1/2)}
{\pi\,\theta^s(1-\theta)^{m-s}}<1/\alpha.
$$
At any fixed candidate $\theta$ equal to the true switching probability of the emitted chain, the left-hand side, evaluated after successive completed trials, is a nonnegative mean-one martingale. It is the likelihood ratio of a beta$(1/2,1/2)$ mixture of Bernoulli laws to Bernoulli$(\theta)$. Ville's inequality gives simultaneous $1-\alpha$ coverage for all trial indices. The resulting event includes the index reached at the end of the raw record regardless of how the raw acquisition and emitted changes correlate. Intersect the set with $1/2<\theta<2/3$ for the physical telegraph model and transform via $\kappa=-\log[(2\theta-1)/(1-\theta)]/\Delta$. For counts $C_1=93750,C_2=28125$ at 1 ms, this gives about $[580,815]$ per second at 95% coverage. These are illustrative counts equal to their long-run rates times a million. [Time-uniform mixture confidence methods](https://doi.org/10.1214/20-AOS1991)

## Joint covariance and independent checks

For one pair of raw bits the six-state chain has initial state (previous raw bit, pending second-stage bit or empty). In state $i$, a random transition to $j$ earns the two-dimensional reward $U$ of first- and second-stage emissions. Let $P$ be its transition matrix, $b_i=E[U\mid i]$, and $\mu=\sum_i\pi_i b_i$ its mean reward per raw pair. Solve $(I-P)g=b-\mu$ at stationary mean zero. The centered rewards $U-\mu+g_j-g_i$ are martingale differences, with the endpoint correction bounded. The covariance of the limiting normal law for $\sqrt{N}[(C_1,C_2)/N-(r_1,r_2)]$ is therefore $\Sigma=\tfrac12 E_\pi[(U-\mu+g_j-g_i)(U-\mu+g_j-g_i)^T]$. This includes the dependence between counters and between successive raw pairs. [Glynn and Infanger on the Poisson-equation method](https://doi.org/10.1287/stsy.2022.0001)

For the example above, exact entries are $\Sigma_{11}=43/512$, $\Sigma_{12}=723/25600$, $\Sigma_{22}=5283/256000$. Propagation to the ratio gives $\operatorname{Var}_{\rm CLT}(\sqrt N\hat z)=32/25$, agreeing with the emitted-trial argument.

Run `python3 -B complexity/algorithm-first/off-contract/check_debiaser_precision.py`. The [checker](check_debiaser_precision.py) verifies the closed variance by an independent rational Poisson-equation calculation on 16 parameter pairs. It also propagates finite count moments from an empty second buffer and compares with direct enumeration of every raw word at lengths 2 through 10 in the example. A seeded simulation of 2,500 independent 4,000-bit traces gives normalized covariance entries $(0.08536,0.02887,0.02063)$ versus asymptotic $(0.08398,0.02824,0.02064)$. The calculation and simulation use ideal telegraph records. Hardware noise and missed transitions introduce separate uncertainties.

## Precision for the four-state driven example

For the one-cadence reversible bound $z\le (1-2r_1)/(3-4r_1)$, consider the proposed four-state circulant benchmark with first row $(41,27,9,3)/80$, subsequent rows shifted right, and two adjacent states per observed bit. The same reward-chain calculation now has twelve states. It independently gives $r_1=3/20$, $z=41/132$ and an excess $E=z-(1-2r_1)/(3-4r_1)=5/264$. For empirical input rates $(C_1/N,C_2/N)$ the gradient of the excess is $(-z/r_1+2/(3-4r_1)^2,1/r_1)$. Its quadratic form against the joint covariance yields a limiting variance of $4127095/5018112$ for $\sqrt{N}(\hat E-E)$. Thus about 20,636 raw samples make this specific model's excess three of its own asymptotic standard errors. Calibrating a test against a class of reversible null models would require their sampling variances and a choice of error criterion.

## A competing instrument with a four-reading counter

If the raw binary readings are available inside the instrument, a simpler fixed-window test already detects the two four-state benchmarks. For each disjoint group of four consecutive readings compare the first with the third, and the second with the fourth. Add 2 to a signed counter when both comparisons differ, subtract 1 when just one differs, and add 0 otherwise. The count rate has a nonpositive long-run limit on every finite stationary hidden jump model with ordinary detailed balance and passive deterministic binary readout. A positive mean therefore excludes that model class. One signed accumulator and a few working bits suffice. Four-time correlations already have experimental precedents in single-molecule spectroscopy. [Multi-order time correlations in single-molecule fluorescence experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610910/)

**Proof.** With recorded signs $s_i=\pm1$, the score on four readings is $s_0s_1s_2s_3-(s_0s_2+s_1s_3)/2$. Let $P$ be the hidden transition operator for one sampling interval, $f$ the sign on hidden states, and $h=f(Pf)$ the pointwise product. Conditional on the two middle hidden states, the two outer readings are independent. Reversibility makes their conditional means $Pf$ evaluated at the two respective middle states. Therefore
$$
 E[s_0s_1s_2s_3]=\langle h,Ph\rangle_\pi
 \le \lVert h\rVert_\pi^2
 = \lVert Pf\rVert_\pi^2
 = E[s_0s_2].
$$
The inequality uses contraction and the last equality uses self-adjointness. Stationarity gives $E[s_1s_3]=E[s_0s_2]$. As with the cascade, any finite-data conclusion requires a sampling error model.

The [exact checker](check_debiaser_precision.py) enumerates all four-reading paths and computes long-run variances, including dependencies between consecutive blocks. It compares the signed score with the upper-bound excess of the two-count cascade on the same sampled models.

| Driven example | Expected score per four readings | Raw samples, four-reading score | Raw samples, cascade |
|---|---:|---:|---:|
| Four-site ring | $27/400$ | 11,256 | 20,636 |
| Four states with the equilibrium telegraph's entire binary two-time law | $1/4096$ | about 680 million | about 13.1 billion |

Sample counts are asymptotic projections for the signal to reach three of its own standard errors under the specified driven process. They are neither hardware measurements nor a power calculation against the composite equilibrium null. For the four-reading test the sample budget is rounded up to complete blocks.

The cascade has a different advantage when its existing interface exposes just its two totals and the raw sample count. Its exact feasible region then supplies the strongest population yes/no test of the stated equilibrium class from those summaries. Both instruments avoid logging trajectories. No comparative hardware-energy measurements or uniquely enabled physical experiment are established here.

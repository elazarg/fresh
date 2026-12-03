# A prescribed sequence of sensors can reveal a hidden arrow of time

For any nonpalindromic word $w=w_0\cdots w_L$ of length at least two over a finite sensor alphabet, there is a finite stationary Markov chain with strictly positive transition probabilities and $P^2=\Pi$, where $\Pi$ is uniform reset. An experiment may read one specified binary sensor per time or skip the time. Every experiment that avoids the contiguous sensor word $w$ sees exactly the same transcript law as uniform equilibrium, even if it chooses sensors adaptively. Reading $w$ in order reveals the arrow of time. Every individual sensor is an independent fair-sign process, and skipping any read in the prescribed experiment eliminates the signal.

The underlying chain reaches stationarity after two steps from every initial state. In stationarity the entire past and future separated by a skipped time are independent. Still, $L$ can be arbitrarily large.

## Construction

Let the state be $x=(J,h,(\xi_a)_{a\in\mathcal A})$, with stage $J\in\{0,\ldots,L\}$, a hidden sign $h\in\{-1,1\}$, and one visible sign $\xi_a\in\{-1,1\}$ per sensor. Write $\pi$ for the uniform product law and $N=(L+1)2^{|\mathcal A|+1}$ for the number of states. A read of $a$ returns $\xi_a$ and has no effect on the chain. Each observation has access to one sign only. The stage and hidden sign stay inaccessible.

For $1\le j<L$, and at the two endpoints, define
$$
\begin{aligned}
a_0(x)&=\mathbf 1_{\{J=0\}}\xi_{w_0},&
b_L(x)&=\mathbf 1_{\{J=L\}}\xi_{w_L},\\
a_j(x)&=\mathbf 1_{\{J=j\}}h\xi_{w_j},&
b_j(x)&=\mathbf 1_{\{J=j\}}h.
\end{aligned}
$$
For $0<\theta<1$, take
$$
P(x,y)=\frac1N\left(1+\theta\sum_{j=0}^{L-1}a_j(x)b_{j+1}(y)\right).
$$
Each term is centered in each argument, so the matrix is doubly stochastic. There is at most one nonzero term for any $(x,y)$, and its value is $\pm1$. All transition probabilities therefore lie in $[(1-\theta)/N,(1+\theta)/N]$. The uniform law is the unique stationary law.

Write $P=\Pi+A$. The centering gives $A\Pi=\Pi A=0$. For $A^2$, consecutive factors can meet only when their stage labels agree at the intermediate state. At an internal stage $j$ their product is $b_j(x)a_j(x)=\mathbf 1_{\{J=j\}}\xi_{w_j}$, which has uniform mean zero. Thus $A^2=0$ and $P^2=\Pi$. In particular, the conditional law of $X_{t+2}$ given the whole history through $t$ is $\pi$, and the Markov property gives independence of the two separated blocks. This is the standard notion of 1-dependence. The chain is discrete-time. A finite continuous-time chain cannot have an exact collapse to a rank-one transition matrix at any finite deterministic time since its matrix exponential is invertible.

## Exact transcript law

For a fixed finite schedule $s=(s_t)$ let $s_t=\ast$ denote a skipped time. For the non-skipped times let $z_t\in\{-1,1\}$ be the outcome. Define $\mathcal I(s)$ to be the intervals $[t,t+L]$ whose schedule spells $w$ exactly, without skips. Let
$$
\delta=\frac{\theta^L}{(L+1)^{L+1}}.
$$
Relative to the independent fair-sign equilibrium law $Q$ for this schedule, the transcript likelihood ratio is
$$
\frac{\Pr_P(z\mid s)}{\Pr_Q(z\mid s)}
  = \sum_{\substack{\mathcal J\subseteq\mathcal I(s)\\
                     \text{intervals pairwise disjoint}}}
      \prod_{I\in\mathcal J}\left(\delta\prod_{t\in I} z_t\right).
$$
The empty collection gives $1$. Intervals sharing even one time do not contribute together. Disjoint intervals can contribute even if they are adjacent.

To prove this identity, begin with independent uniform states at all times. The density of a stationary $P$-trajectory against this product law is the product over consecutive transitions of $1+\theta\sum_j a_j(x)b_{j+1}(y)$. Expand it in the edges at which a perturbation is chosen and group its chosen edges into consecutive runs. Conditional on the recorded signs, the product-law states remain independent. An interior time of a run must match the stage labels of the two factors, because differing stage indicators have disjoint support. The first endpoint of the run must use $a_0$, since every other $a_j$ contains the unobserved centered sign $h$. Likewise the final endpoint must use $b_L$. The only surviving run spans all $L$ stages in order. Each interior product is the indicator of its label times its prescribed visible sensor sign, as are the two endpoint factors. Its conditional average equals zero when any required sensor is skipped or replaced. If every required sensor is read, the conditional average is $(L+1)^{-(L+1)}\prod_t z_t$, to which the chosen transitions contribute $\theta^L$. The runs have disjoint time sets, so their conditional factors multiply. Conversely, a collection of disjoint occurrences specifies a distinct choice of the runs, since an unselected edge separates even adjacent intervals. This proves the likelihood formula. Its normalization also follows directly because each nonempty product contains at least one centered sign with exponent one under $Q$.

Over an adaptive experiment, a fixed feasible transcript specifies both the schedule and its readouts. If the policy is deterministic given past observations, the event of that transcript is exactly the cylinder evaluated using the schedule recorded on the transcript. With private independent randomization, condition on the seed or multiply the cylinder probability by the policy's probabilities along the transcript. Thus the same ratio holds for joint actions and observations wherever the baseline assigns positive probability. It does not assert that conditioning on an adaptive schedule is equivalent to intervening to fix that schedule. Word avoidance along every feasible branch gives equality of finite transcript laws, and hence equality for the infinite transcript. The same finite-cylinder argument also covers decisions to stop. Conversely, if a policy can complete $w$ along a reachable branch, consider the first occurrence on that branch. Its finite transcript up to completion has exactly one occurrence, with a nonzero likelihood correction. All feasible finite leaves have positive probability under both chains.

## Direction, interaction order, and entropy production

For uniform stationarity the reversed kernel is $P^\top$. For a fixed schedule its likelihood is the forward likelihood on the reversed schedule with the observed values also reversed. Equivalently $P^\top$ responds to occurrences of the reversed word. For the exact schedule $w$, nonpalindromicity ensures that the reversed chain has the equilibrium law $2^{-(L+1)}$ for every sign vector. The forward law is
$$
2^{-(L+1)}\left(1+\delta\prod_{t=0}^L z_t\right).
$$
The product of all the signs has expectation $\delta$ forward and zero under the reversed kernel. Every strict marginal of the sign vector is independent uniform. Consequently the joint cumulant of order $L+1$ equals $\delta$ in the forward experiment. This is pure parity dependence, but its appearance is selected by the schedule in a single time-homogeneous chain with one-step dependence. A skipped time also removes all likelihood terms spanning the gap, in agreement with $P^2=\Pi$.

For example, read sensors $a,a,b$ with $\theta=\tfrac12$. The chain has $24$ states. Even parity has probability $\tfrac12+\tfrac1{216}$, compared with $\tfrac12$ for the reversed kernel or the schedule $b,a,a$ in forward time. Every one- or two-read marginal of the three outcomes is independent uniform. For an overlap example use $abab$ as the word and the schedule $ababab$, which allows two overlapping occurrences. Its likelihood has their two contributions and no product of them. The schedule $abababab$ contains a pair of disjoint occurrences, whose product does contribute.

With all coordinates taken even under time reversal, the stationary entropy production in nats per step is the relative entropy of the two stationary pair laws, $\sum_{x,y}\pi(x)P(x,y)\log(P(x,y)/P(y,x))$. The perturbed transitions always increase the stage by one, so their reverse probabilities are unperturbed. Group a perturbed pair with its reverse. Half the ordered pairs at each adjacent stage progression have perturbation $+\theta/N$, and half have $-\theta/N$. Thus
$$
 \sigma=\frac{L\,\theta}{2(L+1)^2}\log\frac{1+\theta}{1-\theta}.
$$
The entropy production grows without bound as $\theta$ tends to $1$ on this fixed state space, while the entire word-avoiding transcript remains unchanged. The strict positivity bound is pointwise in $\theta$; it goes to zero in that limit. For the relation between path time reversal and entropy production, see [Parrondo, Van den Broeck, and Kawai](https://doi.org/10.1088/1367-2630/11/7/073008), and for inference from stationary partially observed trajectories see [Roldán and Parrondo](https://doi.org/10.1103/PhysRevLett.105.150607) and [Martínez et al.](https://arxiv.org/abs/1809.02084).

A finite library of words can be implemented by assigning each word its own disjoint stage labels, keeping the same sign coordinates. Each run then lies within one word's labels. In the formula, each occurrence of a programmed length-$L+1$ word contributes $\theta^L/K^{L+1}$ times its parity, where $K$ is the total number of stage labels. If the library is disjoint from its reversals and the union of the library and its reversals has no strict substring relations, reading any one word exactly gives the same directional parity test and every strict subexperiment remains at equilibrium. The one-word construction already yields every prescribed finite observation length with two sensors.

## Sharp contrast under a uniform reset floor

The staged construction gives contrast $\theta^L/(L+1)^{L+1}$. A second construction gives much larger contrast when the number of sensors can grow with $L$. Let $U_t$ be independent uniformly random sign vectors of length $L$. The consecutive pairs $(U_t,U_{t+1})$ form a stationary Markov chain with kernel $P_0$ and a uniform stationary law. Its two-step kernel is the uniform reset $\Pi$. There are $L+1$ distinct sensors numbered $0,\ldots,L$. On a state $(u,v)$, they read
$$
f_0(u,v)=v_1,\qquad
f_j(u,v)=u_jv_{j+1}\quad(1\le j<L),\qquad
f_L(u,v)=u_L.
$$
Use the positive kernel $P_\beta=\beta P_0+(1-\beta)\Pi$, with $0<\beta<1$. Then $P_\beta^2=\Pi$ and all transition probabilities are at least $(1-\beta)/N$. It is still a factor of consecutive iid variables. Let $Z_t=(V_t,W_t,B_t)$ be iid triples of two independent uniform sign vectors and an independent Bernoulli$(\beta)$ flag. Set the right vector of $X_t$ to $V_t$ and its left vector to $V_{t-1}$ if $B_t=1$, or $W_t$ otherwise. This depends only on $Z_{t-1},Z_t$ and has exactly the kernel $P_\beta$.

To calculate the observed parity moments, first condition on which transitions copy the right vector of the current state to the left vector of the next one and which reset. Each copy has probability $\beta$. Every independent sign variable used in a product of observed signs must occur twice, or its expectation is zero. A nontrivial product can start only with sensor $0$, which uses no left sign. At every next time it must read the sensor whose left index matches the preceding right index, with a copy transition between them. It stops at sensor $L$, which uses no right sign. Hence a nonzero product consists of disjoint occurrences of $0,1,\ldots,L$ and needs $L$ copies in each occurrence. Every compatible parity moment is $\beta$ to the number of required copies. Fourier expansion of the fair-sign cylinder indicators gives the same transcript formula as above with $\delta=\beta^L$. All sensor labels are distinct, so two different occurrences cannot overlap. The adaptive cylinder and reversal arguments apply unchanged.

Take $\beta=1-1/(2L)$. Then $\delta\ge1/2$ by Bernoulli's inequality, even though the first distinguishing experiment requires $L+1$ successive reads and every individual sensor remains independent fair noise. This version grows both the sensor alphabet and the hidden state space. The relative transition floor $1-\beta$ also decreases with $L$.

That decrease is necessary for fixed parity contrast under a uniform reset floor. For any stationary chain with $P(x,y)\ge\eta\pi(y)$ for all states and $0<\eta<1$, write $P=(1-\eta)R+\eta\Pi$ with $R$ a Markov kernel. Suppose a fixed schedule of $L+1$ binary reads has independent fair signs in every strict marginal. In the reset representation, conditional on the first reset occurring at an internal edge, the nonempty suffix starts from $\pi$, follows $P$, and is independent of the prefix. Its parity has zero expectation by the strict marginal hypothesis. Therefore the full parity expectation $\delta$ comes only from paths with no reset:
$$
\delta=(1-\eta)^L\,\mathbb E_R\!\left[\prod_{t=0}^L z_t\right],
\qquad |\delta|\le(1-\eta)^L,
$$
where the expectation starts the $R$ chain at $\pi$. The same conclusion at $\eta=1$ follows from independent reset at every step. The positive shift construction attains the inequality at every $L$ with $\eta=1-\beta$. This bound is independent of the state count or sensor alphabet. The [companion two-block bound](two_block_bound.md) rules out a large first contrast for a fixed sensor alphabet when the sensors are functions of consecutive iid variables. The positive shift construction fits that model and uses each sensor once. A corresponding bound for unrestricted two-step-reset Markov kernels with a fixed sensor alphabet remains open here.

## Antecedents and checks

The reset and finite-dependence properties are classical. A stationary one-dependent Markov chain can be characterized in this setting by $P^2=\Pi$. The literature studies how such chains and related one-dependent processes arise from blocks of independent randomness. See [Aaronson, Gilat, and Keane](https://doi.org/10.1007/BF01060435) and [Holroyd and Liggett](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7779D64A2BF1BD4BE388D5DEEE1A3877/S205050861600007Xa.pdf/div-class-title-finitely-dependent-coloring-div.pdf).

Observation probabilities are regular hidden-Markov cylinder probabilities, computed by products of transition and diagonal emission matrices. Treating the chosen sensor and sign together as the alphabet gives a weighted-series representation of these probabilities, with the sensor as a query. See [Heller](https://doi.org/10.1214/aoms/1177700000) for processes derived from finite Markov chains and [Tzeng](https://doi.org/10.1137/0221017) for comparing probabilities across words of probabilistic automata. The isolated signal has a standard higher-order interaction form, since all proper marginals are independent. See [Lancaster-type higher-order interaction statistics](https://academic.oup.com/jrsssb/article/42/3/357/7027481). These antecedents explain the separate mechanisms. The combination proved here uses one positive, stationary, two-step-reset Markov kernel, programs the exact contiguous experimental words, and gives the full adaptive transcript likelihood with overlap constraints. The targeted search did not establish priority for that combination.

The checker multiplies integer-scaled transition and emission matrices independently of the transcript formula. It enumerates 5,967 finite transcripts on two staged examples, including skips and overlaps, compares an adaptive policy's leaves, and checks the shift construction at three lengths. Run it with `python3 observation/masked-nonequilibrium/check.py`.

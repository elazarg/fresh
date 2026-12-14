# A single reset chain can hide time direction on a nonregular set of schedules

There is one stationary Markov chain on 128 states with four fixed binary sensors $s,a,b,e$, positive rational transition probabilities, and $P^2=\Pi$, where $\Pi$ is uniform reset. Read one sensor at each time, in the order $s\,a^m b^n\,e$. The entire observed law agrees with the law under the time-reversed chain exactly when $m=n$. Every strict marginal of the outcome vector consists of independent fair signs for both chains. The equality test therefore uses the entire contiguous window. Skipping a read loses the signal, while deleting a letter and closing the gap defines a different experiment.

The order of sensor choices is supplied by the experimenter. The chain evolves with the same kernel at every time, regardless of which sensor is read. Time reversal here means comparing the forward and stationary reversed kernels under the same schedule, or reversing the order of both sensors and outcomes in the forward chain's transcript.

## Lifting a signed matrix product to a stationary experiment

Take a finite input alphabet $\mathcal A$ disjoint from $s,e$, real matrices $M_c$ of size $d\times d$ for $c\in\mathcal A$, a row $\alpha$, and a column $\beta$. For a word $w=c_1\cdots c_k$ write
$$
 f(w)=\alpha M_{c_1}\cdots M_{c_k}\beta,\qquad f(\varnothing)=\alpha\beta.
$$
These data are a linear representation of a signed weighted automaton.

Use a uniform product state $x=(J,h,(\xi_c)_{c\in\mathcal A\cup\{s,e\}})$, with stage $J\in\{S,1,\ldots,d,E\}$, a hidden fair sign $h$, and one visible fair sign $\xi_c$ per sensor. Set $K=d+2$ and $N=K2^{|\mathcal A|+3}$. The stage and hidden sign cannot be read. All states have the same stationary weight. Define $R(x,y)$ by the table, where $i,j\in\{1,\ldots,d\}$.

| Stage of $x$ | Stage of $y$ | $R(x,y)$ |
|---|---|---|
| $S$ | $i$ | $\xi_s(x)\alpha_i h(y)$ |
| $i$ | $j$ | $h(x)h(y)\displaystyle\sum_{c\in\mathcal A} M_c(i,j)\xi_c(x)$ |
| $i$ | $E$ | $h(x)\xi_e(y)\displaystyle\sum_{c\in\mathcal A}(M_c\beta)_i\xi_c(x)$ |
| $S$ | $E$ | $\xi_s(x)(\alpha\beta)\xi_e(y)$ |
| Every other pair | | $0$ |

For some $\tau>0$ with $\tau \max_{x,y}|R(x,y)|<1$, define
$$
 P(x,y)=\frac{1+\tau R(x,y)}{N}.
$$
The perturbation is centered in both arguments, by averaging the fair signs on each stage. This makes $P$ doubly stochastic. The positivity inequality gives a unique stationary law and permits rational $\tau$ when the input data are rational.

Only an internal stage can be the midpoint of consecutive perturbations. Its incoming factor has $h$, and its outgoing factor has $h$ multiplied by a centered linear combination of input sensor signs. Their product averages to zero even when the same stage is revisited. Thus $R^2=0$ as a matrix. The row and column centering kills both mixed terms with $\Pi$, so $P^2=\Pi$. In stationarity, blocks separated by a skipped time are independent.

### The whole-window law

Under the uniform reset chain, the states at all times are independent. The stationary $P$ trajectory has density $\prod_t(1+\tau R(x_t,x_{t+1}))$ against that reference law. To condition on a fixed sequence of sensor outcomes, expand the product over chosen perturbation edges. Each maximal run of chosen edges must start at stage $S$, since an internal start leaves an unobserved single $h$ with mean zero. It must end at stage $E$ for the same reason. Its initial factor requires reading $s$ at the first time of the run, and its final factor requires reading $e$ at the last time.

On the schedule $s\,w\,e$, both markers appear once, so any surviving nonempty run occupies the whole window. At internal time $r$, reading $c_r$ and value $z_r$ averages the product of the incoming and outgoing factors to the corresponding coefficient of $M_{c_r}$, times $z_r$, in addition to the probability $1/K$ of the required stage. Summing the internal labels gives the matrix product. For $k=0$, the direct $S\to E$ edge gives the same formula with $f(\varnothing)$. Thus
$$
 \Pr_P(z\mid s\,w\,e)
 =2^{-(k+2)}
   \left(1+\frac{\tau^{k+1}}{K^{k+2}}f(w)
                    \prod_{r=0}^{k+1}z_r\right).
$$
For $P^\top$, reverse the schedule and the outcomes in the same calculation. There is no $s$ followed later by $e$ on that reversed schedule, so the law is independent uniform. Any proper marginal under $P$ kills the full parity term, and every single-sensor stream lacks at least one endpoint, so it is also independent uniform. The total variation distance between the forward and reversed observed laws is $\tau^{k+1}|f(w)|/(2K^{k+2})$.

### A concrete balanced-word experiment

Take $d=2$, $\alpha=(1,0)$, $\beta=(0,1)^\top$, and
$$
 M_a=\begin{pmatrix}1&1\\0&1\end{pmatrix},
 \qquad
 M_b=\begin{pmatrix}1&-1\\0&1\end{pmatrix}.
$$
Then $f(a^m b^n)=m-n$. With $\tau=1/4$ all transition entries lie between $1/(2N)$ and $3/(2N)$. The experiment $s\,a\,e$ has full parity expectation $1/1024$, $s\,b\,e$ has expectation $-1/1024$, and $s\,a\,b\,e$ gives independent fair signs. Within the regular family $s a^* b^* e$, the reversal-blind schedules are precisely $s a^m b^m e$, including $s e$. This set is nonregular. Distinct prefixes $s a^i$ and $s a^j$ are distinguished by the suffix $b^i e$. The contrast decays with word length, and this is a statement about exact laws.

## Exact characterization of the blindness languages

The converse works for arbitrary stationary finite chains with deterministic sign sensors. Work on the support of the stationary row law $\pi$ and write $P^\leftarrow$ for the stationary reversed kernel. For sensor $c$ and output $z\in\{-1,1\}$, let $D_{c,z}$ be the diagonal indicator of that output, and write
$$
B_{c,z}=\operatorname{diag}(D_{c,z}P,\ D_{c,z}P^\leftarrow),\qquad
\lambda=(\pi,-\pi),\qquad
\gamma=(\mathbf 1,\mathbf 1)^\top.
$$
The difference of the two cylinder probabilities along a schedule $c_0\cdots c_\ell$ is
$\lambda B_{c_0,z_0}\cdots B_{c_\ell,z_\ell}\gamma$. The last factor may include a transition because both kernels fix $\mathbf 1$.

Take the sum of the squared differences over all output strings. It is zero exactly when the observed laws agree. The tensor product identity $(AB)\otimes (AB)=(A\otimes A)(B\otimes B)$ permits squaring the scalar expression. Then summing independently over each output replaces its corresponding transfer matrix by
$$
 C_c=\sum_{z\in\{-1,1\}} B_{c,z}\otimes B_{c,z}.
$$
On marked schedules $s\,w\,e$, absorb $C_s$ into the initial row $(\lambda\otimes\lambda)$ and $C_e$ into the final column $(\gamma\otimes\gamma)$. The resulting sum of squares is a signed weighted series in $w$. If every proper marginal is silent, the full parity difference alone gives a smaller matrix representation of the same zero language, by the binary parity basis. The tensor argument needs no silence assumption.

The attainable reversal-blind languages are therefore exactly the zero languages of real weighted automata. The lower-direction realization already achieves the whole class with strictly positive kernels, two-step reset, and independent proper marginals. Both directions preserve rational coefficients for strictly positive rational chains, since their unique stationary law solves a rational linear system.

### A cheapest schedule that reveals time direction

Give each interior sensor $c$ a nonnegative rational price $p_c$. A schedule is **revealing** if some readout has different forward and reverse probabilities. For a finite chain with rational stationary data and a regular set of permitted interior words, one can decide whether a revealing schedule exists and, if so, return one of minimum total price together with a distinguishing readout. The endpoint sensors have fixed prices and contribute the same amount to every candidate.

Use the cylinder matrices $B_{c,z}$ above directly. Take a deterministic automaton recognizing the permitted interior words. At its start state seed the two rows $\lambda B_{s,z_s}$ with their respective initial signs and interior cost zero. From each state, reading $(c,z)$ multiplies the current row by $B_{c,z}$, advances the automaton on $c$, and incurs $p_c$. At an accepting state test the row against each terminal column $B_{e,z_e}\gamma$. A nonzero pairing is exactly the probability difference for the recorded schedule and signs. The experimenter chooses the schedule in advance; the signs identify an event whose probability can be compared under repeated runs.

Process rows in increasing accumulated cost, keeping a separate linear basis at each automaton state. Extend a row only when it increases the span there. Any discarded row is a linear combination of retained rows of no greater cost at the same state. Appending a given sensor and sign preserves that combination and adds the same cost to every term. Induction on the remaining suffix therefore shows that a nonzero terminal pairing always has a retained witness at equal or lower cost. The first such pairing is optimal. If the chain has $N$ states and the schedule automaton has $r$ states, at most $2Nr$ rows can be retained, so the search terminates even with free sensors. This specializes the [cost-filtered basis argument](https://github.com/elazarg/multitubes/blob/a8648f1fd0dca48108305a649b3efd9fe08d4e86/Applications/CoalgebraicRefinement/algorithms/cheapest-distinguishing-word.md).

In the 128-state example, price $a$ at 3 and $b$ at 1, and permit $a^*b^*$. The only cheaper interior than $b$ is empty, whose amplitude is zero. Thus $s\,b\,e$ is cheapest. For the all-positive readout its forward probability is $(1-1/1024)/8=1023/8192$ and its reverse probability is $1/8=1024/8192$. The [blind-schedule decision problem](blind_schedule_decision.md) asks for a single schedule on which *every* readout probability agrees. Vanishing of a linear functional on a linear combination can arise by cancellation, so pruning dependent rows does not decide that existence question.

### Unary schedules and the Skolem problem

**Announcement, 7 December 2026.** Alpöge's released Skolem statement includes a computable description of the whole zero set of an integer recurrence. Its public Lean file ends in a proof placeholder. If proved, it would give all blind repetition counts for one sensor or one fixed block by the reduction below. [Statement archive](https://alpo.ge/statements_only.tar.gz) · [Dated literature note](../../sources/public-results-2026-12-08.md#three-consequences-of-the-arithmetic-announcement)

Given a rational linear recurrence with initial values $u_0,\ldots,u_{d-1}$, let $M$ be its companion matrix in the convention that
$$
 M(u_k,\ldots,u_{k+d-1})^\top=(u_{k+1},\ldots,u_{k+d})^\top.
$$
Take $\alpha=(1,0,\ldots,0)$, $\beta=(u_0,\ldots,u_{d-1})^\top$, and $M_a=M$. Then $f(a^k)=u_k$. One can compute a positive rational $\tau$ for the lift. The resulting rational chain has three fixed sensors $s,a,e$, and some schedule $s a^k e$ is reversal-blind if and only if the recurrence has a zero term. This is a reduction from the Skolem problem, also if the initial data and recurrence coefficients are required to be integers.

Conversely the sum of squared differences gives a rational recurrence sequence for unary schedules by Cayley–Hamilton. This direction holds for all strictly positive rational kernels. A rational recurrence can be converted to integer coefficients and initial data without changing its zeros by a positive geometric scaling and a constant denominator clearing. Indeed choose an integer $B\ge1$ clearing every recurrence coefficient denominator, so the recurrence for $B^ku_k$ has integer coefficients, then clear its finitely many initial denominators. Consequently the rational unary problem is interreducible with the usual Skolem zero problem. General Skolem decidability remains open. See [Luca, Ouaknine, and Worrell, Conjectural Decidability of the Skolem Problem](https://arxiv.org/abs/2607.15510) and [Bacik et al., survey of Skolem and Positivity](https://people.mpi-sws.org/~joel/publications/skolem_and_positivity_survey26abs.html).

## Exact blindness and observational resolution

A fixed strictly positive lifted kernel has some uniform reset floor $P(x,y)\ge\eta/N$ with $\eta>0$. The [reset contrast bound](NOTES.md#sharp-contrast-under-a-uniform-reset-floor) applies to the fair strict marginals. Since the reversed law on every marked schedule is exactly independent fair signs, the pure parity formula gives
$$
 \big\|\Pr_P(\,\cdot\mid s\,w\,e)-\Pr_{P^\top}(\,\cdot\mid s\,w\,e)\big\|_{\mathrm{TV}}
 \le \frac{(1-\eta)^{|w|+1}}{2}.
$$
For every positive tolerance, all sufficiently long marked schedules in this construction are within that tolerance of the reversed law. The [companion decision note](blind_schedule_decision.md) shows that deciding whether there is an exactly blind schedule with a nonempty interior over two free symbols is undecidable, using four fixed binary sensors in total. The unary interior problem above has a different decision status.

## Antecedents and check

Signed matrix representations originate in weighted automata, and probabilistic automata already have nonregular exact-cutpoint behavior. Turakainen gives a classical conversion of generalized automata to stochastic automata. The embedding here uses one fixed autonomous kernel with passive deterministic sensor choices, stationary reversal as the comparison, two-step reset, and complete silence of all proper marginals. The targeted literature search located the component mechanisms and did not establish priority for this combination. [Schützenberger](https://igm.univ-mlv.fr/~berstel/Mps/Travaux/A/1961-4DefinitionFamilyAutInfCtl.pdf), [Rabin](https://doi.org/10.1016/S0019-9958(63)90290-0), [Turakainen](https://doi.org/10.1090/S0002-9939-1969-0242596-1), [Aaronson, Gilat, and Keane](https://doi.org/10.1007/BF01060435).

The companion checker directly multiplies integer-scaled transition matrices and emission filters. It tests 75 forward and reverse parity moments and 320 full cylinders with all single-read deletions, and five tensor identities directly against enumerated cylinders. Run `python3 observation/masked-nonequilibrium/schedule_language_check.py`.

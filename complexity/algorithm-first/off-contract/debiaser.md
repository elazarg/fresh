# Identifying a two-state source by counting discarded bits

A device hides its binary readings. You may see how many bits emerge from each of two identical filters in series. Each filter takes successive disjoint pairs, keeps the first bit of 01 or 10, and discards 00 and 11. This is the ordinary von Neumann coin debiaser. Can two output lengths reveal how the device switches between its two states?

**Yes, for a stationary binary first-order Markov source with both switching probabilities strictly between zero and one.** Let $a=P(1\mid0)$ and $b=P(0\mid1)$. If $r_1,r_2$ are the limiting outputs of stages one and two per original input bit, put $z=r_2/r_1$. Then
$$
 a+b=\frac{2-6z}{1-2z},\qquad ab=r_1(a+b).
$$
The roots of the quadratic with that sum and product give both transition probabilities up to exchange of the hidden labels. Complementing every reading leaves both lengths unchanged, so this ambiguity is unavoidable. These are long-run rates. Finite records estimate them.

## Follow-up investigations

* [Exact equilibrium region at one sampling clock](debiaser-hidden.md). Two throughputs can exclude every finite hidden jump model with ordinary detailed balance, even when the measured binary trajectory is time-reversible and its two-time law is that of an equilibrium switch.
* [An additional cadence and a finite experiment](debiaser-equilibrium.md). A sharper count inequality characterizes autonomous binary kinetics in the reversible class. Independent stationary preparations give a conservative finite-sample rejection test.
* [Statistical precision and alternatives](debiaser-precision.md). The cascade pays a substantial rate-estimation penalty against a two-integer occupancy and transition counter; its distinctive role is the model test.
* [Recorded ion-channel data](debiaser-recordings.md). Sixteen grid and cadence combinations on two published recordings illustrate the finite-record uncertainty of testing either edge of the equilibrium region.
* [Prior art and minimal numbers of cadences](debiaser-prior-art.md), [noisy binary detectors](debiaser-readout.md), and [quantum measurement and classical time-odd variables](debiaser-quantum.md).

## Even all the timestamps of the first filter can miss the difference

Consider an independent source with probability $1/4$ of one. Each pair is kept independently with probability $3/8$. Now take a source with fair stationary marginals that switches state with probability $3/8$ at each step. Its successive switch indicators are independent coins, so its disjoint pairs also give independent keep indicators with probability $3/8$. The **entire distribution of output timestamps** is identical. In the first source the imbalance lies in the marginal counts. In the second it lies in the tendency to repeat.

| Source | Stage-one outputs per input bit | Stage-two outputs per original input bit |
|---|---:|---:|
| Independent, probability $1/4$ of one | $3/16$ | $3/64$ |
| Fair marginals, switch probability $3/8$ | $3/16$ | $5/96$ |

The second filter uses the emitted bits internally. The observer only counts its outputs.

### How many retained bits reveal the difference?

Suppose the observer sees the first filter's entire keep/discard history for free and can inspect individual retained bits. For these two sources, **two inspections are necessary and sufficient** for some observable event to have different probabilities.

Condition on any finite timing history and select one of its keeps using that history alone. For the independent source, the pairs are independent and $01$ and $10$ have the same probability, so the selected bit is fair. For the symmetric Markov source, complementing the entire raw path preserves its probability and every timestamp, and exchanges the two values of the selected bit. Its conditional law is fair as well. Since timing itself has the same law, even choosing which keep to inspect after seeing the history cannot distinguish the sources with one inspection.

For two inspections, consider the event that the first two input pairs are both kept and both emit zero. The only raw string is $0101$. Its probability is $(3/4)^2(1/4)^2=9/256$ under independence and $(1/2)(3/8)^3=27/1024$ under the symmetric chain. This is a difference of observable laws; a single occurrence is possible under both sources. [Weighted-automata calculation](../../../programs/bit-arithmetic/experiments/fingerprint_extensions/theory_trials.json)

## Why the inversion works

The stationary probabilities of 01 and 10 are each $ab/(a+b)$. Dividing their sum by two input bits gives $r_1=ab/(a+b)$. To get the second rate one needs the law of *successive emissions*, which may be separated by discarded pairs.

Let $P$ be the input transition matrix, in the order 0, 1. Immediately after an emission the raw source is in the opposite state to the bit just emitted. From a known previous raw state $i$, the next raw pair is a rejection ending in state $j$ with probability $F_{ij}=P_{ij}P_{jj}$, or an acceptance printing $j$ with probability $R_{ij}=P_{ij}(1-P_{jj})$. Thus $B=(I-F)^{-1}R$ gives the next printed bit after any number of rejections. The series converges because the success probability per pair from either state is bounded away from zero. If $J$ exchanges 0 and 1, the transition matrix of the emitted bit sequence is $JB$. Its two emission types have equal long-run frequencies by stationarity of the raw pairs. Therefore this two-state transition matrix is symmetric. Initialization at the first accepted pair may affect the first bit's law and has no effect on the limiting rates.

Write $s=a+b$. Directly, $\det R=ab(1-s)$ and $\det(I-F)=ab(3-s)$. The second eigenvalue of $JB$ is its determinant, $(s-1)/(3-s)$. In a symmetric binary chain with second eigenvalue $v$, two neighboring bits disagree with probability $(1-v)/2$. The second filter uses two such bits per trial, hence
$$
 \frac{r_2}{r_1}=\frac{1-v}{4}=\frac{2-s}{2(3-s)} .
$$
All raw transitions are positive. The raw chain sampled at pair boundaries and the emitted chain at its pair boundaries are ergodic. Their empirical rates therefore converge almost surely, including for a fixed initial state.

## Exactly what one filter's timing reveals

Let $M_j$ indicate that raw pair $j$ is kept, $p=E[M_j]=2ab/s$, and $\lambda=1-s$. Then for $h\ge1$,
$$
 \operatorname{Cov}(M_j,M_{j+h})=
 p\frac{(a-b)^2}{2s}\lambda^{2h-1}.
$$
Conditional on a keep, the ending raw state is uniform. By the next pair's start its probability of zero is $(1-a+b)/2$. Its stationary value is $b/s$. Their difference is $(a-b)\lambda/(2s)$. Each additional intervening raw step multiplies the difference by $\lambda$, and the two starting states' keep probabilities differ by $a-b$. This gives the formula.

If the lag-one covariance is nonzero, its sign and the lag-two to lag-one ratio determine $\lambda$ and then $s$ and $ab$. If it vanishes, either $a=b$ or $s=1$. In the first case all switch indicators are independent, and in the second the raw bits themselves are independent. Both give independent Bernoulli keep indicators of parameter $p$. Thus these two families exhaust the ambiguity of the entire first timing record within the stated model.

## Evidence and antecedents

[The exact checker](check_debiaser.py) uses the literal cascade at raw pair boundaries. Its state is (last raw bit, pending bit or empty in the second filter). It solves the six-state stationary equations with rational arithmetic, independently of the two-state emission derivation. It checks both rates, their inverse, and both timing covariances on 441 rational parameter pairs. It also compares all 256 eight-pair timing histories for the two examples. Run `python3 -B complexity/algorithm-first/off-contract/check_debiaser.py`.

Chen et al. already study von Neumann output rate, bias and autocorrelation for a random telegraph source, giving the first-stage rate and an approximate correlation expression in their setting. Peres's iterated extraction instead recycles information from discarded pairs and the pattern of rejections. The inverse problem here uses a cascade on the retained bits and exposes only its length counters. The targeted searches found these direct antecedents and did not settle priority for the inverse characterization. [Chen et al., equations 15–18](https://users.ece.cmu.edu/~xinli/papers/2016_TCAD_noise.pdf) · [Peres, *Iterating von Neumann’s procedure for extracting random bits*](https://www.math.univ-toulouse.fr/~agarivie/sites/default/files/vn.pdf)

## What the counts measure in a physical two-state fluctuator

Take a stationary telegraph process with constant positive rates $u$ from 0 to 1 and $v$ from 1 to 0. Assume ideal instantaneous, passive binary readout at intervals $\Delta>0$. Put $\kappa=u+v$, $p=u/\kappa$, and $x=e^{-\kappa\Delta}$. The exact sampled transition probabilities are $a=p(1-x)$ and $b=(1-p)(1-x)$, even when several physical jumps occur between samples. Substitution in the two-filter law gives
$$
 z=\frac{r_2}{r_1}=\frac{1+x}{2(2+x)},\quad
 x=\frac{4z-1}{1-2z},\quad \kappa=-\frac{\log x}{\Delta},\quad
 p(1-p)=\frac{r_1}{1-x}.
$$
Here both counts are divided by the same number of raw samples. Thus $z$ isolates the relaxation time independently of the equilibrium occupancy imbalance. The first count then gives the stationary probabilities up to exchange, and the unordered rates are $\{\kappa p,\kappa(1-p)\}$. For example, a one-millisecond sampling interval, $r_1=3/32$ and $z=3/10$ give $x=1/2$, occupancies $1/4$ and $3/4$, and switching rates about 173 and 520 per second. The feasible range is $1/4<z<1/3$. Near its lower end the dependence on the physical rate becomes exponentially small. This is an identification result for limiting frequencies. Detector bandwidth, thresholding errors, and uncertainty in finite counts all matter in an experiment.

The earlier timestamp example uses an independent source, which would require $x=0$ for an instantaneous sample of a telegraph process. Finite rates and a finite sampling interval give $x>0$. Indeed the entire first-filter timing law alone identifies a finite-rate telegraph process within this model. A nonzero lag-one covariance identifies $x$ by the timing formula above. If that covariance vanishes, $a=b$ and the keep probability identifies this common value. The cascade trades the timestamp record for two totals at one cadence. Another simple option when two cadences are available is to use only the first filter. Writing $R(t)$ for its outputs per raw sample at cadence $t$ gives $R(2\Delta)/R(\Delta)-1=x$.

Indirect switching-rate measurements already exist in experimental physics. For example, Singh et al. used digital filtering and measured the distributions in single-electron-transistor data. Chen et al. studied this particular coin filter on random telegraph noise. The candidate contribution here is the exact inverse using only two throughput counters at one clock rate. Historical priority for that observable is unresolved. [Singh et al.](https://research.aalto.fi/en/publications/determining-the-parameters-of-a-random-telegraph-signal-by-digita/) · [Chen et al.](https://users.ece.cmu.edu/~xinli/papers/2016_TCAD_noise.pdf)

## Can the same device detect hidden relaxation modes?

Suppose the visible bit is a nonconstant deterministic label $f$ of a stationary, finite, irreducible continuous-time Markov chain. Assume detailed balance of the microscopic transition rates, so the generator $Q$ is self-adjoint for the stationary inner product. The following test uses a **single** filter at each of three sampling intervals (or three decimations of one ideal trace). Write $R(t)$ for the long-run number of emitted bits per input sample at that interval and set
$$
 d_0=R(\Delta),\qquad d_1=R(2\Delta)-R(\Delta),\qquad
 d_2=R(3\Delta)-R(2\Delta).
$$

**Three-cadence test.** $d_0 d_2-d_1^2\ge 0$. Equality holds precisely when the binary label itself has autonomous two-state Markov jump dynamics from every microscopic starting state. Strict positivity detects at least two distinct relaxation rates visible to this measurement.

For any stationary binary trace, $R(t)=\Pr[f(X_0)\ne f(X_t)]/2=C(0)-C(t)$, where $C$ is the autocovariance of the bit. For the reversible model, expand the centered indicator $g=f-Ef$ into eigenspaces of $-Q$. If $w_i>0$ are its squared projection norms at distinct visible rates $\kappa_i>0$ and $x_i=\exp(-\kappa_i\Delta)$, then $C(t)=\sum_i w_i\exp(-\kappa_i t)$ and $d_j=\sum_i w_i(1-x_i)x_i^j$. Directly,
$$
 d_0d_2-d_1^2=\sum_{i<j}w_iw_j(1-x_i)(1-x_j)(x_i-x_j)^2 .
$$
Thus equality means $Qg=-\kappa g$ for one rate. At every microscopic state labeled zero, $Qf$ is the total jump rate into label one. At states labeled one it is minus the total jump rate into label zero. The eigenvector equation makes each total constant throughout its class. This is precisely the criterion for autonomous binary dynamics (strong lumpability). Conversely constant class exit rates $u,v$ give $Qg=-(u+v)g$. The spectral and lumpability ingredients are standard. The count implementation gives a test with no fitted multiexponential and no transmitted bit values. Observed near-equality in a finite sample can also occur when another mode has a small weight. [Spectral representation, Aldous and Fill](https://stat-www.berkeley.edu/pub/users/aldous/RWG/Book_Ralph/Ch3.S4.html) · [Lumpability for continuous-time Markov chains](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/lumpability-and-marginalisability-for-continuoustime-markov-chains/52418B77E531D0733B6792C967E1BB6E)

The distinction matters even for three independent fluctuators. Take three symmetric telegraph spins whose relaxation rates are $\log 2,2\log 2,4\log 2$ in the same time units. At cadences 1, 2 and 3 the sampled kernels have rational entries. [The checker](check_debiaser.py) counts changes directly for each of the 254 nonconstant binary labelings of the eight microscopic states. Exactly 14 produce equality. They are the parities of any nonempty subset of the spins and their complements: flipping any chosen spin toggles the parity, so their rates add. The other 240 have strictly positive determinant.

## Which physical information remains hidden?

In a four-state ring, let every microscopic state jump clockwise with rate $c$ and counterclockwise with rate $d$. Observe only even versus odd position. Every jump changes parity and the exit rate is always $c+d$. Consequently the **entire binary trajectory law**, including all cascade counts at all cadences, is the same for every choice with the same $c+d$, under stationary initialization. Meanwhile the uniform stationary ring carries current $(c-d)/4$ on each edge. Its stationary Markov entropy production is $k_{\rm B}(c-d)\log(c/d)$ per unit time, zero at $c=d$ and unbounded as $d$ tends to zero at fixed sum. This example specifies where exact identification of visible rates ends. More general hidden dissipation under coarse observation is well established. [Kawaguchi and Nakayama, *Fluctuation Theorem for Hidden Entropy Production*](https://arxiv.org/abs/1209.6333)

# Recovering switching and detector errors from counts of disagreements

Suppose an ideal telegraph source is read by a binary detector with unknown, state-dependent error rates. The error on each sample is independently drawn given the hidden trajectory. Five event counts identify both switching rates and both emission probabilities under this model. The observer needs neither the individual readings nor the labels of the states. The extra measurement beyond ordinary pair counts is how often **both** of two specified pairs disagree. Binary hidden Markov models have established identifiability theory using labeled word probabilities. This construction asks which summaries unchanged by bit complementation suffice. [Critch, *Binary hidden Markov models and varieties*](https://arxiv.org/abs/1206.0500)

At a known interval Δ, take a stationary two-state chain with nonzero stationary probabilities and persistence $0<x=\exp[-(u+v)\Delta]<1$. Conditional on hidden state $i$, a recorded sign $S=\pm1$ has mean $g_i$. Assume $g_0\ne g_1$. Measure the following five long-run probabilities per eligible window. A clock tick below is one sampling interval.

* The disagreement probability for a pair of readings separated by 1, 2, or 3 ticks.
* The joint probability that both pairs disagree in a four-reading window with successive gaps $(1,1,1)$ or $(2,1,2)$. In each window compare the first two and separately the last two.

All five totals can be accumulated on one trace at one base clock. They are additional counters, with a different use of the bits from the original two-stage cascade.

## Inversion

Write $m=E[g]$, $V=\operatorname{Var}(g)>0$ and $C_l=E[S_0 S_l]$. Each single-pair count gives $C_l=1-2\Pr(S_0\ne S_l)$. For positive lags, conditional independence gives $C_l=m^2+V x^l$. Thus
$$
 x=(C_2-C_3)/(C_1-C_2),\quad V=(C_1-C_2)/(x(1-x)),\quad m^2=C_1-Vx .
$$
Choose $m\ge0$ by complementation of the visible signs.

Let $h=g-m$ and let $\delta=h_0+h_1$. Since $Eh=0$, the product of the two values of $h$ is $-V$, hence $h^2=V+\delta h$. Define $w=m+\delta$. For the two pair products in a window with gaps $(l,1,l)$ their covariance is
$$
 K_l=Vx\,(m+x^l w)^2 .
$$
Indeed the conditional mean of a pair product given its inner endpoint's hidden state is $g(m+x^l h)=C_l+(m+x^l w)h$. This holds looking in either direction by reversibility of the hidden two-state chain. The two inner endpoints are one tick apart and their centered hidden values have covariance $Vx$. The measured double-disagreement probability minus the square of the single-disagreement probability equals $K_l/4$.

If $m>0$, each value $K_l/(Vx x^{2l})$ gives the squared distance from $w$ to $-m/x^l$. The two reference points are distinct. Subtracting the squared distances gives $w$ uniquely. If $m=0$, either count determines $|w|$ and its sign is a visible-label choice. Then $h_0,h_1$ are the roots of $H^2-\delta H-V=0$. Adding $m$ yields the two detector means. The stationary probabilities are the unique positive weights making $Eh=0$. This recovers the two emission probabilities $(1+g_i)/2$ and the two switching rates by multiplying the *destination* state's stationary probability by $-\log(x)/\Delta$. The remaining symmetries are the independent relabelings of hidden and visible states. Very weak contrast or fast mixing can make these exact inversions statistically ill-conditioned.

## Two simpler detector models

If an unknown symmetric bit-flip probability $0\le e<1/2$ is justified, the first three disagreement counts already suffice: $m^2+V=(1-2e)^2$. If detector noise has temporal memory the independent-emission factorization used above need not hold.

Under reversible finite-state kinetics and an ideal binary state label corrupted by independent symmetric bit flips, the uncorrupted positive-lag covariances are all multiplied by $(1-2e)^2$. The difference of two positive-lag filter rates removes the additive noise offset. Consequently the three successive differences formed from four positive sampling intervals $\Delta,2\Delta,3\Delta,4\Delta$ obey the same determinant test for autonomous binary kinetics as the noiseless three-interval test, provided $e\ne 1/2$. Physical interpretation here requires a specified underlying state label.

Run `python3 -B complexity/algorithm-first/off-contract/check_debiaser_readout.py`. The [exact checker](check_debiaser_readout.py) sums over hidden paths for the five event probabilities and reconstructs the model on 540 rational cases, including balanced observations and noiseless detectors. Priority for the five-count implementation and its finite-record usefulness is unresolved.

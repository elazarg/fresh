# Three clocks share one arrow of time

Three people watch **the same bit of the same stationary system**. One
records it every 15 seconds, one every 10, one every 6. Their clocks
start together. Any two can pool their entire timestamped records,
including coincidences, and cannot tell forward dynamics from reversed
dynamics. Together they can tell with the four readings at

$$
                           0,\quad15,\quad20,\quad24.
$$

No choice of three times, even with arbitrary real spacings, works.
In fact the same eight-state physical system gives a different rule
with clocks 2, 3 and 5. Now any two suffice and no one alone does.

All statements concern exact laws, so a distinguishing experiment can
require many repetitions. The signal in the explicit example is very
small. The bit is deterministic and the chain has positive rates
between every two states. There is no choice of sensor, intervention
on the chain or label attached to a hidden transition.

## Two follow-ups

* [Stronger contrast](contrast.md) comes from a different eight-state
  generator and the shorter window 10, 12, 15, 18. The fourth-moment
  difference can approach $2.85\times10^{-11}$ and its dependence
  on a common jump-rate floor has a sharp exponential bound.
* [Random waits](random-waits.md) change the data available to the
  observer. With independent waits and **discarded timestamps**, a
  Laplace transform criterion compares any two clocks. [Two exponential
  stages preserve every visible arrow](gamma.md), while three can erase
  it. Even [a fair coin between two individually safe clocks](mixture.md)
  can erase it.

## Results

* [BS1 · Which sampling intervals erase the arrow?](classification.md)
  Unless the bit is reversible at all times, the complete set of blind
  intervals is a finite union of lists $T,2T,3T,\ldots$, possibly empty.
  Every such union is attainable.
* [BS2 · The price of hiding from unrelated clocks](classification.md#how-many-hidden-states)
  Suppose the first distinguishing experiment uses $b+1$ readings,
  and $m$ blind intervals have rationally independent reciprocals.
  The number of hidden states required is
  $\Theta(b\,2^{m/b})$, with absolute constants. This covers arbitrary
  $b\ge2$, including simultaneous growth of $m$ and $b$. For odd
  $m=b$ the [exact balanced uniform minimum](classification.md#an-exact-optimum-for-a-balanced-sensor)
  is $2m+2$.
* [BS3 · Construction](construction.md)
  A rotation in each of several mutually orthogonal spaces controls the
  transmission of the signal between readings. The generator can be
  real normal, stationary uniform and arbitrarily close in relative
  rates to a common-rate chain.
* [BS4 · Which observers can jointly see time direction?](sharing.md)
  Every monotone authorization rule on finitely many observers that
  excludes the empty group can be implemented by assigning integer
  periods. The rule also works if the group takes turns waiting their
  respective periods in any repeating order.
* [BS6 · A different parameter for every coalition](rotation.md)
  Use the same integers as powers of a single random rotation. Every
  group of at least two observers learns a parameter that no proper
  subgroup can recover. All low-degree polynomial tests can still fail.

[Eight-state calculation](sharing.md#eight-states) · [Clock checks](check.py) · [Rotation checks](check_rotation.py) · [Research register](../../research/README.md)

## Model

Let $Q$ be a finite continuous-time row generator with stationary
distribution $\pi$. For the general bounds assume all stationary weights
positive, deleting any zero-weight states. A deterministic sign $Y_t$
is read from the hidden state. Write $F$ for the diagonal sign matrix.
The reversed dynamics use $Q^*=\operatorname{diag}(\pi)^{-1}
Q^\top\operatorname{diag}(\pi)$. A set of reading times is **blind**
if all its finite joint laws agree under $Q$ and $Q^*$, at the same
timestamps. In particular a sampling interval $\Delta>0$ is blind if
the stationary discrete process $(Y_{j\Delta})_{j\ge0}$ is reversible.
A schedule is exogenous and the comparison preserves its timestamps.

For gaps $t_1,\ldots,t_b>0$ the sign-product moment is

$$
M_Q(t_1,\ldots,t_b)=
\pi F e^{t_1Q}F\cdots e^{t_bQ}F\mathbf 1.
$$

Reversed dynamics give the moment with reversed gaps. Sign-product
moments on all subsets determine the joint law by expanding
$\prod_i\big((1+z_iY_i)/2\big)$.
Consequently the first difference in a joint law is a difference
in the full moment. Two readings never suffice for a stationary bit.

## How this question arose

The [scheduled-sensor example](../../observation/masked-nonequilibrium/NOTES.md)
depends on which binary sensor is read. The [cycle calculation](../cyclic-time-reversal/arrow.md)
keeps one sensor and varies block length. The [rotation experiment](../../observation/rotation-power-traces/NOTES.md)
suggests looking at which harmonics a clock identifies. Here a single
continuous-time process is fixed while the observers choose clocks.

Related work studies [loss of entropy production under coarse sampling](https://www.nature.com/articles/s42005-026-02667-8)
and [aliasing in system identification](https://ieeexplore.ieee.org/document/10549777/).
Our question is equality of entire observed laws under two directions of
time. The proofs below are research drafts. No claim of priority is made.

Run `.venv/bin/python -B research/track.py --check BS` from the repository root.

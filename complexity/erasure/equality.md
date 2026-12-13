# When can a register cancel its own fluctuations?

A register reads letters from an alphabet of size $m\ge2$. At any
one time the reader can name a letter and ask whether it was the
latest one. For every fixed prefix and question, the answer must
be correct with probability at least $1-p$, where $0<p<1/2$.
Every update is injective given the letter and the program.

Here we change **one resource** in the [original experiment](noisy.md#the-experiment).
Draw a deterministic program once, independently of the input.
The program may specify its initial state, all its transitions and
its readouts. We charge its peak number of state bits, taking the
worst program in the distribution. Consulting the random choice of
program is free. Equivalently a random tape is available at public
times, and we require reversibility for each fixed tape. The reader
cannot use the tape to choose the query. With the original rules
all retained randomness is part of the state.

**ER17.** In this free-tape model the excess above the linear
memory cost is either bounded or of logarithmic order. Which one
occurs can change at a *single isolated error tolerance*.

| Alphabet | Error | Excess memory with free tape |
|---|---|---|
| 2 letters | any $0<p<1/2$ | $\Theta(\log n)$ |
| 3 letters | $1/4$ | $O(1)$ |
| 4 letters | $0.35$ | $O(1)$ |
| 4 letters | $p_*\approx0.372481$ | $\Theta(\log n)$ |
| 4 letters | $0.40$ | $O(1)$ |
| 6 letters | $1/4$ | $\Theta(\log n)$ |

The four-letter exception is at the exact root defined below.
The constants are for fixed $m,p$ and need not be uniform as
$p$ approaches that root. There is no claim that allowing more
error increases the full memory cost. Its linear term also changes.

For three letters, the [earlier construction](three.md) stabilized
one backwards tree. [The new construction](transport.md) fits all
paths into common permutations and works on every input. The
remaining question in ER14 is the price of consulting the tape.
Every logarithmic lower bound here applies in the original model too.

## What moves in opposite directions?

Imagine the machine has already filled out a sheet of yes or no
answers to every possible question, although the reader will see
only one. In the optimal three-letter experiment at quarter error,
three quarters of the sheets say yes to one letter. The rest say
yes to two. On uniform input, seeing a particular singleton sheet
reduces uncertainty about the input by about 0.402 bits. Seeing
a pair reduces it by about 0.222 bits. Their average is 0.357 bits.
Neither size alone gives the required mix of correct yes and no
answers at that rate.

Those two deviations from the average are the drifts. Working
backwards, assign the less informative sheets to slots already
carrying a lot of probability. Assign the more informative ones
to lighter slots. The total mix stays close to the optimum, while
the spread of slot probabilities stays under control. The difficult
part is to realize these assignments with whole slots and invertible
updates. A randomized swap of two slots can transfer any fraction
of their probability difference without merging them on any run.

## The test

Use natural logs for the calculations. Write $k$ for the number
of questions a sheet answers yes and $I$ for whether it includes
the true letter. Set

$$
b=1+(m-2)p,\qquad j=\lfloor b\rfloor,\qquad a=b-j.
$$

Let $K$ have mean $b$ on the nearest integers, with probabilities
$1-a,a$ on $j,j+1$ when $a>0$, and $K=j$ otherwise.
Define

$$
D_k=m-k+k e^\lambda,\qquad u_k=\frac{k e^\lambda}{D_k}.
$$

Choose the unique $\lambda>0$ such that $\mathbb E u_K=1-p$.
Indeed at zero the left side is $b/m<1-p$, it increases strictly,
and its limit is one. The used sizes lie between $1$ and $m-1$.

When $a>0$ set $\mu=\ln(D_{j+1}/D_j)$. When $a=0$ set
$\mu=(e^\lambda-1)/D_j$. Both choices have $0<\mu<\lambda$
by the secant or tangent slope of $\ln D_k$ at positive sizes.
For the tangent, $(e^\lambda-1)/D_j\le1-e^{-\lambda}<\lambda$.

Define a rate in nats and a difference of drifts by

$$
c=\lambda(1-p)+\mu(j-b)-\ln(D_j/m),
\qquad
\Delta=\lambda(u_{j+1}-u_j)-\mu\quad(a>0).
$$

The minimum peak memory in bits is

$$
\frac{nc}{\ln 2}+
\begin{cases}
\Theta(\log n),&a=0\text{ or }\Delta=0,\\
O(1),&a>0\text{ and }\Delta\ne0 .
\end{cases}
$$

## Why these numbers decide it

Take uniform input and score
$g=\lambda(I-(1-p))-\mu(k-b)$. Accuracy at every request implies
nonnegative expected score on each prefix. Indeed the expected
number of false positives is at most $(m-1)p$, and the coefficient
of a true positive after separating those terms is $\lambda-\mu>0$.

For any fixed sheet, the log of the average of $e^g$ over a
uniform letter is

$$
\ln(D_k/m)-\lambda(1-p)-\mu(k-b).
$$

Strict concavity in $k$ gives maximum $-c$ exactly at the used
sizes. Under the tilted law that weights the letters by $e^g$,
the probability of inclusion is $u_k$ and the mean score is

$$
d_k=\lambda(u_k-(1-p))-\mu(k-b).
$$

These means average to zero under $K$. In particular they are
either all zero or of opposite signs, with difference $\Delta$
when both sizes occur.

For clarity, $c$ is the one-letter minimum capacity from ER4
converted to nats. Every feasible channel has mutual information
at least $c$ under uniform input. Compare the posterior of the
letter given each sheet to the tilted law by nonnegativity of
relative entropy and average the score bound. For equality, choose
$K$, select a uniform sheet of that size, then draw the letter
from the tilted law. Read this joint distribution as a channel
from letters to sheets. The letter is uniform by symmetry. Each
true positive has probability $1-p$ and each false positive has
probability $(b-(1-p))/(m-1)=p$. The expected log posterior ratio
to uniform is $c+\mathbb E g=c$. Uniform input attains capacity
by permutation symmetry and concavity. In particular $c>0$ since
the posterior is nonuniform.

The elementary [backwards count](volume.md#which-paths-fit-in-one-state)
gives the lower bound $nc$ in nats even with a free tape. For
any given horizon, fix a program with nonnegative average total
score under uniform words. Such a program exists by averaging.
Apply the count to this deterministic program.

* If the means are zero, each maximizing sheet has two distinct
  possible scores of positive probability. [ER16](centered.md)
  gives the logarithmic lower bound. [ER8](flat.md) gives the
  upper bound even with charged randomness.
* If the signs differ, [ER15](transport.md) constructs the free-tape
  machine with constant excess. It puts the negative drift on the
  heaviest states when working backwards and the positive drift
  on the others.

## The isolated four-letter exception

For $m=4$ we always have $j=1$, $a=2p$.
Treat $\mu$ as a function of $\lambda$, and write $z=e^\lambda$.
Then

$$
\mu=\ln\frac{2(z+1)}{z+3},\qquad
\mu'=\frac{2z}{(z+1)(z+3)},\qquad
\Delta=\lambda\mu'-\mu .
$$

The derivative of $\Delta$ is $\lambda\mu''$, whose sign is that
of $3-z^2$ for $\lambda>0$. The gap starts at zero, increases,
then decreases to $-\ln 2$. It therefore has exactly one positive
root. As $p$ increases from zero to one half, the defining equation
$(1-2p)u_1+2p u_2=1-p$ makes $\lambda$ decrease continuously from
infinity to zero. Hence the positive root gives exactly one $p_*$.
The [finite checks](check_tape.py) bracket it between $0.372480$ and
$0.372482$ with rational bounds on the logs.

This also distinguishes two reasons for logarithmic cost. At six
letters and quarter error there is only one optimal size. At
four letters and $p_*$ there are two optimal sizes but neither
can push the mean score in the needed direction.

## What to test next

Does a charged seed of bounded entropy suffice for the three-letter
result? The construction uses a common fresh random choice on each
layer. Storing a complete tape as part of the state can be expensive.
[ER14](three.md#the-remaining-question) asks about the actual
minimum width when the initial state is the only source of randomness.
If accuracy can be averaged over earlier uniform input instead,
[ER18](source.md) proves bounded entropy suffices and
[ER19](bootstrap.md) gives a seedless construction with an
iterated logarithm of overhead.

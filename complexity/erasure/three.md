# The three-letter obstruction

Take the [six-letter experiment](volume.md#six-letters) down to
three letters, keeping error $1/4$. Again the question is whether
the latest letter equals one named by the reader. Now a yes to
one possible question and yeses to two possible questions can be
equally good. They have opposite effects on the backwards count.

**ER13.** For this table the leading rate is $0.356726\ldots$ bits
per tick. With the capacity score below, a single unconstrained
backwards tree can account for weight of order $e^{-nc}$ in
the counting argument of ER11, where $c$ is the leading rate in
nats. Thus a uniform bound of order $e^{-nc}/\sqrt n$ on those
trees is false. This leaves the memory overhead for an actual
machine open. Its different trees must come from one set of
injective transitions and satisfy pointwise error guarantees.

## Two optimal sheet sizes

Take uniform input. Write $k$ for the number of yes answers in a
sheet, $I$ for the indicator that it includes the actual letter.
Set

$$
z=2+\sqrt7,\quad \lambda=\ln z,\quad
\mu=\ln\frac{2z+1}{z+2},\quad
g=\lambda(I-3/4)-\mu(k-5/4).
$$

The average score of any feasible answer channel on any letter
is nonnegative. Indeed $\lambda>\mu>0$, the true-positive rate
is at least $3/4$ and the sum of false-positive rates at most
$1/2$. For a sheet of size $k$ the log normalizer of ER11 is

$$
\ln Z_k=\ln\frac{3-k+kz}{3}-\frac34\lambda-\mu(k-5/4).
$$

Strict concavity and the choice of $\mu$ give equal maxima at
$1,2$ among the integers. Put $c=-\ln Z_1$. The first two
conditions of ER11 alone imply a lower bound of $nc$ nats by
the same path argument, since $e^{-S}(1+S)_+\le 1$.

To attain the rate, choose a random sheet first, uniform within
size, with sizes 1 and 2 in proportions $3/4,1/4$. Given that
sheet, draw a letter from its tilted law, with weight $z$ for
each included letter and weight one for each excluded letter.
The conditional inclusion probabilities are

$$
p_1=z/(z+2),\qquad p_2=2z/(2z+1).
$$

They satisfy $3p_1+p_2=3$ by $z^2-4z-3=0$. The marginal input
is uniform by symmetry. Read this joint law in the other direction
as a channel from letters to sheets. Each true positive has
probability $3/4$, and each false positive has probability
$(5/4-3/4)/2=1/4$. Its mutual information is the expected log
posterior-to-prior ratio, here $c+\mathbb E g=c$. Uniform input
maximizes mutual information by concavity and permutation symmetry.
Consequently ER8 gives an upper bound of $nc+O(\log n)$ nats.

## A tree that keeps its score close to a target

The conditional mean score under a tilted law is

$$
d_k=\lambda(p_k-3/4)-\mu(k-5/4).
$$

Here $d_1>0$ and $d_2=-3d_1<0$. For instance
$4.64<z<4.65$ gives $p_1>0.698$, $\lambda<1.54$ and $\mu>0.43$,
so $d_1>0.43/4-1.54(0.052)>0$.

Build a full tree starting with $S=0$ at its root. At each node
label it by a fixed singleton if $S<A$ and a fixed pair otherwise,
where $A>0$ is a constant chosen below. Each of the three letters
leads to a child with the score of that letter and sheet added
to $S$. For the backwards probability calculation choose the child
using the tilted law. The score moves towards $A$ in expectation
from either side.

To see the effect uniformly over time, let $K$ bound absolute
increments. When $|S-A|>K$ the next step cannot cross $A$ and
the mean increment in distance is at most $-d_1$. Since increments
are bounded, for small enough fixed $u>0$ the conditional expectation
of $e^{u|S'-A|}$ is at most $\rho e^{u|S-A|}$ for some $\rho<1$,
by expanding the exponential with a uniform quadratic remainder.
Inside the band it is at most $e^{2uK}$. Iteration gives

$$
\mathbb E e^{u|S_n-A|}\le \rho^n e^{uA}+e^{2uK}/(1-\rho).
$$

Choose $A$ large and then $n$ sufficiently large. Markov's
inequality puts $S_n$ in $[0,2A]$ with probability at least $1/2$.
Every node used a maximizing sheet, so the exact change of measure
from ER11 gives

$$
\mathbb E_{\text{uniform words}}(1+S_n)_+
=e^{-nc}\mathbb E_{\text{tilted tree}}e^{-S_n}(1+S_n)_+
\ge \tfrac12 e^{-2A} e^{-nc}.
$$

This is the full order allowed by the elementary upper bound.
The freedom to select the next sheet after observing the score is
exactly what the common-law hypothesis in ER11 controls.

## The remaining question

[ER15](transport.md) fits the paths into a whole machine of width
$O(e^{nc})$ when a random program can be consulted for free. It
meets every forward request. ER14 remains open under the original
rule that the initial state is the only source of randomness.
The [general equality criterion](equality.md) identifies precisely
which tolerances admit constant overhead with a free tape.
[ER22](prefix.md#a-consequence-for-private-seeds) forces a
logarithmic correction at quarter error for uniform initial states
whose number is a power of three. The restriction on the number
of states matters to that proof.

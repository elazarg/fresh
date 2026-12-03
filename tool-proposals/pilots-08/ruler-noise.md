# What fast algebraic calibration costs in precision

The [depth calculation](ruler-depth.md) holds the algebra and its tangent controls fixed while changing how many actions are needed for identification. Over the reals, the same change can have an outsized effect on precision. The truncated exponential calibration reaches the dimension bound within one step, but at square-root depth a unit state can give readings bounded by $\exp(-\tfrac12 N\log N+O(N))$. A monomial calibration at a slightly larger square-root depth admits worst-case error amplification at most $\exp(O(\sqrt N))$.

## What is measured

Use $A_N=\mathbb R[x,y]/(x^2,y^N)$ and write the state as $s=a(y)+xb(y)$. The physical coordinate norm $\|s\|_\infty$ is the maximum absolute coefficient of $a$ or $b$ in the original monomial basis. Keep the same units and the same readout after changing the controls. For $u=x+f(y)$, the raw reading after $q$ forward applications of $1+u$ and $j$ forward applications of $1+y$ is
$$
R_{q,j}(s)=[xy^{N-1}]\,s(1+x+f(y))^q(1+y)^j,\qquad q+j\le d.
$$
The whole budgeted family is available, each reading from a fresh copy. In the absolute error model, every reported number differs from its raw reading by at most $\eta$. In the row-normalized model, first divide each reading by $\|R_{q,j}\|_1$, the sum of the absolute coefficients of its linear functional in physical coordinates. The same error bound $\eta$ then applies to this normalized number. This is an error relative to the channel's full-scale reading on the unit coordinate ball.

For either model write $M$ for the measurement map including any normalization and define
$$
K=\sup_{h\ne0}\frac{\|h\|_\infty}{\|Mh\|_\infty}.
$$
Every recovery rule has worst-case error at least $\eta K$ on unrestricted states. Given a direction $h$, scale it to $\|Mh\|_\infty=\eta$. The readings for $h$ and $-h$ can both be reported as zero, so at least one reconstruction error is at least $\|h\|_\infty$. An undetected direction gives infinite $K$. On a unit coordinate ball the same argument gives a lower bound capped at one. Repeating readings cannot improve this lower bound with deterministic per-copy error.

## Exponential lift at fast depth

Take $f(y)=\sum_{i=2}^{N-1}y^i/i!$. For the fixed physical state $s=1$, the reading vanishes when $q=0$. For $q\ge1$ it is
$$
R_{q,j}(1)=q[y^{N-1}](1+f(y))^{q-1}(1+y)^j.
$$
The power series have nonnegative coefficients, and $1+f(y)$ and $1+y$ are bounded coefficientwise by $e^y$. For $N\ge2$ and $d\ge2$ this gives
$$
0\le R_{q,j}(1)\le \frac{d(d-1)^{N-1}}{(N-1)!}.
$$
Each reading has coefficient one on the state coordinate $xy^{N-1}$, so dividing by its row norm can only decrease the signal in direction $1$. In both models,
$$
K\ge \frac{(N-1)!}{d(d-1)^{N-1}}.
$$
For any fixed $C$ and depth $d\le C\sqrt N$, Stirling's formula gives $\log K\ge \tfrac12 N\log N-O_C(N)$. In particular the lower bound applies at the one-step identification depth of this lift and also at the larger depth where the monomial calibration succeeds. It bounds the precision needed to resolve a unit displacement. It also applies with any decoder because it comes from a pair of states that can produce identical reports.

## A constructive inverse for the monomial lift

Take $f(y)=y^b$ with $2\le b<N$, and give $x$ weight $b$ and $y$ weight one. For each pair $q,j$, a binomial difference of raw readings gives
$$
L_{q,j}(s)=[xy^{N-1}]\,s u^q y^j.
$$
Indeed, expand $u^q=((1+u)-1)^q$ and $y^j=((1+y)-1)^j$. The difference uses only readings within the budget, and the sum of absolute coefficients in the difference is $2^{q+j}$. Its error is at most $2^d\eta$.

At weight $t=bQ+r$, with $0\le r<b$, the first difference uses $(q,j)=(Q,r)$. For $t<b$ this already measures the coordinate paired with $y^t$. In the middle range $b\le t<N$, use also $(Q-1,r+b)$. The differences measure $Y+QX$ and $Y+(Q-1)X$, where $Y$ and $X$ are the state coordinates paired with $y^t$ and $xy^{t-b}$. Subtract to obtain $X$, then use $(1-Q)L_{Q,r}+Q L_{Q-1,r+b}$ to obtain $Y$. For $N\le t<N+b$, the first difference measures $QX$ and division by $Q$ recovers $X$. At the full-rank depth for this calibration all required differences are available, and $Q\le d$ for each. This gives a linear inverse with worst-case error at most
$$
(2d+1)2^d\eta.
$$
Each raw row has norm at most $3^q2^j\le3^d$, by the sum of coefficients before truncating products. Multiplying normalized reports back by their row norms therefore gives an error bound $(2d+1)6^d\eta$ in the row-normalized model. Choosing $b$ near $\sqrt{N/2}$ gives $d=2\sqrt{2N}+O(1)$ and the claimed $\exp(O(\sqrt N))$ amplification. The fixed state $1$ has an integer raw signal of at least one on some channel at this depth, since that channel can reach the monomial $xy^{N-1}$ with positive integer coefficient.

## The original controls at their identification depth

With $f=0$, each coordinate has a direct binomial difference using at most $N$ steps. The inverse has absolute error at most $2^N\eta$, and normalized error at most $4^N\eta$ since each row norm is at most $2^N$.

There is an exponential lower bound at that depth even with all the forward reports. Restrict to states of the form $xb(y)$, on which the first control acts trivially. Their readings are a polynomial in $j$ of degree at most $N-1$, given in the Newton basis by
$$
R_{q,j}(xb(y))=\sum_{k=0}^{N-1} b_{N-1-k}\binom{j}{k}.
$$
Choose sample values $z_j=(-1)^j\operatorname{sgn}(N-2j)$ for $j=0,\ldots,N$. Their $N$th forward difference at zero vanishes by reflection across $N/2$, so they are readings of such a state. Its coefficient $b_0$ is the $(N-1)$st forward difference of the sample. Alternating signs cancel in that difference and the remaining signed binomial sum has magnitude $\binom{N-1}{\lfloor(N-1)/2\rfloor}$. All raw reports have magnitude at most one, and normalization only decreases them. Thus $K\ge\binom{N-1}{\lfloor(N-1)/2\rfloor}$ in both noise models. In the absolute model the upper and lower bounds place $\log K$ between $N\log 2-O(\log N)$ and $N\log 2$.

## Finite cases and scope

The [exact arithmetic checker](ruler_noise.py) computes the raw signals, reconstructs example states with monomial calibration from clean and perturbed readings, and checks the original-controls lower-bound witness. The displayed signals are rounded only when printed. Here the exponential depth is one step above the dimension lower bound, and the monomial depth is its exact full-rank depth.

| $N$ | Exponential depth | Monomial $b$ | Monomial depth | Max raw signal of $1$, exponential | Max raw signal of $1$, monomial |
|---|---|---|---|---|---|
| 10 | 6 | 2 | 6 | 4.484 | 5 |
| 18 | 8 | 3 | 9 | 0.8103 | 42 |
| 32 | 11 | 4 | 13 | 0.002677 | 360 |
| 50 | 14 | 5 | 17 | $2.616\times10^{-8}$ | 3300 |

These comparisons fix the readout, the coefficient units, and the deterministic error model. The exponential lower bound is for the specified truncated exponential, and the monomial upper bound concerns worst-case recovery rather than a single favorable state. The minimum possible amplification over other lifts at the dimension depth remains open.

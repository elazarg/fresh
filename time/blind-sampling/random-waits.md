# When does a random clock preserve the arrow of time?

Read one deterministic bit of a stationary finite continuous-time Markov
chain. The intervals between readings are independent, identically
distributed and independent of the chain. Keep the ordered bit sequence
and **discard the intervals**. Call a clock blind for this system when
every sampled bit law is unchanged on reversing the dynamics.

A person sampling after two independent exponential waits will see some
evidence of the arrow whenever any experiment on this bit can. Requiring
a third exponential wait can erase the evidence completely. There is
also a pair of individually safe two-wait clocks whose **fair mixture**
can erase the arrow. All these assertions concern equality of laws.
The distinction may require many samples.

## BS10 · Comparing every pair of clocks

Let $L(z)=\mathbb E e^{-zT}$ and $M(z)=\mathbb E e^{-zS}$ be the Laplace
transforms of two laws on finite nonnegative waits, each giving positive
probability to a strictly positive wait. Write $\mathcal H=\{z:\Re z>0\}$.

The following are equivalent.

1. For every stationary finite chain and binary sensor, blindness under
   $L$ implies blindness under $M$.
2. For any two stationary finite chains with finite-alphabet readouts,
   equality of all observed laws under $L$ implies equality under $M$.
3. For $z,w\in\mathcal H$,

$$
                      L(z)=L(w)\quad\Longrightarrow\quad M(z)=M(w).
$$

Condition 3 says precisely that the values identified by the first
transform remain identified by the second. If it fails, a single
uniformly stationary chain with **strictly positive jump rates** and
a sensor marking just two states witnesses failure. Under $L$ the
record agrees with that of a reversible continuous-time chain. Under
$M$ three sampled readings, with intervening ticks allowed, show the
arrow. The first difference can therefore occur at the least possible
order for a binary sensor.

In particular a clock preserves every visible arrow exactly when its
Laplace transform is one-to-one on $\mathcal H$. This is a different
problem from the [fixed clock grids](classification.md), or from
[reporting a random count of repeated experiments](../../sources/missing-fields/clocks.md).
The connection between random observation times and matrix functions
also occurs in [work on the identifiability of Markov chains sampled at unknown times](https://www.sciencedirect.com/science/article/pii/S0167715214002478).
Here it is enough to test a single bit and the reverse of the same system.

## Why the complex condition suffices

Use row generators $Q$ and set $A=-Q$. At the reading times the
transition matrix is $K_L=\mathbb E e^{-TA}=L(A)$. At $n$ ticks use
$K_L^n$ by independence. The spectrum of $A$ apart from zero is in
$\mathcal H$, since $e^{tQ}$ is stochastic with a strictly positive
diagonal for $t>0$. Zero is semisimple by boundedness of the semigroup.
After removing zero-weight states the reversal has the same spectrum.

Assume condition 3. Define $\phi$ on $L(\mathcal H)$ by
$\phi(L(z))=M(z)$. This function is holomorphic. Near a point $z_0$,
choose a local holomorphic coordinate $u$ in which
$L(z)=L(z_0)+u^k$, by taking a local $k$th root of the nonvanishing
factor of $L(z)-L(z_0)$. The expansion of $M$ in $u$ is invariant
under multiplication by any $k$th root of unity by condition 3. It
uses only powers of $u^k$. This proves holomorphy even at a branch
value.

For any two fixed systems, Hermite interpolation gives **one**
polynomial $p$ with $K_M=p(K_L)$ in both. Match $\phi$ and its
derivatives through the needed Jordan orders at the finitely many
nonzero spectral images. Impose $p(1)=1$ separately at zero, since
$|L(z)|<1$ in $\mathcal H$. No assumption about moments of the
waiting time at zero is needed.

A word probability is a product of transition matrices interleaved
with diagonal output indicators, contracted against the initial law
and the ones column. Substitute $p(K_L)$ and expand. Each term is a
constant times an observed probability under $L$ with integer gaps,
obtained by marginalizing skipped readings. Gap zero just multiplies
indicators at the same time. Thus 3 implies 2. Comparing a system with
its reversal yields 1.

If $L$ is injective this argument also applies with $M(z)=e^{-tz}$
for every deterministic gap $t$. Different gaps in a single experiment
may use different polynomials, so all continuous-time comparisons are
preserved. Conversely, given a collision $z\ne w$ of $L$, some
$e^{-tz}\ne e^{-tw}$, so the necessity proof below applies.

## Building a counterexample from any separated pair

Suppose $L(z)=L(w)$ but $M(z)\ne M(w)$. Choose a complex scalar $d$
so $\Re[d(M(z)-M(w))]\ne0$. We will make the only directional term
in a two-by-two block of the physical transition matrix proportional to

$$
                 f(t)=\Re[d(e^{-zt}-e^{-wt})].
$$

The sum of independent $L$ waits over any number of ticks averages
this function to zero. The main problem is making the full observed
law depend on it without violating the generator inequalities.

### Two visible states and hidden cycles

Mark states 1 and 2. On all $N$ states let $u$ be the uniform unit
vector. Let $e$ be the unit vector parallel to the centered indicator
of the marked set, positive there, and let
$h=(\mathbf e_1-\mathbf e_2)/\sqrt2$. Put
$x=(e+h)/\sqrt2$ and $y=(e-h)/\sqrt2$.

Start with the generator

$$
             Q_0=-a(I-uu^\top)+(a-b)yy^\top+Q_{\rm cycles}.
$$

Choose $0<a<\min(\Re z,\Re w)$ and $b>a$ so close to $a$ that
$b-a<a/(2N)$. Require $M(a),M(b)$ to avoid $M(z),M(w)$ and their
conjugates. This excludes only finitely many real choices since
$M$ is strictly decreasing along the positive real axis. One can
first bound $a$ away from its upper limit, allocate enough states,
and then choose $a,b$. The base term contributes $a/N$ off diagonal.
The symmetric adjustment costs less than half of this. The last
summand consists of independent cycle generators on disjoint groups
of unmarked states. All row and column sums vanish. The vectors $x,y$
have eigenvalues $-a,-b$ respectively.

To put $-z$ on a hidden plane of a cycle of size $l\ge3$, choose $l$
so that

$$
   |\Im z|/(\Re z-a)<\cot(\pi/l).
$$

On this cycle use clockwise and anticlockwise rates whose sum is
$(\Re z-a)/(1-\cos(2\pi/l))$ and whose signed difference is
$\Im z/\sin(2\pi/l)$, orienting the sine vector appropriately.
Both rates are positive. The first sine and cosine modes then carry the
desired decaying rotation after the base term is included. Do the same
for $w$. They are orthogonal to $u,e,h$. Even a real spectral point
can use this recipe with equal rates.

Choose real vectors $r,s$ on the two planes such that
$r^\top e^{tQ_0}s=f(t)$. In coordinates where the evolution is
multiplication by $e^{-zt}$ or $e^{-wt}$ on $\mathbb C$, take $s$
to have coordinates $1,1$ and $r$ to have coordinates
$\bar d,-\bar d$. In particular $r^\top s=f(0)=0$.
For a conjugate pair one plane suffices, using perpendicular unit
vectors to obtain a damped sine.

### A change of coordinates that preserves positive rates

Put $B=xr^\top+sy^\top$. Then $B^2=0$ and $B$ kills the constant
mode on either side. For sufficiently small $\epsilon>0$,

$$
          Q=(I+\epsilon B)Q_0(I-\epsilon B)
$$

is a generator with positive rates and uniform stationary law.
The inverse is exact and the off-diagonal inequalities are open.
Let $V$ be restriction to the two marked coordinates. Since the
hidden planes are invariant and vanish on those coordinates, expanding
the similarity gives

$$
 V e^{tQ}V^\top=V e^{tQ_0}V^\top-
        \epsilon^2 f(t)(Vx)(Vy)^\top .
$$

The terms linear in $\epsilon$ are zero. This identity also holds
after averaging over any number of ticks.

### Why the entire record is blind under one clock

For any gap $n$ let $H_n=VK^nV^\top$, where $K$ is the sampled
transition. The probability of marked states at prescribed instants
with intervening gaps $n_1,\ldots,n_k$ is

$$
                 N^{-1}\mathbf1_2^\top H_{n_1}\cdots H_{n_k}\mathbf1_2 .
$$

These probabilities determine the whole binary law by inclusion-exclusion.
For $L$ the correction vanishes at every gap. The baseline block is
unchanged on deleting $Q_{\rm cycles}$, because marked coordinate
vectors lie in the span of $u,x,y$. That deletion gives a symmetric
generator, proving exact agreement with an equilibrium experiment.

### Why three readings reveal time under the other clock

Use the orthonormal sum and difference basis of the two marked
coordinates. Set $\rho=\sqrt{1-2/N}$. Then
$Vx=(\rho,1)^\top/\sqrt2$, $Vy=(\rho,-1)^\top/\sqrt2$. For clock $M$
the two off-diagonal entries of $H_n$ are

$$
 \frac{\rho}{2}(g_n+\epsilon^2 f_n),\qquad
 \frac{\rho}{2}(g_n-\epsilon^2 f_n),
$$

where $g_n=M(a)^n-M(b)^n$ and $f_n=\Re[d(M(z)^n-M(w)^n)]$.
The three-mark probability difference for gaps $n,k$ and $k,n$ is

$$
              \frac{\rho^2\epsilon^2}{N}(f_n g_k-g_n f_k).
$$

It is nonzero for some $n,k$. In fact $f_1\ne0$, and $f$ and $g$ as
sequences cannot be proportional by independence of distinct nonzero
exponential bases and the choice of $a,b$. A zero base contributes
nothing at positive indices. This proves necessity.

[Gamma clocks and a fair mixture](gamma.md) · [Original model](README.md)

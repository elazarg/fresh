# Every large subset recovers the answer. Can one seed use it?

A test case for [TM16](seed-repetition.md). Can we replace exact
address guesses by many individually weak observations of a table?
There is a simple family where **every $N$ probe means determine the
answer**, and a fresh uniform probe gives an advantage on every block.
Yet a seed that grants access to only a few of these probes is useless
asymptotically, however many agreeing blocks arrive.

Take $N=2^m$, addresses $0,\ldots,N-1$ and tables $y$ in signs
$\{-1,+1\}$. The common answer is $y_x$. Let $M=4N$ and use the angles
$\theta_j=(j+1/2)\pi/M$ for $0\le j<M$.

## TM20 · One bit from a trigonometric polynomial

Probe $j$ returns a random sign of mean
$$
   \frac{P_{x,y}(\theta_j)}{2N},\qquad
   P_{x,y}(\theta)=\sum_{\ell=0}^{N-1} y_\ell
                                    \cos((\ell-x)\theta).
$$
It needs only four states at the address checkpoint. Choose cosine
or sine uniformly and store this choice and a random sign of mean
$\cos(x\theta_j)$ or $\sin(x\theta_j)$ respectively. On the table
choose a uniform $\ell$ and multiply the stored sign by $y_\ell$
and an independent sign of mean given by the same trigonometric
function at $\ell\theta_j$. The cosine difference identity proves
the formula. The angles give computable algebraic transition
probabilities. This count treats the index as fixed in the program
and uses free workspace between checkpoints.

A uniform probe has success $1/2+1/(4N)$ on every block. Indeed
$\sum_j\cos(d\theta_j)=0$ for $1\le d<N$ by summing the geometric
series and taking real parts. Moreover $P$ is a polynomial of
degree at most $N-1$ in $\cos\theta$ by the cosine recurrence.
Any $N$ probe means recover that polynomial by interpolation,
hence its constant **cosine coefficient** $y_x$.

This argument survives averaging over arbitrary distributions of
blocks. Thus no two opposite-label distributions have identical
output laws at $N$ or more of the $4N$ probes. In particular an attempt
to prove a general lower bound by finding opposite-label block laws
matching exactly on a large subset of seeds would already fail here.

## TM21 · A limit on the number of probes accessible to one run

Before the stream a public seed selects a menu $J$ of at most $q$
angles, $1\le q\le M$. The distribution of menus is arbitrary.
The machine may adaptively select any one probe in $J$ per block
using its entire past, seeing the returned sign and even the address.
Probe coins are fresh. **The sign is its only observation of the
table**. Internal probe choices are hidden. Give this outer machine
unlimited memory, computation and private randomness.

For every stream length $r$, worst-case success is at most
$$
                   \frac12+O\!\left(\frac{q^2\ln N}{N}\right).
$$
In particular constant advantage requires
$q=\Omega(\sqrt{N/\ln N})$. The proof allows arbitrary seed support.
The menu restriction concerns the number of different probes available
within one run.

### Place the signal where most menus cannot see it

Assume $N$ sufficiently large and $q\le N/8$, since larger menus
make the upper bound trivial. Put
$$
   d=\lceil4q\log_2(2M)\rceil,\qquad h=\lfloor N/(4d)\rfloor+1 .
$$
We may assume $h\ge8$, since otherwise the bound is trivial after
enlarging its constant. Form the real even trigonometric polynomial
$$
   W(t)=\left|\frac1h\sum_{a=0}^{h-1} e^{iat}\right|^{2d},
       \qquad
   F(t)=W(t)/a_0=1+2\sum_{n=1}^{D} c_n\cos(nt)
$$
where $D=d(h-1)\le N/4$ and $a_0$ is the constant Fourier coefficient
of $W$. The $d$-th power before taking squared modulus has nonnegative
coefficients summing to one on $0,\ldots,D$. Thus their sum of
squares $a_0$ is at least $1/(D+1)$. The other coefficients of $W$
are inner products with shifted copies, giving $|c_n|\le1$ by
Cauchy–Schwarz. At distance at least $2\pi/h$ from $2\pi\mathbb Z$,
the geometric sum divided by $h$ has magnitude at most
$1/(h|\sin(t/2)|)\le1/2$. Consequently $F(t)\le N2^{-2d}$ there.

For $u\in[\pi/4,3\pi/4]$ write
$$
   P_u(\theta)=\tfrac12(F(\theta-u)+F(\theta+u))
         =1+2\sum_{n=1}^{D} c_n\cos(nu)\cos(n\theta).
$$
The second argument $\theta+u$ stays at least $\pi/4$ from
$2\pi\mathbb Z$. For uniform $u$ in this interval, the chance of
being within $2\pi/h$ of any angle of a fixed menu is at most $8q/h$.
Averaging over menus gives a **single** $u$ for which menus of total
mass at most $8q/h$ are exceptional. On every other menu,
$$
          |P_u(\theta_j)|\le\epsilon=N2^{-2d}
                    \le N(2M)^{-8q}\qquad(j\in J).
$$

### Use hidden coefficients shared across all blocks

Set $x=N/2$ in every block. Draw $2q$ independent real numbers
$\eta_a$ uniformly in $[-1,1]$ **once per stream**, for
$0\le a<2q$. For answer $b\in\{-1,+1\}$, generate each table
independently conditional on this vector, with independent signs
of the following means.

* At $x$ put $b$ with certainty.
* At $x\pm n$ for $1\le n\le D$ use mean $b c_n\cos(nu)$.
* At $x-(s+a)$ for $s=N/4+1$ use mean $\eta_a$.
* Use mean zero everywhere else.

The locations are disjoint since $D\le N/4$ and
$s+2q-1\le N/2$. These mixtures define distributions on finite
legal streams, independent of the actual machine seed. Conditional
on $\eta$ the mean of the probe sign, multiplied by $2N$, is
$$
               bP_u(\theta_j)+\sum_{a=0}^{2q-1}
                          \eta_a\cos((s+a)\theta_j).
$$

For each nonexceptional menu there is a vector $\Delta$ with
$\|\Delta\|_1\le N^{-3}$ satisfying
$$
        \sum_a\Delta_a\cos((s+a)\theta_j)=2P_u(\theta_j)
                         \quad(j\in J).
$$
Indeed interpolate a polynomial $Q(z)=\sum_a\Delta_a z^a$ on the
$2|J|$ nodes $z=e^{\pm i\theta_j}$ with values $2P_u(\theta_j)z^{-s}$.
Take degree less than $2|J|$ and pad with zeros. Conjugate symmetry
gives real coefficients. Taking real parts after multiplying by $z^s$
proves the equations. An empty menu needs no change. Distinct nodes
are at distance at least $2/M$ since they belong to a rotated grid
of $2M$ roots of unity. Each linear factor $(z-z')/(z_i-z')$ in
a Lagrange basis polynomial has coefficient norm at most $M$ in
$\ell_1$. Submultiplicativity gives
$$
            \|\Delta\|_1\le4q\epsilon M^{2q-1}\le N^{-3}.
$$

The conditional sign laws for $b=+1$ at $\eta$ and $b=-1$ at
$\eta+\Delta$ now agree for **all** probes of this menu whenever
both vectors are in the cube. Couple two uniform cube draws by
translation on the overlap and couple the leftover parts arbitrarily.
The failure probability is at most $\|\Delta\|_1/2$ by the union
bound on lost lengths. The coupling may depend on the menu since
each marginal is still the same uniform law. On success the entire
transcripts can be coupled identically by induction, even under
adaptive choices. No factor of $r$ occurs.

Averaging over seeds bounds total variation between experiments by
$8q/h+N^{-3}/2=O(q^2\ln N/N)$. Under equal prior probabilities the
success advantage is at most half this distance. Worst-case success
cannot exceed the average.

## TM22 · What fresh randomness can do

If every probe is accessible, choosing a fresh uniform index in each
block and taking majority already gives error at most $1/3$ after
$12N^2$ blocks. Conditional on a fixed legal stream the signed votes
multiplied by the common answer are independent of mean $1/(2N)$
and variance at most one. Apply Chebyshev to their sum. This uses
the unlimited outer memory of the probe model. A private choice
of a fresh index would itself need to survive the checkpoint for
the four-state implementation in TM20, and majority needs a counter.

This comparison separates access to different probes from memory for
combining observations. A single repeated probe cannot be rescued by
any amount of the latter. It also explains why matching the exact
one-block laws is too demanding for an adversary. Conditioning on one
shared hidden variable allows a different coupling at each seed while
keeping input distributions independent of the seed.

**Scope.** TM21 restricts the observations available from each
table. A general streaming program can change its entire transition
rule with the clock, can retain information from inside a probe, and
need not use these observations at all. The optimal two-sided time at
linear seed support in [TM16](seed-repetition.md) remains open.

[TM23–24](linear-bank.md) give a different bank for which the
number of accessible probes must grow linearly in $N$. [TM26–29](menu-entropy.md)
settle the sharp order for this cosine family as well.

[Checks](check_seed_probes.py) · [Complexity map](../../README.md)

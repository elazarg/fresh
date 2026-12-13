# One angle, a different parameter for every coalition

Give $n\ge2$ people one positive integer $h_i$ each. They observe
normalized traces of different powers of the **same** random rotation,

$$
                 X_i=\cos(h_i\theta)
                 =\tfrac12\operatorname{tr}(U^{h_i}),
                 \qquad U\in SU(2).
$$

The unknowns are features of the probability law, so recovery means
identifiability from the joint distribution. One draw does not estimate
that distribution.

**BS6.** There is a fixed family of angle laws with $2^n-n-1$
independently variable real parameters $\alpha_A$, one for each subset
of size at least two. For every prescribed $D\ge1$ there are integers
$h_i=O_n(D)$ with the following properties.

1. Each coalition $S$ learns exactly the parameters with $A\subseteq S$.
   Changing any or all other parameters leaves its entire joint law
   unchanged. A single person's law is always the same arcsine law.
2. Even if everybody pools their observations, **every polynomial moment
   through total degree $D$** is independent of every parameter. The
   unknown angle family is unchanged as $D$ grows.
3. Reuse these very integers as the periods of synchronized clocks.
   The [arrow-of-time construction](sharing.md) can then implement
   **any** monotone authorization rule by changing the physical system
   alone. The rule can be chosen after the integers are distributed.

In the one-parameter comparison with just $\alpha_{[n]}=-1$ versus zero,
these are the Haar and uniform-angle experiments of the
[earlier two-power result](../../observation/rotation-power-traces/NOTES.md).
Every proper coalition has zero total variation between the experiments,
and all $n$ together retain the original $1/\pi$.

## A dictionary of frequencies

Choose distinct odd primes $p_1,\ldots,p_n>n$. Write

$$
 P=\prod_i p_i,\qquad
 K_A=2\prod_{i\notin A}p_i,\qquad g_i=K_{\{i\}}.
$$

Use the probability density on $[0,\pi]$

$$
 \frac1\pi\left(1+\sum_{|A|\ge2}\alpha_A\cos(K_A\theta)\right),
 \qquad \sum_A|\alpha_A|\le1 .
$$

This includes an open neighborhood of the zero parameter. All frequencies
are distinct. The arithmetic requirement is that for $|S|\ge2$,

$$
 \gcd(h_i:i\in S)=K_S.
$$

Then $K_S\mid K_A$ precisely when $A\subseteq S$. For singletons we
will have $h_i>\max_A K_A$.

### What a group of traces actually measures

Let $d=\gcd(h_i:i\in S)$ for a nonempty group. The observations are
polynomials in $\cos(d\theta)$ by the Chebyshev identities. Conversely
they determine $\cos(d\theta)$ almost surely. If two angles give equal
observations, then for each $i$ their multiples by $h_i$ agree up to
sign modulo $2\pi$. Conflicting signs force the first angle divided
by $\pi$ to be rational, a null event. For common signs use Bézout's
identity. A measurable recovery chooses the first consistent candidate
among the finitely many angles compatible with one observed trace.

Under uniform angle, conditioning on $\cos(d\theta)$ retains
$\cos(K\theta)$ if $d\mid K$ and averages it to zero otherwise.
Indeed its inner products with all $\cos(jd\theta)$ vanish in the
second case, and these span a dense subspace of functions of the trace
by polynomial approximation. Thus the observed likelihood ratio to the
uniform-angle law consists exactly of the retained terms plus one.
Each retained $\alpha_A$ equals twice the expectation of the recoverable
$\cos(K_A\theta)$. This proves the exact information statement. In the
Haar comparison the sole frequency is two, and
$\int_0^\pi|\cos(2\theta)|\,d\theta/(2\pi)=1/\pi$.

## Making all the short moment tests fail

Take $L$ divisible by $2P$ and by every integer from 1 through $n$,
with $L>2P$. Take $M\equiv1\bmod L$ to be the smallest positive such
integer exceeding $2P+DnL\max_i g_i$. Set

$$
                     h_i=g_i(M+iL).
$$

The extra factors are coprime to $2P$ and pairwise coprime, since
a common prime would divide $L(i-j)$ and hence $L$. This gives the
required gcd and the linear-in-$D$ size bound for fixed $n$.

A product moment of total degree at most $D$ only uses frequencies
$\sum_i a_i h_i$ with integral $\sum_i |a_i|\le D$. If
$\sum_i a_i g_i\ne0$, then

$$
\left|\sum_i a_i h_i\right|\ge M-DnL\max_i g_i>2P.
$$

Otherwise the frequency is a multiple of $L$. Neither case can hit
$\pm K_A$. Orthogonality proves the moment assertion.

Linear growth of the largest power is necessary even for the Haar
comparison. Put $H=\max_i h_i$ and divide all powers by their gcd two.
Write $u=\min_i h_i/2$. In the additive group modulo $u$, the divided
powers generate every residue. A shortest sum reaching the residue
of one takes at most $u-1$ steps, since a repeated partial sum could
be removed. Correct it to one with at most $H/2+1$ signed copies of
$u$. Hence a signed combination reaches frequency two with coefficient
norm at most $H+1$. The product of the corresponding Chebyshev
polynomials has a positive Fourier coefficient at two, because its
cosine expansion has only nonnegative coefficients. It distinguishes
Haar from uniform angle. The constants in the upper bound can grow
rapidly with $n$.

## A small optimal example

Three people receive $175,126,240$. Use the density

$$
\frac{1+\alpha_{12}\cos(14\theta)+\alpha_{13}\cos(10\theta)
+\alpha_{23}\cos(6\theta)+\alpha_{123}\cos(2\theta)}{\pi}.
$$

Their pairwise gcds in order $12,13,23$ are $7,5,6$ and their joint gcd
is one. This gives precisely the information rule above. These smaller
integers also work as universal clock assignments with primes $3,5,7$.
The [integer check](check_rotation.py) gives the earliest total degree
at which each coefficient can affect a polynomial test.

| Observers | $\alpha_{12}$ | $\alpha_{13}$ | $\alpha_{23}$ | $\alpha_{123}$ |
|---|---:|---:|---:|---:|
| 1 and 2 | 19 | — | — | — |
| 1 and 3 | — | 38 | — | — |
| 2 and 3 | — | — | 29 | — |
| All three | 19 | 22 | 23 | 22 |

For example $8\cdot175-11\cdot126=14$. Products of Chebyshev polynomials
give nonnegative Fourier coefficients, so the first possible signed sum
really is the first detecting degree. The check enumerates the reachable
frequencies by number of signed steps.

**240 is the least possible largest power** for this four-parameter
family and blindness through degree 18, with exactly this information
rule. Indeed the pair gcd for 12 must divide 14 without dividing 2,
so it is 7 or 14. The analogous options for 13 and 23 are 5 or 10
and 3 or 6. Thus the three powers must be multiples of 35, 21 and 15.
There are 990 such positive triples below 240. Of these, 318 pass the
pair gcd tests. Every one of those hits a target frequency within 18
signed steps. This finite minimum concerns the stated family. It does
not constrain other angle distributions.


## Reusing the same integers as clocks

For any proper subset $B$ put $T_B=\prod_{i\notin B}p_i$.
It divides $h_j$ exactly for $j\in B$. Assign one period $T_B$ to each
maximal unauthorized set, using [BS4](sharing.md). Its proof used
primality only to arrange this divisibility condition. The residue and
repetition argument works for these composite periods unchanged.
As before the rule excluding all observers uses a reversible system.

**BS7.** For fixed $n$, what is the best leading constant in the maximum
power required for degree-$D$ blindness with this fixed angle family?
Already for three people there are competing short integer relations
for the three pairs and the whole group.

[Checks](check_rotation.py) · [Overview](README.md)

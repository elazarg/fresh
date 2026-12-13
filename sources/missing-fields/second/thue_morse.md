# The hardest step spells Thue–Morse

Turn one linear Boolean function into another by changing one answer at
a time. Each test picks three or four uniform inputs conditioned on XOR
zero and rejects if their answers have XOR one. The barrier is the least
possible peak rejection probability anywhere on such a path. The
[optimal path theorem](barriers.md) reduces this to maximizing the
best rejection profile over distances from the starting function.

With four inputs the first worst distance on a truth table of size $N=2^d$
is the nearest integer to

$$
  \frac{N}{2}\,(0.0110100110010110\ldots)_2 .
$$

The digits are the parities of the numbers of ones in $0,1,2,\ldots$.
The limiting barrier is about $0.396629935652666$. **Both the fraction
of entries changed and the rejection probability are transcendental
in the limit, and they are algebraically independent.** There are
infinitely many rational mixtures for which this holds jointly across
all the tests. [Independence proof](independence.md)

## XB3 · A family with exact finite answers

For an integer $k\ge0$ use four inputs with probability
$p=1/(2^{k+1}-1)$ and three otherwise. Write $y_k=0.b_1 b_2\ldots$ in
binary, starting with $k+1$ zeros. Append the pairs

$$
               b_{k+2i}=b_i,\qquad b_{k+2i+1}=1-b_i
               \qquad(i\ge1).
$$

Let $s_k=(1-y_k)/4$. For every $d\ge2$ the first worst distance
is $t=\operatorname{round}(Ns_k)$. The full set of worst distances on
the optimal path is $\{t,N/2-t\}$, allowing coincidence.
Every path, even one with detours, must incur at least the barrier
at both of these distances. In dimension one both entries of the
distance profile are zero.

| Four-input probability | Limiting first distance divided by $N$ | Limiting barrier |
|---|---|---|
| 1 | 0.206227016820054 | 0.396629935652666 |
| 1/3 | 0.228906070484675 | 0.378503767044083 |
| 1/7 | 0.239550779847538 | 0.375745715705969 |
| 1/15 | 0.244787597645293 | 0.375173708098276 |

For $k=0$ the recurrence gives $b_i=1-(\operatorname{popcount}(i)\bmod 2)$
for $i\ge1$. Hence $1-y_0$ has the parity digits starting at index one.
Restoring the initial zero gives $2s_0$, the
[Thue–Morse constant](https://mathworld.wolfram.com/Thue-MorseConstant.html).

## The four-input energy has a simple derivative

For $0\le x<1$ read the binary digits as base-four digits,

$$
 D(x)=\sum_{i\ge1} b_i(x)4^{-i},\qquad K(x)=\int_0^x D(u)\,du .
$$

Use terminating binary expansions at dyadics. The increasing function
$D$ is continuous at every nondyadic and has a positive jump at every
interior dyadic, since each digit outweighs the entire remaining tail.
Its mean on $[0,1]$ is $1/6$. On a binary interval $[l,l+h)$ of length
$h=2^{-m}$ starting at a multiple of $h$,

$$
 D(l+hu)=D(l)+h^2 D(u) \qquad (0\le u<1).
$$

For dyadic $s=t/N\le1/2$ let $e(s)=E_4(t)/N^3$, the normalized count
of ordered zero-XOR quadruples in an initial segment. Then

$$
                      e(s)=2s^3-6K(s).
$$

Indeed write $s=m+r$ with $m$ its leading binary place and $0\le r<m$.
Then $K(m)=m^3/6$ and $K(m+r)=K(m)+m^2r+K(r)$. The right side of the
claimed formula thus satisfies $e(m+r)=m^3+6mr^2+e(r)$ with $e(0)=0$,
exactly the [counting recurrence](barriers.md#the-four-input-test-already-behaves-differently).

Consequently the three- and four-input biases (acceptance minus
rejection) on the optimal path extend continuously to

$$
 B_3(s)=1-6s+12s^2,\qquad B_4(s)=1-8s+24s^2-96K(s).
$$

Each is symmetric about $1/4$. On the dyadic grid one can XOR the
endpoint function and reverse the order in the upper half by XOR
with the mask of all low bits. For the three-input test it suffices
to use the displayed quadratic. Continuity extends the symmetry.

## A stationary point that writes its own digits

Work on the first half of the path with $y=1-4s\in[0,1]$. Away from
dyadics the complement rule gives $D(s)=1/48-D(y)/16$.
Set $\lambda=2p/(1+p)=2^{-k}$. Both biases at $s=1/4$ are $1/4$.
Integrating their weighted derivative, the rejection probability is

$$
 R_p(y)=\frac38-\frac34(1+p)
     \left[\frac{y^2}{2}-\lambda\left(\frac y6+\frac{K(y)}2\right)\right].
$$

The bracket has one-sided derivatives given by the corresponding
limits of
$$
                  g(y)=y-\lambda(1/6+D(y)/2).
$$
They jump down at interior dyadics, excluding a minimum there.
The derivative at zero points down and at one it points up. Therefore
a minimum exists at a nondyadic root of $g$.

Now $1/6=\sum_{i\ge1}2^{-(2i+1)}$. In $1/6+D(y)/2$ the coefficient
of $2^{-(2i+1)}$ is $1+b_i$. Its two binary places are exactly
$(b_i,1-b_i)$. They occupy disjoint pairs, so multiplying by $2^{-k}$
gives precisely the digit recursion. It has only one solution. This
proves uniqueness on the half path and gives the limiting barrier
$R_p(y_k)$, since the finite grids are dense in the limit.

## Why rounding is exact

The bracket decreases strictly up to $y_k$ and increases strictly
afterwards. Indeed any rise before $y_k$ would give an earlier local
minimum by minimizing from zero through the end of the rise. The
initial decrease excludes zero. The same argument from one applies
on the other side, and a constant interval would have local minima.
It remains to choose between the two grid points bracketing $y_k$.

Put $M=d-2$ and $h=2^{-M}$. On the grid cell $[l,l+h]$ containing
$y_k$ the average of $g$ differs from $l+h/2-y_k$ by at most
$\lambda h^2/12$, by the binary interval formula and $0\le D\le1/3$.
If $M\le k+1$, then $y_k/h<3/8$. In fact the first $k+1$ digits
vanish, the next pair is $01$, and the remaining digits cannot all
be ones. If $M\ge k+2$, the binary tail after position $M$ has no
three consecutive equal digits, as it lies in complementary pairs.
It stays at least $1/16$ away from $1/2$ (the forbidden prefixes
are $0111$ and $1000$). Here $h\le1/4$.

In both cases the error is strictly smaller than the distance to the
midpoint. The integral thus favors the nearer endpoint, exactly as
claimed. The same estimate gives an upper bound on the limiting
barrier minus the grid barrier of
$\frac34(1+p)(h^2/8+\lambda h^3/12)$, by integrating from the root
to the nearer endpoint and bounding the variation of $D$ by $h^2/3$.

[Algebraic independence](independence.md) · [Exact checks](check_digits.py) · [Survey](README.md)

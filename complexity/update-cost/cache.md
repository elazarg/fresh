# RU2 · Cache a bit that the current state already determines

The [delayed permutation](delay.md) keeps two copies of each residual.
Can extra space help if histories having the same residual **must
always use the same physical state**? Yes. The extra wire can cache
a hard-to-compute property of the residual.

Use the [same model](README.md), $N=2^s$, and an arbitrary Boolean
table $h$ on $s-1$ bits. Interpret $x=(u,p)$ as an $s$-bit integer
with low bit $p$. Read

1. $x$,
2. $D$ bits, each XORed into $p$,
3. a bit $t$ asking whether to toggle $p$ by $h(u)$,
4. a bit $a$ asking whether to add one to the entire word modulo $N$,
5. $s$ bits $y$ testing the binary inner product with the resulting word.

Write $H(u,p)=(u,p\oplus h(u))$ and $C(x)=x+1\bmod N$.
The two commands implement $C^a H^t$. At every cut after loading
$x$ up through those commands the current word is exactly the
residual information. With future controls and parity bits zero,
unit vectors in $y$ distinguish the words. The word suffices to
compute every future answer. Hence the minimum memory is $s$ bits.

## Two ticks are expensive

With $s$ bits every logical word has a unique physical name. Write
$E,F$ for the namings on the ends of the two-command window.
Its physical actions satisfy $T_{ta}=F C^a H^t E^{-1}$.
Thus $T_{00}^{-1}T_{01}=ECE^{-1}$ and $T_{00}^{-1}T_{10}=EHE^{-1}$.

A permutation commuting with a single $N$-cycle is determined by
the image of zero. Consequently a fixed pair of circuits allows at
most $N$ choices for $E$, each determining $h$. This holds even if
computing $E$ beforehand costs nothing.

There are $2^{N/2}$ possible tables $h$. By the
[circuit count](README.md), with at most $g$ gates per update,
at most $N\,2^{O((g+s)s)}$ are covered for $g\le N$. For a
sufficiently small fixed $c>0$, the fraction covered at $g=cN/s$
is $2^{-\Omega(N)}$. This forces $\Omega(2^s/s)$ gates on at least
one of two adjacent updates for almost every table. Direct evaluation
of $h$ in the natural encoding takes $O(2^s/s)$ gates, and a controlled
increment takes $O(s)$ by propagating the carry. The order is sharp.

## The spare bit never records extra history

While reading the parity bits, accumulate $h(u)$ in one cache wire.
For a simple construction take $D=N/2$. At the tick assigned to
$v\in\{0,1\}^{s-1}$ XOR $h(v)[u=v]$ into the cache. This costs
$O(s)$ gates. Also XOR the incoming bit into $p$. At the command
$t$ use the cache and discard it. Apply the controlled increment
and then accumulate the inner product as in [RU1](delay.md).

At every position the cache has a value fixed by $u$ and the public
position. It carries zero conditional entropy given the residual for
**every** input law. During the initial load the prefix itself is
distinguishable. During the final test store exactly the unused word
bits and the accumulated parity, with unused wires fixed to zero.
These are precisely the coefficients and constant term of the
remaining affine answer. Thus the extra wire introduces no extra
distinctions even outside the interval where it does useful work.

## How much preparation time is needed?

For peak size $O(s)$ one can shorten the preparation to
$$
                      D=\Theta\left(\frac{2^s}{s\log s}\right).
$$
Choose $k=\lfloor\log(s\log s)\rfloor$. Group the $u$ inputs by
their first $s-1-k$ bits. At one tick per group, test that prefix
and XOR the corresponding $k$-bit subfunction into the cache on a
match. Its circuit size is $O(2^k/k)=O(s)$ by the general bound.
The number of groups has the stated order. Round for large $s$.

Conversely each tick of a machine with at most $s+1$ bits and at
most $Ks$ gates, for fixed $K$, takes $O_K(s\log s)$ description
bits. All $O(s+D)$ ticks together must distinguish the $2^{N/2}$
tables. Indeed use zero parity inputs, $t=1$, $a=0$, $p=0$ and
select the low bit by $y$. If $D$ is below a sufficiently small
constant times $N/(s\log s)$, an exponentially small fraction of
tables is possible. This bound even permits machines that keep
irrelevant history. Every parity input affects the answer in the
shortened construction too.

## A version with constant-size updates

Replace the single increment command by $s$ input bits, one requesting
a flip of each specified coordinate in turn. Comparing the individual
flip paths with the zero path recovers all the flips up to the same
naming $E$. As the translations act transitively, a permutation
commuting with all of them is again fixed by the image of zero.
There are now $s+1$ circuits to count. The same argument forces
$\Omega(2^s/s^2)$ gates at some command for almost every $h$.

For the upper bound choose $h$ of even weight. This costs one bit
in the table count. The map $(u,c)\mapsto(u,c\oplus h(u))$ on the
data and cache wires is then even. Start $c$ at zero and use the
[reversible synthesis bound from RU1](delay.md#why-three-gates-suffice-with-one-extra-bit)
over $O(s2^s/\log s)$ parity inputs, one gate per tick. Throughout
this preparation $(u,c)$ depends only on the original $u$ and the
position, and remains injective in $u$. The physical representation
can change while still representing exactly the residual. The separate
wire $p$ takes the parity. Each later command costs at most two gates.
Peak cost with the extra wire is at most three gates.

[Checks](check.py) · [Overview](README.md)

# Counting backwards with several possible questions

[ER8](flat.md) leaves an additive logarithmic term for every
reversible register. Here is a sufficient condition for at least
half a logarithm to be necessary. It applies even when answers to
different questions can be mutually inconsistent.

**Example.** The register reads one of six letters. At any time
a reader can name a letter and ask whether that was the most
recent one. Allow a 25% error probability at each fixed request.
Then the minimum peak memory is

$$
n\,D_{\rm bin}(3/4\Vert 1/3)+\Theta(\log n)
=0.523684\ldots\,n+\Theta(\log n)
$$

in bits. A machine may answer yes to more than one hypothetical
question at the same time. This freedom is built into the bound.

## ER11 · A sufficient condition

Use the [register model](noisy.md#the-experiment), with all updates
injective for each input. In this note use **natural** logs and
measure the leading rate $c$ in nats. Choose a law $\pi$ of the
input letter and a real score $g(x,a)$ for a letter and an answer
sheet. Suppose the following hold.

1. Every feasible law of answer sheets on letter $x$ has
   $\mathbb E g(x,A)\ge0$.
2. For every sheet $a$, $Z_a=\sum_x\pi(x)e^{g(x,a)}\le e^{-c}$,
   with equality for at least one sheet.
3. For each sheet attaining equality, under the law
   $Q_a(x)=\pi(x)e^{g(x,a)}/Z_a$, the score has the **same**
   distribution, supported on at least two values.

Then any machine with terminal width $M$ satisfies

$$
\ln M\ge nc+\tfrac12\ln n-O(1).
$$

There is no requirement that the machine use these distributions.
They enter only in the proof. In particular, if $c=C\ln 2$ for the
capacity in ER4, this proves the logarithmic order together with
ER8.

### Which paths fit in one state?

Feed the machine independent letters of law $\pi$. The expected
sum of scores is nonnegative by the pointwise accuracy guarantee.
Fix an initial seed for which the expectation over words is still
nonnegative. For a word with score sum $S$ put weight $(1+S)_+$,
the positive part of $1+S$. The expected weight is at least one.

Fix one terminal state. From that state, run backwards by reading
the sheet $a$ of the current state, drawing a letter $x$ of law
$Q_a$, and inverting its update. There is at most one predecessor.
If any inverse is missing, continue with arbitrary sheets and
discard that path in the comparison below. For each actual path
ending here the ratio of its original probability to its probability
in this backwards experiment is

$$
e^{-S}\prod_t Z_{a_t}\le e^{-nc-S}\rho^J,
$$

where $J$ counts strict inequalities in condition 2 and
$\rho=\max_{a:Z_a< e^{-c}}e^c Z_a<1$. If all sheets give equality
take $\rho=1/2$ and $J=0$. The alphabet of sheets is finite.
Thus this terminal state's share of the expected weight is at most

$$
e^{-nc}\ \mathbb E_{\rm back}[\rho^J e^{-S}(1+S)_+].
$$

### The machine can choose when to deviate

Prepare an independent list of $n$ scores with the common law
from condition 3. Every time an equality sheet is selected, take
the next unused score from the list and draw the letter conditionally
on that score under $Q_a$. For strict sheets draw directly from
$Q_a$. This simulates the backwards experiment even though the
choice of sheet depends on the past of that experiment.

Let $T$ be the sum of the **whole** list and $K=\max|g|$.
On $J=j$, we have $|S-T|\le2Kj$ because exactly $j$ entries
are unused and $j$ other terms took their place. We do not condition
the law of the list on $J$.

For any interval of length $l\ge0$,

$$
\Pr(T\text{ lies in the interval})\le O((1+l)/\sqrt n).
$$

To see this, select two distinct atoms of the common law. The
number of entries falling on this pair is binomial and is at least
a fixed positive fraction of $n$ except with exponentially small
probability. Reveal which entries these are and the other values.
The remaining sum is a scaled and shifted binomial with maximum
atom $O(n^{-1/2})$ by Stirling's formula.

On $J=j$ and $k-1\le S<k$ for integer $k\ge0$, the sum $T$ lies
in a specified interval of length $1+4Kj$. The expectation in
the preceding display involving $S$ is therefore bounded above by

$$
\frac{O(1)}{\sqrt n}
\sum_{j,k\ge0}\rho^j(1+j)e^{1-k}(1+k)=O(n^{-1/2}).
$$

All terminal states together must account for weight at least
one. This proves ER11. $\square$

## Six letters

Use uniform $\pi$. Let $a$ be the set of questions answered yes,
$k=|a|$, and $I$ the indicator that $x\in a$. Set

$$
g(x,a)=(\ln6)(I-3/4)-\tfrac5{16}(k-2).
$$

Condition 1 follows by writing the score as

$$
(\ln6-5/16)(I-3/4)-\tfrac5{16}((k-I)-5/4).
$$

The first centered term has nonnegative mean and the second
nonpositive mean by the five false-positive bounds. Also

$$
\ln Z_a=\ln(1+5k/6)-\tfrac34\ln6-\tfrac5{16}(k-2).
$$

This strictly concave function has derivative zero at $k=2$.
At two, its value is $-D_{\rm bin}(3/4\Vert1/3)$ in nats.
The tilted law then puts probability $3/4$ on $I=1$ for every
pair. Thus all three conditions hold. The feasible channel that
selects a uniform pair containing the input with probability
$3/4$ and a uniform pair excluding it otherwise has precisely this
capacity, as [computed in ER4](noisy.md#two-prices-you-can-compute-by-hand).

## More examples and the remaining gap

If a letter is a tuple of $k$ bits and the question asks for any
one coordinate at error $0<p<1/2$, take uniform input and sum
the scores $(\ln((1-p)/p))(p-\mathbf 1_{\rm error})$ over
coordinates. Every sheet gives equality for
$c=k(1-h_2(p))\ln 2$. Under each tilted law the number of errors
is binomial with parameters $k,p$. Independent bit flips achieve
this capacity, so the same logarithmic correction is necessary.

More generally the proof allows any strict sheets with arbitrary
score laws. [ER16](centered.md) also handles different maximizing
laws with zero means and positive variances. With opposite means,
[three-letter equality](three.md) permits an adaptive backwards
walk to steer the score towards a small interval.

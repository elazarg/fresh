# One more observation, one tick later

[Interactive example](two-times.html) · [Snapshot model](local-marginals.md) · [Fixed number of hidden bits](integer-vectors.md) · [Checks](check_two_times.py)

How much can a comparison with the past expose? Let an observer
choose $s$ of the $w$ coordinates just **before** an update, then
one coordinate just **after**. The extra bit can even be a second
look at one of the previous coordinates.

As in [ER74](local-marginals.md#er74--what-can-remain-hidden),
the initial law is uniform on a specified half of the cube and
each input selects a permutation. Require every $s$-coordinate
snapshot, including the initial one, to be uniform for every
fixed input prefix and program. Additionally require that the
joint law of the two observations be independent of the input
word, conditional on the program. The answers at the two times
may be correlated. The observer gets **one** such comparison,
and may choose the last coordinate adaptively, since fixed
choices determine all these transcript probabilities.

The separate reader of the whole state, time and program must
predict the latest bit. As before the program is independent of
the inputs and the guaranteed bias averages over it and the
hidden starting state. Let $0\le s<w$, $k=s+1$ and
$w_0=\lceil 3k/2\rceil$.

## Three bits, one update

In ordinary bit notation let $a,b$ be independent fair bits and
$u$ the input. Make the update

$$
     (a,a,b)\longmapsto (a,b,a\oplus b\oplus u).
$$

On the whole cube use $(x,y,z)\mapsto
(x,x\oplus y\oplus z,x\oplus z\oplus u)$, a permutation for
each fixed $u$. The new triple reveals $u$ by parity. Any single
old bit paired with any single new bit has the same joint law
for both inputs. But compare the first and third old bits with
the last new one, and $u$ is completely exposed.
[Try all the choices](two-times.html).

## ER84 · Exactly when a response is possible

**Below $w_0$ every update ignores its input on all reachable
states. At $w_0$ and above, bias at least $1/n$ is possible.**
The impossibility needs only that the comparison cannot see the
current bit for each fixed past. The construction hides the
whole word from that comparison.

**Upper bound.** Fix a past and a program. The pre-update law
has density $1+f$ for a balanced sign $f$. Write $P$ for full
parity on the cube. Uniformity implies $g=Pf$ has Fourier degree
at most $w-k$. For each output coordinate, let $u_0,u_1$ be
its two possible values as sign functions of the previous state.
The observation requirement says

$$
                 D=(1+f)(u_0-u_1)
$$

has no Fourier terms of degree below $k$. Indeed, multiply
the output by any product of the observed previous bits and
take expectations. Thus $v=PD$ has degree at most $w-k$.

But $D$ vanishes outside the current half of the cube, so
$D=fD=gv$ has degree at most $2(w-k)$. If $2w<3k$ these two
degree ranges are disjoint and $D=0$. Every output coordinate
therefore agrees on the support. By induction the entire state
trajectory is independent of the input. No prediction bias is
possible, even with global readout.

At exact equality $2w=3k$ the same argument forces any
nonzero $D$ to have all its Fourier mass on level $k$. Compare
the [static correlation immunity bound](../LITERATURE.md#reversibility-and-noise).

**Construction.** Use subsets $A,B$ of $[w]$, each of size $k$,
with intersection of size $\lfloor k/2\rfloor$. Then
$|A\triangle B|\ge k$. Write $\chi_S$ for parity on $S$.
Start uniformly on $\chi_A=1$. The mask $\chi_B$ is fair even
given any $s$ coordinates there, since both $\chi_B$ and
$\chi_A\chi_B$ have degree at least $k$.

Choose a uniform tick to record. Before and after it use the
identity. At that tick use an invertible linear coordinate
change whose last output is $\chi_B$ and whose full output
parity is $\chi_A$. Such a basis exists. Extend $A,B$ as
binary vectors to a basis and replace $A$ by the sum of all
basis vectors. Negate the last output if the input bit is one.
The changed output is masked against any allowed previous
snapshot and the other outputs ignore the bit. The full new
parity reveals the bit. After the chosen tick the law is
uniform on a full-parity class, so inspecting at most $s+1<w$
coordinates through an identity step reveals nothing. Use a
fair guess away from the chosen tick.

## ER85 · Sustained prediction just above the threshold

With $w\ge w_0+2+b$ physical bits the machine can attain
$B(n,2^b)$ from [ER63](one-clean-bit.md#er63--preserving-a-uniform-law)
under the two-time test. In particular a surplus of
$\tfrac12\log_2 n+\omega(1)$ bits above $w_0$ suffices to approach
the universal bias ceiling $\mathbb E|S_n|/n$ in relative error
by [ER65](one-clean-bit.md#er65--the-width-for-near-equality).

Here is the encoding. Keep $w_0$ base bits $x$ unchanged, use
one more bit $z$, and use bits $y_0,\ldots,y_b$ for the label.
All bits are signs. Put $A,B$ as above on the base bits.
Alternate which of $A,B$ is used for decoding at consecutive
times. If the present choice is $A$, the logical bit and label
are

$$
             c=z\chi_A(x),\qquad
             \ell=(y_0 y_i)_{i=1}^b .
$$

Initialize uniformly on $c=1$. ER63 gives optimal updates of
the form $c'=c\,a(\ell)$ and $\ell'=\pi(\ell)$ with $a$ a sign
function and $\pi$ a permutation, both possibly depending on
time, input and program. For a change from $A$ to $B$ implement

$$
 \begin{aligned}
 z'&=z\,\chi_{A\triangle B}(x)\,a(\ell),\\
 y'_0&=y_0\,\chi_B(x),\\
 y'_i&=y'_0\,\pi(\ell)_i\quad(1\le i\le b).
 \end{aligned}
$$

Swap $A,B$ in this rule at the next tick. Given $x$ the map
is invertible by recovering $\ell'$ and inverting $\pi$, then
undoing the two sign changes. The reader decodes the intended
logical update exactly. Extra bits may be left untouched.

**Why the second look fails.** At any fixed prefix and program
the logical label is uniform, and the logical bit is some sign
function $g(\ell)$, as the label transitions are permutations.
Conditional on each label the base $x$ and $y_0$ remain
independent and uniform, since $x$ is fixed through time and
$y_0$ is only multiplied by functions of $x$. Thus the current
physical law has density

$$
                    1+z\chi_A(x)g(\ell).
$$

Every term in the deviation uses the $k$ base coordinates of
$A$ and also $z$. This already gives uniformity on $s+1$
coordinates, covering any second look at an unchanged bit.
For each changed bit multiply its displayed update by this
density. Every resulting term contains base parity either
$\chi_B$ or $\chi_{A\triangle B}$, each of weight at least
$k$. It is orthogonal to every product of at most $s$ previous
bits. Thus the new bit is fair even jointly with the chosen
previous bits, for every fixed past and current input.

This uses an unbounded-cost reversible update, a global reader
and a single comparison. Repeated observations along one run
are a different constraint. In particular a third snapshot
could compare two uses of the same mask.
[ER88–90](observation-times.md) extend the construction to
longer schedules and price the freedom to wait between reads.

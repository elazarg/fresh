# The price of choosing which measurements are available

In the [cosine experiment](cosine-menus.md) let $N$ be a power of
two, $q$ the maximum number of probes available per run and $r$
the number of blocks. The optimal worst-case advantage over a
fair guess, for all $1\le q\le4N$ and $r\ge1$, is
$$
                    \Theta\!\left(\frac{\min(q,\sqrt r)}N\right).
$$
The order stops improving at about $q^2$ blocks. The random choice
of menu needs only $O(N/q)$ possible values, and even **positive**
advantage requires $\Omega(N/q)$ values.

When $N/q$ is large there is also a sharp price, up to constants,
in the **entropy** of that random choice. For example, at least
order $\log_2(N/q)$ bits of entropy are needed for any fixed
fraction of the optimal advantage. A long list of rarely selected
menus cannot replace this entropy.

The observer sees the address and receives one random sign from a
chosen available probe per table. It has free outer memory, position,
and private coins for using a menu and deciding its final answer.
TM33 then charges separately for the running state.
Only the initial choice of available probes is charged as seed
entropy. Menus may be random but are independent of the actual
stream. A general streaming algorithm in [TM16](seed-repetition.md)
is not restricted to this interface.

## TM29 · Time, menu size and number of possible menus

The $O(q/N)$ upper bound is [TM27](cosine-menus.md).
For the time bound, set address $x=N/2$ and make all other
table entries independent fair signs, with fresh tables each
block. Each reply has mean $b/(2N)$ for true label $b$,
regardless of the probe. The two single-reply laws have affinity
$\sqrt{1-1/(4N^2)}$ (the sum of square roots of matching masses).
Affinity multiplies across these independent replies. Thus
one minus path affinity is $O(r/N^2)$ and total variation is
$O(\sqrt r/N)$ by Cauchy–Schwarz. Equal label priors give the
desired upper bound on worst-case advantage.

### A small random choice and a bounded vote

Round $q$ down to a power of two $s>q/2$. Reflect the midpoint
grid of [TM20](seed-probes.md) to the full circle, giving $8N$
equally spaced points. Reflection preserves every cosine probe.
Choose one of the $8N/s$ residues modulo $8N/s$ uniformly.
The menu consists of the $s$ equally spaced angles at that residue,
with multiplicities allowed. Independently on each block choose
a uniform slot. Repeated angles after reflection need only one
available probe.

Fix any legal stream. The reply signs $X_i$ are independent
conditional on the residue, of conditional means $\mu_i$.
Averaging over the residue,
$$
       \mathbb E\mu_i=b/(2N),\qquad
       \mathbb E\mu_i^2\le 1/(Ns).
$$
Indeed averaging over the slots kills every nonconstant mode
except multiples of $s$. There are at most $(N-1)/s$ remaining
nonconstant modes of coefficient magnitude at most two before
division by $2N$. Squaring and using grid orthogonality gives
$(1+2N/s)/(4N^2)\le 1/(Ns)$ for $s\le2N$. For $s>2N$ only the
constant remains and $s\le4N$ suffices.

Take $t=\min(r,s^2)$ first votes and $\alpha=1/(8\sqrt t)$.
Output a random sign with conditional mean
$\sin(\alpha\sum_{i=1}^t X_i)$. To see the purpose of the sine,
put $a=\cos\alpha$, $d=\sin\alpha$. Conditional on the menu,
the mean is the imaginary part of
$\prod_i(a+\mathrm i d\mu_i)$. The difference from its linear
term in the imaginary part is at most
$$
                   d^2\sum_{i<j}|\mu_i\mu_j|.
$$
Telescope once around the product $a^t$, then telescope the
remaining products in each first-order term once more. Each
other factor has modulus at most one. This avoids any assumption
about the signs of the conditional biases.

Averaging, the signed linear term is $da^{t-1}t/(2N)$,
at least $\sqrt t/(40N)$ since $d\ge\alpha/2$ and
$a^{t-1}\ge1-t\alpha^2/2$. By Cauchy–Schwarz the expected error
is at most $t/(128Ns)\le\sqrt t/(128N)$. This proves the matching
advantage after dividing the signed expectation by two.

### A small union loses even with unlimited time

If the union of all available menus contains at most $N/4-1$
angles, take
$$
 G(t)=c\prod_{\theta\ {\rm in\ union}}(\cos t-\cos\theta)^2
$$
with $c$ making its circle average one. The real even polynomial
has degree less than $N/2$ and complex Fourier coefficients of
magnitude at most one by nonnegativity. Set $x=N/2$. Fix $y_x=b$
and independently draw the signs at $x\pm j$ with means $b$ times
the $j$-th Fourier coefficient, taking missing coefficients to be
zero. The remaining positions are fair. Use fresh tables each
block. At every available angle the resulting mean is
$bG(\theta)/(2N)=0$. No algorithm can gain any advantage.
This proves the support lower bound.

## TM30 · Removing the most likely menus

For $N/q$ sufficiently large, delete the $K=\lfloor cN/q\rfloor$
most probable menus from the seed distribution, where $c>0$
is a sufficiently small absolute constant. If necessary pad with
zero probabilities. Let $\delta$ be the remaining probability.
For every algorithm its worst-case advantage is at most
$$
                 O\!\left(\delta\frac{\min(q,\sqrt r)}N\right).
                 \tag{1}
$$
To show this, construct hard distributions that hide the signal
**exactly** on the deleted menus and retain the earlier upper
bounds on the others. The time and menu bounds can use different
hard distributions. We concentrate on the case $N\ge16$.

### Keeping the time bound

Use $n=N/8$ and $v(t)=n^{-1/2}(1,e^{it},\ldots,e^{i(n-1)t})$
as in [TM26](cosine-menus.md). Project orthogonally by $\Pi$
onto the span of $v(\pm\theta)$ for the union of deleted menus.
Its rank $a$ is at most $2Kq\le n/2$. Use the preceding
zero-signal argument with
$$
                 G(t)=\frac{\|(I-\Pi)v(t)\|^2}{1-a/n}.
$$
It is even by conjugate symmetry, nonnegative, bounded by two
and has average one since the circle average of $v(t)v(t)^*$
is $I/n$. It vanishes on the union. For every remaining menu the
conditional reply means have magnitude at most $1/N$. The
affinity argument of TM29 still applies under adaptive choices,
since at every common history the conditional affinity is at
least $\sqrt{1-1/N^2}$. Induct on the histories and average over
menus to get $O(\delta\sqrt r/N)$.

### Keeping the menu bound

We give the modifications to [TM26–27](cosine-menus.md), including
the effect of losing symmetry. Use their notation for $A(t)$,
$a_0$, $D$, $L$, $t_j$ and the grid interpolation. At a prospective
center $u$, write $\Pi_u$ for projection onto the span shifted by
$-u$, so the deleted angles now contribute vectors
$v(\pm\theta-u)$. Set $w=(I-\Pi_u)v(0)$. For each remaining menu
$J$ let $p_J$ be the projection of $w$ onto the corresponding
shifted span of $J$ and put $e_J=\|p_J\|^2$.

Averaging over $u$, $\mathbb E_u\|v(0)-w\|^2=a/n$. Also
$\mathbb E_u e_J\le2q/n$. Indeed undoing the shift replaces
$w$ by $(I-\Pi)v(u)$, whose mean outer product is at most $I/n$.
For any fixed small $\xi>0$, by taking $c$ small enough and
applying Markov twice, choose a single center with
$$
      \|v(0)-w\|\le\xi,\qquad
      \mathbb E_J[e_J\mid J\text{ remaining}]\le 8q/n .
$$
For $\delta=0$ only the first condition is needed.

Replace the signal polynomial of TM26 by
$$
 F(t)=|A(t)|^6|\langle w,v(t)\rangle|^2/Z,
 \qquad Z=\overline{|A|^6|\langle w,v\rangle|^2},
$$
where the bar denotes circle averaging. It vanishes on every
deleted shifted angle and has average one. The normalization is
comparable to $a_0$. In fact
$|\sqrt Z-\sqrt{a_0}|\le\xi\sqrt{\overline{|A|^6}}\le\xi/\sqrt n$
by the triangle inequality, $|A|\le1$ and
$\overline{|A|^2}=1/n$. Use $a_0\ge1/(4n)$.

For a remaining menu replace $w$ by $p_J$ in the numerator of $F$
to obtain $Q$, keeping $Z$ unchanged. The two agree at that menu's
shifted angles. Both $F(t_j)/L$ and $Q(t_j)/L$ are bounded by
$C(1+|j|)^{-6}$, with an additional factor of $e_J$ for $Q$,
by the geometric sum in TM26. Thus
$R=(Q-\overline Q F)/(1-\overline Q)$ again obeys its correction
bound for small $e_J$. On a deleted menu simply use $R=0$.

It remains to check that common noise can still be used in legal
sign tables. The positive-frequency coefficients $c_d$ of $F$
can be complex. They are normalized autocorrelations of the
coefficient vector of $A^3\langle w,v\rangle$. Hence for
$s=d/(D+1)$,
$$
        |c_d|\le1-s^2/4,\qquad
        |\operatorname{Im}c_d|\le C_1s .
$$
For the first inequality use the shift argument in TM26, multiplying
each shift by a phase that aligns the inner product. After enough
shifts the supports are still disjoint. For the second, compute
the Fourier coefficient on the grid and bound $|\sin(dt_j)|$
by $2\pi s |j|$ in the summable envelope for $F(t_j)/L$.

Use the same noise as TM27 with widths
$\lambda(1+|j|)^{-4}$ for a sufficiently small fixed $\lambda>0$.
Its coefficients satisfy $|\operatorname{Re} h_d|\le C_2\lambda s^2$
and $|\operatorname{Im} h_d|\le C_2\lambda s$. Expanding the square,
$$
 |bc_d+h_d|^2\le (1-s^2/4)^2+O(\lambda s^2)\le1
$$
for both labels, uniformly in $d$. This justifies the same paired
sign means $\operatorname{Re}((bc_d+h_d)e^{-idu})$ at $x\pm d$.
The box translation from TM27 now costs $O(e_J)$ in total variation
on remaining menus and zero on deleted ones. This proves
$O(\delta q/N)$ and completes (1).

## TM31 · Pricing the entropy of the choice

Put $B=\min(q,\sqrt r)/N$ and let $h$ be a budget in bits for
the entropy of the initial choice. For $N/q$ sufficiently large,
the optimal advantage is of order
$$
   B\ \max\{d\in[0,1]:d\log_2(N/(qd))\le h\},              \tag{2}
$$
using zero for the expression at $d=0$. Costs of drawing fresh
coins inside a chosen menu are still free.

Indeed any tail of mass $\delta$ in TM30 contributes at least
$\delta\log_2 K$ bits, since each probability there is at most
$1/K$. Grouping the tail into one outcome also gives at least
$\delta\log_2(1/\delta)$ bits. Thus
$\delta\log_2(N/(q\delta))\le C h$ for an absolute constant.
Replacing $Ch$ by $h$ in the inverse changes its value by at
most a constant factor. To see this, shrinking $d$ by a large
fixed factor $A$ multiplies the cost by at most
$(1+\log_2 A)/A$ when $N/q\ge2$. This proves the upper bound.

Conversely, with probability $d$ run the random-residue construction
of TM29, and otherwise choose a fixed menu and guess fairly. This
costs at most $h_2(d)+d\log_2(16N/q)$ bits, where $h_2$ is binary
entropy. It gives advantage $\Omega(dB)$. Taking $d$ a sufficiently
small constant times the maximizer in (2) respects the entropy
budget by the same scaling argument. If only the menu is recorded,
any coincident choices can be merged and the branch resampled
conditionally with free coins. For a fixed positive fraction of
the best order, the entropy scale is therefore $\Theta(\log(N/q))$.

## TM33 · Memory at the turning point

Price $w$ persistent states **between** blocks. The menu and clock
are read-only, and a transition can use fresh coins. For worst-case
advantage $A$ we have
$$
          A\le C\min(q,\sqrt r,(rw)^{1/3})/N.
$$
Consequently with $r\le q^2$, attaining order $\sqrt r/N$ costs
$\Theta(\sqrt r)$ states. At $r=q^2$ this is order $q$ states,
or $\log_2 q+O(1)$ bits. Longer runs can use less memory.

For sufficiency set $D=\lceil16\pi\sqrt t\rceil$ and use
$\alpha=2\pi/D$ in TM29. Accumulating modulo $D$ suffices.
Since $1/(9\sqrt t)\le\alpha\le1/(8\sqrt t)$, the linear term
is still at least $\sqrt t/(40N)$ with the same error bound.
This also implements the entropy tradeoff with $O(\min(q,\sqrt r))$
states.

For necessity use the fair unaddressed entries of TM29. The signs
are independent tosses of a coin of head probability
$1/2+b/(4N)$. For each label a run identifies it with probability at
least $1/2+A$. Amplify by taking $R=\lceil4/A^2\rceil$ independent
runs, stopping the vote count at either boundary
$\pm B$ with $B=\lceil2/A\rceil$. Otherwise use final majority.
In coordinates where a correct vote is $+1$, the chance of hitting
the wrong boundary is at most $e^{-4AB}$. Indeed for vote sum $S$
the process $\exp(-4AS)$ is a supermartingale by Hoeffding's
lemma. The probability of nonpositive final sum in the unstopped
walk is at most $e^{-2RA^2}$.

Fix all coins and menus by averaging over equal label priors.
The resulting deterministic read-once branching program still has
constant advantage. With the public position locating each run,
it uses $O(RrBw)$ nodes. [Braverman, Garg and Zamir, after
Lemma VI.13](https://ieee-focs.org/FOCS-2021-Papers/pdfs/FOCS2021-5stbVHiOp5jRHWlSl41FkR/205500b068/205500b068.pdf#page=11)
give a lower bound of order $N^3$ nodes for this coin problem.
Thus $rw/A^3=\Omega(N^3)$, as required.

[Fixed widths and much longer runs](menu-memory.md) · [Checks](check_menu_entropy.py) · [Resource comparison](../../RESOURCES.md)

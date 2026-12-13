# A reversible register must lose track of how it answered

In [three-letter equality](three.md), a reader names one letter
and asks whether it was the most recent input. A sheet is the set
of letters the machine would answer yes to at that time. For any
run let $K$ count the times the sheet had size two.

Suppose a designer wants to know this single count at shutdown.
An ordinary counter has logarithmic cost. Could the designer
instead reconstruct it from the memory already present, given
the random choices that built the machine?

**ER26.** If the machine operates within a constant of the optimal
linear information cost, the remaining uncertainty in the count
is **half a logarithm**, even after revealing the final state and
all random choices. Such machines exist in the [free-tape model](transport.md).
The bound also applies to any proposed solution with just a
private initial state.

The same statement holds for the count of either optimal sheet
size in [any equality experiment with opposing drifts](equality.md).
We use the size of higher cardinality for definiteness. All
entropies here use natural logs.

## Precise experiment

Use independent uniform letters for the analysis. Require the
guarantee on each fixed request as in ER17, or even the weaker
[uniform-past guarantee](source.md). Let $I$ be all initial
randomness, independent of the letters. This includes the whole
program in the free-tape version. Given $I$ every transition is
deterministic and reversible for each input. Let $Y$ be the final
state, with at most $M$ possibilities, and $D=\ln M-nc$.
Let $K_b$ count uses of the larger optimal sheet size during
the last $b$ ticks. Thus $K=K_n$.

For the entire run,

$$
\boxed{D+H(K\mid Y,I)\ \ge\ \tfrac12\ln n-O(1).}
$$

If $D=O(1)$, then

$$
H(K\mid Y,I)=\tfrac12\ln n+O(1),
\qquad \mathbb E|K-an|=O(\sqrt n),
$$

where $a$ is the weight of the larger size in the optimal mixture.
At three letters and quarter error, $a=1/4$. The randomness of
the input is essential to the meaning of these entropy statements.
The inverse of one update is allowed to use the incoming letter.
At shutdown the observer does not have the input word.

## What an adaptive backwards tree can concentrate

Use the [score and tilted laws of ER17](equality.md#why-these-numbers-decide-it).
For a sheet $A$ put
$r_A=e^c\mathbb E_{\rm unif}\exp g(X,A)\le1$. Under the tilted
law $Q_A$ each letter has probability
$m^{-1}e^{g(x,A)+c}/r_A$. Exactly two sizes $j,j+1$ have
$r_A=1$. On any other size, $r_A\le\rho<1$. Fix a program and a
terminal slot. Invert $b$ updates, drawing each next letter from
the tilted law for the sheet at the current node. Complete missing
branches arbitrarily for the probability calculation.

Write $G$ for the sum of the $b$ scores and $J$ for the number
of nonoptimal sheets. Uniformly in the tree, real $s$ and integer $k$,

$$
\mathbb E_{\rm back}\left[
\mathbf1_{\{K_b=k,\ s\le G<s+1\}}\prod r_A\right]
\le C/\sqrt b .
\tag{1}
$$

Prepare two independent lists of tilted scores, one per optimal
size, with independent entries. Each time the backwards walk
chooses a sheet of one of these sizes, consume the next score in
its list and draw a letter conditional on that score. For a
nonoptimal size draw directly. This works because under a tilted
law the score distribution depends only on size.

On $K_b=k,J=l$ the sum differs by at most $2l\max|g|$ from the
sum of the first $k$ scores of the second list and the first
$b-k$ of the first. The latter sum has probability at most
$O((1+l)/\sqrt b)$ in the resulting interval. Indeed the longer
list has at least $b/2$ entries, each with a fixed nondegenerate
two-point law. Its sum is a scaled binomial with maximum atom
$O(1/\sqrt b)$ by Stirling's formula. Use independence of the
other list. This estimates an unconditional event on the lists.
Conditioning on the adaptive counts could invalidate the estimate.
Sum against $\rho^l$ to prove (1).

Thus an adaptive walk can [stabilize the score](three.md) only
if it retains freedom to vary its **total count**.

## The information inequality

Fix $I=i$. Write $U$ for the state at the start of the final $b$
ticks and $P_i$ for its law. Given $Y=y$ and a suffix word there is
at most one possible $U$. On a valid backwards path the probability
of that state and suffix under the actual experiment is $P_i(U)m^{-b}$.
Its ratio to the backwards path probability is

$$
P_i(U)\exp(-bc-G)\prod r_A .
$$

For a suffix we have to account for how the machine got to its
starting state. Set $L=\lfloor-\ln P_i(U)\rfloor$. For the entire
run $L=0$ because fixing $I$ fixes the initial state.

For a fixed possible triple $(y,k,l)$ let
$w=\Pr(Y=y,K_b=k,L=l\mid I=i)$. Sum (1) over unit intervals
beginning at $s,s+1,\ldots$, including only valid paths, and use
$P_i(U)\le e^{-l}$ and the probability ratio. This gives

$$
\Pr(Y=y,K_b=k,L=l,G\ge s\mid I=i)
\le C' e^{-bc-l-s}/\sqrt b .
$$

Divide by $w$. The resulting conditional tail bound is at most
$e^{-v}$ at $s=\ln(C'/w)-bc-l-\tfrac12\ln b+v$.
Integrating over $v\ge0$ bounds the conditional mean by
$\ln(C'/w)-bc-l-\tfrac12\ln b+1$. Average over the triples
and programs. Since $\mathbb E L\ge H(U\mid I)-1$,

$$
H(Y,K_b,L\mid I)\ge bc+\mathbb E G+H(U\mid I)
+\tfrac12\ln b-O(1).
$$

The expected score is nonnegative. Applying the [entropy identity](prefix.md#an-entropy-charge-for-precision)
to the first $n-b$ letters with the program fixed and then averaging
gives $H(U\mid I)\ge(n-b)c$. Thus

$$
D+H(K_b,L\mid Y,I)\ge \tfrac12\ln b-O(1).
$$

This proves the boxed claim for $b=n$. For shorter suffixes the
additional variable $L$ matters. Variation in the probability of
the incoming state could absorb some of the fluctuation.
For an initial seed with common updates and readouts one can also
omit $I$ throughout the full-word argument and keep
$L=\lfloor-\ln P(U)\rfloor$. Injectivity given the word suffices.
This gives $D+H(K,L\mid Y)\ge H(U)+\tfrac12\ln n-O(1)$.

## Matching upper bound on count uncertainty

Take $b=n$. Under the actual law $P$, sample the program, run
forward on uniform letters and record the program, terminal slot
and reversed word. Under a comparison law $Q$, sample the same
program law, choose a uniform terminal slot out of $M$ (pad if
necessary), then use the backwards tilted tree. On actual paths,

$$
\ln(P/Q)=D-G+\sum\ln r_A.
$$

Indeed the program fixes the initial state. In particular
$D_{\rm KL}(P\Vert Q)\le D$ and $\mathbb E_P J\le D/|\ln\rho|$
by nonnegativity of relative entropy and of $\mathbb E_P G$.
Also $\mathbb E_P e^G\le e^D$ by the same ratio. Integrating the
positive tail and using $\mathbb E_P G\ge0$ gives
$\mathbb E_P |G|\le2(D+1)$.

Let $Z$ be the sum of the score increments minus their respective
tilted means. Under $Q$ these differences are centered conditional
on the preceding draws and bounded. Thus
$\mathbb E_Q e^{s|Z|}\le 2e^{Cns^2}$ for $s>0$, by iterating
the bounded centered moment estimate of ER4 for both signs.
Comparing $P$ with the probability law proportional to
$e^{s|Z|}Q$ gives

$$
s\mathbb E_P|Z|\le D+\ln2+Cns^2.
$$

Taking $s=n^{-1/2}$ for bounded $D$ gives
$\mathbb E_P|Z|=O(\sqrt n)$. On every path,

$$
G-Z=(d_{j+1}-d_j)(K-an)+O(J).
$$

The coefficient is nonzero, so the claimed mean absolute
deviation follows. Compare the law of $K$ with probabilities on
the integers proportional to $\exp(-|k-an|/\sqrt n)$. Their
normalizing sum is $O(\sqrt n)$, hence by relative entropy
$H(K)\le\tfrac12\ln n+O(1)$. Combine with the lower bound.
$\square$

## How many guesses does an observer need?

The entropy estimate has a stronger operational counterpart.
For bounded excess, an observer who sees $(Y,I)$ and can list
$o(\sqrt n)$ candidate counts has **vanishing success probability**.
Conversely a fixed interval of $O(\sqrt n)$ counts suffices for
any prescribed constant success probability below one.

For the first claim let the list size be at most $r$. Apply the
conditional tail bound in the proof with $b=n$, $l=0$ and
$s=-u$. Sum over at most $M r$ pairs of slots and listed counts
for each fixed program, then average programs. By the absolute
moment estimate for $G$,

$$
\Pr(\text{list contains }K)
\le C'e^{D+u}r/\sqrt n+2(D+1)/u .
$$

When $r=o(\sqrt n)$ take $u=\tfrac12\ln(\sqrt n/r)$ for $r\ge1$.
Both terms vanish. For the converse, use the mean absolute
deviation bound around $an$ and Markov's inequality.

## What changes if we ask for an audit?

If the count must be recoverable at the end, even with access
to all random choices, the log width is at least
$nc+\tfrac12\ln n-O(1)$. The correction is of logarithmic
order. The [general upper bound](flat.md) and an ordinary
counter of $n+1$ positions suffice, since adding the current
sheet indicator can be undone from the new state and the
program. [ER27](audit.md) sharpens this in the free-tape
model and under the uniform-past assumption. The lower coefficient
of one half is attainable.

The same lower bound applies if the count is fixed by the program
and never adapts to the word. More generally, if the terminal
observer can always narrow it to a list of $r$ possibilities,
the lower bound loses at most $\ln r$.

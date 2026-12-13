# The weaker direction of correction imposes a price

**ER39.** In the [schedule experiment](envelope.md), write
$F(t)=\sqrt{t\ln\ln(e^e+t)}$. Define

$$
v=p(1-p)\ln^2((1-p)/p),\qquad
a_+=\ln(z)\left(\frac z{z+2}-\frac34\right)
       +\frac14\ln\frac{2z+1}{z+2},\quad z=2+\sqrt7 .
$$

Here $v$ is the variance of a tilted binary score and $a_+$
is the [positive drift](three.md#a-tree-that-keeps-its-score-close-to-a-target)
of a singleton trit sheet. The pair drift is $-3a_+$.
If, beyond a fixed initial segment,

$$
K(t)\le A F(t),\qquad A<\frac{\sqrt{2v}}{a_+},
$$

then the excess $D$ is $\Omega(\ln\ln n)$. At quarter error
on both jobs the coefficient on the right lies between
**21.640936365 and 21.640936366** by [rational bounds](check_envelope.py).
This is a necessary bound for bounded excess. For regular schedules [ER38](sharp.md)
attains every strictly larger coefficient. [ER40](endpoint.md)
excludes equality. The proof works with a charged seed too.

Why does the smaller drift appear? A backwards walk might try
to keep its score far on the positive side before a difficult
stretch, compensating for how slowly it can climb back from a
negative fluctuation. But under the actual input law, every
prefix has nonnegative expected score. This limits how often
the walk can arrange that head start.

## Compare two laws

Use the [scores of ER30](order.md#lower-bounds) throughout,
with total score $S$ and prefix score $G_t$ through bit $t$.
Let $P$ be the true law of independent uniform inputs and the
random program, recording the terminal slot too. In particular
$\mathbb E_P G_t\ge0$ and $\mathbb E_P S\ge0$.

Under $Q$ draw the same program law and an independent uniform
terminal slot among all $M$ slots. Draw the input backwards
using the tilted letter laws and inversion, completing invalid
branches with arbitrary sheets. For a sheet at a tick of rate
$c_i$, let $r_i=e^{c_i}\mathbb E_{\rm unif}e^{g_i}$ where
$g_i$ is the score. Then $r_i=1$ on bits and optimal trit sheets.
On the other trit sheets $r_i\le\rho<1$ by strict concavity.
If $J_0$ counts nonoptimal sheets, on true paths

$$
\ln(dP/dQ)=D-S+\sum_i\ln r_i,\qquad
{\rm KL}(P\Vert Q)+(-\ln\rho)\mathbb E_P J_0\le D .
\tag{1}
$$

Also $P(S>D+x)\le e^{-x}$ by the likelihood ratio. Hence
$\mathbb E_P|S|\le 2(D+1)$ since the mean is nonnegative.

Suppose along a sequence $D=o(\ln\ln n)$. We derive a contradiction.
Fix small $\epsilon>0$ and a large integer $L>1$, to be chosen
below. Use times $t=L^j$ with $n^{1/2}\le t\le n$. Write
$B_s$ for the sum of just the binary scores through bit $s$,
and $T_t$ for the trit scores through bit $t$. Under $Q$ the
binary errors are independent Bernoulli variables of parameter
$p$ even conditional on the already drawn reverse suffix.

## The machine cannot always choose its starting score

Uniformly over the selected times there is a constant $\delta>0$
with

$$
P(G_t\ge-\epsilon F(t))\ge\delta .
\tag{2}
$$

To see this, first $\mathbb E_P B_t^2\le C t(1+D)$.
Indeed the bounded centered independent bit scores under $Q$
give $Q(|B_t|\ge u\sqrt t)\le 2e^{-c_0u^2}$ by the exponential
moment bound. Thus $\mathbb E_Q e^{c_0 B_t^2/(2t)}$ is bounded.
Use $\mathbb E_P f\le {\rm KL}(P\Vert Q)+\ln\mathbb E_Q e^f$,
which follows by Jensen applied to $e^f dQ/dP$ on true paths.
Since $|T_t|\le C K(t)$ we obtain
$\mathbb E_P G_t^2\le C' F(t)^2$.
If the probability in (2) is $u$, then
$0\le\mathbb E_P G_t/F(t)\le -\epsilon(1-u)+\sqrt{C'u}$
by Cauchy–Schwarz, proving (2).

## One high-probability event at all scales

Let $E$ require the following for every selected $t$, with $s=t/L$.

$$
|S|\le\epsilon F(t),\qquad
T_t\le a_+ K(t)+\epsilon F(t),\qquad
B_s\le\epsilon F(t).
\tag{3}
$$

Then $P(E)=1-o(1)$ for sufficiently large fixed $L$.

* The first requirement follows from (1) and the bound on
  $\mathbb E_P|S|$, using the smallest selected time.
* Under $Q$, at each trit the conditional mean is at most
  $a_+$ plus a fixed constant times its nonoptimal indicator.
  This indicator is known before drawing that letter in reverse.
  Subtract the conditional means. Bounded centered differences
  have conditional moment generating function at most
  $e^{C\theta^2}$ for small $\theta$ by Taylor expansion.
  Thus a deviation above $\epsilon F(t)/2$ has probability
  at most $e^{-c_\epsilon F(t)}$ since $K(t)\le A F(t)$.
  The sum over selected times is exponentially small in
  $F(\sqrt n)$. Under $P$ the nonoptimal contribution is
  negligible by (1) and Markov's inequality.
* For the last requirement use the bit tail bound under $Q$.
  The union probability is at most
  $C\ln n\cdot \exp(-c_0\epsilon^2 L\ln\ln(e^e+\sqrt n))$,
  at most $(\ln n)^{-2}$ by choosing $L$ large.

Both exceptional unions under $Q$ have $P$-probability $o(1)$
by $P(H)\ln(1/Q(H))\le D+\ln2$ from binary relative entropy.
This proves the claim. Put $P'=P(\cdot\mid E)$. Splitting the
relative entropy according to $E$ gives
$\mathrm{KL}(P'\Vert Q)\le (D+\ln2)/P(E)=o(\ln\ln n)$.

## Disjoint backwards stretches

At the cut just after bit $t$, the reverse walk has already
accumulated $S-G_t$. By (2) and (3), under $P'$ the probability
that this known score is at most $2\epsilon F(t)$ is at least
$\delta/2$ for large $n$. From any such history, $P'$ must avoid

$$
B_t-B_s<-(a_+ A+5\epsilon)F(t).
\tag{4}
$$

Indeed adding this block to the known score, $B_s$ and $T_t$
would give $S<-\epsilon F(t)$.

Under $Q$ the conditional probability of (4) at every history
is at least $j^{-\theta}$ for some $\theta<1$. Choose $\epsilon$
small and then $L$ large enough that

$$
\frac{(a_+ A+5\epsilon)^2}{2v(1-1/L)}<\theta<1 .
$$

For detail, the block has $m=t-s$ independent errors. With
$\lambda=\ln((1-p)/p)$, sum the binomial masses over the first
$\lfloor\sqrt m\rfloor$ integers strictly above
$mp+(a_+ A+5\epsilon)F(t)/\lambda$.
Stirling gives each mass at least a constant times
$m^{-1/2}\exp(-m\,{\rm KL}(x\Vert p))$ for count fraction $x$.
Expanding binary relative entropy about $p$ gives exponent
$m\,{\rm KL}(x\Vert p)$ equal to the displayed coefficient
times $\ln j$ plus $o(\ln j)$, uniformly on these integers.
This proves the probability estimate.

Avoiding an event of conditional probability $q$ costs at least
$-\ln(1-q)\ge q$ in conditional relative entropy. These reverse
blocks are disjoint. The chain rule now gives

$$
{\rm KL}(P'\Vert Q)\ge
\frac{\delta}{2}\sum_{\sqrt n\le L^j\le n}j^{-\theta}
=\Omega((\ln n)^{1-\theta}),
$$

a contradiction. Since $D\ge0$, ruling out every sequence with
$D/\ln\ln n\to0$ proves the stated lower bound. $\square$

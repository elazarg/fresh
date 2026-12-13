# Different score laws with zero drift

**ER16.** In the [backward counting argument of ER11](volume.md),
keep conditions 1 and 2. Replace condition 3 by the following
weaker condition for the centered case. Under its own tilted law
each maximizing sheet has mean score zero and positive variance.
The variances and the distributions can differ. Then for some
$\alpha>0$ fixed by the table and score, the terminal width obeys

$$
\ln M\ge nc+\alpha\ln n-O(1).
$$

This includes a free choice of random program as in
[the equality experiment](equality.md). The conclusion concerns
the order of the extra term. ER11 gives a sharper coefficient
when the score laws coincide.

## A bound that survives adaptive choices

Write $Z_a=\mathbb E_\pi e^{g(X,a)}$, $r_a=e^c Z_a\le1$ and
$Q_a(x)=\pi(x)e^{g(x,a)}/Z_a$. Let $Y$ denote the score for
a draw under $Q_a$. All scores are bounded, say by $K$, and for
$r_a=1$ we have $\mathbb E Y=0$ and
$0<v\le\mathbb E Y^2\le V$. We need to bound the weighted payoff

$$
\mathbb E\left[e^{-S}(1+S)_+\prod_{t=1}^n r_{a_t}\right]
$$

in a backwards tree. Here $S$ is the sum of the scores. Each
sheet can be chosen using the entire past of that walk. It is
enough to find a family $U_s$ for $s$ remaining steps with

$$
U_0(x)\ge e^{-x}(1+x)_+,\qquad
r_a\mathbb E_{Q_a} U_{s-1}(x+Y)\le U_s(x)
$$

for every sheet, and $U_n(0)=O(n^{-\alpha})$. Iterating the
inequality gives the desired payoff bound. The change of measure
in ER11 then bounds the weight behind a terminal state by
$O(e^{-nc} n^{-\alpha})$, while the weights sum to at least one.

Take $D\ge\max(1,6V)$ and $0<\alpha<\min(v/(2D),1/8)$.
Put $t=s+B$ and choose

$$
U_s(x)=A t^{-\alpha}(1+x^2/(Dt))^{-1}.
$$

Choose $B$ large and finally $A$ large enough to dominate the
payoff at zero remaining steps. This is possible because the
payoff vanishes below $-1$ and decays exponentially to the right.

## Verifying the one-step inequality

Write $u=x^2/(Dt)$ and $F(t,x)=t^{-\alpha}/(1+u)$. For a maximizing
sheet of variance $\sigma^2$, the continuous comparison is

$$
\frac{t}{F}\left(F_t-\tfrac12\sigma^2 F_{xx}\right)
=-\alpha+\frac{u}{1+u}+\frac{\sigma^2}{D}\frac{1-3u}{(1+u)^2}.
$$

After multiplication by $(1+u)^2$ the constant coefficient is
$\sigma^2/D-\alpha$, the linear coefficient is
$1-2\alpha-3\sigma^2/D$ and the quadratic coefficient is
$1-\alpha$. All are bounded below by positive constants, so
the comparison is at least some fixed $\eta>0$ before multiplication.

For the discrete step, Taylor expansion gives

$$
\mathbb E F(t-1,x+Y)
=F-F_t+\tfrac12\sigma^2 F_{xx}+O(F t^{-3/2}).
$$

The estimate is uniform in $x$. Indeed for $i+j\le3$ each
$\partial_t^i\partial_x^j F$ is bounded by a constant times
$F t^{-i-j/2}$. Substituting $x/\sqrt{Dt}$ leaves bounded
rational functions after dividing by that factor. Over a change
of one time unit and at most $K$ in space, $F$ stays within a
constant factor of its starting value. Centering removes the
linear space term. For $B$ large the remainder is smaller than
$\eta F/t$, as required.

For nonmaximizing sheets the ratio $F(t-1,x+Y)/F(t,x)$ is
$1+O(t^{-1/2})$ uniformly. Their finitely many factors $r_a<1$
absorb the error after enlarging $B$. This proves the bound even
for adaptive choices. $\square$

The zero-mean hypothesis matters. [Three-letter equality](three.md)
admits two optimal sheets with opposite mean scores, which can
stabilize the backwards sum in a bounded region.

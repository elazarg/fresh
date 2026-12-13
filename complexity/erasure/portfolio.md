# Two kinds of correction that work better together

**ER45–46.** A reversible register alternates between two sorts
of work. At an ordinary tick it reads a whole binary vector.
At a correction tick it reads a letter and answers equality
questions. At the same frequency of correction ticks, using
only three-letter inputs can leave unbounded excess memory,
as can using only five-letter inputs. **Alternating them keeps
the excess bounded**, even with the same error tolerance.

This also gives a reading of [KFOL's grid](../equilibrium-storage/README.md)
in a different resource model. A vector of $d$ bits can be the
game with the indicated subset of $d$ grid points selected.
An address asks for the presence of one point. The current game
arrives in one tick and the register must cover any one address.
The game presentation is a symbol. We do not charge the time
of solving an explicit game.

## The two sums

Use the reversible [free random program](order.md). Fix a public
schedule and horizon. For a fixed tape and letter every update
is injective. Charge worst-case peak log width in nats. Error
is constrained at every fixed prefix, stopping tick and request
about that tick. The types come from fixed finite lists.

* At vector ticks the $d\ge1$ bits arrive together. The reader
  names a coordinate. Error is at most $p$ for each coordinate,
  $0<p<1/2$. Both $d$ and $p$ may vary by type. Charge rate
  $d c(p)$ and add variance $d v(p)$ to a clock $t$ starting
  at zero, where $c(p)=\ln2+p\ln p+(1-p)\ln(1-p)$ and
  $v(p)=p(1-p)\ln^2((1-p)/p)$.
* At equality ticks use any [ER17 type](equality.md#the-test)
  with two strictly opposite optimal drifts $a>0$ and $-b<0$.
  Charge its ER17 rate. Add $a$ to $A$ and $b$ to $B$, both
  starting at zero. These ticks do not advance $t$.

Let $T$ be the terminal clock and $D_T$ the minimum log width
minus the sum of all rates. Put $\ell=\ln\ln(e^e+t)$,
$h=\sqrt{t/\ell}$, $F=\sqrt{t\ell}$ and $L=l(\ell)$ for
the regular functions of [ER43](integral.md#a-random-walk-decides-boundedness).
In particular one may use $l(u)=u+\alpha\ln u$.

**ER45.** Suppose at every sufficiently late cut, uniformly,

$$
A=\lambda_A\sqrt{2tL}+O(h),\qquad
B=\lambda_B\sqrt{2tL}+O(h),\qquad
\min(\lambda_A,\lambda_B)=1
\tag{1}
$$

with fixed coefficients. Then

$$
1+D_T\asymp 1+\int_{t_0}^T\frac{\sqrt{\ell(t)}e^{-L(t)}}{t}\,dt .
\tag{2}
$$

The lower bound needs only one of $A,B$ bounded above by
$\sqrt{2tL}+O(h)$, with the same direction throughout. Thus
the [fair walk criterion](integral.md#a-random-walk-decides-boundedness)
survives batching, variable error rates and different alphabets
of correction ticks. The normalization uses cumulative variance.

## ER46 · A separation at quarter error

Use a total of $\lfloor31\sqrt{2t\ell(t)}\rfloor$ equality
ticks through clock $t$, inserting the increments after each
vector. Use quarter error on all equality ticks.

| Alphabet | Positive drift $a$ | Magnitude $b$ of negative drift |
|---|---:|---:|
| 3 | 0.03108737 | 0.09326212 |
| 5 | 0.03533491 | 0.01177830 |
| Alternating average | 0.03321114 | 0.05252021 |

The two entries for a type are the optimal singleton and
pair drifts in absolute value. In ER17 the exponential tilts
are $2+\sqrt7$ and $6$, respectively. [Rational checks](check_portfolio.py)
certify the strict inequalities used below.

Using threes alone gives $31a<1$. Using fives alone gives
$31b<1$. In either case the lower bound with $L=\ell$ forces
at least order $\ell(T)^{3/2}$ excess. In the alternating
case **both averages** multiplied by 31 exceed one. The minimum
of the sums has crossed the threshold even though the sum
of the per-tick minima would still be below it.

To see boundedness directly, put $\bar a=(a_3+a_5)/2$ and
retain a subsequence of whole alternating pairs targeting
$\lfloor\sqrt{2t(\ell+2\ln\ell)}/(2\bar a)\rfloor$ pairs.
Index supplied pairs by $j$, substitute $t$ solving
$31\sqrt{2t\ell(t)}=2j$ in this target, and take a pair at
each increase of the integer part. Before rounding, the
derivative in $j$ tends to $1/(31\bar a)<1$. Thus this works
past a fixed initial segment and gives the target up to $O(1)$
at every cut. Apply ER45 with $\lambda_A=1$ and
$\lambda_B=\bar b/\bar a>1$. The integral converges. Handle
the discarded ticks with one separate [ER15 register](transport.md)
per type, idle between its own ticks. Their combined excess
is bounded. This compares overhead above each schedule's own
linear cost.

## Proof of ER45

### Scores and the lower bound

At a vector tick each slot and program specifies a guess vector.
Under independent uniform inputs give the sheet score
$g=\ln((1-p)/p)(dp-H)$, with $H$ the number of differing
coordinates. Its expected score at that tick is nonnegative.
The uniform exponential normalizer is $e^{-dc(p)}$ by taking
the product over coordinates. Under the normalized tilt the
errors are independent Bernoulli $p$, so the score has mean
zero and variance $s=d v(p)$. At equality ticks use the ER17
scores, whose expected values are also nonnegative. Nonoptimal
sheets lose at least a fixed factor in the exponential normalizer
because the list is finite.

Under the [reverse law](coefficient.md#compare-two-laws) the
same likelihood identity gives $\mathrm{KL}(P\Vert Q)+c_0\mathbb E_P J\le D_T$
and $\mathbb E_P|S|\le2(D_T+1)$ for total score $S$ and number
$J$ of nonoptimal equality sheets. Complete invalid histories
with arbitrary valid sheet types. The vector scores are independent
under $Q$ since the conditional tilted score law depends only on
the scheduled type. Their prefix sum has second moment under
$P$ at most $Ct(1+D_T)$ by the same exponential moment bound
as in [ER39](coefficient.md#the-machine-cannot-always-choose-its-starting-score).
Indeed the summands are bounded and their number is $O(t)$.

Let $X$ be the already revealed suffix score when reading
backwards. Every tick has nonnegative mean under $P$,
so $0\le\mathbb E_P X\le D_T$ by the likelihood identity.
For the $A$ bound use $y=(A+X)/\sqrt t$. For the $B$ bound
use $y=(B-X)/\sqrt t$. At an optimal equality step the mean
change under $Q$ is nonpositive in either version. The change
is bounded by $C/\sqrt t$. On a vector step the next value is

$$
y'=\frac{y\sqrt t+\xi}{\sqrt{t-s}},\qquad
\mathbb E_Q\xi=0,\quad \mathbb E_Q\xi^2=s
$$

conditionally, with $\xi$ the corresponding signed score.
Thus in [ER41's bounded test](integral.md#a-bounded-test)
the generator coefficient is $s/(2t)$ in place of $1/(2t)$.
The Taylor error for $|y|\le R$ stays $O((1+R)^3 t^{-3/2})$.
Outside this range deterministic scaling gains or loses the
same order as before, since $s$ lies between positive constants.
For the negative tail its gain is at least $c/(t|y|)$, enough
to absorb the $O(1/(t|y|^3))$ noise cost. The parameter
variation still telescopes by monotonicity.

Either one-sided supply bound implies $O(F)$ equality ticks
through $t$ since every relevant drift magnitude is bounded
below. Hence their $1/t$ errors are summable and their prefix
scores bounded by $CF$. These are the two counting inputs in
[the entropy argument](integral.md#from-the-generator-to-conditional-entropy).
In (8) there replace $1/t$ by $s/t$. The mean estimate for
$y$ holds for either sign by the bound on $\mathbb E_P X$,
and the same truncation applies using the prefix moment and
$\mathbb E_P|S|$. Since $s$ is exactly the mesh of the clock,
summing gives the integral in (2) up to constants. This proves
the lower bound including for a charged seed.

### A vector update in one reversible tick

For a slot requesting drift $u$, solve $d c(q)=d c(p)+u$
on the smooth local branch. Use likelihood ratios
$r_z=2^d q^{|z|}(1-q)^{d-|z|}$ indexed by error masks $z$.
Their sum is $2^d$. The ideal log increment $\ln r_z-dc(p)$
under probabilities $2^{-d}r_z$ has mean $u$ and second
moment $s+O(|u|)$. The error on each fixed address is $q$.
The Taylor coefficient linear in $u$ is the same across slots
within the tick. Mean-zero compensation again makes the
integrated excess error $O(\mathbb E u^2)$.

Use [whole groups](bridge.md#realizing-the-rule-with-whole-slots)
of $2^d$ nearby slots. In a group sort masses $p_i$ and ratios
$r_i$ in decreasing order. For $b_0=\min_i p_i$ use previous
masses $p'_i=p_i+b_0(r_i-1)$. Assign the guess vectors bijectively
to slots by a uniform random translation on the binary cube.
For fixed input and translation the desired outgoing law is
$w_i=p_i+b_0(r_{\pi(i)}-1)$ for the induced permutation of masks.

This law is a mixture of permutations of $p'$. Indeed for
any linear functional $f$, the rearrangement inequality applied
separately to the two terms bounds $f\cdot w$ by
$f^\downarrow\cdot p'$, the maximum over these permutations.
Separation proves the assertion. Sample a permutation with
that law using a finite tape choice for each possible input
and translation. Each fixed update is reversible. Averaging
translations gives the required masses $p_i$ for each input.
The common portion realizes exactly the product error law.
Unused mass in a group is bounded by group size times its
span, as in ER34. Fixed finite group sizes keep the rounding
estimates exponentially small. This step requires no saved
list of earlier coordinate answers.

### The two distances

Run [the ER41 register](critical-register.md) with reference
mass given by the remaining rates and with distances

$$
y_-=(A/\lambda_A+Z)/\sqrt t,\qquad
y_+=(B/\lambda_B-Z)/\sqrt t .
$$

On equality steps assign the negative drift sheet to the
heaviest fraction $a/(a+b)$ and the positive sheet to the rest.
These are precisely the optimal proportions. Both fractions
are bounded below uniformly. When the rank split points
inwards, the mean increments of the near distances are
$(a-a/\lambda_A)/\sqrt t$ on the low side and
$(b-b/\lambda_B)/\sqrt t$ on the high side, both nonnegative.
The division by the separate coefficients is essential here.

Here are details ensuring the estimates in that register remain
uniform.

* Both numerators before adding the signed $Z$ equal
  $\sqrt{2tL}+O(h)$. Condition (1) implies $O(h)$ vector
  steps in a gap and $O(F)$ equality steps through clock $t$,
  by the derivative argument of ER41. Only a bounded number
  of vector steps occur per clock unit up to an additive constant.
* Use the same steering rule in the near region $y\le2$,
  with $y=\min(y_-,y_+)$, and central compensation. The sign
  is determined by the near tail for large $t$. In the first
  estimate use $z=\sqrt2$ and $v=1$. On a vector step the
  Gaussian generator has coefficient $s/(2t)$. The log tangent
  on the near region gives the same contraction by choosing
  $M$ large compared with the maximum $s$ and squared jump
  bound, then taking the wall slope small. The compensation
  is still $O(V_0/\sqrt t)$. On equality steps the nonnegative
  distance drift just proved gives the same multiplier
  $1+C(1+\ell)/t$ outside the central range. For each type the
  rank split contracts the second moment by at least
  $c\mathbb E|Z|-C$ by the covariance argument of
  [ER15](transport.md#contraction-for-the-ideal-split).
  Choose the small second moment bound in the variance induction so
  the mass beyond its tail cutoff is less than both split fractions
  for every type. The contraction over vector steps sums as before
  since $\sum s/t$ on a clock interval is its log ratio up to
  bounded error. At the wall the retreat per step is at most
  the slope times $\max s$, covered by the same choice of $M$.
* In the clipped cosh estimate take the smallest of the finitely
  many rank contraction constants. The proof of (2)–(3) there
  uses only the gap bound, bounded increments and the change of
  slope $O(\theta/t)$, all unchanged. Choose $C_2$ so that the
  mass in each tail past $C_2h$ is less than either split
  fraction of any type, relative to active mass.
* In the final Gaussian tail test $xf'+f''=0$ cancels the
  central term even with the factor $s$. If one argument is
  at most two, the other is at least $2\sqrt{2L}-2-O(1/\sqrt\ell)$.
  The opposite-tail error is therefore summable as before.
  On equality steps outside the appropriate tail the distance
  is at least $\sqrt{2L}-O(1/\sqrt\ell)$, giving the addition
  $Ce^{-L}/\sqrt t+C/t$. Thus the same telescoping estimate
  pays $O(1+I_T)$ for all steering, with $I_T$ the integral
  in (2).

Finally use the [shared offset](critical-register.md#from-a-sum-of-errors-to-a-register)
with a dedicated exact register per selected tick sized for
the largest alphabet plus a blank. Its cost is bounded per
selection because the lists are fixed. The bounded initial
segment and rounding errors have bounded total cost.
This proves (2). $\square$

## Switching directions

[ER47](switching.md) removes the fixed proportions. Its proof
uses a bounded window of variance time to show that a large
drift budget cannot hide too much probability far from the center.

# How many moves reveal the wiring?

[Hidden pairs](noisy-registers.md#fc22--sharp-separation-and-learning-from-positive-examples) · [Noisy labels](pair-noise.md) · [Exact checks](check_pair_learning.py)

A machine can flip either switch in each pair per tick, or leave
the pair alone. We see uniform examples of the simultaneous moves
in scrambled coordinates. For $r$ pairs, the number of clean
examples needed to reconstruct the split is

$$
                      \frac{4r}{\log_2(4/3)}+O(1)
                      \simeq 9.63768r+O(1).
$$

The error term here is **additive** at any fixed success target
strictly between zero and one. Even learning only the grouping
into planes, with no obligation to identify the allowed moves
within them, costs this much. The upper bound searches exponentially
many pairs of linear forms. Efficient decoding at this sample
count remains open.

## FC34 · The transition in clean sample size

Let $S=\{00,10,01\}$. The observations are $N$ independent uniform
draws from $T(S^r)$ for an arbitrary unknown invertible binary
linear map $T$. Recover the unordered images of the $r$ coordinate
planes. Write $c=4/\log_2(4/3)$. As $r$ grows, at $N=cr+\omega(1)$
one decoder succeeds uniformly with probability tending to one.
At $N=cr-\omega(1)$ every decoder has worst-case success tending
to zero. In fact the latter holds on average over uniform $T$.

We may do the analysis in true coordinates. A candidate is a
pair of independent linear forms $U=(a,b)$. It passes if $U$
never takes the value $11$ on the sample. The true coordinate
pairs pass. If these and their swaps are the only survivors,
their dual planes give the split. Take the common kernel of
all other pairs to obtain each primal plane.

A candidate passing the **whole population** must be one of those
true pairs. By [FC23](noisy-registers.md#fc23--polynomial-time-with-clean-samples)
the quadratic $ab$ then lies in the span of the forbidden products
$x_i y_i$. Its polar form has rank two. A sum of $j$ distinct
forbidden products has polar rank $2j$, so $ab$ equals one
$x_i y_i$. Its polar row space gives the correct dual plane,
and the forbidden value fixes the order up to swap. Any false
candidate hits $11$ with probability at least $1/9$, also by FC23.

### Why the upper bound has this constant

Write $w(a)$ for the number of true planes touched by a form.
The absolute bias of its parity is $3^{-w(a)}$. Take
$t=\lceil4\log_3 r\rceil$. The number of forms of weight at most
$4t$ is $2^{O(\log^2 r)}$, by choosing supports and three possible
nonzero restrictions per plane. We may work with $N=cr+O(1)$
and then use monotonicity. Classify the three forms $a,b,a+b$.

* If at least two have weight at most $t$, there are only
  $2^{O(\log^2 r)}$ candidates. Each false candidate passes with
  probability at most $(8/9)^N$.
* With just one such form there are at most
  $2^{2r+O(\log^2 r)}$ candidates. Expanding the indicator of $11$
  into four signs shows a single-draw pass probability at most
  $3/4+1/12+O(r^{-4})$. This contribution vanishes since
  $2+c\log_2(5/6)<0$.
* Otherwise the pass probability per draw is $3/4+O(r^{-4})$.
  There are at most $2^{4r}$ candidates.

Thus the failure probability is at most
$(1+o(1))2^{4r}(3/4)^N+o(1)$. An arbitrarily large **constant**
added to $cr$ makes the limiting upper bound arbitrarily small.

### Why a spurious pair can replace real wiring

If the restriction of $U$ to true plane one is invertible, replace
the first pair of coordinate readings by $U$ and keep all other
pairs. This is an invertible coordinate system. If $U$ passes,
the sample fits the alternative law. We will count many such
competitors. A count of all decompositions divided by the number
of possible datasets alone loses a logarithmic term in the sample
threshold.

Take the candidates with invertible first restriction and all
three weights **greater than $4t$**. Their number is
$L=(3/8+o(1))2^{4r}$, since six of sixteen two-by-two binary
matrices are invertible. In addition to passing, require each
of the three parities to take **each** bit value on at least
$\gamma N$ samples, with $\gamma=0.32$. Call such a candidate good.
Let $Y$ be the number of good candidates.

For each candidate the pair is within $O(r^{-4})$ of uniform
pointwise on a single draw. Conditional on avoiding $11$ on all
draws, its outputs are independent and nearly uniform on $S$.
Each tested frequency has limiting mean $1/3$ or $2/3$, so the
extra test loses a vanishing fraction. Hence

$$
           \lambda=\mathbb E Y=(1+o(1))L(3/4)^N .
$$

Requiring ordinary frequencies rules out large clusters of
explanations that owe their success to a single exceptionally
unbalanced shared parity.

### Controlling shared parities

For candidates $U,V$ consider the four output bits. In the
coefficient space $\mathbb F_2^4$, span the vectors whose linear
combination of the four forms has weight at most $t$, **including
combinations giving the zero form**. Denote the dimension by $j$.
Every vector in this span gives weight at most $4t$, by taking a
basis from the defining list. Thus each projection of this span
onto a coefficient pair is injective, since neither candidate
has a nonzero low-weight combination of its own. In particular
$j\le2$.

The number of ordered candidate pairs in stratum $j$ is at most
$2^{(8-2j)r+O(\log^2 r)}$. Choose the $j$ independent coefficient
vectors and their low-weight images. Solving these equations leaves
$4-j$ forms free. On a single draw the joint law differs pointwise
by $O(r^{-4})$ from the law obtained by keeping the distribution
of the $j$ low-weight combinations and filling their fibers
uniformly. Indeed in the sign expansion of the distribution this
removes exactly the coefficients outside the span. There are at
most fifteen removed coefficients and each has magnitude at most
$3^{-t}$.

* **$j=0$.** The contribution to $\mathbb E Y^2$ is at most
  $L^2(9/16+O(r^{-4}))^N=(1+o(1))\lambda^2$.
* **$j=1$, nonzero image.** The one retained nonconstant sign
  has bias at most $1/3$. Its coefficient in the joint pass
  indicator has absolute value $1/16$ since it uses both pairs.
  Thus the joint pass probability per draw is at most
  $7/12+O(r^{-4})$.
* **$j=1$, zero image.** The two candidates share an exact
  parity. On the uniform fiber, first reveal $U$ on all draws.
  If it is good, at least $\gamma N$ times the shared parity
  takes the value it would take at $V=11$. On each of these
  draws one of the two remaining choices for $V$ is forbidden.
  The joint probability of goodness is at most
  $(1+o(1))(3/4)^N 2^{-\gamma N}$. The pointwise approximation
  above is multiplicative on the eight-point fiber and the true
  law is supported there.
* **$j=2$.** In the filled-fiber law write $V=BU+W$, with $B$
  invertible and $U$ uniform independent of $W$. This follows
  from injectivity of both coefficient projections. If $W$
  has a nonzero linear form as a component, no one value of
  $W$ has probability greater than $2/3$. For fixed $W$ the two
  forbidden inputs of $U$ coincide for exactly one value of
  $W$. The pass probability is then $3/4$, otherwise $1/2$.
  Consequently the total is at most $2/3+O(r^{-4})$. When
  $W$ is identically zero and $B$ moves $11$, use $1/2+O(r^{-4})$.
  The remaining $B$ fix $11$ and are exactly identity and swap.
  These duplicates contribute at most $2\lambda$.

All nonduplicate terms with $j>0$ tend to zero in total. For
$j=1$ both $6+c\log_2(7/12)$ and
$6+c(\log_2(3/4)-\gamma)$ are negative. For $j=2$ use
$4+c\log_2(2/3)<0$. This proves

$$
             \operatorname{Var}(Y)\le o(1)\lambda^2+2\lambda+o(1).
$$

### From explanations to failure of every decoder

For a uniform invertible $T$ the induced laws are uniform on
their orbit. Given the data, every compatible law has the same
likelihood $3^{-rN}$. Each good candidate supplies one such law
by replacing the first pair. At most two candidates give the
same law in this construction. Indeed the population argument
above recovers the unordered coordinate pairs of that law up
to swaps, and the unchanged pairs are fixed.

With probability at least $1-2r(2/3)^N$, each true plane has
displayed both of its allowed nonzero moves in projection. In that
case there is just **one** compatible law for the true split.
For any decoder, conditional on the data, the chance of correctly
selecting a split that has just one compatible law is at most
the reciprocal of the number of compatible laws. This statement
allows randomized answers.

Consequently success is at most
$2r(2/3)^N+\Pr(Y<\lambda/2)+4/\lambda$. Chebyshev and the
variance estimate make this arbitrarily small by subtracting a
sufficiently large constant from $cr$. Symmetry lets us use the
same estimates averaged over $T$. Monotonicity in sample count
gives both claims with diverging offsets.

[Finite checks](check_pair_learning.py) enumerate small laws and
the local joint bounds. They do not estimate this asymptotic
constant by fitting data. [The noisy version](pair-noise.md)
also separates access to actual examples from access to averages.

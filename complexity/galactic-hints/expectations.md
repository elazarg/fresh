# How fast can we compute many conditional expectations?

[Earlier survey](NOTES.md) · [Transfers](TRANSFER.md) · [Information needed to choose a test](../structural-complexity/rate-probes.md) · [Checks](tests/check_expectations.py)

The November [OpenAI Fourier preprint](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex)
suggests a specific test for our program. If both the data and the
answer are probabilities, what can be gained by letting intermediate
calculations leave the space of probability distributions?

Let $X$ be a uniform $n$-bit string and let the input be the table of
$N=2^n$ real scores $f(x)$ in $[0,1]$. Output the mean and, for every
nonzero binary mask $a$, both conditional means
$$
                   M_{a,b}=\mathbb E[f(X)\mid a\cdot X=b],
                \qquad b\in\{0,1\}.
$$
The dot product is modulo two. Charge binary linear gates and allow
free fan-out and shared subcomputations. Gates can be required to
take genuine convex combinations, or allowed arbitrary real linear
combinations. These are exact nonuniform circuits. No cost for
constructing coefficients or working to finite precision is included.
Equality on the score cube determines the entire linear map.

## RU17 · Averaging versus signed arithmetic

| Permitted gates | Complexity |
|---|---:|
| Convex combinations | $\Theta(N\log N)$ |
| Arbitrary nonnegative linear combinations | $\Theta(N\log N)$ |
| Arbitrary real linear combinations | $N(\log N)^{1/2+o(1)}$ assuming the Fourier preprint |

The first two bounds and the reduction in the third row are
unconditional. The comparison also scales linearly with the number
of independent tables, even with mixing between tables.

For the averaging upper bound, split on the last input bit. In
each half recursively compute all conditional means over the other
bits. For a nonzero remaining mask the desired mean averages one
conditional mean from each half, switching the selected parity
in the second half if the last mask bit is one. For a zero remaining
mask use the two ordinary means. This costs $O(N)$ extra gates.

For the unrestricted reduction let $H_{a,x}=(-1)^{a\cdot x}$ and
$\mu=\mathbb E f(X)$. For $a\ne0$,
$$
         (Hf)_a/N=(M_{a,0}-M_{a,1})/2,\qquad
         M_{a,b}=\mu+(-1)^b(Hf)_a/N .
$$
The remaining coefficient is $\mu$ after normalization. The two
maps thus differ by $O(N)$ gates in either direction. Apply the
preprint's Theorem 1.1 to the elementary abelian two-group over
the reals. Nonnegative lower bounds follow from RU18.

## RU18 · Where cancellation must occur

For a path from an input to an output, multiply its edge coefficients,
including any final output scaling. Let $p_a$ be $N$ times the maximum
absolute path product ending at either conditional mean for mask $a$,
or the ordinary mean for mask zero. This quantity is unchanged
under any nonzero rescaling of internal gates with compensating
rescalings on outgoing edges.

For **any** subset $S$ of masks in an exact circuit of $s$ gates,
$$
        \sum_{a\in S}\log_2(\sqrt N/p_a)\le s+|S| .
$$
The same inequality holds for subsets of table-mask pairs when
several tables are processed at once.

**Proof.** Apply the first identity of RU17 and scale the outputs
to obtain the unnormalized Walsh rows in $S$ at cost at most
$s+|S|$. The largest absolute product on any path to each row
is at most $p_a$. Normalize each nonzero node by its largest
absolute incoming path product from an input. Input scales are one.
Then each rescaled edge has modulus at most one, since a maximal
path to its source can be extended along this edge. Remove nodes
with no nonzero paths. Normalize final outputs in the same way.

Use [Morgenstern's volume argument](https://www.cs.tau.ac.il/~shpilka/publications/SY10.pdf#page=49).
The largest Euclidean $|S|$-volume of any $|S|$ available coefficient
vectors starts at one. A binary gate increases it by at most a
factor two by multilinearity of the exterior product and the
triangle inequality. The Walsh rows are orthogonal with norm
$\sqrt N$, even on distinct tables. After normalization their
volume is at least $\prod_{a\in S}\sqrt N/p_a$, proving the claim.

With nonnegative paths, any one path contributes at most the
entry it reaches, so $p_a\le2$. Taking all rows proves the lower
bound in RU17. This includes circuits with arbitrarily large individual
positive coefficients.

In a circuit with $s=o(N\log N)$, for each fixed $\delta>0$ all
but $o(N)$ masks have $p_a>N^{1/2-\delta}$. Indeed apply the
inequality just to the exceptions. A path contributing that much
to a conditional mean must be canceled almost completely, since
each final entry is zero or $2/N$. This necessity holds regardless
of which fast circuit is used. The argument is a rescaled
bounded-coefficient lower bound. It says nothing by itself about
floating-point stability or total work to construct the circuit.

## RU19 · How widespread must cancellation be?

RU18 witnesses a large path into almost every output pair. Could
the cost be concentrated on a few inputs per pair? For each output
replace every edge coefficient by its absolute value and evaluate
on the all-ones input. This gives the sum of absolute path products,
which equals one for true averaging. Can $o(N\log N)$ gates keep
the **average** of this quantity bounded by an absolute constant?
One path of size $N^{-1/2-o(1)}$ per row does not rule this out.

[RU27–30](path-concentration.md) show that in any such
speedup, almost every row has absolute path sum at least
$3-o(1)$. At least two units must cancel on a vanishing
fraction of the inputs. Any uniformly bounded moment of
order strictly above one of the normalized endpoint masses
prevents this speedup. The first moment alone remains open.

[RU20–22](negative-gates.md) separate two related resources, the
number of subtractions and whether intermediate values can go below
zero. Their conversions can increase absolute path sums, so the
question above remains open.

## What transfers from the recent results?

* **One direct consequence.** RU17 turns a faster transform into
  a faster algorithm for a whole family of probabilistic queries.
  The distinction is closure under subtraction. A positive final
  map can have a cheaper signed realization. [Subset sums on the
  Boolean lattice](followups/zeta-transfer/README.md) give another
  conditional transfer.
* **One methodological consequence.** The
  [tensor geometry preprint](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)
  constrains all allowed constructions using prices compatible
  with composition. [DT156](../structural-complexity/rate-probes.md#dt156--what-optimal-compression-forces-at-every-probe)
  asks the analogous question for equality in an information
  bound. It produces linear constraints on every adaptive history
  and uses no tensor theorem. Those constraints currently give
  necessity only. Whether locally feasible weights compose to an
  actual protocol is a separate question.
* **One limit on transfer.** The
  [counting algorithm for fixed-width CNF](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026)
  targets explicit clauses. The [two-direction survey](SURVEY.md)
  also covers the independent Anthropic approach. Fast arithmetic
  on a known representation does not give an encoder black-box
  access to unobserved answers. In particular DT155's hard rows
  are easy to handle when their edge descriptions are supplied.
  Its exponential cost concerns the number of necessary experiments.
  The ETH-based comparisons in the [older survey](../complexity-generators/PRIOR-ART.md)
  should be read as historical conditional statements.

These comparisons use the [OpenAI release record](https://github.com/openai/math/blob/main/history.md)
through 12 December 2026. The December arithmetic tensor geometry
work is a further application of the November framework. The
external proofs and Lean artifacts have not been independently
checked here, and no priority claim is intended.

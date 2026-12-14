# How much can a guessing curve identify?

**DT83–84.** Ask for the best probability of recovering the entire
input, for **every prior and every probe budget**. This information
can still miss an arbitrarily large gap for computing a specified
bit. Change the score to exact Shannon information and even budget
one determines the entire menu. The precision of that measurement
matters.

[Checks](check_entropy_menus.py) · [What changes with private rows](private-paths.md) · [Resource guide](../RESOURCES.md)

## Conventions

Use deterministic binary probes on a known finite set of $N$
possible inputs, with free local work. Each input is its own
label. There are no private representations here. A budget of
$t$ means a tree of worst depth at most $t$. A transcript $T$
identifies its leaf. For prior $p$ on input $X$ write

$$
 G_p(T)=\sum_\ell \max_{x:T(x)=\ell}p_x,
 \qquad I_p(X;T)=H_p(T).
$$

The first is the best chance of guessing $X$ from the transcript.
Its negative base-two logarithm is [conditional min-entropy in
the guessing convention](https://arxiv.org/abs/0807.1338).
The second equality uses determinism. Optimize each score over
trees separately for each prior and budget. Public randomization,
with the random seed observed and charged no probes, cannot improve
these average scores. The second score then conditions on the seed.

## DT83 · Guessing an entire input

Take the ordered inputs $0,\ldots,N-1$. As soon as a menu contains
every threshold $[X\le j]$, its optimal guessing probability is

$$
                 \sum_{i=1}^{\min(2^t,N)}p_{(i)}
$$

where the probabilities are sorted decreasingly. A leaf can
credit only one input. Conversely separate the top inputs by
balanced binary search in their **spatial** order and guess each
at its leaf. This proves the formula independently of any other
probes. Even the probability of returning a list of at most $k$
names containing the input has the universal formula with
$k2^t$ in place of $2^t$. Separate consecutive groups of $k$
top inputs.

Give a second menu one extra probe, the low bit of $X$. For
$N=2^m$ it costs one there and $m$ by thresholds alone. Each
leaf of a threshold tree is an interval. Under the uniform
prior even the best depth-$t$ prediction succeeds with probability
at most $1/2+2^t/(2N)$, since each leaf has imbalance at most one.
The same guessing curves coexist with almost useless prediction
of a known bit.

For a prior uniform on **any** subset, thresholds even maximize
Shannon information. The most balanced possible integer leaf
counts maximize entropy by concavity, and consecutive groups
realize them. Thus allowing all subsets is weaker than allowing
general priors.

## DT84 · One exact Shannon experiment per proposed split

A nonconstant binary probe is an unordered split $A,B$ with
$a,b$ elements respectively. Give each element of $A$ mass
$1/(2a)$. Give $b-1$ elements of $B$ mass $1/(2ab)$ apiece,
and give its last element the remaining mass to total $1/2$
on that side.

Only the proposed split is balanced. Indeed, in units of
$1/(2ab)$, one side has atoms of size $b$, the other has
$b-1$ unit atoms and one atom of size $ab-b+1$. A subset
of mass $ab$ must contain all of one side and none of the
other. Every other split differs from half by at least
$1/(2ab)$. Consequently a menu scores one bit in this experiment
exactly when it contains that probe up to complementation.
Constant probes and duplicates are immaterial. Equal exact
one-probe optima at all priors give mutual probe-by-probe
simulation, including inside arbitrary interleaved callers.

### The resolution of a balanced test

The spacing $1/(2ab)$ is best possible among priors balancing
the proposed split, counting the trivial constant partition as
a competitor. Scale each side to mass one. In any order mark
the $a$ proper prefix sums on the first side, including zero,
and similarly the $b$ sums on the second. Put all $ab$ pairwise
differences modulo one on a circle. Two are within $1/(ab)$
around the circle. Their difference modulo one is the difference
of two cyclic segment masses, one per side. For a repeated
prefix index one may take an empty or a full segment. When the
two indices differ on a side the segment is nonempty and proper.

To see why the wrap is harmless, let those masses be $u,v$.
If $|u-v|\le1/(ab)$, exchange the two segments between the
sides to get a competing split. If $|u-v|$ is within $1/(ab)$
of one, the smaller segment or the complement of the larger
has mass at most $1/(ab)$. Move such a nonempty proper piece
alone. At least one side has differing indices. A zero-mass
proper piece also works. For $ab=1$ use the constant partition.
Undoing the scaling proves the claim. The sharp Shannon gap
in this balanced experiment against all other splits is

$$
           1-h_2\!\left(\tfrac12+\tfrac{1}{2ab}\right).
$$

For equal-size sides this is of order $N^{-4}$. This statement
concerns tests designed to give the target one bit. It does
not optimize over unbalanced experiments.

[DT166–169](tilted-entropy.md) allow the optimal prior to
put the target slightly off balance. They give a quantitative
conversion to one-call simulation and two sharpness examples.

## DT87 · Near equality at every prior and budget

Let $N=2^m$ with $m$ even, write inputs as pairs of $m/2$-bit
strings, and take $0<\delta\le1/64$. There are nested menus
B and A, with A adding just their binary inner product. At every
prior and every budget the optimal Shannon scores differ by at most

$$
              h_2(8\delta)+8\delta(m+1).
$$

Both menus have the same optimal guessing and list curves.
For $\delta=m^{-c}$ with any fixed $c>1$ and sufficiently large
$m$, addresses have polynomial length. The inner product still
costs one probe on A and $\Omega(m)$ on B, even for success
$2/3$ on the uniform input. Thus the Shannon discrepancy can be
smaller than any *prescribed* inverse polynomial by choosing the
family accordingly.

### Probes and hard bit

Take $K$ the least power of two at least $\delta^{-10}$.
B has every affine bit of the input over the binary field and
every spatial threshold in ordinary binary order, the latter
with an arbitrary list of up to $R=\lceil2K/\delta^2\rceil$
individual exceptions. This takes $O((R+1)m)$ address bits.

Sum the sign of the inner product times any affine sign over
the cube. Its magnitude is $2^{m/2}$ by summing over the
second half first. The same upper bound holds for the sum
of the inner-product sign over an affine subspace. Expand
its indicator as a product of factors $(1\pm\chi)/2$ for
linear signs $\chi$, with absolute coefficient sum at most one.

Ignoring exceptions, a leaf of depth at most $t$ is an affine
subspace intersected with an interval. An interval is a union
of at most $2m+1$ binary prefix blocks, themselves affine.
Restoring exceptions changes membership on at most $tR$ inputs.
Thus the success of any depth-$t$ tree is at most

$$
 \tfrac12+2^{t-1-m}\big((2m+1)2^{m/2}+tR\big).
$$

This proves the cost claim. Reading the input always suffices.

### Why the Shannon score can be matched

We give the proof since a tempting shortcut fails. Equal-weight
classes can be interleaved in spatial order. Cutting each class
at its own threshold would require a test of class membership.
Instead, first divide the inputs into groups by a few affine
probes. Inside a group only the heavy atoms need special handling.

Fix a prior and $M=2^t\le N$. Larger budgets already recover
everything. Compare with an **unrestricted** entropy-maximizing
assignment to $M$ bins. Any bin of mass above $2/M$ contains
only one positive atom. Otherwise moving its smallest positive
atom to a lightest bin strictly increases entropy by concavity.

Call an atom giant if its mass exceeds $1/(\delta M)$, medium
if between $\delta/M$ and $1/(\delta M)$ inclusive, and small
otherwise. Give each giant a distinct extra symbol, leaving
its old bin empty. The target distribution on the $M$ slots
plus these symbols still has the optimal entropy. Each ordinary
slot now weighs at most $1/(\delta M)$.

Put $k=\min(K,M)$ and $G=M/k$. Group actual inputs by a
uniform random affine map to $\log_2 G$ bits, giving pairwise
independent uniform group assignments. Independently permute
the target slots into groups of exactly $k$. The aim is to
place actual non-giants into slots of their own group. We
bound the expected error. When $G=1$ the following sampling
discrepancies are zero.

**Medium atoms.** Split the medium range into $H\le4/\delta^2$
bands of ratio at most $1+\delta$. For a band containing $n$
atoms, match actual atoms to target occurrences in the same
group as far as possible. The actual count in one group has
variance at most $n/G$. The target count has variance at most
$\delta^{-2}n/G$, since a slot contains at most $\delta^{-2}$
such atoms. Indeed the slot indicators in sampling without
replacement have nonpositive pairwise covariance, and summing
the squared slot counts gives at most $\delta^{-2}n$.

By Cauchy–Schwarz the expected sum of absolute count discrepancies
over groups is at most $\sqrt{G(1+\delta^{-2})n}$. Multiply
by the band's upper weight $w$ and sum over bands. The expected
total unmatched weight on **both** sides is at most

$$
 \sqrt{G(1+\delta^{-2})\,\sum w n\,\sum w}
 \le \sqrt{G(1+\delta^{-2})(1+\delta)H/(\delta M)}
 \le\delta
$$

when $G>1$, using $k=K$. Place unmatched actual atoms anywhere
in their own group. Matched weights cost at most another
$\delta$ in total absolute error, since the ratio is at most
$1+\delta$.

**Small atoms.** Compare the total actual and targeted small
mass in each group. The same variance calculation, now for
weights, gives expected summed absolute discrepancy at most
$\sqrt{G(\delta+1/\delta)/M}\le\delta$ when $G>1$.
In each group scale its targeted small masses to the actual
total, using any allocation for a zero target. This costs
exactly the group discrepancy. Fill these amounts with small
atoms in spatial order, rounding cumulative cuts down to atom
boundaries. Each internal cut moves by at most $\delta/M$,
so summed absolute error increases by at most $2\delta$.
Thus the expected total variation from the target on the
enlarged alphabet, with giants still separate, is at most
$5\delta/2$.

**Realizing the slots.** In each group assign the giants to
distinct uniformly chosen slots if they fit, allowing collisions
on overflow. Decode occupied slots as their giant, and other
slots as themselves. Count all giants in an overflowing group
as decoding errors. Conditional on a given giant's group, the
expected number of other giants there is at most $\delta k$,
so expected giant error is at most $\delta$ by Markov.
A non-giant in a group with $g$ giants has collision probability
at most $g/k$ by the random choice of slots, made after the
non-giant assignment. Pairwise independence gives expected
non-giant error at most $\delta$ as well.

A group with more than $R$ medium and giant atoms may simply
give a constant reply sequence. Conditional on any input's
group, the expected number of these atoms there is at most
$1+k/\delta$, so this sacrifices expected mass at most
$\delta$. In every other group, use the remaining $\log_2 k$
bits to binary search the slots. At each split the small
atoms use one spatial threshold and the medium and giant
atoms use the exception list. Thus these are actual B probes.

Fix choices for which total variation plus decoding error is
at most $8\delta$ by averaging. Couple the enlarged target
with the actual enlarged assignment by matching their common
mass. Hence from the real transcript one can predict a symbol
having the target distribution with error at most $8\delta$.
This coupling compares distributions only. The predicted symbol
need not be the unrestricted tree's answer on the same input.
Giving an error flag and, on error, the target symbol costs
at most $h_2(8\delta)+8\delta\log_2(2M)$ in conditional entropy.
This proves the claimed bound.

### What survives

The information measurements forget **which inputs** share a
transcript. Exact calibration over priors recovers that identity
in DT84. Approximate calibration can reward a completely different
grouping for every prior. A [task-dependent gain](https://homepages.dcc.ufmg.br/~msalvim/publications/2012-CSF.pdf)
can explicitly ask about the missing bit. With private rows,
even matching the cost of every standalone search task can
[fail in an interaction](private-paths.md). The models differ.

# What changes when an observer gets averages or noisy moves?

[Experiment](noisy-registers.md#fc22--sharp-separation-and-learning-from-positive-examples) · [Clean threshold](pair-threshold.md) · [Exact checks](check_pair_learning.py)

Two changes to the hidden-switch experiment have different
consequences. If an observer receives averages of tests on small
groups of moves, there is an unconditional query lower bound even
for perfect equipment. If the observer receives the actual moves
but one known bit is unreliable, an efficient decoder would also
learn parity with noise. The second statement is a reduction.
It supplies no unconditional time lower bound.

## FC35 · A single unreliable bit

As in FC22 the true moves are uniform on an unknown invertible
linear image of $S^r$, $S=\{00,10,01\}$. Suppose a polynomial-time
algorithm recovers the unordered planes with high constant success
from polynomially many independent observations in which **one
known bit** is flipped independently with fixed probability
$0<\eta<1/2$. It would solve search
[learning parity with noise](https://arxiv.org/abs/cs/0010022)
at the same noise rate in polynomial time. It suffices that the
decoder work for the particular changes of coordinates below.

In the parity problem the samples are $(x,y)$, with $x$ uniform
on $n$ bits, $y=s\cdot x+e$, $s$ unknown and $e$ an independent
Bernoulli bit of mean $\eta$. All bit operations below are over
$\mathbb F_2$. Fix any constant $\varepsilon>0$. The construction
uses at most $(1+\varepsilon)n+O_\varepsilon(\log n)$ planes.
The dimension overhead concerns the number of **planes**. Each
plane outputs two bits.

### A shear writes the secret into the split

We first need a known linear map $H$ taking $m$ source pairs
to a string the length of the parity covariate. The next section
constructs it and shows how, by accepting some independent parity
samples and lifting their covariates, we can obtain exactly

$$
        z\text{ uniform on }S^m,\qquad y=s\cdot Hz+e.
$$

We allow padding $s$ by zeros. Append one more source pair $(u,v)$
uniform on $S$, independently. The true change of coordinates is

$$
                  (z,u,v)\longmapsto (z,u+s\cdot Hz,v).
$$

Give the decoder $(z,u+y,v)$. This is precisely the one-bit fault
model. No call to the decoder requires knowing $s$.

The target plane is the last coordinate plane. The other $m$
planes together span the graph of $z\mapsto(s\cdot Hz,0)$ over
the whole $2m$-dimensional input space. From the returned split
discard the target plane, solve for this linear functional and
then solve $s^\top H$ for $s$. The map $H$ has full row rank.
Even knowing the target plane and the grouping of the other
pairs in projection therefore leaves this problem.

**Implication for FC29.** When $v=0$, the bit $u$ is uniform.
Flipping it changes no conditional law. We can equivalently
replace samples only when $v=1$ and $e=1$, a fraction $\eta/3$
in expectation. Under this coupling the replaced observations
are outside the true table, so the total variation distance is
exactly $\eta/3$. For any fixed tolerated replacement fraction
$\alpha>0$, choose $0<\eta<\min(3\alpha,1/2)$. With probability
tending to one the corruptions meet the budget, by concentration.
Thus an efficient worst-case robust decoder at **any** fixed
positive fraction below the FC22 threshold would give a
polynomial-time algorithm for a fixed positive parity noise rate.
This conclusion also holds for a guarantee under arbitrary
distributional error in a ball of radius $\alpha$.

### Lifting uniform inputs exactly

A parity learner ordinarily receives uniform binary covariates.
Simply feeding it coordinates drawn from $S^m$ would change its
input law. The following rejection step keeps both experiments
exact. An attempt uses just one fresh parity example.

Choose $b=\lceil C_\varepsilon\log_2(n+2)\rceil$ and
$\ell=\lceil(1+\varepsilon/2)b\rceil$, with $C_\varepsilon$ large
enough that $2^{b-\ell}\le(n+2)^{-3}$. Pad the covariates with
independent uniform bits to $h=\lceil n/b\rceil$ blocks of $b$
bits and pad the secret with zeros. Use the same $b$ by $2\ell$
binary matrix $F$ on each block of $\ell$ source pairs, so
$H$ is block diagonal and $m=h\ell$. Increasing $C_\varepsilon$
if needed gives the stated plane count for $m+1$.

For a nonzero $b$-bit form $a$, let $w(aF)$ count the pairs
it touches. Choose $F$ with

$$
                   \sum_{a\ne0}3^{-w(aF)}\le2^{b-\ell}.
$$

For a random pair of columns, each nonzero $a$ gives two uniform
bits. Its expected multiplier is $1/4+(3/4)/3=1/2$. The bound
follows by averaging. To construct the matrix, successively
choose the column pair minimizing the current sum. Each choice
at least halves it, and enumerating $2^{2b}$ pairs and $2^b-1$
forms is polynomial in $n$ for fixed $\varepsilon$.

By sign expansion and the bias formula of FC22, every output
probability of $F$ on $S^\ell$ lies between
$2^{-b}(1-2^{b-\ell})$ and $2^{-b}(1+2^{b-\ell})$. In particular
every output occurs. Write $P(x)$ for the resulting product law
of $Hz$. Its density relative to the uniform covariate law is
at most $(1+(n+2)^{-3})^h<2$.

Accept a padded parity example with probability $2^{bh}P(x)/2$.
Acceptance has probability $1/2$ and preserves independence of
the noise. On acceptance, draw $z$ uniformly in the fiber of
$x$ inside $S^m$. Both the probabilities and the draws use
enumeration of $3^\ell$ words per block, which is polynomial.
This produces the asserted joint law. All finite counts have
polynomial bit length. Independent repetitions provide the
decoder's samples. A fixed large multiple of the required sample
count suffices with high probability, or truncate with polynomial
slack to cover exact rational sampling with fair coins.

This is a learning reduction. No claim about the security of a
particular system follows. It leaves polynomial time on linearly
many **clean** samples open.

## FC36 · Averages can hide the entire split

Here we change only the observation rule, leaving the samples
clean. A query may choose **any** function of $t$ independent
observations with range $[-1,1]$. The answer can be any number
within $\tau$ of its true expectation. Queries may be adaptive.
There is no bound on work to choose or evaluate a function.
Estimates supplied at different queries need only obey the
tolerance. This is the statistical query model with groups of
$t$ samples. For background compare the
[multiple-example queries of Blum, Kalai and Wasserman](https://arxiv.org/abs/cs/0010022).

**Claim.** For any fixed $0<\delta<1$, if $t\le(1-\delta)r$ and
$\tau$ is inverse polynomial in $r$, exponentially many queries
are necessary for constant worst-case success. At $t=cr+O(1)$,
$c=4/\log_2(4/3)$, polynomially many queries with tolerance $1/4$
suffice, using unbounded internal computation. Thus the useful
group size is linear, with its sharp constant open.

**Why small groups fail.** Randomize the hidden invertible map
$T$ uniformly. For a query $f$ let $m_f$ be its average on a
uniform ordered linearly independent $t$-tuple in the ambient
space. Draw two independent lists $X,Y$ of $t$ source moves each
from $S^r$. If the $2t$ vectors together are independent, their
images under random $T$ form a uniform ordered independent list,
also called a frame.

We first bound the probability of linear dependence by
$2^{-\Omega_\delta(r)}$. For a specific sum of $j>0$ source
moves the probability of vanishing is

$$
              \left(\frac{1+2(1/3)^j+(-1/3)^j}{4}\right)^r .
$$

This follows from the three nontrivial signs of a single pair.
For any fixed bounded range of $j$ each probability is at most
$3^{-r}$ and there are polynomially many sums. Beyond a sufficiently
large constant depending on $\delta$ the base is at most
$2^{-2+\delta}$. There are at most $2^{2t}$ sums. The same
exponential estimate holds for uniform ambient vectors by
a union bound with probability $2^{-2r}$ per nonempty sum.

Two independently sampled uniform $t$-frames therefore
already form a joint independent list except with exponentially
small probability. Conditioning them on that joint independence
gives the uniform $2t$-frame. In particular

$$
 \mathbb E_T\left(\mathbb E_X f(TX)-m_f\right)^2
 =\mathbb E_{T,X,Y}[(f(TX)-m_f)(f(TY)-m_f)]
 \le 2^{-\Omega_\delta(r)}.
$$

Indeed the two centered factors have product mean zero for
independent frames and absolute product at most four on all lists.
Consequently the fixed reply $m_f$ is valid except for a fraction
at most $2^{-\Omega_\delta(r)}/\tau^2$ of hidden maps.

Fix the algorithm's coins and follow the path always receiving
these fixed replies. A union bound over that path works even with
adaptation. A valid oracle can give the fixed reply when allowed
and the true mean otherwise. Unless some fixed reply fails, the
output is independent of the unknown map along this path. Its
chance of guessing the random split is at most the reciprocal
of the number of plane decompositions, plus the path failure
probability. Average over the coins to obtain the lower bound.

**Why larger groups work.** By [FC34](pair-threshold.md), at
$cr+C$ clean samples the exhaustive decoder has success above
$7/8$ for large enough constant $C$. Encode its answer canonically
in $O(r^2)$ bits, for example by sorting the three nonzero vectors
of each plane and then the planes. Ask for each output bit as a
sign on a fresh group of that size. Every expectation has the
correct sign with absolute value at least $3/4$. All the answers
decode correctly despite the tolerance.

The observation rule matters even with **no** restriction on
local computation. Polynomial time on raw clean examples is
possible by [FC23](noisy-registers.md#fc23--polynomial-time-with-clean-samples).
An observer seeing only accurately estimated averages of small
groups can miss the wiring entirely. The [finite checks](check_pair_learning.py)
verify local sign and lifting identities. They do not establish
computational hardness.

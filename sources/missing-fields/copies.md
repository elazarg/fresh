# How many independent copies does a new observable require?

Two familiar operations on a Markov chain are to run independent copies and to observe a coarser state that still evolves autonomously. What can become observable if we take copies **before** looking for a quotient?

Let $a(P)$ be the least $k\ge1$ such that $P^{\otimes k}$ has a nonconstant deterministic binary readout whose next-output distribution depends only on the current output, for every starting configuration. Use infinity if no such $k$ exists. No transition probabilities or balance are prescribed for the readout. Copies update in parallel. This is strong lumpability, with the number of copies now the resource.

**Theorem.** For any prime $p\ge5$, on $\mathbb Z/p$ take
$$P(x,x)=2/3,\qquad P(x,x+1)=1/3.$$
Then
$$
 a(P)=p-1,\qquad a(PP^{\mathsf T})=(p-1)/2.
$$
Both assertions persist if the specified transition matrix is mixed with any amount less than one of the uniform reset matrix. So strictly positive rational chains and even reversible ones have arbitrarily late first appearances. These thresholds are maximal among translation-invariant walks on the same prime cycle, respectively unrestricted and symmetric.

At the first possible copy count **every** such binary readout under uniform inputs is independent of every proper subset of the input coordinates. Yet its time series can retain memory.

## Why every smaller number fails

Write $\zeta=\exp(2\pi i/p)$. The eigenvalues on additive characters indexed by $b$ are
$$
 \lambda_b=(2+\zeta^b)/3,\qquad
 \nu_b=\lambda_b\lambda_{-b}
$$
for the two chains. The zero index gives 1. Reset multiplies all other eigenvalues by the same nonzero factor.

A binary indicator $f$ is an exact readout precisely when $P^{\otimes k} f=\alpha+\beta f$ for some constants. The uniform distribution is stationary, so $f-\mathbb E f$ is an eigenfunction. Its Fourier support is closed under simultaneous multiplication of every index by any $u\in(\mathbb Z/p)^*$: the coefficients are sums of powers of $\zeta$ with rational weights and the automorphism $\zeta\mapsto\zeta^u$ preserves nonvanishing. Here rationality is required of the observable, not of the noise parameters.

Choose a nonzero support vector $(b_1,\ldots,b_k)$ and let $m_b$ count its entries equal to $b\ne0$. Its product eigenvalue must be the same after every such multiplication. Cancelling denominators and any reset factors gives, with $t_b=2+\zeta^b$,
$$
 \prod_{b\ne0} t_b^{m_b}=\prod_{b\ne0}t_{ub}^{m_b}
$$
for $P$. For the reversible chain replace $m_b$ by $m_b+m_{-b}$.

**An elementary separation of factors.** Choose any prime $\ell$ dividing
$$\Phi_p(-2)=(2^p+1)/3>1.$$
It cannot be 3 since $\Phi_p(-2)\equiv p\bmod 3$. Thus $-2$ has order exactly $p$ modulo $\ell$. For any designated $b\ne0$ reduce $\mathbb Z[\zeta]$ to $\mathbb F_\ell$ by sending $\zeta$ to $(-2)^{b^{-1}\bmod p}$. The image is a primitive $p$th root, so this is well defined. It kills $t_b$ and none of the other factors. Cancel equal factors first in the displayed product equality. Any remaining factor on one side now gives a contradiction by choosing its reduction. Hence exponents agree individually.

The multiplicative group acts transitively on nonzero indices. For $P$ every nonzero residue occurs equally often, forcing at least $p-1$ nonzero coordinates. For the reversible walk the count in each unsigned pair is constant, forcing at least $(p-1)/2$. At equality all nonconstant Fourier terms involve **every** coordinate. Averaging over just one coordinate annihilates them all, which proves the independence claim.

## Why these bounds suffice

Take weights $b_i$ listing all nonzero residues, or one per pair $\{b,-b\}$ in the symmetric case. Output one exactly when
$$\sum_i b_i x_i=0\bmod p.$$
Every nonconstant Fourier term is a nonzero scalar multiple of this weight vector. The corresponding eigenvalues agree by permutation of the factors, using symmetry in the second case. This argument gives the upper bounds for *every* walk in the indicated classes. For the specified two walks before reset the common eigenvalue in both constructions is
$$\beta=\prod_{b=1}^{p-1}\lambda_b=(2^p+1)/3^p.$$
The next-output probability is $(1-\beta)/p+\beta f$. For $p=5$ it equals $14/81$ when off and $25/81$ when on. The readout is neither a constant nor a sequence of independent coin flips.

## The opposite extreme is typical

For $n\ge3$, almost every positive stochastic matrix in the ordinary row-simplex volume has $a(P)=\infty$. Here is a polynomial argument. For fixed $k$ and nonconstant binary $f$, lumpability is a finite system of polynomial equalities in entries of $P$. If it has positive-measure solution set it holds identically. In particular use the chain that retains its input with probability $1/2$ and otherwise resamples from any strictly positive law $\pi$. In the orthogonal product expansion with respect to $\pi^{\otimes k}$, terms with $j$ centered coordinates have eigenvalue $2^{-j}$. Thus for each $\pi$ all nonconstant terms have one common degree.

If degree one ever occurs then $f$ is a sum of separate functions of coordinates plus a constant. Two nonconstant summands would give at least three output values by varying those coordinates, so $f$ is a one-coordinate partition. This cannot be lumpable for every $P$ since some output class contains at least two states whose transition probabilities into the other class can differ. Otherwise every single-coordinate conditional expectation equals the mean for all positive $\pi$. Differentiating $\mathbb E_{\pi^{\otimes k}} f$ along any zero-sum direction now gives zero by expanding one factor at a time. The mean is constant throughout the simplex, and at a vertex it is zero or one, forcing $f$ constant. This contradiction rules out positive measure. Take the countable union over all powers and colorings.

**Follow-up.** [Eight invertible states](../../observation/emergent-observability/eight.md) realize every positive threshold with persistent output. [Three-state classifiers, a singular family and the memory-floor decision procedure](../../observation/emergent-observability/NOTES.md) address parts of the questions below. [Current status](../../research/README.md)

## Scope and next tests

[Strong lumpability](https://pmc.ncbi.nlm.nih.gov/articles/PMC7971158/), [composition chains](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2354F695F0497E28F6E6203CAA365730/S0001867800003220a.pdf/composition_markov_chains_of_multinomial_type.pdf) and [perfect colorings](https://www.sciencedirect.com/science/article/pii/S0012365X11005644) supply nearby established questions. Counting occupancies is an immediate many-valued quotient of independent copies. Here the observable has exactly two values and we minimize over all choices of it. Allowing fresh private randomization at every read would give a trivial fair coin from one copy.

* Is finiteness of $a(P)$ decidable for rational input matrices? The generic argument is silent on individual rational inputs.
* **Resolved for the unrestricted binary question.** [A five-state reversible family](../../observation/emergent-observability/fixed-size.md) realizes every finite threshold at fixed spectrum. The original question was as follows. For reversible chains on $n$ states, how large can a **finite** $a(P)$ be? Is there a bound in terms of $n$ even without transitivity?
* How many copies buy an approximately autonomous readout with a specified lower bound on temporal correlation and on stationary mass? The example has exponentially small memory at onset, making exact and experimentally useful emergence different problems.

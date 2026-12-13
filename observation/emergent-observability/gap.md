# How much memory can a first observation retain?

[Program](../../research/README.md) · [Eight-state construction](eight.md) · [Exact tuning](lib/persistent.py) · [Checks](tests/check_gap.py)

Let $0<\eta<1$. Consider chains whose most different rows have total variation distance at most $\eta$. If a deterministic binary readout $f$ of $k$ simultaneous independent copies satisfies
$$P^{\otimes k}f=\alpha+\beta f,$$
call $|\beta|$ its memory. At stationarity, when both outputs occur, this is the absolute lag-one correlation. At first appearance no smaller positive number of copies has a qualifying readout.

## A sharp bound when all inputs interact

The degree $d$ of $f$ is the largest order of a nonvanishing rectangular difference, equivalently the maximum number of coordinates used by a term of its orthogonal product expansion. By the [contrast inequality](NOTES.md#memory-floor),
$$|\beta|\le\eta^d.$$
Thus if $d=k$, the upper bound is $\eta^k$. This applies in particular when the bit is independent of every proper subset of the inputs under the uniform product measure. Simply depending on every coordinate does not imply degree $k$.

**Theorem.** For each $k\ge1$ the supremum of the memory of a first observation of degree $k$ at $k$ copies is exactly $\eta^k$. Strictly positive symmetric invertible rational chains on eight states suffice to approach this supremum. Every first observation in the examples is independent of every proper subset of the inputs. The proof does not require that the copy order be irrelevant.

**Proof.** Use the [eight-state basis](eight.md#turn-the-integers-into-a-markov-chain) with parameter $m=k$. Keep the same five local integer costs $0,1,-1,-2,k$ and the same readout. Choose any desired relative loss $0<\epsilon<1$. Pick an odd-over-odd rational $c$ with
$$\eta(1-\epsilon/(2k))<c<\eta.$$
Let $p,r$ be successive sufficiently large odd primes with $p$ larger than the numerator and denominator of $c$. Set the eigenvalues of $z,w$ to $c(p-2)/p$ and $c(r-2)/r$. Use eigenvalue $c q^j$ for local cost $j$, where $q=1-2^{-l}$ for a sufficiently large positive integer $l$.

All centered eigenvalues can be made arbitrarily close to $c$. In particular make their distances from $c$ at most
$$\Delta=\min((\eta-c)/4,(1-c)/16).$$
The resulting matrix differs from $cI+(1-c)J/8$ by a matrix of operator norm at most $\Delta$. It is strictly positive by the entrywise bound. For any pair of rows, the change in their difference has Euclidean norm at most $\sqrt2\Delta$ and hence total variation norm at most $2\Delta$ by Cauchy–Schwarz. The new contraction coefficient is at most $c+2\Delta<\eta$.

All the [lower-bound arguments](eight.md#why-every-smaller-power-fails) survive. Specifically a product eigenvalue has the form
$$c^{a+b+d}(1-2/p)^a(1-2/r)^b q^D.$$
The exponent of two first determines the total cost $D$. Remove that factor. The exponent of $r$ then determines $b$, and after removing its factor the exponent of $p$ determines $a$. Finally $0<c<1$ determines $d$. The prime reductions on the eigenvectors and the squared-coefficient argument are unchanged. Hence the first appearance is still $k$, and all first observations use every slot in every term.

The constructed memory is $c^k q^{k\bmod2}$. Taking $q>1-\epsilon/2$ and using Bernoulli's inequality gives
$$
 |\beta|>(1-\epsilon)\eta^k.
$$
This proves the supremum. For an irrational cap one may first choose a slightly smaller rational cap. The implementation accepts exact rational inputs.

## An exponential upper bound when copy order is irrelevant

**Theorem.** Suppose the readout is invariant under every permutation of its $k$ inputs. For any finite alphabet,
$$
 |\beta| \le \eta^{\,k-\Delta_k},\qquad
 \Delta_k=\max_{1\le l\le k}\big(l-b(l)\big),
$$
where $b(l)$ is the minimum real multilinear degree of a nonconstant symmetric Boolean function of $l$ bits. In particular $\Delta_k=o(k)$. No symmetry assumption on $P$ is needed.

**Transfer to two letters.** The key is to retain the degree *deficit* when restricting to two letters. Let $d$ be the degree of $f$. On commuting indeterminates indexed by the alphabet form
$$
 F(X)=\sum_{w} f(w)\prod_{i=1}^k X_{w_i},\qquad L(X)=\sum_a X_a .
$$
Each term of the product expansion of $f$ omits at least $k-d$ slots. Summing over those free slots shows $L^{k-d}$ divides $F$. Complementation preserves this divisibility.

If some pair of letters gives a nonconstant restriction, set all other variables to zero and take $t=0$. Otherwise all two-letter restrictions have the same constant value since they agree on shared vertices. Complement if necessary to make it zero. Pick an accepted word with the fewest distinct letters and set to zero the variables outside its alphabet. Every accepted word remaining must use every letter of that alphabet.

Pick two of the remaining letters $a,b$. Minimize the number $t$ of positions outside this pair among the remaining accepted words. Choose a minimizing multiset of outside letters and extract the coefficient of exactly this outside monomial in $F$. Since the lowest degree in the outside variables of $L$ is zero with leading part $X_a+X_b$, the quotient $F/L^{k-d}$ also has lowest outside degree $t$. The extracted coefficient is therefore divisible by $(X_a+X_b)^{k-d}$.

Up to the positive integer counting placements of the fixed outside letters, the extracted polynomial is
$$
 \sum_{i=0}^{l}\binom li h(i)X_a^i X_b^{l-i},\qquad l=k-t ,
$$
where $h$ is the symmetric Boolean restriction on the remaining positions. In the second case both endpoints of $h$ vanish, since either endpoint omits a necessary letter, and at least one interior value is one. Thus $h$ is nonconstant in both cases.

Substitute $X_a=x,X_b=1-x$. Divisibility bounds the resulting degree by $l-(k-d)$. This polynomial is the expectation of $h$ on independent Bernoulli inputs of parameter $x$. Its degree is exactly the real multilinear degree of $h$, since by symmetry all multilinear coefficients of a given order agree. Hence $k-d\le l-b(l)\le\Delta_k$, proving the transfer.

**Explicit estimates.** Let $p$ be the largest prime at most $l+1$. The classical prime-gap argument gives $b(l)\ge p-1$. Indeed take a nonconstant symmetric restriction on $p-1$ positions by fixing the rest so that a change in the sequence $h(0),\dots,h(l)$ stays in range. If its degree were below $p-1$, the alternating binomial sum would vanish. Modulo $p$ all its signed binomial coefficients agree, so the sum of its $p$ binary values would be divisible by $p$. That would make the sequence constant. The prime number theorem gives $\Delta_k=o(k)$ using this bound alone.

The [November 2026 preprint by Sun and Wang](https://arxiv.org/abs/2611.26446) gives a stronger binary estimate. Applying it here yields $\Delta_k=O(k^{1/3}(\log k)^{2/3})$. The reduction above and the elementary prime bound are independent of that refinement.

**Blocks.** If $f$ is invariant under permutations within a block of $l$ positions and actually depends on that block, fix the other positions to keep a nonconstant restriction. The whole degree is at least $l-\Delta_l$. In particular a first observation with a bounded number of interchangeable blocks has exponentially small memory, using its largest block. First appearance ensures that no input is unused.

## What remains open

The sharp construction uses copy order to allocate costs. The permutation-invariant result is an upper bound, with no claim of matching examples in that subclass. For general first observations of degree much smaller than the number of inputs, the exponential upper bound remains open. A counterexample would require first observations of sublinear degree and no interchangeable block of linear size.

Run `.venv/bin/python -B observation/emergent-observability/tests/check_gap.py`. The tests contract tuned chains on all starting words at small thresholds, check larger matrices and compare degree deficits by enumeration. The proofs await independent review.

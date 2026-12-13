# Local and global costs of bilinear algorithms

Take an integer bilinear map. Over a field $K$ the fewest products of an input-linear form on the left by one on the right, with free linear recombination, is its tensor rank $r_K$. Define its arithmetic gap by
$$
 g(T)=r_{\mathbb Q}(T)-\max_{v} r_{\mathbb Q_v}(T)
$$
including $\mathbb R$ among the completions. Can the map require more products over the rationals than its worst local cost suggests? How big can the gap be in each format? Which natural algebras pay it?

**An inherited construction.** There are integer three-way tensors of dimensions $O(m)$ in each direction with gap at least $m$. The main work is already in [Shitov, Corollary 12 and §5](https://arxiv.org/pdf/1611.01559#page=8), using the matrix completion reduction of Derksen. The following argument spells out the consequence and avoids presuming tensor rank is additive on direct sums.

The polynomial
$$
 (x^2-13)(x^2-17)(x^2-221)
$$
has no rational root and has a root over every completion. At an odd prime other than 13 and 17 at least one of those three units is a square modulo the prime by multiplicativity of the quadratic character. Lift the simple root. At 13 use $17\equiv 2^2$, at 17 use $13\equiv8^2$, at 2 use $17\equiv1\bmod 8$ (one can lift an odd square root modulo $2^k$ by optionally adding $2^{k-1}$ for $k\ge3$). The real case is immediate.

Shitov's reduction gives **one** partial integer matrix $B$ whose minimum completion rank is three when the polynomial has a root and is at least four otherwise. Its specified identity minor ensures the lower bound three. Write $b$ for its number of holes. Make a partial matrix $M$ of $m$ diagonal copies of $B$, specifying all other entries as zero. Its minimum completion rank over any field of characteristic zero is $m$ times the original one.

Use one slice for $M$ with holes zeroed and one matrix-unit slice per hole. If there are $h=mb$ holes the resulting tensor has rank exactly
$$h+\min\{\operatorname{rank}(A): A\text{ completes }M\}.$$
Indeed a decomposition of $A$ and the $h$ matrix units span the slices, giving the upper bound. Conversely in any length-$r$ tensor decomposition, the coefficient rows for the $h$ unit slices are independent because the slices are. Select $h$ pivot columns. Subtract a combination of the unit slices from the zero-filled slice to cancel all $h$ pivot coordinates. This is a completion spanned by at most $r-h$ rank-one matrices. Thus the local cost is $m(b+3)$ and the rational cost at least $m(b+4)$.

**A second scale.** The exponential rate of ranks of powers of a fixed rational tensor is the same at every completion. For each fixed power $T^{\otimes k}$, existence of a length-$r$ decomposition over a completion implies existence over $\overline{\mathbb Q}$ by the weak Nullstellensatz applied to the coefficient equations. Those finitely many coefficients belong to a number field $L$. Repeat the decomposition $s$ times and project the answer linearly from $L$ to $\mathbb Q$ fixing 1. Each product over $L$ costs at most $[L:\mathbb Q]^2$ rational products on rational inputs. Take $(ks)$th roots as $s\to\infty$, then the infimum over $k$, using submultiplicativity. Scalar extension gives the other inequality. This is ordinary descent of asymptotic rank.

**What is left after these two reductions?** For one fixed tensor, is the ratio between rational rank and worst local rank of its $k$th power bounded independently of $k$? The number field above can depend on $k$. Another test is whether the gap can grow for multiplication tensors of number fields, whose algebra structure rules out the free use of partial matrices. The elementary obstruction alone is weak evidence of a new field. Quantitative descent under composition is the more discriminating problem.

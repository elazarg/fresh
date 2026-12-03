# Finite witness periods: uniform realization and a parity obstruction

Let the witness update replace $d(x,y)$ by the total weight of observers $z$ with $d(x,z)\ne d(y,z)$. Weights are positive. Unit weights give the integer count. Normalizing all weights to sum to one rescales the periodic metrics by a common factor and keeps their periods.

## Any finite weighted clock lifts to a uniform isometry clock

**Theorem.** If a finite space with positive real observer weights has a periodic labelled orbit of least period $P$, there is a finite space with unit observer weights whose least period up to isometry is $P$. The construction simulates every tick by the full integer update.

Take the periodic orbit $d_0,\ldots,d_{P-1}$, with indices modulo $P$. For each $t,x,y$, let $L_{t,xy}(u)$ be the sum of the variable weights $u_z$ over the observers that distinguish $x$ from $y$ in $d_{t-1}$. Include the zero diagonal forms. At the given weights, these forms give $d_t$. Impose every equality and strict inequality between their values at the given weights, including comparisons across phases. The comparisons give a homogeneous system of linear equalities and strict inequalities in the weights.

For an $n$-point orbit, this system has a positive integer solution with every weight at most $n^{n/2}$. To see this, orient each strict comparison as a positive difference and include positivity of every coordinate. Scale the original weight vector until all these positive linear expressions are at least one, then impose the lower bound one on each of them. Minimize the sum of the weights on the resulting nonempty polyhedron. An optimum occurs at a vertex because the nonempty objective sublevel sets are compact. Take $n$ independent active constraints there, giving a square system $Au=b$ with entries of $A$ in $\{-1,0,1\}$ and entries of $b$ in $\{0,1\}$. Let $A_i$ be $A$ with its $i$th column replaced by $b$. By Cramer's rule, scaling the vertex by $|\det A|$ gives integers $m_i=|\det A_i|$ since every coordinate is positive. This scaling preserves the original homogeneous comparisons. Every column of $A_i$ has Euclidean norm at most $\sqrt n$, so Hadamard's inequality gives $1\le m_i\le n^{n/2}$.

At the new integer weights, the matrices of these linear forms evolve in the same cyclic order. The comparisons within each phase preserve all observer decisions. Hence each matrix is the weighted Hamming update of its predecessor and is a metric. The comparisons across phases preserve the labelled first return. They also preserve the first return up to isometry of the underlying metrics, since each candidate permutation can be tested by these comparisons. Call the resulting quotient orbit $b_t$. In every phase $b_t(i,j)\ge m_i+m_j$ for $i\ne j$, by the endpoint observers.

For $n$ quotient vertices, take $B=2n+2$. Replace vertex $i$, indexed from 1 to $n$, by a fiber of $2Bm_i$ points, partitioned into $2m_i$ blocks of size $B$. Each block has the following stationary metric. Split it into equilateral parts of sizes $i$ and $B-i$, with distance 2 within each part and distance $B$ across. Two targets in the same part are distinguished just by their endpoints. Two in opposite parts are distinguished by all $B$ observers. The two part sizes are recoverable from the metric, and $i<B/2$ makes the block type identify $i$.

Set distances between blocks in one fiber to $2B$. Set distances between fibers $i$ and $j$ at time $t$ to $2B\,b_t(i,j)$, which is at least $4B$. These are metrics by the quotient triangle inequality and the strict gaps between the levels.

In a block, observers outside it give equal readings to an internal pair, so the block stays stationary. For targets in different blocks of one fiber, the observers in the two blocks distinguish them and all others agree, giving $2B$. For two targets in different fibers, the target fibers always distinguish them by the strict gap. Elsewhere each fiber votes exactly as its quotient vertex does, with multiplicity $2Bm_i$. This proves the claimed update, including the exact integer distances.

Distances at most $2B$ recover the fibers, and distances at most $B$ recover the blocks inside them. The block types identify every fiber under any isometry between phases. Thus an isometry return forces a labelled quotient return. At time $P$ the lifted matrix itself returns. The least labelled period and the least isometry period of the lift are both $P$.

Consequently, an unrestricted bound on periods is equivalent in the following settings: finite with positive real weights and labelled return, finite with unit weights and labelled return, and finite with unit weights and isometry return. The same boundedness question for finite weighted spaces up to measure-preserving isometry is equivalent as well. The lift uses exactly $2B\sum_{i=1}^n m_i$ uniform observers. Since $B=2n+2$ and $\sum_i m_i\le n^{1+n/2}$, this is at most $4(n+1)n^{1+n/2}$. Joins with stationary cross distances take least common multiples of periods, so joins of any fixed list of clocks cannot by themselves give unbounded periods.

## The single doubling orbit on a Mersenne group leaves the two-color rule

Let $s\ge7$ be odd, $N=2^s-1$, and work on $\mathbb Z/N$. Write $H=\{\pm2^j:0\le j<s\}$. Give a symmetric set $S\subseteq H$ one off-diagonal color and its complement the other. For $g\ne0$, put
$$
q(g)=\#\{(x,y)\in S^2:x+y=g\}+\mathbf1_S(g).
$$
The updated distance is $2(|S|+1-q(g))$. The parity of $q$ is the indicator of $S\triangle 2S$.

**Proposition.** If $S$ contains at least two shells $\{\pm2^j\}$, the updated row has at least three distinct off-diagonal distances. Starting with one shell gives two colors for one tick, then at least three after the next tick.

Use the $s$-bit representative of a residue in $[0,N-1]$. Two distinct positive powers sum to a word of weight two. Their negatives sum to a word of weight $s-2$, because negating a nonzero residue complements all its bits. A difference of powers is a cyclic rotation of a word with a single run of ones, since $2^a-2^b$ for $a>b$ has ones from positions $b$ through $a-1$, and negation complements this run. Repeated summands double to another signed power. Therefore $g=1+2^2+2^4$ lies outside both $H$ and $H+H$, and $q(g)=0$.

Suppose first that $S$ is a proper subset of $H$ and contains at least two shells. Doubling is transitive on the shells, so $S\triangle 2S$ is nonempty. Hence some value of $q$ is odd. The sum $h$ of two distinct positive powers from $S$ has weight two and lies outside $H$. It has at least two representations from $S$ by reversing the two summands, so $q(h)>0$. Since $S$ and $2S$ both lie in $H$, $q(h)$ is even. These give three different values.

For $S=H$, $q(1)\ge4$ by the representations $(2,-1)$, $(-1,2)$, $(2^{s-1},2^{s-1})$ and the indicator. At $h=1+2^3$, the weight-two word has two separated bits. It cannot arise from a difference of powers, two negative powers, or repeated summands. Its two ordered positive representations give $q(h)=2$, again yielding three values with the zero above.

For a singleton shell $S=\{\pm a\}$, the positive values of $q$ are all 1, occurring on $\{\pm a,\pm2a\}$. This is the two-shell state just covered. Renaming the two colors does not change the update.

Thus the unbounded additive parity orbits in [long-clock.tex](long-clock.tex) do not lift by keeping one integer distance per parity class along those same shell masks. In particular the starting mask $1+t$ already splits an integer color class at its first tick. The argument still permits full-metric orbits with additional colors, or exact two-color clocks on other families.

## Remaining gap

Neither construction produces periods $P$ tending to infinity. The reduction means a finite weighted or labelled construction would suffice to settle the uniform isometry question. The shell obstruction concerns the stated finite family, while the spatial magnification identity of [witnesses.tex](witnesses.tex) concerns an infinite space and yields no finite cyclic time shift.

# Two twist menus indistinguishable by every single-sheet experiment

Two explicit, noncongruent 54-sheet menus on the 154-point circle grid have identical full rooted folded-distance histograms under one bijection of sheets. By the [single-sheet form calculation](welded-circles-lengthening.md), their ordinary spectra agree whenever corresponding single sheets are lengthened by the same amount, at every height. Their periodic lifts are also nonisometric and have identical unoriented pointwise distance distributions for every number of neighbors. This gives a counterexample to the $h=1$ case of Widdowson and Kurlin's Conjecture 3.5. [Widdowson and Kurlin, *Higher-order, generically complete, continuous, and polynomial-time invariants of crystalline materials*](https://doi.org/10.1007/s40314-026-03905-z)

## The menus and one common matching

The [higher-dimensional construction](all-dimensional-pdd.md) supplies fixed full-rank pairs for all remaining dimensions, including equality of all the higher-order measurements required in each dimension.

Use the Chinese remainder identification
$$
\mathbb Z/154\mathbb Z\simeq
\mathbb Z/2\mathbb Z\times\mathbb Z/7\mathbb Z\times\mathbb Z/11\mathbb Z.
$$
A grid position $t$ is the angle $2\pi t/154$. Distances below are physical grid distances folded into $[0,77]$. Let $A=\{0,1,3\}\subset\mathbb Z/7\mathbb Z$ and $B=\{0,1,3\}\subset\mathbb Z/11\mathbb Z$. In the first menu $P$, put a point at $(0,i,j)$ exactly when $i\in A$ and at $(1,i,j)$ exactly when $j\in B$. The second menu $Q$ uses $-A$ in the first layer and the same $B$ in the second. The layers have 33 and 21 points respectively. There are no repeated twists.

The bijection $\varphi:P\to Q$ is $(\ell,i,j)\mapsto(\ell,-i,j)$, or $t\mapsto111t\pmod{154}$. For a root $x=(\ell,i,j)$ and a nonzero, non-antipodal folded distance $d$, write the grid step $d$ as $(e,u,v)$. The two potential neighbors $x+d,x-d$ lie in the same parity layer $\ell+e$, since $e=-e$ in $\mathbb Z/2\mathbb Z$. If this is layer zero, their count in $P$ is $\mathbf1_A(i+u)+\mathbf1_A(i-u)$. At $\varphi(x)$ in $Q$ their count is $\mathbf1_{-A}(-i+u)+\mathbf1_{-A}(-i-u)$, which is the same sum with terms exchanged. If the target layer is one, both menus give $\mathbf1_B(j+v)+\mathbf1_B(j-v)$. At $d=77$ the two potential neighbors coincide, so the same equality gives the single antipodal count after division by two. At $d=0$ both rows include their root once. Thus every rooted row agrees under $\varphi$.

Summing the rooted rows also gives homometry. For each Fourier mode the real part of the rooted Fourier sum is the cosine transform of that row, and the squared total Fourier magnitude is the sum of those transforms over all roots. The [single-sheet form calculation](welded-circles-lengthening.md) applies with $k=54$ and matches the whole mode form for each marked sheet. This supplies equality of the ordinary spectra for the paired single-sheet experiments, including coincident spectral contributions from different modes.

## Noncongruence

Any circle isometry carrying one nonempty grid menu to the other is a grid translation followed by a possible global reflection. In Chinese remainder coordinates it has the form
$$
(\ell,i,j)\longmapsto(\ell+e,\ s i+a,\ s j+b),\qquad s\in\{1,-1\}.
$$
The parity layers have different populations, so $e=0$. If $s=1$, layer zero would require $A+a=-A$. If $s=-1$, layer one would require $-B+b=B$. Neither is possible. The cyclic gap triples of $A$ and $B$ are respectively $(1,2,4)$ and $(1,2,8)$. Translation preserves the cyclic gap word up to cyclic shift, while reflection reverses it. A triple with distinct entries cannot be a cyclic shift of its reversal.

Any two distinct odd primes $p,q\ge7$ give the same construction on $\mathbb Z/(2pq)\mathbb Z$. Use the same three residues in the $p$- and $q$-coordinates. The layer sizes $3q$ and $3p$ are unequal, and the cyclic gaps $(1,2,p-3)$ and $(1,2,q-3)$ each have distinct entries.

## One pair experiment separates the menus

The first Fourier sums of both menus vanish. In the first layer the unrestricted $\mathbb Z/11\mathbb Z$ coordinate makes its sum vanish, and in the second layer the unrestricted $\mathbb Z/7\mathbb Z$ coordinate does the same. The balanced $k\ne4$ [pair readout](welded-circles-lengthening.md#reconstructing-the-menu-with-several-controlled-experiments) measures the cosine of the twist separation by stretching the two marked sheets to the same height $h>1$. Some pair has different cosine under the shared labeling because equality of all pair cosines would give a congruence. Here one can explicitly use the roots $0$ and $1$. Their images are $0$ and $111$, changing the folded distance from $1$ to $43$ in grid units. The matched pair spectra therefore differ. The exact checker also verifies the 54 rooted rows are individually distinct in each menu.

## Every unoriented periodic line readout agrees

Directly on the integer line, let $S$ contain the even integers with residue in $\{0,1,3\}$ modulo 7 and the odd integers with residue in $\{0,1,3\}$ modulo 11. For the rival $S'$ negate the three allowed even residues. For a root $x\in S$ take any $y\equiv111x\pmod{154}$ as its match in $S'$. For every positive integer distance $d$, the two candidate sites $x\pm d$ have the same parity, as do $y\pm d$. If they are even, $y\equiv-x\pmod 7$ exchanges their two membership tests. If odd, $y\equiv x\pmod{11}$ keeps both membership tests. Hence every positive distance has the same multiplicity at the matched roots. Both are simple periodic point sets with 54 points per period $L=154$. A smaller integer translation period would preserve the parity-layer populations and each residue set. Because 7 and 11 are prime, these proper nonempty residue sets have no nonzero translation symmetry, so $L$ is primitive. Any line isometry would induce a circle congruence modulo 154, which was just excluded.

The full neighbor-distance multiset at a lifted root is determined by its circle row. Each nonzero folded distance $d$ supplies the two sequences $d+jL$ and $(L-d)+jL$ for $j\ge0$. Both sequences count when $d=L/2$. The root itself contributes a pair at every distance $jL$ for $j\ge1$. The same bijection of the two motifs therefore matches the entire infinite ordered neighbor-distance lists with multiplicity. For every $k$, the lists of the first $k$ neighbor distances, with the normalized weights that define PDD, agree. In dimension one the higher-order invariant in Conjecture 3.5 uses just this order-one, unoriented distribution. The right-facing shift distribution of their Theorem 3.7(b) uses different observations. [Widdowson and Kurlin, Conjecture 3.5 and Theorem 3.7(b)](https://doi.org/10.1007/s40314-026-03905-z)

The [rooted-menu companion](welded-circles-rooted-menus.md) gives uniqueness hypotheses and shows that any simple circle collision can be realized on a finite grid.

The [exact checker](welded_single_sheet_collision_check.py) constructs the two sets as integer points, compares all 54 matched folded rows, tests all 308 grid rotations and reflections, and verifies the corresponding first 432 nearest-neighbor distances on the line. The proof supplies agreement for all $k$.

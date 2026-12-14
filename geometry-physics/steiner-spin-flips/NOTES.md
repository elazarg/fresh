# Four triples turn a sharp mixing transition into a long plateau

Put a bit on each of $v$ points. In one time step, stay put with probability $1/2$; otherwise pick a uniformly random triple from a Steiner triple system and toggle its three bits. Each pair of points occurs in exactly one triple. Start at all zeros and measure total variation distance from uniform on the reachable component.

On the projective system $v=2^m-1$, the distance drops from one to zero around $t_*=(v/6)\log v$, with a window of order $v$. Change just four triples on six points, preserving every pair. The new walk drops from one to **one half** in the same window. It stays near one half for $v\log v\ll t\ll v^2$, then decays on the $v^2$ scale. Write $b=v(v-1)/6$ for the number of triples. At $t=\lfloor ub\rfloor$, for each fixed $u>0$, the limiting distance is $e^{-4u}/2$.

The one-bit and two-bit transition laws are identical before and after this change. Each bit belongs to $r=(v-1)/2$ triples, and there is exactly one triple containing any specified pair. Yet the spectral gap on the reachable component drops from $3/v$ to $4/b$. For example, at $v=127$ the two relaxation times are $127/3$ and $2667/4$ steps. Below, all logarithms are natural, $m\ge4$, and asymptotic statements take $m\to\infty$. In the scale comparisons, $x\ll y$ means $x/y\to0$.

## The four replacements and the newly reachable states

The projective points are the nonzero vectors of $\mathbb F_2^m$ and the triples are $\{x,y,x+y\}$ for distinct points. Choose independent vectors $a,b_0,h$, put $c=a+b_0$, and use subscripts $i\in\mathbb F_2$ for translation by $ih$. Thus $a_i=a+ih$, with analogous notation for $b_i=b_0+ih$ and $c_i=c+ih$. Replace
$$
 \{a_i,b_j,c_{i+j}\}\quad\text{by}\quad\{a_i,b_j,c_{i+j+1}\},
 \qquad i,j\in\mathbb F_2 .
$$
The old and new sets cover the same twelve pairs, each once. This is the classical Pasch trade.

Let $M$ have the bit vectors of the triples as columns. Its image $H$ is the reachable component. A sign character on $H$ is indexed by $f\in\mathbb F_2^v$ through $x\mapsto(-1)^{f\cdot x}$. Two indices give the same character exactly when they have the same **syndrome** $y=M^Tf$. Write $w(y)$ for its Hamming weight, the number of triples on which $f$ has odd sum. Averaging the character over a lazy step gives eigenvalue $1-w(y)/b$. In particular the spectral gap equals the minimum positive weight of the binary point code $C=\operatorname{im} M^T$, divided by $b$.

Match old and new columns in the order just displayed. Each changed column differs by the same bit vector $e=e_{c_0}+e_{c_1}$. If $q$ indicates the four changed column indices, the new matrix is $M'=M+eq^T$. Take a linear form $L$ on $\mathbb F_2^m$ with $L(h)=1$, and let $f$ list its values at the projective points. It sums to zero on every old triple and $f\cdot e=1$, so $(M')^Tf=q$. It follows that the new point code is $C+\langle q\rangle$: every new syndrome differs from its old one by zero or $q$, and $q$ itself is attained. The projective minimum weight is $r>4$, as proved below. Hence the point-code dimension rises by one and the reachable component becomes $H'=H\sqcup(e+H)$. Indeed $e\notin H$ by the character $f$, the new columns belong to $H+\langle e\rangle$, and the dimensions agree.

The walk crosses between those two cosets precisely when it toggles one of the four new triples. The crossing probability per step is $2/b$. Its probability of occupying $H$ at any time $t$ is exactly
$$
                       \tfrac12[1+(1-4/b)^t].
$$

## How small can a spectral gap be?

For the projective system put $N=v+1=2^m$. Extend any parity test $f$ on the points to the origin by $f(0)=0$. The zero-syndrome tests are precisely the linear forms, because the triple equations express additivity. Denote by $d$ the minimum Hamming distance of $f$ to one of these forms. Write $w$ for the weight of its syndrome. There are exactly $6w$ ordered pairs $(x,y)$ that fail $f(x)+f(y)=f(x+y)$, since each failed triple gives six witnesses. The elementary Fourier bound from the Blum–Luby–Rubinfeld linearity test gives
$$
                         w\ \ge\ Nd/6.
$$
Indeed, for $F=(-1)^f$ the mean of $F(x)F(y)F(x+y)$ is $\sum_\xi \widehat F(\xi)^3$, using normalized Fourier coefficients. This is at most $\max_\xi\widehat F(\xi)\sum_\xi\widehat F(\xi)^2=1-2d/N$. The same mean is $1-12w/N^2$.

A one-point test has $w=r$. A two-point test has $w=2r-2$, since the two points share one triple. If $d\ge3$, the Fourier bound gives $w\ge N/2>r$. Thus the projective minimum positive weight is exactly $r$, attained only by the $v$ distinct single-point syndromes. For later use, a subset of $d$ points with $T$ internal triples has the exact weight
$$
                     w=dr-2\binom d2+4T.
$$
To check this, count incidences and pairs inside each triple with zero, one, two or three selected points.

For **every** Steiner triple system of order $v\ge15$ with $v\equiv3\pmod4$, a nonzero syndrome has weight at least four. Over $\mathbb F_2$, $MM^T$ is the all-ones matrix: diagonal entries are $r$ modulo two and off-diagonal entries are one. Thus the failed triples contain every point an odd number of times if $f$ has odd weight. They must number at least $v/3>4$. If $f$ has even weight, every point occurs an even number of times among the failed triples. A nonempty such family has even size because triples have odd size, and cannot consist of two distinct triples. The bound follows. For the switched projective system the syndrome $q$ attains it, so the new gap is exactly $4/b$.

The same bound is attained for every admissible $v\ge15$ in this congruence class. Put $k=(v-1)/2$, which is $1$ or $3$ modulo six, and choose a Steiner triple system on $k$ points by Kirkman's theorem. Introduce a point $h$ and pairs $x_0,x_1$ for old points $x$. Use vertical triples $\{h,x_0,x_1\}$ and, for each base triple $\{x,y,z\}$, all four lifts $\{x_i,y_j,z_{i+j}\}$. Each pair is covered exactly once. Replace the four lifts of a single base triple by the odd-parity lifts. The test $f(h)=1$, $f(x_i)=i$ now fails exactly four triples. Colbourn determined the possible low weights of these point codes more generally. [Minimum weights of point codes](https://doi.org/10.1016/S0378-3758(00)00285-8) · [Projective point codes](https://digitalcommons.mtu.edu/math-fp/155/) · [Kirkman's existence theorem](https://webspace.maths.qmul.ac.uk/p.j.cameron/design/encyc/sts/m/)

## The two profiles in the first time window

Let $D(t)$ and $D'(t)$ denote the old and switched distances to their respective uniform laws. For fixed real $c$ take $t=\lfloor(v/6)\log v+cv\rfloor$, $s=e^{-3c}$, and $a=s/2-(\log 2)/s$. If $\Phi$ is the standard normal distribution function, then
$$
 \lim D(t)=2\Phi(s/2)-1,\qquad
 \lim D'(t)=\tfrac12+\tfrac12\Phi(a)-\Phi(a-s).
$$
These profiles give respective early-window limits $1\to0$ and $1\to1/2$ as $c$ runs from $-\infty$ to $+\infty$.

Here is a Fourier proof. Write $U_H$ for uniform measure on $H$ and $\sigma_i(x)=(-1)^{x_i}$. Put $u=(1-3/v)^t$, so $\sqrt v\,u\to s$. The old walk at time $t$ has density, relative to $U_H$, within $o(1)$ in $L^2(U_H)$ of
$$
     g(x)=Z^{-1}\prod_{i=1}^v(1+u\sigma_i(x)),\qquad
     Z=1+v u^{N/2}.
$$
For the normalization, expanding the product and averaging retains just subsets in $\ker M^T$, namely the zero test and the $v$ nonzero linear forms, each of weight $N/2$.

To prove the approximation, index characters by syndrome, and as above let $d$ be the minimum weight among representatives of that character. The Fourier coefficient of $g$ is $Z^{-1}\sum_A u^{|A|}$ over its representative subsets. For $d\le N/6$ the minimizer is unique and every other representative has size at least $N/2-d\ge N/3$. Its coefficient therefore differs from $u^d$ by $O(vu^{N/3})$, uniformly. For $d>N/6$ the coefficient and $u^d$ are each at most $(v+1)u^{N/6}$. Even after summing squares over at most $2^v$ characters, the total errors vanish since $u=O(v^{-1/2})$.

The old walk's coefficient is $(1-w/b)^t$. For each fixed $d$ it is $(1+o(1))u^d$ uniformly, by $w=dr+O(d^2)$ and $t=O(v\log v)$. At most $\binom vd$ characters have that $d$, so the sum of squared differences for bounded $d$ tends to zero. For completeness, the tails are uniformly summable:

* At $d\le v/\log v$, the weight identity gives $w\ge dr-d(d-1)$. Consequently $(1-w/b)^{2t}\le (K_c/v)^d$ for some constant $K_c$ independent of $v,d$: use $2tr/b=\log v+6c+o(1)$ and $2t(d-1)/b=O(1)$. Multiplying by $\binom vd$ gives the summable bound $K_c^d/d!$. The coefficients $u^{2d}$ satisfy the same type of bound.
* At $d>v/\log v$, the Fourier bound $w\ge Nd/6$ gives $(1-w/b)^{2t}\le \exp[-(\tfrac13\log v+O_c(1))d]$, while $\binom vd\le(e\log v)^d$. The combined tail vanishes.

Parseval now gives the $L^2$ approximation. Under $U_H$ the bits on every set of fewer than $N/2$ coordinates are uniform and independent, because no nonempty subset of those coordinates is a zero-syndrome test. Thus $v^{-1/2}\sum_i\sigma_i$ tends to a standard normal by moments: every fixed moment eventually equals the corresponding independent-spin moment. Expanding the logarithm gives
$$
         \log g=u\sum_i\sigma_i-vu^2/2+o(1)
              \ \Longrightarrow\ sZ_0-s^2/2,\qquad Z_0\sim N(0,1).
$$
The squared Fourier coefficients above have uniformly bounded sum at fixed $c$, so expectations of the absolute deviations also converge. Against $U_H$, the limiting distance is half the expected value of $|\exp(sZ_0-s^2/2)-1|$, giving the first formula.

Couple the two walks using the same column and lazy coin until a changed column is toggled. Their disagreement probability through this window is at most $2t/b=o(1)$. The old walk is supported on $H$, while the new stationary law puts half its mass there. Its distance from a law of density $g$ on $H$ is $1/2+\mathbb E_{U_H}(1/2-g)_+$. In the limit the positive part is supported on $Z_0<a$, and exponential tilting shifts the standard normal mean by $s$. This gives the second formula.

## The late time window

Take $t_0=\lceil v\log v\rceil$. The limiting old cutoff profile and monotonicity imply $D(t_0)=o(1)$. The coupling then puts the new law within $o(1)$ of $U_H$ at $t_0$, since $t_0/b\to0$. Evolve both with the new transition operator. Starting from $U_H$, translation invariance keeps the law uniform inside each coset, and the two-state chain gives distance $(1-4/b)^{t-t_0}/2$ at time $t\ge t_0$. Total variation contracts. Removing $t_0$ from this exponent costs $O(t_0/b)=o(1)$ uniformly, proving
$$
           D'(t)=\tfrac12(1-4/b)^t+o(1)
                   \qquad\text{uniformly for }t\ge t_0.
$$
Thus a four-triple replacement doubles the reachable set and turns the old cutoff into the entrance to a plateau. The profile on the later scale has no cutoff.

## Any fixed number of separated plateaus

For each fixed $k$, the same construction gives a single family with successive positive plateau heights
$$
     1-2^{-k},\quad 1-2^{-(k-1)},\quad\ldots,\quad 1-2^{-1}.
$$
Fix $1>\alpha_1>\cdots>\alpha_k\ge0$, choose independent $h_1,\ldots,h_k\in\mathbb F_2^m$, and perform $n_i=\lfloor v^{\alpha_i}\rfloor$ Pasch trades in direction $h_i$. The $k$ relaxation scales $T_i=b/n_i$ have successive ratios tending to infinity. Every one-bit and two-bit trajectory has exactly the original law at every horizon, since its iid projected increments depend only on $v,r$ and the single triple containing each pair.

Here is why the prescribed trades can coexist. Their total number $R=\sum n_i$ is $o(v)$. At each choice of direction $h$, take tentative independent uniform vectors $a,b_0$. The probability that $a,b_0,h$ are linearly dependent is $O(1/v)$. Each of $a,a+h,b_0,b_0+h,a+b_0,a+b_0+h$ is uniform, so the probability that any of them hits a previously used point is at most $36R/(v+1)=o(1)$. Some choice works, yielding pairwise point-disjoint trades for all sufficiently large $m$.

Let $S(x)$ be the XOR of the labels of points whose bits are one. Then $H=\ker S$: all original triples lie in the kernel, and its codimension $m$ equals the dimension of the zero-syndrome tests. For large $v$, the untouched triples still span $H$. Otherwise some test would be nonzero on $H$ while vanishing on all untouched triples, contrary to the old minimum positive weight $r>4R$. Each new triple in direction $h_i$ has XOR $h_i$. The new component therefore consists of exactly $2^k$ cosets of $H$, indexed by $\operatorname{span}\{h_i\}$. Projected onto these cosets, the walk flips coordinate $i$ with probability $2n_i/b$ per step, and otherwise stays put.

At $t_0=\lceil v\log v\rceil$ the new law is $o(1)$ from $U_H$, by the old cutoff and coupling: $2Rt_0/b=o(1)$. At every $t\ge t_0$ its distance to stationarity is consequently within $o(1)$ of that of the quotient walk from zero at time $t$. Indeed evolution from $U_H$ is uniform inside each coset, and using $t$ in place of $t-t_0$ costs at most the probability $2Rt_0/b$ of a quotient move in the extra steps. For $A\subseteq\{1,\ldots,k\}$ the quotient Fourier coefficient at time $t$ is exactly
$$
      \left(1-\frac4b\sum_{i\in A}n_i\right)^t.
$$
If $t_0\le t\ll T_1$, the quotient stays at zero with probability tending to one. If $T_j\ll t\ll T_{j+1}$, Fourier inversion shows convergence to uniform on the first $j$ coordinates and zero in the remaining $k-j$; for $t\gg T_k$ all coordinates become uniform. The corresponding distances are $1-2^{-(k-j)}$, giving the claimed plateaus.

The transitions themselves also have closed forms. At $t\sim uT_j$ with $u>0$, the first $j-1$ coordinates are uniform, the $j$th is one with probability $p_u=(1-e^{-4u})/2$, and the last $f=k-j$ are frozen. These factors are independent in the limit by the displayed Fourier coefficients. The overlap with stationarity is $2^{-f-1}+\min(p_u,2^{-f-1})$, so the limiting distance is
$$
              1-2^{-f-1}-\min\{p_u,2^{-f-1}\}.
$$
For $f\ge1$ the limiting distance has already reached the next plateau at the finite rescaled time $-\log(1-2^{-f})/4$, while the probability of the $j$th bit being one continues to increase.

The trade, the binary point code and the Fourier bound for the linearity test all have established literature. The time profiles above concern the specific spin walk. Priority of these dynamical formulas has not been established. [Switching codes and designs](https://www.sciencedirect.com/science/article/pii/S0012365X11002238) · [Fourier analysis of the linearity test](https://theory.epfl.ch/courses/complexity/Lecture11.pdf)

Run `python3 -B geometry-physics/steiner-spin-flips/check.py`. The checker enumerates both point codes at $v=15$, evolves the switched walk with exact integer path counts, verifies the trades through $v=127$, enumerates the minimum weight of a nonprojective example of order $19$, and verifies the four-coset laws for three disjoint trades of unequal multiplicities on $31$ points.

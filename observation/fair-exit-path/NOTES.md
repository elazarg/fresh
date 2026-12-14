# A path that flips a fair coin at algebraic numbers

Take a path on $n$ sites numbered $0$ through $n-1$. Set every path-edge conductance to the same dial value $x>0$. At site $i$ attach a red exit of conductance $a_i$ and a blue exit of conductance $1-a_i$. Zero conductance omits an exit. Start a walk at site zero, choose each next edge in proportion to its conductance, and stop at an exit. Write $h(x)$ for the probability of red. Identifying all exits of each color gives a simple planar graph. Draw one exit above the path and one below it.

**Two scales of reversal.** On $n$ sites you can prescribe the sign of $h(x)-1/2$ to be the sign of *any* rational polynomial of degree at most $n-1$, including its exact zeros and their multiplicities. Yet the largest possible number of trips between $h\le1/4$ and $h\ge3/4$, as the dial increases, is only $\Theta(\log n)$. The lower bound on trips works with a single exit color at each site.

## Programming the exact fair settings

Let $L$ be the unit path Laplacian and put $D(x)=\det(I+xL)$. First-step conditioning gives $(I+xL)u=a$ for the red probabilities at all starting sites. The matrix is positive definite and $D$ has degree $n-1$ because $L$ has rank $n-1$. The constant vector $\mathbf1$ is fixed by $I+xL$.

**Proof.** Consider the rational linear map
\[
v\longmapsto D(x)e_0^T(I+xL)^{-1}v .
\]
Its output lies in the polynomials of degree at most $n-1$ by the cofactor formula. If the output vanishes identically, expansion at zero gives $e_0^T L^k v=0$ for all $k$. The row $e_0^TL^k$ vanishes beyond site $k$ and has entry $(-1)^k$ at site $k$ for $0\le k<n$. Reaching that site in $k$ matrix steps requires taking the forward edge every time. These rows are a triangular basis, so $v=0$. Equal dimensions now give surjectivity over the rationals. For the preimage of a desired polynomial $P$, set $a=\mathbf1/2+\epsilon v$ with a sufficiently small positive rational $\epsilon$. Every exit conductance is strictly positive and
\[
h(x)-\tfrac12=\epsilon P(x)/D(x).
\]

**Example.** On three sites choose red conductances $(8,1,13)/14$. Then
\[
h(x)-\tfrac12=\frac{x^2-3x+1}{14(1+x)(1+3x)}.
\]
Both $(3-\sqrt5)/2$ and $(3+\sqrt5)/2$ make the walk fair. With rational fixed conductances, any walk of this kind that is fair at one of these numbers is fair at the other.

**Optimal edge count.** In any finite connected undirected exit network with rational fixed conductances and $k$ edges of conductance $c_e x$, $c_e>0$ rational, a nonidentically fair readout has a rational polynomial numerator of degree at most $k$ after subtracting $1/2$. Indeed, first give each variable edge its own parameter. In the Dirichlet system each edge adds a rank-at-most-one matrix to the augmented array of coefficients and right-hand side. For an internal edge its left factor is a signed incidence vector. For an exit edge only one row is affected. Every determinant used in Cramer's rule is affine in each parameter separately, since using the same rank-one increment in two columns gives determinant zero. The denominator is nonzero for positive conductances and reachable exits. Identifying parameters gives the degree bound. Consequently a positive real algebraic number of degree $d$ needs exactly $d$ adjustable edges to occur as an isolated fair setting. Its other positive conjugates are unavoidable. Transcendental isolated fair settings are impossible.

## How many of the reversals have a visible margin?

Put $x=t/(1-t)^2$, an increasing bijection from $(0,1)$ onto $(0,\infty)$. Draw $K$ in $\{0,\ldots,2n-1\}$ with probabilities proportional to $t^K$, and fold at the far endpoint by taking $i=\min(K,2n-1-K)$. Then
\[
h(x)=\mathbb E[a_i],\qquad
\Pr(i=j)=\frac{t^j+t^{2n-1-j}}{\sum_{k=0}^{2n-1}t^k}.
\]
To verify this identity, apply $I+xL$ to the displayed probability vector. The interior recurrence follows from $1+2x=x(t+t^{-1})$. At the far endpoint the two powers give equal values at the reflected sites $n-1$ and $n$, so the homogeneous endpoint equation also holds. The entries sum to one, and the column sums of $I+xL$ are one, leaving unit residual at the starting site. This identifies the vector with $(I+xL)^{-1}e_0$.

Write $p_k=\Pr(K=k)$. Its logarithmic derivative with respect to $\log t$ equals $k-\mathbb E[K]$, and $d\mathbb E[K]/d\log t=\operatorname{Var}(K)\ge0$. Thus $p_k$ is unimodal. Since $p_0\ge\cdots\ge p_k$, its maximum is at most $1/(k+1)$. Its total variation is at most twice this maximum. For every fixed choice of exit colors or biases, the total variation of $h$ is therefore at most $2H_{2n}$, where $H_m=\sum_{j=1}^m1/j$. Each completed trip between the two specified levels spends at least $1/2$ of variation, so there are at most $4H_{2n}$ trips.

For the matching order of growth, color the integer blocks $[A,32A)$ alternately red and blue for $A=1,32,32^2,\ldots$ while $32A\le n$. Color any remaining sites arbitrarily. At $t_A=1-1/(8A)$ the chance of $K$ outside $[A,32A)$ is at most
\[
\frac{1-t_A^A+t_A^{32A}}{1-t_A^{2n}}
\le \frac{1/8+e^{-4}}{1-e^{-8}}<\frac14 .
\]
Here $1-t_A^A\le1/8$ by Bernoulli's inequality. Inside this block folding leaves $K$ alone. Thus each successive setting chooses its block's color with probability greater than $3/4$. There are $\lfloor\log_{32} n\rfloor$ complete blocks.

## A restricted-coefficient question

When every site has a single exit color, the numerator for $2h-1$ in the folded formula is a reciprocal Littlewood polynomial, with coefficients $s_i=2a_i-1\in\{-1,1\}$ followed by the same list in reverse. Conversely every such even-length coefficient list is realized. Borwein, Erdélyi and Kós give an $O(\sqrt n)$ upper bound for the number of real zeros in this class, even counting multiplicities. The block construction supplies $\Omega(\log n)$ distinct sign changes in $(0,1)$. How fast can the number of sign changes grow if the margin may shrink? The general real-zero estimate alone leaves a gap for this reciprocal subclass. [Borwein, Erdélyi and Kós, Theorem 4.1](https://www.cecm.sfu.ca/~pborwein/PAPERS/P122.pdf)

The inverse matrix and the endpoint basis both have classical antecedents. Chebotarev and Shamis study the same resolvent through rooted spanning forests. Endpoint controllability of the path Laplacian is established in the control literature. Minimum-element synthesis also has a long history in passive RC networks. The proofs here specialize these ideas to a single starting site with rational exit biases and compare exact fairness with fixed-margin reversals. Priority for that combination has not been established. [Chebotarev and Shamis](https://arxiv.org/abs/math/0602573) · [Hsu, *Generalising Laplacian controllability of paths*](https://doi.org/10.1049/iet-cta.2018.6214) · [Reddy, Swamy and Ramachandran on RC synthesis](https://doi.org/10.1016/0016-0032(82)90086-2)

Run `.venv/bin/python -B observation/fair-exit-path/check.py` from the workspace root.

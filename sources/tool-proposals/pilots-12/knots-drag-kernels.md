# Three research pitches on dependence

## 3. Madhyamaka × higher-dimensional knots and links (57K45)

### Which retained components determine a link?

In §5.2 of the archived *Madhyamaka* entry, Candrakīrti explains the Buddha’s use of expressions such as “I” and “self” through the linguistic conventions of his audience. The availability of these expressions in well-formed speech does not, for Candrakīrti, confer an independently grounded referent. This is part of his account of how teachings can use conventions and expose their presuppositions. My mathematical translation keeps the names of the components fixed and varies the context in which a named component is observed. An observation returns the full isotopy class of the components retained after deletion. The problem is to determine exactly which sets of observations recover the original relation. [Archived SEP, §5.2](https://plato.stanford.edu/archives/fall2025/entries/madhyamaka/#Cand)

**Pilot theorem.** Fix integers $t\ge 3$, $h\ge 2$, and $r\ge t$, and put $m=th+3$ and $p=(t-1)h+1$. Consider ordered oriented links of $r$ copies of $S^p$ in $S^m$, up to smooth isotopy. An observation reveals the class of a sublink on at most $b$ retained labels, where $t\le b\le r$. The minimum worst-case number of observations for exact reconstruction, even allowing adaptive deterministic choices, equals the covering number $C(r,b,t)$, the fewest $b$-subsets whose union of contained $t$-subsets is all $t$-subsets. On an omitted $t$-subset the data can miss an arbitrarily large integer family.

**Proof.** Write $E(Q)$ for the link group on $Q$, $R_Q$ for restriction, and $I_Q$ for the split inclusion adding distant trivial components. Put $P_Q=I_Q R_Q$ on the group of all $r$-component links. These commute and satisfy $P_U P_V=P_{U\cap V}$, as can be seen by putting the surviving sublink in one ball and the inserted trivial components in the other. Boolean inclusion-exclusion gives

$$
D_S=\sum_{Q\subseteq S}(-1)^{|S|-|Q|}P_Q,\qquad \operatorname{id}=\sum_{S\subseteq [r]}D_S .
$$

For $S$ of size at least two the image of $D_S$ is the split inclusion of the Brunnian group on $S$, whose members become trivial upon deletion of any one label. Indeed, $P_{S\setminus\{i\}}D_S=0$ by cancellation, $P_SD_S=D_S$, and a Brunnian class on $S$ is fixed by $D_S$. A singleton image is the knot group. The component $D_S x$ is recoverable from $R_Qx$ whenever $S\subseteq Q$ and an isolated $S$-supported Brunnian class is invisible upon restricting to $Q$ otherwise. This is the observation form of the classical support splitting. [Haefliger, *Enlacements de sphères en codimension supérieure à 2*](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/haeflig1.pdf), [Crowley, Ferry and Skopenkov, Theorem 1.2](https://arxiv.org/pdf/1106.1455)

The integral support cutoff uses both neighbors of $E_B^m(S)$ in the Brunnian Haefliger sequence (2.1).

$$
 {}^{0}\Pi_{m-1}\longrightarrow E_B^m(S)
       \longrightarrow \bigoplus_{i\in S}{}^{i}\Pi_p .
$$

The ${}^{0}\Pi$ group uses Hilton–Milnor words containing every label, and ${}^{i}\Pi$ uses words containing every label other than $i$, with $i$ optional. To see this integrally, order the meridian generators once and use the inherited Hall bases for each subwedge. A collapse of a meridian kills exactly the summands indexed by words using that meridian, with the other summands identified by the same basis words. Every meridian has dimension $h+1$, so a word of length $\ell$ contributes a homotopy group of $S^{\ell h+1}$. If $|S|>t$, the right-hand term has $\ell\ge |S|-1\ge t$, hence $\ell h+1>p$. The incoming term has $\ell\ge |S|\ge t+1$, hence $\ell h+1\ge (t+1)h+1>m-1$, using $h\ge2$. All of these homotopy groups vanish by connectivity, which also rules out torsion in the omitted support. Exactness gives $E_B^m(S)=0$.

At $|S|=t$, use the rational kernel description in Theorem 2.2 and Lemma 2.3(a) of Crowley, Ferry and Skopenkov. In the outgoing map to the Lie degree $m-3=th$, each of the $t$ source summands is multilinear in the other $t-1$ generators and has dimension $(t-2)!$. The target is multilinear in all $t$ and has dimension $(t-1)!$. The map is surjective by the Jacobi identity in the form used in Lemma 2.3(a). The rank is $t(t-2)!-(t-1)!=(t-2)!$. This establishes a free part and suffices for the lower bound regardless of the torsion within supports of size at most $t$. [Crowley, Ferry and Skopenkov, §2.1–2.2](https://arxiv.org/pdf/1106.1455)

Every $t$-cover also covers every smaller support, so all $D_S x$ are recoverable and summing reconstructs $x$. Conversely, run any proposed adaptive procedure on the unlink. If it finishes with an uncovered $t$-subset $S$, insert a nonzero Brunnian class of infinite order on $S$. Every answer on the unlink transcript still applies, so the procedure cannot distinguish these inputs. The argument gives the covering bound because every query of size below $b$ can be padded to size $b$.

**Research direction.** The result assigns an exact information cost to retaining context in one dimension family. The analogous integral cost for $h=1$ tests the first case where words for an extra label reach the degree of the incoming term. With unequal dimensions, support can depend on which labels are retained, because $\ell h$ is replaced by the sum of meridian degrees counted with multiplicity. Here the problem becomes to identify the actual maximal nonzero integral supports, including torsion, and solve the corresponding covering problem. The support decomposition, higher Borromean obstruction and Lie ranks are classical inputs. The pilot extracts an adaptive reconstruction result from them. [Crowley, Ferry and Skopenkov, Theorems 1.2 and 1.9 and the final discussion](https://arxiv.org/pdf/1106.1455)

## 6. John Philoponus × singularities of maps between manifolds (58K20)

### Two damping histories with the same endpoint and different folds

As discussed in §2.2 of the archived entry, Philoponus’s *Physics* commentary distinguishes what a mover impresses on a body at release from the role of the surrounding medium after release. He rejects the Aristotelian account in which displaced air sustains projectile motion, proposes an impressed motive activity that exhausts itself, and treats the medium as an impediment. My translation uses an imposed initial velocity on a sheet of starting points, followed by homogeneous dissipative evolution with no further drive. The mathematical operation is to project the evolving phase sheet to position and study the resulting map germs. It is a modern model with independently specifiable drag histories. [Archived SEP, §2.2](https://plato.stanford.edu/archives/fall2025/entries/philoponus/#TheoImpe), [Philoponus, *In Phys.* 642.9ff in Wildberg’s analysis](https://www.bibliotheca-classica.org/sites/default/files/wildberg.pdf)

**Pilot theorem.** There are two smooth strictly dissipative diagonal drag histories on $[0,1]$ with identical full time-one maps on phase space. A common analytic launch sheet stays regular in position on a neighborhood of its center for one history, whereas the other produces a Whitney fold there during the flight. For gradient launch germs, whether a given starting point encounters a singularity is determined by the terminal displacement transfer matrix alone.

**Proof.** Let $a\in\mathbb R^2$ label position at release and set $v(0)=u(a)$. Take $\dot x_i=v_i$ and $\dot v_i=-\gamma_i(t)v_i$. For $q_i(t)=\exp(-\int_0^t\gamma_i(\tau)\,d\tau)$ and $s_i(t)=\int_0^t q_i(\tau)\,d\tau$, the position map is

$$
  F_t(a)=a+D(t)u(a),\qquad D(t)=\operatorname{diag}(s_1(t),s_2(t)).
$$

The full phase map takes $(a,w)$ to $(a+D(t)w,\operatorname{diag}(q_1(t),q_2(t))w)$. Use $q(t)=1-t/2$ in both coordinates of the first history. In the second history take

$$
  q_\pm(t)=q(t)\pm\tfrac14 t(1-t)(1-2t).
$$

Each $q_\pm$ decreases strictly from $1$ to $1/2$, because the derivative of the perturbation has absolute value at most $1/4$, and its integral over $[0,1]$ vanishes by antisymmetry. Consequently each history has $\gamma_i=-q_i'/q_i>0$, and both time-one matrices are the same, with $s_i(1)=3/4$ and $q_i(1)=1/2$.

Take

$$
 M=\begin{pmatrix}-16/7&1/32\\-1/32&-16/7\end{pmatrix},
 \qquad u(a)=Ma+a_1^2e_1 .
$$

For scalar $D=sI$ the determinant at $a=0$ is $(1-16s/7)^2+s^2/1024>0$. Compactness of the time interval gives a common neighborhood of $0$ on which every map along this history is regular. In the second history, at time $1/2$ the clocks are $s_1=57/128$ and $s_2=55/128$. The determinant at $0$ is

$$
 (1-16s_1/7)(1-16s_2/7)+s_1s_2/1024
   =-1/3136+\frac{3135}{128^2\cdot1024}<0 .
$$

It equals $1$ at release and is positive again at the common endpoint, so in each intervening interval it vanishes at some positive time. At a zero, the off-diagonal entries are nonzero, so the derivative has rank one. A right kernel vector $w$ and a left kernel covector $\ell$ each have first component nonzero. Then $\ell(D^2F_t(0)[w,w])=2s_1\ell_1 w_1^2\ne0$, the Whitney fold condition. The strict determinant signs and the fold condition also give a local stable difference under small perturbations of the launch sheet. [Whitney, *On Singularities of Mappings of Euclidean Spaces. I*](https://doi.org/10.2307/1970070)

For $u=\nabla\phi$, each fixed $a$ has a symmetric $H=Du(a)$. For $t>0$, singularity is equivalent to a zero eigenvalue of $D(t)^{-1}+H$. This real symmetric matrix starts positive definite and decreases strictly in the Loewner order. A zero is reached in $(0,1]$ exactly when the terminal matrix fails to be positive definite. This proves the stated endpoint criterion.

**Research direction.** Scalar damping merely reparametrizes the unforced characteristic map $a\mapsto a+su(a)$; for gradient launches this is the usual pre-shock Burgers setting. The endpoint ambiguity above requires several independent clocks and a non-gradient jet. For general launch germs, characterize the possible fold/cusp diagrams among all positive drag histories with the same phase endpoint. In particular, the determinant at a point is bilinear in the two response clocks, but a realizable path through that zero set must have positive decreasing rates and satisfy both terminal conditions. Comparing all monotone paths to realizable ones would give a direct test of which singularities are imposed by the launch and which depend on the medium history. [Bec and Frisch, primary study of preshocks and cubic inversion](https://link.aps.org/doi/10.1103/PhysRevE.61.1395)

## 9. Collective intentionality × canonical kernels and integral representations (32A25)

### How fast does a jointly constrained Bergman kernel reach its hard limit?

The SEP’s central problem asks how intentionality can belong to the participants while exceeding a distribution of their separate attitudes. In §3.3, Margaret Gilbert’s account locates the directed obligation in a joint commitment formed and ordinarily rescinded jointly. One may be committed to believing something as a body while privately believing otherwise. My mathematical translation gives each participant a function encoding a public response, separate from any private belief. The same participants jointly adopt a rule for comparing their public responses, expressed by one penalty parameter on a complete cycle. Every participant still has a separate response function and a separate evaluation functional. The constraint changes the norm on the space of responses and therefore changes the joint reproducing kernel. [Archived SEP, §§1 and 3.3](https://plato.stanford.edu/archives/fall2025/entries/collective-intentionality/#Sub), [Gilbert, *Shared intention and personal intentions*](https://escholarship.org/content/qt53n6117d/qt53n6117d.pdf)

Use normalized area on the disk, write $A^2$ for its Bergman space, and set $C_\theta f(z)=f(e^{i\theta}z)$. For three participants indexed cyclically, choose one joint coupling strength $\lambda\ge0$, and use

$$
 \|f\|_\lambda^2=\sum_{i=1}^3\|f_i\|_{A^2}^2+
      \lambda\sum_{i=1}^3\|f_i-C_{\theta_i}f_{i+1}\|_{A^2}^2 .
$$

Independent rotations of the response coordinates remove all angles on any proper edge subsystem, which is a forest. This observation compares each subsystem up to its own coordinate choices. A shared global calibration would give the relative rotations directly. On the triangle they preserve the net angle $2\pi\alpha=\theta_1+\theta_2+\theta_3\pmod{2\pi}$. The equal-angle gauge makes the diagram circulant. Cycle holonomy and the magnetic graph Laplacian are classical here. The extra ingredient is the holomorphic grading, so degree $k$ sees the $k$-th power of the same holonomy. [Bandeira, Singer and Spielman, *A Cheeger inequality for the graph connection Laplacian*](https://web.math.princeton.edu/~amits/publications/OdCheeger.pdf), [Torres-Hugas et al., *Cycle holonomy captures higher-order compatibility constraints in remote synchronization*](https://arxiv.org/abs/2604.19682)

The monomial basis gives the matrix Bergman kernel

$$
 K_\lambda(z,w)=\sum_{k\ge0}(k+1)(z\bar w)^k(I+\lambda L_k)^{-1}.
$$

With $Bf=(f_i-C_{\theta_i}f_{i+1})_{i=1}^3$, this is the usual disk kernel acted on in its holomorphic argument by the regularizing resolvent $(I+\lambda B^*B)^{-1}$. It gives the integral representation $f(z)=\int_{\mathbb D}K_\lambda(z,w)[(I+\lambda B^*B)f](w)\,dA(w)$ for the public responses. Here $L_k$ is the triangle connection Laplacian on the coefficient vector in degree $k$. In the circulant gauge it has eigenvalues $2-2\cos(2\pi(k\alpha+j)/3)$, $j=0,1,2$. The diagonal coefficient of $(I+\lambda L_k)^{-1}$ is the average of the three corresponding resolvents, with the same value in any gauge. In particular the $k=0$ contribution is $a_0(\lambda)=1/3+2/[3(1+3\lambda)]$. For $s=1-|z|^2$ and $\lambda\ge1$, the nonconstant diagonal contribution satisfies

$$
 E_\alpha(s,\lambda):=K_{\lambda,ii}(z,z)-a_0(\lambda)
 \asymp \sum_{k\ge1}\frac{(k+1)(1-s)^k}{1+\lambda\|k\alpha\|_{\mathbb R/\mathbb Z}^2}.
 \tag{1}
$$

Indeed, the least eigenvalue is comparable to $\|k\alpha\|_{\mathbb R/\mathbb Z}^2$, and the average is between one third of the least-eigenvalue resolvent and that entire resolvent. Thus the hard limit at fixed interior points is $1/3$ for irrational $\alpha$. If $\alpha=a/q$ in lowest terms, the hard scalar diagonal is $\frac13\sum_{\ell\ge0}(\ell q+1)|z|^{2\ell q}$, growing as $1/(3qs^2)$. In the hard limit the coefficient rule is the classical orthogonal projection onto invariant holomorphic functions by averaging over the closed rotation group. Finite-character Bergman decompositions generalize the rational case. [Ghosh, *The Weighted Bergman spaces and Pseudoreflection groups*](https://arxiv.org/abs/2104.14162)

**Pilot theorem.** Suppose first that $\alpha$ is badly approximable, meaning $\inf_{k\ge1}k\|k\alpha\|>0$. Uniformly as $s\downarrow0$,

$$
 E_\alpha(s,\lambda)\asymp_\alpha
 \begin{cases}
   s^{-2}\lambda^{-1/2}, & 1\le\lambda\le s^{-2},\\
   s^{-3}\lambda^{-1}, & \lambda\ge s^{-2}.
 \end{cases}
 \tag{2}
$$

The diagonal thus reaches the hard limit along a boundary approach exactly when $\lambda s^3\to\infty$. For general irrational $\alpha$ and $\lambda=s^{-P}$ with $P>1$, the exact criterion is

$$
 K_{\lambda,ii}(z,z)\longrightarrow 1/3
 \quad\Longleftrightarrow\quad
 k^{P-1}\|k\alpha\|^2\longrightarrow\infty .
 \tag{3}
$$

**Proof of (2).** The orbit points $k\alpha\bmod1$, $1\le k\le N$, have separation at least $c/N$ from one another and zero. For the sum of the resolvent weights in (1) over $1\le k\le N$, this gives the upper bound $O_\alpha(\min\{N/\sqrt\lambda,N^2/\lambda\})$ by comparing the $j$-th-nearest distance to $cj/N$ and summing $(1+\lambda(cj/N)^2)^{-1}$. Every block of $N$ consecutive orbit points has maximal gap $O_\alpha(1/N)$. One way to see this is to take the largest convergent denominator $q\le N$. Bounded partial quotients give $q\asymp_\alpha N$, and the first $q$ points lie within $1/q$ of a permuted $q$-grid, a property preserved by a translation of the block. For $\lambda\le N^2$, a sufficiently large fixed multiple of the window $\|k\alpha\|\le1/\sqrt\lambda$ contains $\gtrsim_\alpha N/\sqrt\lambda$ points in such a block, each contributing a weight bounded below. For $\lambda\ge N^2$ there is at least one point with $\|k\alpha\|\lesssim_\alpha 1/N$, giving $\gtrsim_\alpha N^2/\lambda$. Taking $N\asymp 1/s$ and applying the lower bound to $N\le k<2N$ multiplies it by $\asymp N$. The upper bound follows from the prefix estimate on successive dyadic blocks above that scale, since their exponential factors dominate the polynomial factors. The same spacing and gap arguments occur for inverse-power sums in Diophantine approximation. Here the squared circle-rotation small divisor is regularized by the resolvent, and $(1-s)^k$ imposes a second cutoff at the Bergman boundary scale. [Kutasov, Marklof and Moore, §3 on rotation gaps in *Melvin Models and Diophantine Approximation*](https://people.maths.bris.ac.uk/~majm/bib/melvin.pdf), [Borda, *Remarks on sums of reciprocals of fractional parts*](https://arxiv.org/abs/2305.07394)

**Proof of (3).** Write $d_N=\min_{1\le k\le N}\|k\alpha\|$. Spacing by $d_N$ gives

$$
 \sum_{k\le N}\|k\alpha\|^{-2}\lesssim d_N^{-2}.
$$

The right side of (3) implies $d_N^{-2}=o(N^{P-1})$. For any fixed large factor the required lower bound holds for all sufficiently large $k$, and the finitely many earlier distances are positive. The prefix of the sum of $(k+1)\|k\alpha\|^{-2}$ is then $o(N^P)$. Abel summation gives an exponentially weighted sum $o(s^{-P})$, so (1) is $o(1)$ at $\lambda=s^{-P}$. For necessity take $s=1/k$ along any sequence with bounded $k^{P-1}\|k\alpha\|^2$. Just its $k$-th term in (1) is bounded below by a positive constant. The initial contribution $a_0$ always tends to $1/3$ in this limit.

Let $\mu$ denote the irrationality exponent defined by approximations $|\alpha-a/k|<k^{-\nu}$ infinitely often. If $P>2\mu-1$ there is recovery; if $1<P<2\mu-1$ a single resonant term diverges along a subsequence. For finite $\mu>2$, both outcomes at $P=2\mu-1$ occur. Condition (3) can be tested at the convergent denominators $q_j$ by their best-approximation property. Since $\|q_j\alpha\|\asymp (a_{j+1}q_j)^{-1}$, choosing continued-fraction digits $a_{j+1}\asymp q_j^{\mu-2}/\log q_j$ gives recovery, while $a_{j+1}\asymp q_j^{\mu-2}$ prevents it. Both have exponent $\mu$ by the convergent formula. For $\mu=2$ the critical case fails by Dirichlet approximation, and for Liouville $\alpha$ every positive fixed power of $s^{-1}$ fails.

**Research direction.** For a general graph with commuting disk rotations, each degree probes several holonomy angles at once. Identify the simultaneous approximation invariant that governs the boundary recovery of the coupled diagonal kernel, and whether the analogue of (2) separates graph topology from this arithmetic. The triangle model identifies precisely what an observation of the participant spaces or any proper edge subsystem misses, even though every kernel entry evaluates a response owned by a participant. The new target is the joint soft-to-hard boundary limit, which has no analogue in simply applying a fixed finite character projection.

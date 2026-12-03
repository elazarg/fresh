# A one-clock test for hidden nonequilibrium dynamics

Sample a nonconstant binary label of a stationary finite irreducible continuous-time Markov chain at spacing $\Delta>0$. Pass disjoint input pairs through an ordinary von Neumann filter, which emits the first sign of each unequal pair. Apply the same filter to its emissions. Let $r_1,r_2$ be the two output counts per raw sample in the long-run limit, let $p=2r_1$ be the probability a raw pair is kept, and put $z=r_2/r_1$. Assume instantaneous passive readout and ordinary detailed balance, in which every microscopic state is even under time reversal.

**Every such reversible hidden model satisfies**
$$
0<p<1/2,\qquad \frac14<z\le\frac{1-p}{3-2p}.
$$
The top boundary is attained exactly when the sign has balanced occupancies and autonomous, symmetric two-state jump dynamics. The bound holds with any finite number of hidden states. A strict upper violation excludes every reversible model in this class. Two examples below have strictly positive forward and reverse transition rates on their allowed edges. Their visible time series are invariant in law under time reversal.

**Every point in this region occurs.** Given $r=p/2$ and $z$ as above, set $s=(2-6z)/(1-2z)$. The inequalities are exactly $4r\le s<1$. The two positive roots of $t^2-st+rs=0$ lie below one and give sampled switching probabilities $a,b$ with $a+b=s$. Choose continuous-time total relaxation rate $-\log(1-s)/\Delta$ and stationary occupancies $a/s,b/s$. This reversible telegraph produces the specified two rates. Thus the population feasible region over *all* finite equilibrium jump models coincides with that of a single possibly biased two-state switch. Counts inside the region admit an equilibrium explanation; counts outside it exclude that entire class.

## Proof of the count bound

Let $P=e^{\Delta Q}$ act on functions on the microscopic states, and $\langle\ ,\ \rangle$ be the stationary inner product. Write $g$ for the visible $\pm1$ sign and $G$ for multiplication by $g$. A pair starting at a known microscopic state is rejected according to the kernel $F_0=(P+GPG)/2$. The signed accepted-pair kernel, weighted by its emitted sign, is $J=(GP-PG)/2$. Each pair is followed by one raw transition to the next pair's first sample. Thus the rejection kernel per full pair is $F=F_0P$ and the signed acceptance kernel is $JP$.

The stationary probability of acceptance per raw pair is $p=(1-\langle g,Pg\rangle)/2$. Among successive accepted pairs, the sign correlation is
$$
c=\langle 1,JP(I-F)^{-1}JP1\rangle/p .
$$
Indeed summing $(F_0P)^j$ sums all possible intervening rejected pairs. The geometric sum converges since a finite irreducible continuous-time chain has a strictly positive transition kernel at every positive cadence and both labels occur. Its embedded chain at acceptance has strictly positive transitions between possible endpoints. The asymptotic fraction of unequal pairs among disjoint pairs of emissions is therefore the unequal fraction for two consecutive emissions. Hence $z=(1-c)/4$. This argument applies to driven chains too.

Under detailed balance, $P$ is self-adjoint with eigenvalues in $(0,1]$. $F_0$ is positive semidefinite, $J$ is skew-adjoint and $v=J1=(I-P)g/2$. Rewriting $P(I-F_0P)^{-1}=(P^{-1}-F_0)^{-1}$ gives
$$
4z-1=\langle v,(P^{-1}-F_0)^{-1}v\rangle/p.
$$
The inverse is positive definite since $P^{1/2}F_0P^{1/2}$ is similar to the substochastic rejection kernel of spectral radius below one. Thus $z>1/4$. Positivity of $P$ also gives $p<1/2$.

Since $GPG\le I$, we have $P^{-1}-F_0\ge L=P^{-1}-(I+P)/2$. The kernel of $L$ is the constants, perpendicular to $v$. The variational identity for the inverse quadratic form, obtained by maximizing $2\langle v,y\rangle-\langle y,Ay\rangle$, gives
$$
\langle v,(P^{-1}-F_0)^{-1}v\rangle
 \le \langle v,L^+v\rangle
 =\tfrac12\langle g,\phi(P)g\rangle,\qquad
 \phi(x)=\frac{x(1-x)}{2+x}.
$$
Here $L^+$ is the inverse on the orthogonal complement of constants, extended by zero on constants. The spectral distribution as seen by $g$ has total mass one and mean $1-2p$. Strict concavity of $\phi$ gives $4z-1\le \phi(1-2p)/(2p)=(1-2p)/(3-2p)$, as claimed.

Equality forces $g$ to belong to a single eigenspace. Its eigenvalue is less than one, so it has zero stationary mean. Since $P$ is the exponential of the self-adjoint generator, $Qg=-\kappa g$ for one $\kappa>0$. From every state of either sign the total rate of jumping to the opposite sign is then $\kappa/2$. Such a symmetric telegraph process attains equality by the explicit two-state cascade law. [Two-state result](debiaser.md)

## Four states with exactly telegraph two-time statistics

In $\mathbb R^4$ use the orthogonal signs $g=(1,1,-1,-1)$, $u=(1,-1,1,-1)$, $w=g\odot u$ and the constant vector $1$. Set
$$
\Pi=11^\top/4,\quad N=(ug^\top+gw^\top)/4,\quad
Q=\kappa(\Pi-I)+\epsilon N,\qquad 0<\epsilon<\kappa/2 .
$$
Both row and column sums of $Q$ vanish, its off-diagonals are strictly positive and its stationary distribution is uniform. It is driven since $Q$ is asymmetric. The perturbation maps $w\mapsto g\mapsto u\mapsto 0$. Put $x=e^{-\kappa\Delta}$ and $h=\epsilon\Delta$. The one-step matrix is exactly $P=\Pi+x(I-\Pi+hN+h^2N^2/2)$.

Reading $g$ yields balanced occupancies and $E[g_0g_t]=e^{-\kappa t}$ at **every real lag**. Those facts determine the entire two-time law of a binary process. Yet
$$
 E[g_0g_sg_{s+t}]=\epsilon^2 st\,e^{-\kappa(s+t)}.
$$
This is positive while every such odd moment of the symmetric telegraph vanishes. Both formulas follow by applying the semigroup and multiplying by $g$ at each observation. At unit multiples of $\Delta$, $E[g_0g_1g_2g_3]=x^2+h^4x^3/2$. Even a bit-blind recorder that keeps the first filter's timestamps sees a covariance $h^4x^3/8$ between successive keep indicators. The symmetric telegraph's disjoint keep indicators have zero covariance.

For the two total counts at the single clock, write $d=\det(I-F_0P)>0$. The strict excess over the reversible bound is
$$
 z-\frac{1+x}{2(2+x)}
 = \frac{(1+x)h^4x^3(1-x)^2}{32(2+x)d}.
$$
For a short way to check the algebra, use the ordered basis $(1,g,u,w)$. Then $G$ swaps basis elements 1 and 2, and 3 and 4, while
$$
P=\begin{pmatrix}
1&0&0&0\\0&x&0&xh\\0&xh&x&xh^2/2\\0&0&0&x
\end{pmatrix}.
$$
With $e=(1,0,0,0)^\top$ use the signed-acceptance correlation formula above. Equivalently the following symbolic calculation verifies the displayed identity using polynomial determinants.

```python
from sympy import Matrix, eye, factor, symbols
x, h = symbols('x h')
P = Matrix([[1,0,0,0], [0,x,0,x*h], [0,x*h,x,x*h**2/2], [0,0,0,x]])
G = eye(4)[:, [1,0,3,2]]
F = (P + G*P*G)*P/2
S = (G*P - P*G)*P/2
M = eye(4) - F
d = M.det()
p = (1-x)/2
corr_numerator = (S * M.adjugate() * S)[0,0]
residual = (d - corr_numerator/p)/4 - d*(1+x)/(2*(2+x))
assert factor(residual - (1+x)*h**4*x**3*(1-x)**2/(32*(2+x))) == 0
```

At $\Delta=1,\kappa=\log 2,\epsilon=1/4$, the first count rate is $1/8$. The reversible ceiling is $3/10$. The driven model gives $36791/122626$, an excess of $8/306565$ (about $0.0000261$). Exchanging the last two microscopic states swaps $u$ and $w$, preserves $g$, and conjugates $Q$ to $Q^\top$. The **entire visible trajectory law is time-reversal invariant**, in spite of the detectable incompatibility with a microscopically reversible jump model.

**Four is minimal for this all-lag ambiguity.** Suppose a stationary finite irreducible chain has at most three microscopic states, and the centered binary readout $f$ has exactly $C(t)=C(0)e^{-\kappa t}$. The vectors $(Q+\kappa I)f$ and $(Q^*+\kappa I)f$ are centered and perpendicular to $f$ by the first derivative at zero. Their inner product vanishes by the second derivative. In at most three states, the space perpendicular to $1,f$ has dimension at most one. Thus one of the vectors is zero. The forward or stationary reversed chain then has autonomous binary kinetics by the constant cross-class exit rates criterion. In either case its stationary binary observation is Markov. Thus four states are necessary for an observed process with genuine stationary memory and a perfectly telegraph two-time law.

## A larger signal on another four-state model

Take a four-site ring with clockwise rate $a$ and counterclockwise rate $b$. Give consecutive sites signs $++--$. Choose $a=(\log2+\arctan(3/4))/2$, $b=(\log2-\arctan(3/4))/2$, and $\Delta=1$. Both rates are positive. Diagonalizing the circulant generator gives the one-step kernel with first row $(41,27,9,3)/80$ and cyclic translates for the other rows. Direct evaluation gives
$$
 r_1=3/20,\qquad z=41/132,\qquad
 z-\frac{1-2r_1}{3-4r_1}=5/264\approx 0.01894 .
$$
This larger gap provides a candidate benchmark. The sign autocorrelation itself is $e^{-(a+b)t}\cos((a-b)t)$, so the full autocorrelation also helps detect the driving in this model. Reflection exchanging sites 0 and 1, and 2 and 3, reverses the rates and preserves the sign. Its stationary visible trajectory is again time-reversal invariant.

**Three states suffice for an upper violation.** On a three-site ring with one bright site, take the circulant sampled kernel with first row $(9,4,1)/14$. It is embeddable with positive clockwise and counterclockwise rates at unit cadence. Its nontrivial eigenvalues have modulus $1/2$ and argument $\pm\theta$ with $\cos\theta=13/14$ and $\sin\theta=3\sqrt3/14$. Solving for the rates gives $a+b=2\log(2)/3$ and $a-b=2\theta/\sqrt3$, with $\sqrt3\theta<9/13<\log 2$. The literal counts give $r_1=5/42$, $z=305/1002$ and an excess $133/53106$. Three is the fewest states that can violate the equilibrium bound since all irreducible two-state continuous-time chains are reversible. The earlier four-state minimality requires the stronger equality of all two-time statistics to those of a telegraph.

The same symmetry delimits the thermodynamic conclusion. In each of these models a label-preserving involution $\Theta$ conjugates the stationary reverse generator to the forward one. If $\Theta$ is the *physical* time reversal because hidden variables have odd parity, the generalized forward/reverse path relative entropy is zero. The count violation certifies failure of ordinary all-states-even detailed balance. A physical interpretation as dissipation requires the corresponding assumption about the hidden states.

## A conservative bound on hidden entropy production

For an arbitrary stationary irreducible finite jump generator with ordinary time reversal, write $\sigma/k_{\rm B}$ for its stationary Markov entropy-production rate in natural units. Suppose $0<p=2r_1\le 1/2$ and let
$$
 w=4r_2,\quad B(p)=\frac{2p(1-p)}{3-2p},\quad V=w-B(p)>0 .
$$
For every positive integer $m$ the count violation implies
$$
 \frac{\sigma}{k_{\rm B}} \ge \frac{4(V-1/m)_+^2}{(2m-1)\Delta}.
$$
No hidden-state count or mixing time enters. This is a population inequality. The application to finite data would also need sampling uncertainty.

Let $Q_0=(Q+Q^*)/2$ be the additive reversibilization. It has the same stationary law $\pi$ and the same state exit rates as $Q$. For paths started at stationarity and observed over time $T$, the relative entropy of $Q$ against $Q_0$ is
$$
 T\sum_{i\ne j}\pi_i Q_{ij}\log\frac{Q_{ij}}{(Q_{ij}+Q^*_{ij})/2}
 \le \frac{T\sigma}{2k_{\rm B}} .
$$
The inequality is convexity of $-\log$ applied per edge and the expression for the relative entropy rate against the stationary reverse. A strictly one-way edge gives infinite entropy production in this convention.

Divide the raw stream into windows of $m$ disjoint raw pairs. In a window count the $K$ accepted pairs and the $C$ sign changes between successive accepted outputs inside that window. Stationarity gives $E[K]=mp$. Counting every accepted pair together with its next acceptance, even across window boundaries, would give mean $mw$ changes per window. Dropping the cross-boundary transition loses at most one, so $mw-1\le E[C]\le mw$. With $a=B'(p)\in[0,1]$, the statistic $(C-aK)/m$ has range of length at most one. For the reversible reference law its expectation is at most $B(p)-ap$ by the count bound and concavity of $B$. For the actual law it is at least $w-ap-1/m$. Their difference is at most the total variation distance of the microscopic window laws. Applying Pinsker's inequality with $T=(2m-1)\Delta$ proves the bound. In the ring example $V=1/88$ and $m=264$ gives $4/(132^2\cdot527)$ per unit time, compared with actual rate $(a-b)\log(a/b)$. The gap shows how conservative this particular conversion is.

## Verification and related work

Run `python3 -B complexity/algorithm-first/off-contract/check_debiaser_hidden.py`. It constructs the literal 12-state stationary cascade (four microscopic states times three possible pending symbols), with exact fractions. It checks the moments, time-reversal conjugacy and excess for nine embeddable sampled kernels, as well as the bidirectional ring with the larger signal.

The insufficiency of complete power spectra as descriptions of stochastic structure is well established. Higher-order statistics of two-state trajectories have been used to analyze underlying multisubstate kinetics. Constraints on time-symmetric waiting-time distributions already give hidden dissipation bounds in physics. The claims specific to this note concern the universal region of the two von Neumann count rates, its violation by the explicit continuous-time binary readout, and the quantitative conversion of an excess into a dissipation bound. A search did not establish priority. [Riechers and Crutchfield on correlations hidden from power spectra](https://doi.org/10.1103/PhysRevResearch.3.013170) · [Flomenbom and Silbey on two-state kinetic data](https://doi.org/10.1103/PhysRevE.78.066105) · [Skinner and Dunkel on hidden dissipation from waiting times](https://arxiv.org/abs/2105.08681)

A closer precedent is Dobrynin and Stroujkova's November 2026 preprint. For a specified four-state sensor family their two switching statistics decide whether its reversible trajectory law admits an equilibrium realization. Their entropy-production bound uses the first two short-time persistence derivatives. The present statistics are the two filter throughputs at a *fixed nonzero sampling interval*. Their feasible region above quantifies over all finite hidden detailed-balance chains; an interior point guarantees a realization of those two totals. It need not realize other statistics of the original trajectory. The broad conclusion that time-symmetric observations can force hidden dissipation already has direct precedents. [Dobrynin and Stroujkova, equations 6–7 and discussion](https://arxiv.org/abs/2611.24898) · [Skinner and Dunkel](https://math.mit.edu/~dunkel/Papers/2021SkDu_PRL.pdf)

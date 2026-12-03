# A reversible hidden system with a second sampling interval

The [single-clock inequality and driven counterexamples](debiaser-hidden.md) compare the two long-run throughputs from a cascade at one cadence. One extra disagreement counter yields a sharper equality test. This note assumes a stationary finite irreducible continuous-time jump process with ordinary detailed balance and a nonconstant deterministic binary label. Let $R=R(\Delta)$ be the first-filter outputs per raw sample. Write $R'=R(2\Delta)$ for the first-filter outputs per *decimated* input sample at twice the spacing. Let $z$ be the ratio of the second to first filter outputs at the original cadence. Then
$$
 \boxed{\quad \tfrac14 < z\ \le\ \frac{R'}{2(R+R')}\ \le\ \frac{1-2R}{3-4R}.\quad}
$$
Equality in the middle test $z=R'/[2(R+R')]$ is equivalent to the binary label having autonomous two-state Markov kinetics. This includes biased as well as balanced switches. Thus a reading of $R'$ pins down exactly what the cascade should report for an autonomous switch. A value below that prediction detects several visible relaxation rates under the equilibrium assumptions. A value above it rules out those assumptions at population level.

## Derivation

Let $P=e^{\Delta Q}$, $f=\pm1$ be the label, $G$ multiplication by $f$, and use the stationary inner product. The spectrum of $P$ is in $(0,1]$. The within-label transition kernel is $A=(P+GPG)/2$. Put $v=(I-P)f/2$ and $p=2R=\langle f,(I-P)f\rangle/2$. Summing over rejected pairs between emissions gives $4z-1=\langle v,(P^{-1}-A)^{-1}v\rangle/p$. The [one-clock proof](debiaser-hidden.md) derives this expression from literal filter steps.

Since $GPG\le I$, the quadratic form $P^{-1}-A$ dominates $P^{-1}-(I+P)/2$. The latter annihilates constants. Restrict the variational inverse bound to the source vector $v$, which is orthogonal to constants. More explicitly, the inverse quadratic form is the maximum of $2\langle v,y\rangle-\langle y,(P^{-1}-A)y\rangle$ over all $y$; replacing its last operator by the smaller one gives an upper bound with the same finite maximum on the centered subspace. Consequently
$$
 4z-1\ \le\ \frac{\langle f,(I-P)P(2+P)^{-1}f\rangle}
                         {\langle f,(I-P)f\rangle}.
$$
In the spectral measure of $f$, reweight each eigenvalue $x$ by $1-x$ and normalize to a probability distribution. This removes the constant mode. The last quotient is $E[x/(2+x)]$. Its mean eigenvalue is $E[x]=(R'-R)/R$. Strict concavity of $x/(2+x)$ gives the stated middle bound, with strict inequality if the centered label sees two or more distinct eigenvalues. If it sees just one, the label is an eigenfunction after centering, the class exit rates are constant, and the exact two-state cascade formula attains equality. For the last inequality, in the original probability spectral measure $\langle f,f\rangle=1$ and $\langle f,Pf\rangle=1-4R$. Reweighting by the decreasing function $1-x$ weakly decreases the mean, as follows immediately from nonnegative variance. Equality in the final one-clock envelope requires the *uncentered* sign to see just one eigenvalue, which for a nonconstant label forces balanced occupancy.

State-dependent independent detector errors can be included in the upper inequalities by enlarging a sampled microstate to $(i,y)$, with $y$ its detector sign. The augmented transition kernel is $P_{ij}e_j(y')$, stationary for $\pi_i e_i(y)$. On this support it is reversible and positive semidefinite; its nonzero spectral part acts on functions of $i$. The variational upper bounds extend by the positive-definite approximation $(1-\epsilon)P_{\rm aug}+\epsilon I$ and continuity of the first-success resolvent. This yields a non-strict lower bound $z\ge1/4$ here. Correlated instrument noise and measurement-induced changes to the hidden state require their own model. On a two-state source, extra bit-blind counters can identify independent detector errors. [Noisy readout characterization](debiaser-readout.md)

The [independent exact checker](check_debiaser_equilibrium.py) solves for the full stationary law of the literal two-stage filter, retaining the pending bit and the previous hidden state. It verifies the inequalities and the middle equality criterion on 24 equilibrium readouts, and directly reproduces the driven ring's one-clock excess $5/264$. Run `python3 -B complexity/algorithm-first/off-contract/check_debiaser_equilibrium.py`. All statements here concern limiting expectations.

## A finite experiment with a validity guarantee across hidden-state models

A single stationary trace can mix arbitrarily slowly across models. A different acquisition design gives a finite-sample guarantee without a microscopic mixing-time bound. Obtain $n$ **independent stationary runs**, each comprising $m$ disjoint raw pairs. Within each run let $K$ count accepted pairs and $C$ count all changes between consecutive emitted signs. Both are unchanged by relabeling the signs. This requires comparing *overlapping* neighboring emissions within each run; the original second counter only compares disjoint pairs. Let $p=2R$, $w=4r_2$ and $B(p)=2p(1-p)/(3-2p)$. Fix a tangent point $0<p_0\le1/2$ independently of the test data, and write $a=B'(p_0)$ and $S=(C-aK)/m$.

Under every ordinary detailed-balance model in the one-clock theorem, $E[S]\le B(p_0)-a p_0$. The proof is the same boundary argument as for the entropy-production bound: $E[K]=mp$, $E[C]\le mw$, and $w\le B(p)\le B(p_0)+a(p-p_0)$ by concavity. Since $0\le a\le1$ and $0\le C\le K\le m$, the score lies in an interval of length one. Hoeffding's inequality therefore supplies a level-$\alpha$ rejection rule
$$
 \overline S > B(p_0)-a p_0+\sqrt{\log(1/\alpha)/(2n)} .
$$
Dependence of the microscopic samples *within* a run is allowed. Cutting one long correlated record into pieces does not supply the independent runs required here. Changing the tangent after inspecting the same data would also require accounting for that selection.

For the specified four-state ring, choosing $p_0=3/10$ gives $w-B(p_0)=1/88$. At most one consecutive-emission change is lost at the right edge of any run, so the alternative mean score exceeds the reversible ceiling by at least $1/88-1/m$. At $m=264$ the gap is at least $1/132$. Taking $n=104400$ independent runs suffices for both false-positive and false-negative probabilities at most 5% by the two one-sided Hoeffding bounds. This is a conservative sufficient design, with 528 raw samples per run. The much smaller three-standard-error estimate for a *single specified ring model* answers a different statistical question. [Model-specific precision calculation](debiaser-precision.md)

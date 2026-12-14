# A walk whose bias first shows up exactly when it disappears

Start an iid random walk at the identity of the Heisenberg group of order $p^3$, for an odd prime $p$. At each time an observer learns the conjugacy class of the current position. Compare the walk with a simulator that draws an independent uniform group element at each time. There is a strictly positive rational step law with all three properties below.

* Every individual class has exactly the simulator's law, forever.
* The **entire class history** first differs from the simulator at time $p$.
* The **full position** first becomes exactly uniform at that same time $p$, and stays uniform thereafter.

In higher dimension there are two sharp answers to how long the observer must watch. On the group of order $p^{2n+1}$, $p$ observations certify that the step law is uniform. To identify an arbitrary positive rational step law up to conjugacy requires exactly $np+1$ observations in the worst case. These are statements about joint probability laws from a known starting state.

## What the observation records

Write $H=\mathbb F_p^{2n}$ and $G=H\times\mathbb F_p$, with product
$$
 (x,y,z)(u,v,w)=(x+u,y+v,z+w+x\cdot v),\qquad x,y,u,v\in\mathbb F_p^n.
$$
Conjugation fixes the horizontal coordinate $a=(x,y)$ and changes $z$ by a linear functional of $a$. All linear functionals occur, because the alternating form $(b,a)\mapsto b_x\cdot a_y-a_x\cdot b_y$ is nondegenerate. Thus a class reveals $a$ always, and reveals $z$ precisely at $a=0$.

Let $\eta(a)$ be the horizontal increment probability and $\nu_a$ the conditional distribution of its central coordinate. From a position history one reads every horizontal increment by differencing. Conditioned on a horizontal word $a_1,\ldots,a_k$, the central increments are independent, with respective laws $\nu_{a_j}$. The final center is their sum plus a deterministic term depending only on the horizontal word. In particular, for a word of horizontal sum zero the observable final center gives the convolution $\nu_{a_1}*\cdots*\nu_{a_k}$ after removing this known translation.

**Observation criterion.** Two positive step laws have the same class-history law through time $m$ precisely when they have the same $\eta$ and the same convolution on every zero-sum horizontal word of length at most $m$. Necessity follows by conditioning on the word. For sufficiency, split each horizontal path at its successive returns to zero. Conditioned on the path, the center differences across completed segments are independent and have the specified convolution laws up to the known translations. The unfinished last segment reveals only its horizontal coordinates.

## Sharp time to detect a biased simulator

Write $U$ for the uniform law on the center, $U_G$ for the uniform group law and $J=\delta_0-U$. Then $U*J=0$ and $J*J=J$. Take $n=1$, write $X=(1,0,0),Y=(0,1,0)$ and choose rational $0<\varepsilon<1/(p-1)$. Use uniform horizontal increments. At the horizontal labels of $X,Y$ use $\nu_X=U+\varepsilon J$ and $\nu_Y=U-\varepsilon J$ respectively; use $U$ elsewhere. Every entry is strictly positive.

A nonempty word in the two distinguished labels can return to zero only if the two letter counts are both multiples of $p$. Thus every zero-sum word shorter than $p$ contains a uniform central increment and has uniform central convolution. The observation criterion gives agreement with the simulator up to $p-1$. At length $p$ the only exceptions are the constant words $X^p,Y^p$. Their central laws are $U+\varepsilon^pJ$ and $U-\varepsilon^pJ$, and neither path returns to zero earlier. The two words have probability $p^{-2p}$ each. Writing $D_p$ for the total variation distance of the two history laws and $\delta=\|\mu-U_G\|_{\rm TV}$ for step distance gives the exact values
$$
 \delta=2p^{-2}\varepsilon(1-1/p),\qquad
 D_p=2p^{-2p}\varepsilon^p(1-1/p)
     =[2(1-1/p)]^{1-p}\delta^p.
$$

The full group endpoint behaves differently. Embed $J$ in the center of $G$ and abbreviate point masses by their group elements. In the group algebra,
$$
 \mu^{*k}=U_G+(\varepsilon/p^2)^k (X-Y)^k*J .
$$
Indeed the signed summand in $\mu$ has mass zero, and $J$ is a central convolution idempotent. For $1\le k<p$, only the word $X^k$ has horizontal endpoint $(k,0)$ in that expansion, so its signed fiber is nonzero. At $k=p$ the two pure words cancel since $X^p=Y^p=e$ and $p$ is odd. A mixed word with $b$ copies of $X$ has central coordinate equal to its number of $X$-before-$Y$ pairs modulo $p$. Rotating its first letter to the end changes that coordinate by $b$ modulo $p$, whichever letter moved. Each cyclic orbit therefore distributes equal signed mass across its central fiber, which convolution with $J$ kills. This proves exact mixing at step $p$. Before that time single classes agree by the history calculation, and from $p$ onward the position is uniform.

For any $n$, any step law with a biased horizontal marginal is detected in one observation. If its marginal is uniform and it has a nonuniform conditional law $\nu_a$, repeat $a$ for $p$ steps. This returns to horizontal zero and reveals $\nu_a^{*p}$ up to translation. Some nontrivial Fourier coefficient of $\nu_a$ is nonzero, and its $p$th power is again nonzero. This proves sufficiency of $p$, even for real probabilities with zeros. The preceding two-label example embeds into any $n$ by using one $x$ coordinate and its paired $y$ coordinate and keeping the horizontal marginal uniform on all of $H$.

For $n=1$ and uniform horizontal marginal this argument also gives a modulus of separation. Some $a$ has $\|\nu_a-U\|_{\rm TV}\ge\delta$. Parseval and Cauchy–Schwarz give a nontrivial character $c$ with $|\widehat\nu_a(c)|\ge 2\delta/\sqrt{p-1}$, using the unnormalized Fourier transform of the probability masses. Conditioning on the repeated word and testing this character gives
$$
 D_p\ \ge\ \tfrac12 p^{-2p}(2\delta/\sqrt{p-1})^p .
$$
The construction attains exponent $p$. Its small one-copy discrepancy can become arbitrarily large on a direct product of independent copies: at each time $1,\ldots,p-1$ the full endpoint distances approach one, while the class histories still coincide. At time $p$ the endpoint distance is zero and the history distance approaches one. For each unequal pair of one-copy laws, count across copies an event with distinct probabilities and use the law of large numbers.

## Sharp time to identify a rational step law

**Theorem.** On $G$ with $n\ge1$, two strictly positive rational step laws have identical class-history laws through time $np+1$ if and only if they are conjugates by one fixed group element. There are positive rational nonconjugate laws that agree through time $np$.

Take $\zeta=e^{2\pi i/p}$ and $f_a=\sum_z\nu_a(z)\zeta^z$, with $f'_a$ for the second law. By the repeated-letter experiment, equality through $p$ yields $(f'_a)^p=f_a^p$ for each $a$. Since the coefficients are rational and $\Phi_p(T)=1+\cdots+T^{p-1}$ is irreducible over $\mathbb Q$, $f_a=0$ exactly when $\nu_a=U$. For $f_a\ne0$, write $f'_a=\zeta^{s_a}f_a$ for the unique $s_a\in\mathbb F_p$. Then $\nu'_a$ is precisely $\nu_a$ translated by $s_a$: the difference of these two rational probability vectors evaluates to zero at $\zeta$, so is constant by the same minimal polynomial, and has mass zero.

Let $D=\{a:f_a\ne0\}$. On a zero-sum word in $D$ with letter counts $m_a$, equality of central convolutions holds exactly when $\sum m_as_a=0$ in $\mathbb F_p$, since the Fourier product at $\zeta$ is nonzero and the proposed translation is by this sum. Every word meeting the complement automatically gives equal uniform convolutions. It remains to show that the short relations force $s$ on $D$ to agree with a single linear functional on $H$.

Choose a basis $B\subset D$ of the span of $D$ and extend its assigned values linearly on that span. Each $d\in D\setminus B$ has a relation with the basis, with nonzero coefficient at $d$ and at most $2n+1$ nonzero coefficients altogether. Any such relation has a nonzero scalar multiple whose **positive residue representatives** sum to at most $np+1$. For support size $L\le2n$, compare the relation and its negative: the two sums add to $Lp$. For $L=2n+1$, if the coefficient sum is zero modulo $p$, those sums are multiples of $p$, and the smaller is at most $np$. Otherwise scale the coefficient sum to $1\pmod p$. If the representative sum exceeds $np+1$, it is at least $(n+1)p+1$, making the negative sum at most $np-1$. This proves the bound. The resulting counts give an observed zero-sum word of the required length, forcing $s_d$ to equal the extension at $d$. This also covers $d=0$. Extend the functional from the span to all of $H$. It acts on the center as conjugation by a fixed group element; uniform fibers are invariant. Conversely, conjugating every increment simultaneously preserves each class along the entire walk.

For sharpness, choose a basis $d_1,\ldots,d_{2n}$ of $H$ and the unique $d_{2n+1}$ making their list satisfy the relation with coefficient vector
$$
                 (1,-1,1,-1,\ldots,1,-1,1).
$$
The labels are distinct and the relation space is its span. Both laws have uniform horizontal marginal. Set $\nu_d=U+\varepsilon J$ at all these labels for the first law and use $U$ elsewhere. For the second law translate just the final distinguished law by $1$. Any zero-sum word that can distinguish the two uses only the distinguished labels and its final label count is nonzero modulo $p$. Its counts modulo $p$ must equal a nonzero multiple of the displayed vector. With the last count congruent to $j\in\{1,\ldots,p-1\}$, the least possible length is $np+j$, one contribution of $p$ per opposite pair. Length $np+1$ is attained. The two laws therefore agree through $np$ and differ at $np+1$.

Rationality has observable consequences. For $p\ge5$ take only one nonzero distinguished horizontal label $a$. On its fiber put $\nu(z)=p^{-1}(1+t\cos(2\pi z/p)+t\cos(4\pi z/p))$, $0<t<1/2$. For the second law translate the second cosine by one site and leave the first alone. The first harmonic forces any common translation to be zero, while the second harmonic has changed. Yet every zero-sum word supported on $a$ has length divisible by $p$, so its two convolution powers coincide: at each harmonic the Fourier ratio is a $p$th root of unity. With uniform laws on the other fibers, the two walks agree on **every** class history and are nonconjugate.

Consequently exact identification of rational step laws has no uniform inverse modulus up to conjugacy when $p\ge5$, even with all entries bounded away from zero. Approximate the two positive real laws just constructed by positive rational laws. Their distance modulo the finite conjugation group stays bounded below. At any fixed horizon their history distance tends to zero, since finite history probabilities are polynomials in the step masses. This contrasts with the explicit power-law estimate for certifying uniformity.

For arbitrary real step laws with positive horizontal marginal the same proof gives a complete description of the ambiguity. For each nontrivial frequency $c$ separately, set $f_a(c)=\sum_z\nu_a(z)\zeta^{cz}$. Two laws with the same horizontal marginal agree on every history exactly when, for each $c$, there is a linear functional $L_c:H\to\mathbb F_p$ such that $f'_a(c)=\zeta^{L_c(a)}f_a(c)$ for all $a$. Indeed the repeated-letter experiment gives phase ratios on the support of each frequency, and the same short relations make those phases linear there. Conversely all such phases cancel on every zero-sum word, giving equality by Fourier inversion. Thus $np+1$ still suffices to distinguish any two *observationally inequivalent* real laws. For rational laws, Galois conjugation ties all frequencies to the functional at frequency one, yielding the single fixed conjugation above.

## Where the thresholds come from

The coefficient products on zero-sum words are the invariant monomials for the diagonal action of the dual of $H$ on the indexed Fourier coefficients. The number $np+1$ is already known in invariant theory as the separating Noether number of $C_p^{2n}$. The proof above realizes it as a history length for positive rational random walks. Exact finite-time mixing by convolution also has an established literature, beginning in particular with square roots of the uniform law studied by Diaconis and Shahshahani. The mixed-word rotation gives a direct proof for this particular signed construction. Priority of the simultaneous endpoint/history example has not been established. [Schefler, Zhao and Zhong on separating invariants](https://arxiv.org/abs/2503.01296) · [Domokos on zero-sum monomials](https://real.mtak.hu/70000/) · [Diaconis and Shahshahani on convolution roots](https://statistics.stanford.edu/technical-reports/square-roots-uniform-distribution-compact-groups)

Run `python3 -B observation/conjugacy-class-walks/check.py` from the repository root for exact finite checks.

## Related experiment

[Partial control and shared references](../../complexity/foundations/class-readers.md)
extends the return-word argument to controlled directions and several
step laws used on the same state. On the gauge groups with two central
dimensions, rationality still allows independent phases on different
frequency lines. Every solo history can agree while two mixed calls
distinguish the devices.

# Exactly uniform schedules for finite Heisenberg walks

Five prescribed cyclic subgroup averages on the Heisenberg group of order $p^5$ can reach the uniform law in five steps. In horizontal coordinates their generators are $e_1,e_2,e_3,e_4,-\sum_i e_i$, with a central lift of one on the last generator and zero elsewhere. The alternating form specified below makes that order exact. Deleting any one gate leaves generators of the entire group. The remaining gates can still approach uniformity, but every finite word fails to attain it.

A schedule is a fixed word chosen in advance, with arbitrary repetitions and fresh independent uniform samples. The criteria below concern its terminal law. A rule that selects the next gate based on previous samples or the current group element belongs to a different model.

## A seed translation criterion

Fix an odd prime $p$. Let $V,W$ be vector spaces over $\mathbb F_p$, let $\omega:V\times V\to W$ be alternating bilinear, and give $V\times W$ the law
\[
(v,z)(v',z')=(v+v',z+z'+\omega(v,v')/2).
\]
At each step independently sample a uniform element of a prescribed subgroup and multiply on the right. Each subgroup in these coordinates is a linear subspace: commutators contain $(0,\omega(v,v'))$, powers give scalar closure, and multiplication followed by subtracting half the commutator gives vector-space addition.

Use the direct sum $E$ of the gate subspaces as seed space, with seed $s=((v_j,z_j))_j$. The endpoint is $(As,Q(s)+L(s))$, where $As=\sum_jv_j$, $Q(s)=\frac12\sum_{i<j}\omega(v_i,v_j)$, and $L(s)=\sum_jz_j$. For each nonzero $\lambda\in W^*$, let $B_\lambda$ be the polar form of $\lambda Q$, defined by $B_\lambda(u,v)=\lambda(Q(u+v)-Q(u)-Q(v))$.

**Criterion.** The endpoint is exactly uniform if and only if $A$ is onto and for every nonzero $\lambda\in W^*$ there is an $r_\lambda\in\ker A\cap\operatorname{rad} B_\lambda$ with $\lambda L(r_\lambda)\ne0$. When $W=\mathbb F_p$, one such seed direction suffices. Translating any seed by $t r$ fixes its horizontal output and takes its central output through every value exactly once as $t$ ranges over $\mathbb F_p$. A rank computation finds this direction or certifies failure.

To prove necessity and sufficiency, use the additive characters of the output coordinates, which suffice to test uniformity as a distribution on the underlying set. For fixed nonzero $\lambda$, the expectation at horizontal frequency $\alpha\in V^*$ is proportional to the sum of $\exp(2\pi i f(s)/p)$, where $f=\lambda Q+\lambda L+\alpha A$. For a homogeneous quadratic $q$ with polar form $B$ and a linear form $l$, the squared absolute value of this unnormalized sum is
\[
|E|\sum_{r\in\operatorname{rad} B}\exp(2\pi i l(r)/p).
\]
Indeed, express the double sum by differences of inputs, sum the characters $B(r,-)$, and use $q(r)=B(r,r)/2=0$ on the radical. Hence the sum vanishes exactly when $l$ is nonzero on the radical. Taking $q=\lambda Q$, some $\alpha$ makes $\lambda L+\alpha A$ zero on the radical exactly when $\lambda L$ vanishes on the kernel of $A$ restricted to that radical. Characters with $\lambda=0$ require $A$ to be onto. Finally, translating by $t r$ in the scalar case adds $tL(r)$ to the center, since $Q(r)=0$ and $B(r,-)=0$.

## Testing a gate library with arbitrary reuse

Take $W=\mathbb F_p$ with nondegenerate $\omega$. If a gate contains the center, a uniform word exists exactly when the projected gate subspaces collectively span $V$. A word using all gates gives horizontal surjectivity, and the independent uniform center sample makes the joint output uniform. Otherwise each gate is the graph of a linear lift $l_U:U\to\mathbb F_p$ on an isotropic subspace $U\subset V$. Keep separate labels for gates with the same $U$.

Form a finite directed graph with states $(x,z)\in V\times\mathbb F_p$. For each labeled gate $U$, allow
\[
(x,z)\longrightarrow(x+u,z+l_U(u))\quad (u\in U, x\in U^\perp).
\]
**Library criterion.** A uniform word exists exactly when the projected subspaces span and the graph connects $(0,0)$ to some $(0,z)$ with $z\ne0$. In particular a broad gate library can generate the whole group and still fail every finite word. Every edge has a reverse labeled by the same gate, since $U$ is isotropic.

For the proof, given a prospective radical seed $r=((u_j,l_{U_j}(u_j)))_j$ with $\sum_j u_j=0$, let $x_j=\sum_{i<j}u_i$. Pair the polar form against an arbitrary seed supported at gate $j$. The value on its horizontal part $v\in U_j$ is $\omega(x_j+u_j/2,v)=\omega(x_j,v)$, since $U_j$ is isotropic. Thus the seed translation criterion is exactly the nonzero lift sum of a closed horizontal path based at zero. Conversely take a path and append gates whose projections complete the horizontal span. Extend the seed direction by zero over the appended gates. The horizontal path has returned to zero, so the radical condition continues to hold. The graph has $p^{\dim V+1}$ states and at most $p^{\dim V+1}\sum_U p^{\dim U}$ labeled transitions. A shortest graph path uses at most $p^{\dim V+1}-1$ transitions, after which at most $\dim V$ gates are needed for horizontal span.

For example in dimension two use one lifted gate per line, with at least two lines present. The generating library covers the noncommuting horizontal directions and generates the center by commutators. Yet whenever $x\ne0$ the only permitted line in the graph is $\mathbb F_p x$, so each excursion away from zero follows a single linear lift and returns with zero accumulated center. Arbitrary repetitions still cannot mix exactly. Two different lifts over the same line would instead give a two-edge path with nonzero lift sum.

## Optimal-length words that are almost all wrong

Use $V=\mathbb F_p^n\oplus \mathbb F_p^n$ and $\omega((a,b),(a',b'))=a\cdot  b'-b\cdot  a'$. Prescribe the $2n+1$ cyclic gates with generators
\[
X_i=((e_i,0),0),\quad  Y_i=((0,e_i),0),\quad  T=((\textstyle\sum_i e_i,0),1).
\]
A cyclic gate samples a uniform multiple of its generator. If a word uses each gate exactly once, it is uniform **if and only if no $Y_i$ lies strictly between $X_i$ and $T$**. Every unsuccessful order has total variation distance exactly $(p-1)/p^2$ from uniform. Since there are $p^{2n+1}$ group elements and each gate has only $p$ choices, the successful words are shortest possible.

Fix horizontal output $(a,b)$. The free seed is the multiple $t$ of $T$, with $X_i$ using seed $a_i-t$ and $Y_i$ using $b_i$. The central coordinate as a function of $t$ has coefficient
\[
1+\sum_i(\sigma(T,Y_i)-\sigma(X_i,Y_i))b_i/2,
\]
where $\sigma(A,B)=1$ if $A$ precedes $B$ and $-1$ otherwise. Only straddling indices contribute terms, and their coefficients are $\pm1$. Without straddling the coefficient is one in every fiber. With straddling it vanishes on exactly $1/p$ of all horizontal endpoints, giving a point mass there and a uniform center elsewhere. This proves the claimed distance. For instance, $X_1 X_2 T Y_1 Y_2$ mixes exactly, whereas $X_1 Y_1 X_2 T Y_2$ has distance $2/9$ at $p=3$.

Assign all gates independent uniform locations in $[0,1]$ and sort them. Conditional on the location $t$ of $T$, a given $Y_i$ lies between $X_i$ and $T$ with probability $\int_0^1 |u-t|\,du=(t^2+(1-t)^2)/2$, independently over $i$. The exact fraction of successful orders is therefore
\[
\int_0^1 (1-(t^2+(1-t)^2)/2)^n\,dt\le(3/4)^n.
\]
Moreover, no proper sublibrary can mix in any number of steps. Deleting a $Y_i$ loses horizontal span. When $T$ is omitted all lifts are zero. If any $X_i$ is omitted, all remaining lifts are restrictions of the single functional $(a,b)\mapsto  a_i$, including the lift of $T$. In either case $L$ vanishes on $\ker A$ for every word, precluding exactness. For $n\ge2$ the $X_i$ and $T$ gates even project to different lines in the same isotropic space. Their lifted relation is detected only collectively.

## Every deletion preserves generation but destroys exact mixing

Let $V=\mathbb F_p^4$ and choose the alternating form with upper-triangular entries $\omega_{12}=0,\omega_{13}=1,\omega_{14}=0,\omega_{23}=-1,\omega_{24}=1,\omega_{34}=-1$. Its Pfaffian is $-1$, so it is nondegenerate for every odd $p$. There are five cyclic gates. The first four use the coordinate vectors $e_j$ with zero lift. Gate five is $-\sum_{j=1}^4 e_j$ with lift one.

The word $1,2,3,4,5$ mixes exactly in five steps. The vector of all ones is a radical seed: the successive partial sums are perpendicular to the current gate at each step, and the path closes with lift sum one. Horizontal surjectivity is immediate. Swapping gates two and three fails, since the only possible closing seed directions are multiples of this one and $\omega(e_1,e_3)=1$. The support cardinality bound gives a minimum length of five.

Deleting any one of the five gates leaves a horizontal basis. Any such basis generates the group under the group law, since a bracket of some two basis vectors is nonzero and hence generates the center. All the lift values on that basis extend a single horizontal linear functional, however, so $L=\ell A$ for every word in that sublibrary, even with arbitrary repetitions. Exact mixing is then impossible. Asymptotic mixing still holds by repeating a sweep of the surviving gates. Its increment distribution assigns positive probability to the identity and to every individual subgroup element, so the sweep is an irreducible aperiodic walk on the finite group.

In the preceding $2n+1$-gate family, omitting $T$ or an $X_i$ likewise leaves generators of the entire group, but omitting a $Y_i$ loses horizontal generation. The circuit above gives the stronger separation for every deletion in one library.

## Several central coordinates need separate seed directions

Take $V=\mathbb F_p^2$, $W=\mathbb F_p^2$, and use $\omega((a,b),(a',b'))=(0,ab'-ba')$. Run $X,Y,T,Z$ with respective generators $((1,0),(0,0))$, $((0,1),(0,0))$, $((1,0),(1,0))$, and $((0,0),(0,1))$. For fixed horizontal output $(a,b)$, let the free seeds of $T$ and $Z$ be $t,z$. The central output is $(t,z+ab/2-bt)$, a bijection for all $a,b$. However, a direction $r\in\ker A$ must have $X$-seed minus its $T$-seed and zero $Y$-seed. Pairing with a $Y$-variation in the polar form of the second central coordinate forces its $T$-seed to be zero if the polar form is to vanish. Thus the common radical in $\ker A$ shifts only the second coordinate. Exactness can hold without a common seed subspace sweeping the center through constant translations. If desired, add a second independent horizontal pair with bracket in the first central coordinate and append its two zero-lift gates. Their seeds are fixed in each horizontal fiber, so the same conclusion holds with the bracket spanning all of $W$.

## Antecedents and checks

Kawada and Itô characterize idempotent probability measures as subgroup averages. Amir et al. formulate exact finite group mixing as a factorization in the group algebra with Bernoulli increments and study mixing lengths. Kanai et al. study the same uniform-product condition for ordered subgroup factorizations with freely chosen subgroups and record that order dependence itself was already known to Miller in 1913. The gates here are prescribed subgroup averages, with an exact test for a single word and a graph test for the existence of any word in a fixed library. Related odd-prime stabilizer methods represent Pauli projection and phase calculations with linear and quadratic forms. The proof here uses the elementary quadratic character-sum cancellation directly. These sources supply the standard tools. Priority of the seed translation characterization, graph criterion and order examples remains unverified. [Kawada–Itô](https://doi.org/10.11429/ppmsj1919.22.12_977) · [Amir et al.](https://arxiv.org/abs/2501.17806) · [Kanai et al., §§1–2](https://arxiv.org/html/2302.02831) · [Hostens, Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0408190)

Run `python3 -B geometry-physics/finite-heisenberg-mixing/check.py` from the workspace root. The checker builds endpoint counts by direct group multiplication, independent of the radical criterion being tested.

# Which permutations of equilibria can real payoff loops induce?

An algebraic equation has a finite set of roots. Moving the coefficients around a loop avoiding collisions can permute them. Ask the inverse question for a game, with the additional requirements that every branch stay real, be a probability distribution, and remain a Nash equilibrium. Include **every** Nash equilibrium, even those on the boundary if any arise.

**Theorem.** For every $n\ge2$ there is a two-parameter affine family of finite games on a disk with $2n-3$ points removed. Each player has two actions and each player's payoff difference depends on at most three other players. At every allowed parameter the game has exactly $2n-1$ equilibria, all fully mixed and regular. Continuing them around loops gives precisely
$$ S_n\times S_{n-1} $$
on two disjoint sets. The two sets have opposite signs of the Jacobian of indifference equations. Only two players need a parameter-dependent payoff, each an additive shift of the difference between its actions. The required number of players is $\Theta(\log n)$ under the stated bound on the number of other players.

For $n=3$, five isolated equilibria persist throughout the allowed region. At the end of a payoff loop three can have cycled while two have exchanged places. There is no continuous choice of even one equilibrium over the region. The theorem is about continuation, with no assumption about a learning dynamic tracking these solutions.

## 1. Two inverse functions

For $d\ge2$ let $P_d^a(Z)=Z^d-aZ$. Use $P=P_n^{1/4}$, and $Q=P_{n-1}^{1/128}$ for $n>2$, or $Q(Z)=Z$ for $n=2$. Write $w=u+iv$ in the open unit disk. Remove all critical values of both polynomials. For $P_d^a$ the $d-1$ simple critical points have $Z^{d-1}=a/d$, with distinct images $-a(1-1/d)Z$. For $P$ the critical radius is at least $1/64$, since $(1/8)^{n-1}\le1/(4n)$. For $Q$ it is less than $1/128$ when present. Both sets lie inside the disk.

The branches of $P(Z)=w$ are permuted by the full symmetric group. Small loops around its branch values give transpositions by the local quadratic form at a simple critical point. These loops, brought to a common base point, generate a transitive group. Indeed over the punctured complex plane the inverse surface is the plane minus finitely many points and is connected, and all punctures lie inside the disk, so the same generators suffice there. Transpositions acting transitively generate the full symmetric group by connectivity of their edge graph. Each such loop acts trivially on the inverse of $Q$ since it surrounds no branch value of $Q$. Interchange $P,Q$ to get the other factor independently.

## 2. Force the boundary to point inward

Identify the unit strategy square with $z=x-1/2+i(y-1/2)$. Let $\delta=1/(100n)$ and $\rho=\delta/4$. Set
$$
 F_w(z)=\rho^{2n-1}\big[P((z+\delta)/\rho)-w\big]\,
                \overline{\big[Q((z-\delta)/\rho)-w\big]}.
$$
Every inverse root of either polynomial has modulus less than two by the triangle inequality. The two clusters of zeros lie in disjoint disks about $-\delta$ and $\delta$, each of radius $2\rho$. All are simple as real zeros, with positive Jacobian determinant for the first cluster and negative for the second, by holomorphicity and conjugation.

On the boundary of the square, factor out $z^n\bar z^{n-1}=z|z|^{2n-2}$. Each of the remaining $2n-1$ factors differs from one by at most $3\delta$, since $|z|\ge1/2$. The whole product differs from one by less than $e^{0.06}-1<0.07$. Thus the real component of $F$ is strictly positive on the right and negative on the left. The imaginary component has the corresponding signs on the top and bottom. Subtracting the field points inward on the appropriate faces.

## 3. A game whose entire equilibrium set is the zero set

Each small assignment $a=T$ is implemented by two players with probabilities $a,b$ of action one. Their expected payoff differences (one minus zero) are respectively
$$ b-1/2,\qquad T-a.$$
When $0<T<1$, every equilibrium of the pair has $a=T,b=1/2$. In fact $a=0$ would force $b=1$ and $a=1$ would force $b=0$. An interior $a$ forces $b=1/2$, which forces $a=T$. Any expression affine separately in the other players' probabilities is implemented by its values at pure opponents' actions, by independence.

Use two input pairs to store $1/2+u/4$ and $1/2+v/4$. Evaluate the real and imaginary parts of $F$ in a feedforward arithmetic circuit using addition and multiplication of two real inputs and affine constants. Each internal gate stores an affine rescaling of its value into $[1/4,3/4]$. The rescaling exists by boundedness on the compact closed input boxes for $x,y,u,v$. Decode by the inverse affine expression at the next gate. Duplicate a wire through a fresh pair before multiplying it by itself, so each payoff is separately affine. Each gate uses at most two inputs in addition to its own output player in the partner's payoff. Repeated squaring and binary expansion give $O(\log n)$ gates, counting each complex multiplication as a constant number of real gates. This counts players, with no bound on coefficient precision.

Close the circuit with two pairs for $x$ and $y$ whose targets are
$$T_x=x_{\rm copy}-\operatorname{Re} F,\qquad
  T_y=y_{\rm copy}-\operatorname{Im} F.$$
Use separate rescaled copy gates for $x,y$ decoded in these expressions. At any putative equilibrium the feedforward pairs are forced for the given $x,y$. On $x=0$ the target is positive and on $x=1$ it is below one. The same best-response contradictions therefore rule out these endpoints, and likewise for $y$. Now indifference forces both field components to vanish. Conversely every zero gives a unique fully mixed equilibrium by filling in the gates. The targets of the closing pairs need not lie inside the square away from equilibrium.

For regularity, first eliminate all equations $b-1/2=0$. Next eliminate the feedforward gates in order, using their constant diagonal derivative $-1$ in the corresponding target-minus-output equations. The remaining Jacobian is that of $-F$ in $x,y$. Thus the full determinant is nonzero and its sign differs from the computed sign by one common factor. The usual fully mixed regularity test is precisely nonsingularity of the independent indifference equations. Finally with $N$ players and at most three other inputs per payoff difference these equations have degree at most three. The affine Bézout bound gives at most $3^N$ isolated nonsingular roots, proving the matching order of growth.

## What the inverse problem adds

[Datta's universality theorem](https://arxiv.org/abs/math/0301001) constructs games with prescribed algebraic sets of totally mixed equilibria. [Vigeral and Viossat](https://arxiv.org/abs/1601.01895) realize semi-algebraic sets through projections of binary game equilibria. [Etessami and Yannakakis](https://www.pure.ed.ac.uk/ws/files/17540438/Etessami_Yannakakis_2007_One_the_Complexity_of_Nash_Equilibria_and_Other_Fixed_Points_Extended_Abstract_.pdf) relate games and circuits for fixed points. The question here concerns the covering formed by all equilibria of an affine family, including which permutations can be obtained without passing through a singular game.

Two further tests matter. Which subgroups arise as the **entire** continuation group of an affine plane of games on a connected regular region? What survives if all actions are required to have rational payoffs of bounded bit length at the base point and throughout the description of the two affine directions? The circuit argument alone does not control this cost.

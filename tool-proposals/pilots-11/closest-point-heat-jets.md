# Closest-point heat jets detect extrinsic curvature

Let $M^m\subset\mathbb R^{m+c}$ be a smooth embedded submanifold patch, let $Ef=f\circ\mathrm{cp}$ extend a function by closest-point projection in a tube, and let $R$ restrict to $M$. Write $L=\Delta_{\mathbb R^{m+c}}$, $\Delta=\Delta_M$, and $D_j=RL^jE-\Delta^j$. These are local differential operators. With smooth initial data and a cutoff equal to one near the point of evaluation, they also give the differences of the ambient and intrinsic heat time derivatives at zero.

**Theorem.** $D_1=0$, $D_2$ has order at most two, and $D_3$ has order at most four. At every $q\in M$ and $\xi\in T_q^*M$,

$$
\sigma_4(D_3-3\Delta D_2)(q,\xi)
=8\left|\mathrm{II}_q(\xi^\sharp,\xi^\sharp)\right|^2.
$$

Here $\xi^\sharp$ denotes the tangent vector corresponding to $\xi$ under the induced metric, and $\sigma_j$ is the homogeneous degree-$j$ symbol (zero for operators of lower order). In particular, $D_2=D_3=0$ as operators on a connected patch if and only if the patch is an open subset of an affine plane. The quartic and the intrinsic curvature also determine the pointwise Gram form of $\mathrm{II}$.

## Laplacian in a normal frame

In a smooth orthonormal normal frame $n_1,\dots,n_c$, use tube coordinates $q(x)+\sum_\alpha y_\alpha n_\alpha(x)$. Write $A_\alpha=-(Dn_\alpha)^\top$, $A_y=\sum_\alpha y_\alpha A_\alpha$, and $H_\alpha=\operatorname{tr} A_\alpha$. Set $B_{ij}=g((I-A_y)\partial_i,(I-A_y)\partial_j)$, $P=B^{-1}$, and $C_i^\alpha=\sum_\beta y_\beta\langle\partial_i n_\beta,n_\alpha\rangle$. The coordinate metric and inverse have blocks

$$
G=\begin{pmatrix}B+CC^{\mathsf T}&C\\C^{\mathsf T}&I\end{pmatrix},
\qquad
G^{-1}=\begin{pmatrix}P&-PC\\-C^{\mathsf T}P&I+C^{\mathsf T}PC\end{pmatrix},
\qquad
\sqrt{\det G}=\sqrt{\det g}\det(I-A_y),
$$

where the tube is shrunk so that $\det(I-A_y)>0$. The density has normal logarithmic derivative $-H_\alpha$ at $y=0$. The mixed coefficients vanish there, and their summed normal derivatives in the divergence formula vanish since $\sum_\alpha\partial_{y_\alpha}C_i^\alpha=\sum_\alpha\langle\partial_i n_\alpha,n_\alpha\rangle=0$. Their tangential derivatives vanish along $y=0$, and the normal block differs from $I$ by $O(|y|^2)$. Consequently for every smooth tube function $g_0$,

$$
RLg_0=\Delta Rg_0+N_0 g_0,\qquad
N_0g_0=\left.\sum_\alpha(\partial_{y_\alpha}^2-H_\alpha\partial_{y_\alpha})g_0\right|_{y=0}.
$$

For $g_0=Ef$, the normal derivatives vanish and $RLE=\Delta$. At any tube point, the coefficient of the second tangential derivatives of $L$ is $P$, with polynomial

$$
p_y(\xi)=P^{ij}\xi_i\xi_j
=g((I-A_y)^{-2}\xi^\sharp,\xi^\sharp),\qquad
\left.\partial_{y_\alpha}p_y(\xi)\right|_{0}=2g(A_\alpha\xi^\sharp,\xi^\sharp).
$$

## The fourth-order symbol

Set $hf=LEf-E\Delta f$. The operator $h$ differentiates $f$ only tangentially, to order at most two, with second-derivative polynomial $p_y-p_0$. Since $Rh=0$, $D_2=RLh=N_0h$ and its degree-two coefficient polynomial is $N_0p_y$. Expanding $L^3E$ using $LE=E\Delta+h$ gives

$$
D_3=D_2\Delta+RL^2h=D_2\Delta+\Delta D_2+N_0Lh.
$$

In $Lh$, the purely tangential second derivatives of $L$ can give four derivatives of $f$, mixed derivatives give at most three, and purely normal derivatives give at most two. Normal differentiation of this tube operator acts only on its coefficients because $f=f(x)$. The degree-four polynomial of $Lh$ is thus $p_y(p_y-p_0)$. The product rule gives

$$
N_0\{p_y(p_y-p_0)\}=p_0N_0p_y+
2\sum_\alpha\left(\left.\partial_{y_\alpha}p_y\right|_0\right)^2.
$$

Each of the two compositions involving $D_2$ contributes $p_0N_0p_y$. Subtracting $3\Delta D_2$ leaves the square sum in the theorem, since $g(A_\alpha v,v)=\langle\mathrm{II}(v,v),n_\alpha\rangle$. The symbol convention that inserts $i\xi$ instead of $\xi$ gives the same fourth-order identity.

If $D_2=D_3=0$, the square sum vanishes for every $\xi$, and polarization gives $\mathrm{II}=0$. The tangent spaces then form a constant ambient subspace along every path, by the Gauss formula for differentiation of tangent vector fields. Connectedness places the patch in one affine translate of that subspace, where it is open by the inverse function theorem. For an affine plane, the closest-point extension is constant along its fixed normal directions, so all $D_j$ vanish.

## Recovering the normal Gram form

Let $b_1=\langle\mathrm{II}(X,Y),\mathrm{II}(Z,W)\rangle$, with $b_2,b_3$ the analogous pairings $XZ\mid YW$ and $XW\mid YZ$. Polarizing the quartic divided by eight gives $S=(b_1+b_2+b_3)/3$. With the curvature convention $\mathcal R(X,Y,Z,W)=b_3-b_2$ in the Gauss equation, $\mathcal R(X,Z,Y,W)=b_3-b_1$. Therefore

$$
b_1=S+\tfrac13\big(\mathcal R(X,Y,Z,W)-2\mathcal R(X,Z,Y,W)\big).
$$

This determines the Gram form of the linear map $\mathrm{II}\colon\operatorname{Sym}^2T_qM\to N_qM$. Two such maps with the same Gram form have the same kernel and a well-defined isometry between their images sending each second fundamental vector to its counterpart.

For the underlying closest-point identity $RLE=\Delta$ in the numerical PDE setting, see [März and Macdonald, *Calculus on surfaces with general closest point functions*](https://arxiv.org/abs/1202.3001).

Liu and Tsai estimate extrinsic curvature in arbitrary codimension using derivatives of the closest-point projections of rays. The quartic above uses time derivatives of ambient heat applied to scalar closest-point extensions. [Liu and Tsai, *Extrinsic Curvature Estimation by Closest Point Projection of Rays*](https://arxiv.org/abs/2610.33943).

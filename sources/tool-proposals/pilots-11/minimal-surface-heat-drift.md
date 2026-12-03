# Cubic signed-distance heat drift on minimal surfaces

Let $M\subset\mathbb R^3$ be a connected smooth embedded minimal surface patch. Choose a local unit normal $n$, set $A=(Dn)|_{TM}$, and denote Gaussian curvature by $K$. Near a point $q\in M$, let $d$ be the signed distance with $d(q+s n(q))=s$, extended smoothly with compact support. For the heat equation of unit diffusivity, the nearby zero of $e^{t\Delta_{\mathbb R^3}}d$ on the old normal line is at signed displacement

$$
s(t)=\frac{4}{3}\langle A,\nabla^2K\rangle(q)t^3+O(t^4).
$$

The cubic coefficient vanishes everywhere on $M$ exactly when $M$ is an open piece of a plane or of a right helicoid of some nonzero pitch. The vanishing condition is independent of choices of local normal and distance extension. By Codazzi it is the divergence condition $\operatorname{div}(A\nabla K)=0$ that Bisterzo and Savo derive from heat flow with characteristic-function initial data. They prove the corresponding geometric classification in space forms. Here the same criterion follows from the third time derivative with signed-distance initial data, and the Euclidean proof is included below. [Bisterzo and Savo, *Rigidity of an overdetermined heat equation and minimal helicoids in space-forms*, equation (1.7), Theorem C and §6](https://arxiv.org/abs/2507.08389).

## The heat coefficient

The parallel metric at signed height $s$ is $g_s=g((I+sA)\cdot,(I+sA)\cdot)$. Since $\operatorname{tr}A=0$, the volume factor is $1+Ks^2$. In these coordinates the ambient Laplacian is $\partial_s^2+h_s\partial_s+\Delta_{g_s}$, with

$$
h_s=\Delta_{\mathbb R^3}d=\frac{2Ks}{1+Ks^2}=2Ks-2K^2s^3+O(s^5).
$$

The first variation of $\Delta_{g_s}$ is $D=-2\operatorname{div}(A\nabla\,\cdot)$, from differentiation of the inverse metric and the vanishing first variation of area. Thus

$$
\Delta_{\mathbb R^3}^2d=s(2\Delta_g K-8K^2)+2s^2DK+O(s^3),
\qquad
(\Delta_{\mathbb R^3}^3d)|_M=4DK=-8\langle A,\nabla^2K\rangle.
$$

Here $\operatorname{div}A=0$ by Codazzi. Taylor expansion of the heat solution at $t=0$ and its unit initial normal derivative give the displacement. At the waist of the usual unit catenoid, with the outward radial normal, $A$ has entries $(-1,1)$ in the axial and azimuthal directions, while $K=-\operatorname{sech}^4 v$ has Hessian entries $(4,0)$. The signed coefficient is $-16/3$.

## Classification

On a small simply connected neighborhood of any nonumbilic point, take the holomorphic coordinate $z=x+iy$ obtained by integrating a square root of the nonvanishing Hopf differential. After normalization the metric and second fundamental form are $g=e^{2u}(dx^2+dy^2)$ and $\mathrm{II}=dx^2-dy^2$. In the convention $A=Dn$, the shape operator is the negative of the endomorphism associated to $\mathrm{II}$, which has no effect on the vanishing condition. The Gauss equation is $K=-e^{-4u}$ and $u_{xx}+u_{yy}=e^{-2u}$. The contraction vanishes precisely when $(\nabla^2 K)_{xx}-(\nabla^2 K)_{yy}=0$. Using the conformal Christoffel symbols gives

$$
(\nabla^2K)_{xx}-(\nabla^2K)_{yy}
=K_{xx}-K_{yy}-2u_xK_x+2u_yK_y
=4K\big(6(u_x^2-u_y^2)-(u_{xx}-u_{yy})\big).
$$

Consequently $V=e^{-6u}$ satisfies $V_{xx}=V_{yy}$. Set $r=x+y$, $s=x-y$. In a small rectangle in $(r,s)$, write $V=F(r)+G(s)>0$. Substitution in the Gauss equation gives

$$
(F+G)(F''+G'')-(F'^2+G'^2)=-3(F+G)^{7/3}.
$$

If both $F$ and $G$ are nonconstant on the respective intervals, choose a subrectangle where $F'G'\ne0$. Differentiate once in $r$ and once in $s$, and divide by $F'G'$. This yields

$$
\frac{F'''}{F'}+\frac{G'''}{G'}=-\frac{28}{3}(F+G)^{1/3}.
$$

A further mixed derivative gives zero on the left and $\frac{56}{27}(F+G)^{-5/3}F'G'\ne0$ on the right. Hence one summand is constant on the original rectangle, and both cannot be constant by Gauss.

Take $v=(x+y)/\sqrt{2}$, $\theta=(x-y)/\sqrt{2}$ if $F$ is nonconstant, and interchange the two coordinates otherwise. The metric is $e^{2u(v)}(dv^2+d\theta^2)$ and $\mathrm{II}=2\,dv\,d\theta$. The Gauss equation is $u''=e^{-2u}$. Its first integral is $(u')^2+e^{-2u}=a^2$ for some $a>0$, giving $e^u=a^{-1}\cosh(a(v-v_0))$. Now set $V_0=a(v-v_0)$, $\Theta=a\theta$, and $\ell=a^{-2}$. The scaled helicoid

$$
\ell(\sinh V_0\cos\Theta,\ \sinh V_0\sin\Theta,\ \Theta)
$$

has first fundamental form $\ell^2\cosh^2 V_0(dV_0^2+d\Theta^2)$ and second fundamental form $\pm 2\ell\,dV_0\,d\Theta$, depending on the normal. In $(v,\theta)$ these agree with both forms above for the positive sign, so the fundamental theorem of surfaces yields a local congruence. Either handedness is allowed.

If there are no nonumbilic points, minimality gives $A=0$ everywhere, so $M$ lies in a plane. Otherwise fix one local helicoid given by the argument, and normalize its coordinates by an ambient isometry. It is the regular real-analytic zero set $X\sin(Z/\ell)-Y\cos(Z/\ell)=0$. Its defining function restricted to the connected real-analytic minimal surface $M$ vanishes on a nonempty open subset, hence everywhere by analytic continuation. This also covers possible umbilics without taking limits in the curvature coordinates. As an embedded surface of the same dimension, $M$ is open in this helicoid.

Planes satisfy the vanishing condition directly. For a helicoid, a half-turn about the ruling through any point of the surface reverses its local normal and preserves the surface. A locally matching cutoff extension of $d$ can be made odd under this rotation. The exact heat flow then vanishes at the point for that extension. For any other compactly supported extension agreeing near the point, the Gaussian kernel bounds the local change by $O(e^{-c/t})$ for some $c>0$.

The signed-distance diffusion scheme uses diffusion and redistancing for mean-curvature motion. Uniform-density and stationary-isotherm results also use helicoid symmetries, with characteristic-function initial data. The coefficient here comes from signed-distance initial data and uses only the third time derivative. [Esedoğlu, Ruuth and Tsai, *Diffusion generated motion using signed distance functions*](https://www.oden.utexas.edu/media/reports/2009/0907.pdf). [Magnanini, Prajapat and Sakaguchi, *Stationary isothermic surfaces and uniformly dense domains*](https://flore.unifi.it/handle/2158/214138).

Bernstein and Mettler instead classify minimal surfaces through the entropy differential. In the curvature coordinates used here, their entropy differential has coefficient $-2(u_{zz}+u_z^2)$, whereas the condition defining zero cubic heat drift is $\operatorname{Re}(u_{zz}-6u_z^2)=0$. Their theorem for an imaginary proportionality of the entropy and Hopf differentials includes a family of deformed helicoids. [Bernstein and Mettler, *Characterizing classical minimal surfaces via the entropy differential*, §2.5 and Theorem 4.1](https://arxiv.org/abs/1301.1663).

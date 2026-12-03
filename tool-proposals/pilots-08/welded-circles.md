# Can you hear the allowed welds?

Take two circles of circumference $2\pi$ and a finite menu of rotations that could identify one circle with the other. Give each possible weld its own flat, unit-height cylinder. Attach all the cylinders to both original circles at once. Each cylinder carries one of the rotations in the way its two ends are attached. Erase the cylinder labels and ask whether the resulting space's Laplace spectrum determines the menu.

For three or more cylinders, the intrinsic metric determines the menu up to overall rotation and reversal. The ordinary spectrum determines exactly the multiset of directed pairwise angular differences, including multiplicities. Two distinct four-weld menus are therefore indistinguishable by sound.

## The welded space

Write $S=\mathbb R/(2\pi\mathbb Z)$ and $\Theta=(\theta_1,\ldots,\theta_k)$ with $k\ge3$. For each $j$, glue the bottom $(0,x)$ of a separate product cylinder $[0,1]\times S$ to $x$ on the first circle and the top $(1,x)$ to $x+\theta_j$ on the second. Use the resulting length metric. The multiset formulation allows equal rotations carried by different cylinders.

For $k\ge 3$, the two seam circles are exactly where the metric is locally a book with $k$ half-planes meeting along a line. Removing the seams recovers the open cylinders as connected components. Each component with its own length metric completes to a product cylinder. For every point on one end, the unique shortest path to the opposite end in this completion is perpendicular to the ends. Its endpoint recovers the chosen weld as an isometry between the two seams. Independent choices of origins on the seams shift every recovered angle by a common offset. Reversing both coordinates or exchanging the seams negates the angles, up to offset. An isometry between two rotation menus must transport every recovered map with the same two boundary coordinate changes. These have the same orientation sign, since each individual weld preserves orientation. Conversely, common shift, sign and permutation of the list all give isometries.

## Which information reaches the spectrum?

Use the nonnegative Laplacian from the quadratic form that sums the ordinary Dirichlet energy over the cylinders, with form domain the piecewise $H^1$ functions whose boundary traces agree on each weld circle. This gives continuity across the seams and zero sum of outgoing normal derivatives there. Compactness follows from the compact $H^1$ embeddings on the finitely many cylinders. Use complex functions to separate modes, with ordinary multiplicities obtained by counting both $m$ and $-m$ for $m>0$.

Simultaneous rotation of the circles decomposes the operator into angular modes $e^{imx}$, $m\in\mathbb Z$. Define unit vectors in $\mathbb C^k$ by
$$
 u=k^{-1/2}(1,\ldots,1),\qquad
 v_m=k^{-1/2}(e^{im\theta_1},\ldots,e^{im\theta_k}).
$$
The vertical coefficients are a single vector-valued function $y(s)$ on $[0,1]$. The trace conditions are $y(0)\in\mathbb C u$ and $y(1)\in\mathbb C v_m$. On this domain the mode form is
$$
 \int_0^1 \bigl(\|y'(s)\|^2+m^2\|y(s)\|^2\bigr)\,ds.
$$
The derivative conditions are $y'(0)\perp u$ and $y'(1)\perp v_m$. In particular, the only parameter of the two endpoint lines under a common unitary change of coordinates is
$$
 c_m=|\langle u,v_m\rangle|=\frac1k\left|\sum_{j=1}^k e^{im\theta_j}\right|.
$$
Indeed, rephase $v_m$ so that the inner product is real and nonnegative, and take an orthonormal basis of the span starting with $u$. An isometry on this span matching the two lines extends to a unitary on $\mathbb C^k$. Applying it at every height identifies the forms and therefore the operators. This argument covers exceptional values of the vertical spectral parameter as well.

Here is the explicit frequency description used for the converse. Put $\alpha_m=\arccos c_m\in[0,\pi/2]$. The vertical eigenvalues, before adding $m^2$, are the multiset
$$
 \bigl\{(\pi n)^2:n=1,2,\ldots\bigr\}^{[k-2]}
 \ \sqcup\ 
 \bigl\{(\pi n+\alpha_m)^2:n\in\mathbb Z\bigr\}.
$$
For a positive vertical frequency $z$ with $\sin z\ne 0$, interpolate the two endpoint values $a u$ and $b v_m$ using the solutions of $-y''=z^2y$. After rephasing $v_m$, the projected derivative conditions are
$$
 a\cos z=c_m b,\qquad b\cos z=c_m a.
$$
Thus $\cos z=\pm c_m$. If $c_m=0$, both equations vanish when $\cos z=0$ and the eigenspace has dimension two. At a positive Dirichlet frequency $z=n\pi$, the solution is $y(s)=a u\cos(zs)+w\sin(zs)$. If the endpoint lines are distinct, the other endpoint forces $a=0$, and $w$ lies in the orthogonal complement of their span, of dimension $k-2$. If the lines coincide, the problem splits into one Neumann interval and $k-1$ Dirichlet intervals, with total multiplicity $k$ at these frequencies. Finally, the vertical quadratic form has a zero mode exactly when the endpoint lines coincide. Such a mode is constant and has dimension one. These cases give the displayed multiset, including all resonances and zero modes.

The angular labels are unnecessary for the inverse result. The mode $m=0$ is known from $k$, since $c_0=1$. Subtract its entire multiset. Inductively, after subtracting the spectra from every smaller $|m|$, the least eigenvalue left is $m^2+\alpha_m^2$, since
$$
 m^2+\alpha_m^2\le m^2+\pi^2/4 < (m+1)^2\qquad(m\ge 1).
$$
Read off $\alpha_m$, then subtract the full mode multiset twice for the two signs of $m$. Every subtraction uses multiplicities, including coincidences between modes. If $k$ itself is unknown within this normalized family, Dirichlet and Neumann bracketing by the cut cylinders gives the common leading counting term $N(\lambda)\sim(k/2)\lambda$, so the ordinary spectrum also recovers $k$.

Writing $\mu_\Theta=\sum_j\delta_{\theta_j}$, the coefficient $k^2c_m^2$ is the $m$th Fourier coefficient of $\sum_{i,j}\delta_{\theta_i-\theta_j}$. Uniqueness of Fourier coefficients for finite measures on the circle now proves the claimed equivalence. The angular eigenmodes explain the loss of phase even though the labels can be dispensed with in the inverse calculation.

## Four welds you cannot hear apart

In units of $2\pi/12$, take $A=\{0,1,4,6\}$ and $B=\{0,1,3,7\}$. For both menus the six unordered pairs have circular separations $1,2,3,4,5,6$ once each. Consequently the directed difference counts are four at $0$, two at $6$, and one at every other residue. The cyclic gaps of $A$ have multiset $\{1,2,3,6\}$ and those of $B$ have multiset $\{1,2,4,5\}$. A shift or reversal preserves that multiset. The welded spaces are thus isospectral and intrinsically nonisometric.

The pilot yields opposing reconstruction tests for the same object. A metric observer can follow shortest paths from seam to seam in each recovered cylinder and read the individual rotations. A spectral observer can recover all pairwise differences but cannot assign them back to a menu uniquely. A next test is to split the cylinder heights slightly. Angular separation still works, but a common unitary on all cylinder coefficients no longer respects the unequal interval lengths. One can ask which height profiles break a given ambiguity, and whether a single generic height perturbation suffices.

## Relation to known work

The mode problem is an equilateral magnetic quantum graph on two vertices. Pankrashkin's reduction to the discrete magnetic operator is the general counterpart of the two-line computation above. The explicit form equivalence and the extraction of the mode data from the ordinary surface spectrum address the particular welded geometry. [Konstantin Pankrashkin, *Spectra of Schrödinger operators on equilateral quantum graphs*](https://arxiv.org/abs/math-ph/0512090)

The four-pitch pair is a standard example of homometry or the musical Z-relation. Amiot and Sethares give the same menus and connect them to Fourier magnitudes. [Emmanuel Amiot and William A. Sethares, *An Algebra for Periodic Rhythms and Scales*](https://sethares.engr.wisc.edu/paperspdf/AlgofScales.pdf)

Open-book Laplacians on surfaces with meeting curves and isospectral magnetic graph constructions are both established. The searches for overlap located these ingredients. They did not locate the specific classification of ordinary welded-cylinder spectra by directed differences. [Corbin and Kuchment, *Convergence of spectra of uniformly fattened open book structures*](https://www.sciencedirect.com/science/article/pii/S0022247X20303437) · [Fabila-Carrasco, Lledó and Post, *A geometric construction of isospectral magnetic graphs*](https://link.springer.com/article/10.1007/s13324-023-00823-9)

The [54-sheet continuation](welded-circles-single-sheet-collision.md) constructs noncongruent menus that remain isospectral under every matched single-sheet lengthening and can be separated by stretching a specific pair.

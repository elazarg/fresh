# What changes when one weld grows longer?

The two rotation menus in [Can you hear the allowed welds?](welded-circles.md) have identical ordinary Kirchhoff spectra when all four cylinders have height one. In units of $2\pi/12$, the menus are $A=\{0,1,4,6\}$ and $B=\{0,1,3,7\}$. Choose one cylinder in each space, give it a common new height $h>1$, and leave the other cylinders at height one.

**For every $h>1$, the resulting spaces are isospectral exactly for the choices $(1,0)$ and $(4,3)$, with the first entry from $A$.** They are still nonisometric. The proof uses the ordinary spectrum, with multiplicities and without angular labels. The first angular mode separates twelve choices. The second separates the two crossed choices $(1,3)$ and $(4,0)$.

## What one marked cylinder adds

In angular mode $m$, subtract the marked angle from all angles. This is a change of origin at the far seam, so the marked phase is now $1$. Use
$$
 T_m=\sum_j e^{im(\theta_j-\theta_*)},\qquad R_m=\operatorname{Re} T_m,qquad S_m=T_m-1.
$$
The marked interval has length $h$. The three coordinates on the other intervals form a vector-valued function on $[0,1]$. At the two seams their traces are the marked endpoint values times the vectors
$$
 u=(1,1,1),\qquad v=(e^{im(\theta_j-\theta_*)})_{j\ne *}.
$$
Thus $S_m$ is the inner product of the endpoint vectors, using the convention that the first argument is conjugated.

Suppose two rooted menus have equal $|T_m|$ and equal $R_m$. Their $S_m$ agree up to complex conjugation. If necessary conjugate the full mode coefficients, including those on the marked interval. The two pairs $(u,v)$ now have the same Gram matrix. A constant unitary on the three unmarked coordinates then maps one pair to the other, and the identity acts on the marked interval. The resulting linear or conjugate-linear isometry maps one vertical energy form and trace domain to the other. This proves equality of the entire mode spectrum at any common height, including endpoint resonances and zero modes.

The two menus are homometric, so their $|T_m|$ agree for all $m$, independently of the mark. Also
$$
 R_m=\sum_j\cos(m(\theta_j-\theta_*)).
$$
The table gives the rooted separations, in dial units and folded into $[0,6]$, and the values needed for the first two modes. Write $a=(\sqrt3-1)/2$ and $b=(\sqrt3+1)/2$.

| Menu | Mark | Rooted separations | $R_1$ | $R_2$ |
|---|---:|---|---:|---:|
| $A$ | 0 | 0, 1, 4, 6 | $a$ | 2 |
| $A$ | 1 | 0, 1, 3, 5 | 1 | 1 |
| $A$ | 4 | 0, 2, 3, 4 | 1 | $-1$ |
| $A$ | 6 | 0, 2, 5, 6 | $-a$ | 2 |
| $B$ | 0 | 0, 1, 3, 5 | 1 | 1 |
| $B$ | 1 | 0, 1, 2, 6 | $b$ | 2 |
| $B$ | 3 | 0, 2, 3, 4 | 1 | $-1$ |
| $B$ | 7 | 0, 4, 5, 6 | $-b$ | 2 |

The identical rooted separations in the two stated matches give equality of $R_m$ for every $m$. The form argument proves all-height isospectrality. Metric reconstruction still detects the two seams and the individual cylinders, including their heights and twists, as in the [unit-height argument](welded-circles.md). The unmarked angle menus already differ up to shifts and reversal.

## Which vertical eigenvalues can be heard without angular labels?

Each eigenvalue in mode $m$ has the form $m^2+z^2$ with $z^2$ from the vertical form. Mode zero is independent of all angles, so its entire spectrum can be subtracted. Modes $m$ and $-m$ agree by conjugation and contribute twice for $m>0$.

For $m=1,2$, the least vertical eigenvalue at height $h\ge 1$ is bounded above by its value at height one,
$$
 z^2\le \alpha_m^2=\arccos(|T_m|/4)^2\le \pi^2/4.
$$
To see this, extend the marked coefficient of a unit-height minimizer constantly from height one to height $h$. The boundary trace still matches, the vertical energy is unchanged, and the squared norm does not decrease. Also the least vertical frequency satisfies $z<\pi/h$ for $h>1$. The Dirichlet sine on the marked interval, extended by zero on the other intervals, has Rayleigh quotient $(\pi/h)^2$. If equality held, this trial function would minimize the form and satisfy the flux condition at each seam. Its nonzero derivative on just the marked sheet violates that condition. Finally, $z>0$ in these modes because a zero-energy function would be constant on each interval, forcing all phases to equal the marked phase.

After subtracting mode zero, the least remaining ordinary eigenvalue is the bottom of mode $1$, since it is at most $1+\pi^2/4<4$. When two candidates have equal mode-$1$ data, the form argument gives equality of both entire modes $\pm1$, and these can also be subtracted with multiplicity. The least remaining eigenvalue is then the bottom of mode $2$, since $4+\pi^2/4<9$. These comparisons are unaffected by accidental coincidences with eigenvalues of subtracted modes.

## Reading the marked projection from the first two modes

Away from Dirichlet frequencies, solve $-y''=z^2y$ along each interval with prescribed seam values. For an interval of length $L$, the derivative at its bottom is $z$ times its top value times $\csc(Lz)$ minus $z$ times its bottom value times $\cot(Lz)$. Summing the outward derivatives at the two seams gives a two-by-two matrix with equal diagonal entries up to a common sign. Its determinant condition is
$$
 \bigl(3\cot z+\cot(hz)\bigr)^2
 =
 \bigl|S_m\csc z+\csc(hz)\bigr|^2.
$$
With $p=\csc z$ and $q=\csc(hz)$, the right side is
$$
 p^2(|T_m|^2-1)+q^2+2p(q-p)(R_m-1).
$$
At the bottom frequency just located, both sines are positive. The coefficient of $R_m$ is zero only if $\sin z=\sin(hz)$, equivalent here to $(1+h)z=\pi$. At that frequency the determinant equation would require $|T_m|=2\cos z$. Since $|T_1|=\sqrt2$ and $|T_2|=2$, this can happen in mode $1$ only at $h=3$, and in mode $2$ at no finite height. Thus the bottom eigenvalue determines $R_1$ for $h\ne3$. When $R_1$ ties, subtracting the identical modes $\pm1$ lets the next bottom determine $R_2$.

### The exceptional height $h=3$

At $h=3$, the common frequency $z=\pi/4$ cannot reveal $R_1$. A second frequency below the next angular threshold does. For $0<z<\pi/2$, set $w=4\cos^2 z-1$. Then $\sin(3z)=w\sin z$. Multiply the determinant by $(w\sin z)^2$. Using $|T_1|^2=2$, the mode-$1$ equation becomes
$$
 (w+1)(2w-1)^2-|wS_1+1|^2
 = w(w-1)(4w+2R_1+1)=0.
$$
All the table's values of $R_1$ give a root $w=-(2R_1+1)/4$ in $(-1,1)\setminus\{0\}$. It is distinct from $w=1$ and avoids the Dirichlet pole at $w=0$. Its frequency lies in $(\pi/4,\pi/2)$ and gives an eigenvalue below $1+\pi^2/4<4$. Distinct $R_1$ values give different such eigenvalues. No other mode can supply one after mode zero is removed, and within mode $1$ the polynomial rules out a coincident root for a different $R_1$. Therefore $R_1$ is still observable at $h=3$.

The table now finishes the comparison. Of sixteen cross-menu choices, twelve differ in $R_1$. The four that tie in $R_1$ give the two exact survivors and the two choices separated by $R_2$.

## The same test for other homometric menus

For $k\ge3$ sheets, replace the three unit-height coordinates by $k-1$. The unitary argument still gives equality at every common height whenever rooted separations agree as multisets. Conversely, suppose two homometric menus have different rooted separation multisets. Cosine coefficients determine the symmetrized rooted measures, so let $m\ge1$ be the first mode with unequal $R_m$. All lower mode spectra agree. The lowest vertical frequency at mode $m$ is positive in both menus: a zero mode would force complete phase alignment, hence $|T_m|=k$ and $R_m=k$ in both, contrary to their first difference. Subtract the lower modes and recover this positive frequency by the same bound $m^2+\pi^2/4<(m+1)^2$. The determinant has $(k-1)\cot z+\cot(hz)$ on the left before squaring. A common bottom frequency could hide the unequal projections only at a height satisfying
$$
 |T_m|=(k-2)\cos\bigl(\pi/(h+1)\bigr).
$$
For the fixed pair of rooted menus this equation has at most one solution $h>1$. Thus equality of rooted separations is exactly the criterion for equality under all small lengthenings, and unequal rooted separations imply different ordinary spectra at every height except possibly the one specified. The explicit computation at height three resolves that possible exception for the four-sheet example.

## Reconstructing the menu with several controlled experiments

Suppose the $k\ge3$ sheets can be addressed by actuators and a measurement returns only the ordinary spectrum. Starting from unit heights, experiment by lengthening one or two sheets at a time and returning them to unit height between measurements. These measurements suffice to recover the twist of every addressed sheet up to overall rotation and reversal. No angular labels are required.

Write $e_j=e^{i\theta_j}$ and $T=\sum_j e_j$ in mode $1$. The unit-height spectrum gives $|T|$ from the lowest mode-$1$ frequency $z_0$. If $|T|=k$, all twists coincide. Otherwise every experiment still has positive lowest vertical frequency $z$ in mode $1$ and $z\le z_0\le\pi/2$. Constant extension on each stretched interval gives the upper bound just as before. A Dirichlet sine supported on one longest interval has a nonzero seam derivative, so the lowest frequency is strictly below the first Dirichlet pole, even when several sheets tie for longest. The eigenvalue $1+z^2<4$ is recovered from the ordinary spectrum by subtracting the angle-independent mode zero, which is known for the chosen lengths.

Let $J$ be the stretched subset with individual heights $h_j$. At the observed $z$, put
$$
 \alpha=\csc z,\qquad \Delta_j=\csc(h_jz)-\alpha,\qquad
 C=(k-|J|)\cot z+\sum_{j\in J}\cot(h_jz).
$$
The same endpoint matrix now gives the measured scalar
$$
 C^2=\left|\alpha T+\sum_{j\in J}\Delta_j e_j\right|^2.
$$

For $0<|T|<k$, choose a common $h>1$ close enough to one that $(1+h)z_0<\pi$. Every experiment then has nonzero $\Delta=\csc(hz)-\alpha$, because both sine arguments are in $(0,\pi)$ and their sum is less than $\pi$. A singleton experiment determines $p_j=\operatorname{Re}(T\overline{e_j})$ from
$$
 C^2=\alpha^2|T|^2+2\alpha\Delta p_j+\Delta^2.
$$
For a pair $J=\{i,j\}$, the middle term is $2\alpha\Delta(p_i+p_j)$ and the last term is $\Delta^2|e_i+e_j|^2$. This gives $\cos(\theta_i-\theta_j)$. The numbers are the entries of the real Gram matrix of the unit vectors $e_j$, which determines them up to a common orthogonal map of the plane. In fact, the singleton data give their cosines relative to the axis $T$. If any sheet has nonzero sine relative to that axis, use it as an anchor and measure only pairs containing that sheet. Each resulting pair cosine gives the product of the two sines, determining all sine signs up to a common reversal. If all the sines are zero, the singleton data suffice.

For $T=0$, use pair experiments without singleton measurements. If $k\ne4$, stretch both sheets to the same height $h>1$. A zero $\Delta$ would imply $(1+h)z=\pi$, at which the right side is zero while $C=(k-4)\cot z\ne0$. So $C^2/\Delta^2=|e_i+e_j|^2$ again recovers the pair cosine. When $k=4$, stretch the two sheets to different heights $h_i,h_j>1$. If $\Delta_i=0$, then $h_iz=\pi-z$ and $C=\cot z+\cot(h_jz)$. But
$$
 C^2-\Delta_j^2=
 \frac{4\cos^2((1+h_j)z/2)}{\sin z\sin(h_jz)}>0,
$$
since both sine arguments are in $(0,\pi)$ and $h_j\ne h_i$. This contradicts the measured scalar equation with $T=0$. Exchanging the two sheets rules out $\Delta_j=0$ as well. Subtracting $\Delta_i^2+\Delta_j^2$ from $C^2$ and dividing by $2\Delta_i\Delta_j$ recovers the pair cosine. To use only linearly many pair measurements, first measure all pairs containing one anchor. These determine the cosine of each vector relative to the anchor. If they are all collinear, those cosines determine the arrangement. Otherwise choose one noncollinear vector as a second anchor. For each remaining vector the cosine relative to this second anchor and the two cosines relative to the first give the product of the two sines relative to the first. This fixes the sine signs up to simultaneous reversal. There are at most $(k-1)+(k-2)=2k-3$ pair experiments in the balanced case and at most $k+(k-1)=2k-1$ experiments in the nonbalanced case, in addition to the unit-height measurement.

## Why some experiments must address two sheets

With four named sheets, assign the angles $(0,\pi/2,\pi,3\pi/2)$ to the names in order. For a second assignment, interchange the angles of the second and third names. Both assignments have the same underlying unmarked geometry. For any single named sheet, both rooted separation multisets are $(0,\pi/2,\pi/2,\pi)$, so their singleton spectra agree at every common height by the mode form argument. This holds even when the named sheet and its height are chosen adaptively.

The first and second named sheets are adjacent in the first assignment and opposite in the second. No common rotation or reflection of their angles can change that separation. The unequal-height pair experiment for the balanced four-sheet case distinguishes these two possibilities. Allowing at most two addressed sheets per experiment is therefore sharp for recovering the labeled angles up to rotation and reflection, even with access to arbitrarily many singleton spectra.


The [54-sheet example](welded-circles-single-sheet-collision.md) strengthens the obstruction to unmarked menus. The two menus are noncongruent and one bijection matches all their single-sheet spectra at every height. A single paired experiment separates them by changing the measured folded separation from 1 to 43 on the 154-point grid.

## Relation to known work

The mode model is a magnetic mandarin graph. Band, Berkolaiko and Weyand analyze that family's flux dependence. Berkolaiko and Kuchment treat spectral variation with edge lengths. Rueckriemen's Bloch inverse problem uses the magnetic spectra as a function of all flux characters. Here the observable is one ordinary surface spectrum that combines discrete angular modes, and the question is which equal-length ambiguity a single chosen height can remove. [Band, Berkolaiko and Weyand, *Anomalous nodal count and singularities in the dispersion relation of honeycomb graphs*](https://ramband.net.technion.ac.il/files/2016/10/Anomalous-nodal-count-and-singularities-in-the-dispersion-relation-of-honeycomb-graphs.pdf) · [Berkolaiko and Kuchment, *Dependence of the spectrum of a quantum graph on vertex conditions and edge lengths*](https://arxiv.org/abs/1008.0369) · [Rueckriemen, *Recovering quantum graphs from their Bloch spectrum*](https://aif.centre-mersenne.org/item/10.5802/aif.2786.pdf)

The [rooted-menu companion](welded-circles-rooted-menus.md) proves that the entire collection of single-sheet histograms determines the menu whenever its first Fourier sum is nonzero or its angle-difference group has trivial or prime-power torsion.

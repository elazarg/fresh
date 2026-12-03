# Which hopping graphs let an empty orbital unwind a Hopf state?

Adding empty orbitals can make a two-level Hopf state topologically trivial. Whether they actually do so under a fixed orbital coupling graph has an exact answer. An empty connected component must have access to **both** original orbitals. Arbitrarily many empty orbitals accessible from only one side at a time cannot help.

More precisely, delete all auxiliary vertices whose population cap is zero. A gap-preserving unwinding exists if and only if some connected component of the remaining auxiliary graph touches both old vertices and its population caps sum to at least one. During any unwinding, the ground state must at some parameter and time be supported wholly in such a component. With no caps, the old edge must lie on a cycle. If the largest component touching both old vertices has $m$ vertices, the smallest achievable peak population in any single named auxiliary orbital is exactly $1/m$.

## Model

Take the parameter space $S^3$, two original orbitals $u,v$, and finitely many auxiliary orbitals. A fixed undirected graph on these orbitals allows the corresponding off-diagonal entries of a complex Hermitian matrix. Diagonal entries are free, an allowed coupling may vanish, and a forbidden coupling always vanishes. The original edge $uv$ is allowed. This is a constraint on the orbital zero pattern in a specified basis.

At time zero the initial Hamiltonian is $I-\psi(x)\psi(x)^*$ on the old two-dimensional space, with independent auxiliary diagonal energies $1$. Here $\psi:S^3\to S^3\subset\mathbb C^2$ is continuous and its projective map $x\mapsto[\psi(x)]$ is non-null-homotopic. In particular one may take $\psi(x)=x$, the usual Hopf map after projectivization. At the end the same form uses one fixed unit spinor instead. Population means $|z_i|^2$ for a normalized vector on the simple lowest eigenline. Caps lie in $[0,1]$ and apply only to auxiliary orbitals, at every parameter and homotopy time. Hamiltonians vary continuously and must have a simple lowest eigenvalue throughout. Since the parameter-time domain is compact, this implies a uniform positive gap. Positive semidefinite paths in the proof keep the lowest eigenvalue exactly zero.

For a compact CW parameter space the complete rank-one criterion also includes the line bundle. If the old ray map is already null-homotopic in the old projective line, it can unwind without auxiliaries. If it is non-null-homotopic, unwinding is possible exactly when its complex line bundle is trivial and the graph-and-cap criterion holds. A trivial line bundle supplies a global nonvanishing section, normalized to the continuous spinor used in the construction. Conversely a homotopy of rays to a constant preserves the isomorphism class of the pullback of the tautological line bundle, so a nontrivial old line bundle cannot unwind even with unrestricted added orbitals. The requirement is on the instantaneous lowest eigenline. No dynamical adiabatic approximation or locality in a spatial Fourier representation is needed. A finite Fourier example is given below.

## Why a private auxiliary cannot unwind the ray

The nonzero support of the unique lowest eigenvector of a graph-sparse Hermitian matrix is connected in the allowed graph. Indeed, if the support had several components, the Rayleigh quotient of the vector would be the weighted average of the quotients of its restrictions to those components. The cross terms vanish. Since every quotient is at least the lowest eigenvalue, each nonzero restriction must attain that eigenvalue and hence be an eigenvector. The eigenspace would have dimension greater than one.

Delete the zero-cap vertices, which cannot belong to the support. The ground ray stays in the graph component containing the old edge. Other components could only carry the entire ground ray separately, and the projective subspaces of the graph components are disjoint compact sets. For each fixed parameter, the ray follows a continuous path from the old component, so it stays there.

Within this component classify the auxiliary connected components according to whether they touch $u$ only, $v$ only, or both. Let $L$ consist of $u$ and all its private components, and $R$ of $v$ and all its private components. Discard the auxiliary components that touch both. Whenever the ground ray has nonzero weight on $L\cup R$, there is a continuous map from it to the old projective line. If both sides have positive norm, map a vector $z$ on the ground ray to
$$
 \left[
 \|z_L\|\,\frac{z_u}{|z_u|}
 :
 \|z_R\|\,\frac{z_v}{|z_v|}
 \right].
$$
The two phases exist. For example, any private left auxiliary component can connect to the rest of the support only through $u$. The same argument applies on the right. When exactly one side has zero norm, use the pure old ray of the other side. The formula is independent of the overall phase of $z$. It is continuous at either single-side case since the smaller-to-larger side norm ratio goes to zero regardless of phase. It restricts to the identity on the old projective line.

If no ground ray were wholly in the discarded components, this map would turn an unwinding into a homotopy of the old nontrivial ray to the constant old ray. Therefore some ray is wholly in the discarded auxiliary components. Its support is connected, so it lies in **one** component touching both old orbitals. Its unit population then forces the sum of caps there to be at least one.

With no orbital graph restriction, projecting the ground ray onto the old plane already proves that total auxiliary population must reach one. For one auxiliary orbital this is the familiar complement of a point in $\mathbb{CP}^2$, which retracts to $\mathbb{CP}^1$. The graph result uses the phases of two particular gateway vertices and the norms of entire private regions. It excludes pure occupation in all private components as a way around the Hopf obstruction.

## A sparse positive Hamiltonian for the unwinding

Let $C$ be a connected auxiliary component touching both old vertices and with cap sum at least one. Choose strictly positive numbers $\omega_j$ with $\sum_{j\in C}\omega_j^2=1$ and $\omega_j^2$ no greater than the cap of $j$. For example, normalize the positive caps on $C$ to sum to one and take square roots. Pick a neighbor $g_u\in C$ of $u$ and a neighbor $g_v\in C$ of $v$. The two neighbors can be the same.

For $\theta\in[0,\pi/2]$ put $s=\sin\theta,c=\cos\theta$. Use the Hamiltonian whose energy form on a vector $z$ is the sum of the following nonnegative forms:
$$
\begin{aligned}
 &\|z_{\rm old}\|^2-|\langle \psi,z_{\rm old}\rangle|^2,\\
 &\sum_{\{i,j\}\text{ edge of }C}|\omega_j z_i-\omega_i z_j|^2,\\
 &\sum_{i\in\{u,v\}}\left|s z_i-c\psi_i\,z_{g_i}/\omega_{g_i}\right|^2,\\
 &\sum_{i\notin C\cup\{u,v\}}|z_i|^2 .
\end{aligned}
$$
Each term uses only allowed entries: the old edge, one internal auxiliary edge at a time, or an actual gateway edge. The first two forms force $z_{\rm old}=\lambda\psi$ and $z_C=\mu\omega$, because $C$ is connected and every $\omega_j$ is positive. The two gateway terms give $s\lambda=c\mu$ since at least one $\psi_i$ is nonzero. This holds also at $s=0$ and $c=0$. The kernel is therefore exactly the line spanned by $c\psi+s\omega$. Its auxiliary populations are $s^2\omega_j^2$, so the caps hold throughout.

At $s=0$ the constructed auxiliary block is positive definite, and its interpolation with the initial identity auxiliary block stays positive definite while fixing the old Hamiltonian. At $s=1$ the old block is positive definite and decoupled from the auxiliaries. Interpolate that block to the corresponding block using the desired constant final spinor. The ground line is fixed at $[\omega]$ during this interpolation. Then reverse the construction with the constant spinor and interpolate the final auxiliary block back to the identity. The result is a continuous sparse gapped path with the prescribed endpoints.

Two small cases show the distinction. A three-level path $u-v-w$ fails even with population cap one on $w$. The triangle $u-v-w-u$ succeeds but uses pure $w$. On the four-cycle $u-a-b-v-u$, neither auxiliary is adjacent to both old orbitals. Their component is, so its two gateways suffice and both populations can be kept at most $1/2$. In general the largest admissible component gives the claim $1/m$ by choosing uniform weights. A disconnected collection of private auxiliaries has no effect.

There is also a gap constraint on a single added link. If removing an edge makes the old edge a bridge, and that extra edge is absent in both endpoint Hamiltonians, any unwinding of minimum gap $g$ must use a link magnitude at least $g/2$ somewhere. Otherwise delete its two conjugate entries throughout the path. The resulting perturbation has operator norm strictly less than $g/2$ and leaves the ground simple by the eigenvalue perturbation inequality. The new path may have different populations. Its contradiction is the bridge obstruction even with all caps dropped.

## An exact finite Fourier example

For $k\in\mathbb T^3$, take the nonvanishing lifted spinor
$$
 \widetilde\psi(k)=
 \big(\sin k_1+i\sin k_2,\;
      \sin k_3+i(\cos k_1+\cos k_2+\cos k_3-2)\big).
$$
Its normalization maps the three-torus to the unit three-sphere with degree of absolute value one. The north pole $(0,0,0,1)$ is attained only at $k=0$, and the first three coordinates give an invertible derivative there. If its projective map were null-homotopic in $\mathbb{CP}^1$, homotopy lifting along the Hopf fibration would give a homotopy of this normalized lift to a map with image in one circle fiber, contradicting its nonzero degree.

Use $\|\widetilde\psi\|^2 I-\widetilde\psi\widetilde\psi^*$ as the old block and replace $\psi$ by $\widetilde\psi$ in the edge forms. The same kernel proof now gives the normalized line of $c\widetilde\psi+s\omega$. Its auxiliary populations are at most $\omega_j^2$. The endpoints and interpolations still work, and all entries are trigonometric polynomials with Fourier indices of $\ell^1$-norm at most two. This provides a finite-range crystal representative in addition to the orbital sparsity theorem, which on its own imposes no Fourier range.

## Antecedents and the draw

The usual two-band Hopf model and its linking invariant are classical. Its disappearance under unrestricted stabilization is also established. Requiring additional spectral gaps between unoccupied bands is a different restriction, which is studied in the multigap Hopf literature. The result here keeps only the lowest eigenvalue gap and replaces unrestricted matrix homotopy by an orbital sparsity pattern with population caps. The targeted search located the unrestricted stabilization and linking antecedents, but did not establish priority for the graph criterion. [Moore, Ran, and Wen](https://arxiv.org/abs/0804.4527), [Liu, Vafa, and Xu](https://link.aps.org/accepted/10.1103/PhysRevB.95.161116), [Lapierre, Neupert, and Trifunovic](https://arxiv.org/abs/2102.06210), [Wang et al. on topological links](https://arxiv.org/abs/1705.00781).

The retained crossing applies geometric stabilization (19L64), inspired by engulfing (57Q30), to a sparse Hamiltonian deformation. It does not apply a PL engulfing theorem. An arithmetic alternative applied order and zeta ideas (11R54) to integral operator realizations (47A48). The lattice of integral minimal realizations is already known, and producing more integral symmetric matrices by clearing denominators in rational orthogonal similarities did not give a convincing new operation. A third crossing asked whether gapped Hopf deformations could first be phrased as quantum stochastic boundary processes (81S25) and treated through uniqueness (35A02). The static spectral argument already gives the exact obstruction and does not require a stochastic evolution model. [Lattice of minimal realizations over rings](https://sontaglab.org/PUBDIR/Year/1977.html).

The draw used `pdftotext -layout msc2020.pdf -`, split on form feeds for physical page numbers. Extract the line-leading codes by multiline regex `^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)` and discard those ending in `99`. The 4,969 eligible codes span 63 families. Use `random.Random("msc2020-fifth-umber")` to sample eight from the sorted two-digit families and then choose from the sorted eligible codes within each selected family. The draw, in order, is below.

| Code | PDF page | Label |
|---|---:|---|
| 62F12 | 165 | Asymptotic properties of parametric estimators |
| 57Q30 | 152 | Engulfing |
| 47A48 | 125 | Operator colligations (= nodes), vessels, linear systems, characteristic functions, realizations, etc. |
| 81S25 | 198 | Quantum stochastic calculus |
| 35A02 | 90 | Uniqueness problems for PDEs: global uniqueness, local uniqueness, non-uniqueness |
| 19L64 | 56 | Geometric applications of topological K-theory |
| 11R54 | 25 | Other algebras and orders, and their zeta and L-functions [See also 11S45, 16Hxx] |
| 97G80 | 221 | Descriptive geometry (educational aspects) |

Run `python3 geometry-physics/hopf-hopping-constraints/check.py` for exhaustive pruning on 4,096 graph/cap masks and 36 exact ground-kernel checks.

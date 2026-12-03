# Matched mass moments and energies can leave different stellar pressures

Given any radius `R`, there are two smooth, self-gravitating,
spherically symmetric, isotropic stationary solutions of the Newtonian
Vlasov–Poisson equation with the following properties.

- The mass densities agree inside `R`, as do the force and potential
  normalized to zero at infinity.
- The spatial mass integrals against **every polynomial** agree, including
  total mass. The total binding energies and total kinetic energies agree.
- The velocity pressures differ by a nonzero constant throughout the
  core. The difference in local velocity variance is this constant
  divided by the common local mass density.

The systems have finite mass, bounded velocities and unbounded spatial
support. Equilibrium existence and nonnegative distributions are the
claims here. Stability and equality of higher phase-space moments are
separate questions.

## From a radial profile to a positive equilibrium

Write `r=|x|`, `G>0` for the gravitational constant, and
```
M(r) = 4π ∫_0^r s² ρ(s) ds,
Ψ(r) = G ∫_r^∞ M(s) s⁻² ds .
```
The gravitational potential is `−Ψ`. Since `Ψ'<0` for `r>0`,
write the density as an augmented profile `ρ̃(Ψ)`. If
`ρ̃(0)=ρ̃'(0)=0` and `ρ̃''≥0`, Eddington inversion gives a
nonnegative isotropic density on phase space:
```
F(x,v)= f(Ψ(|x|)−|v|²/2),
f(E)= (1/(√8 π²)) ∫_0^E ρ̃''(u)/√(E−u) du    for E>0,
f(E)=0                                          for E≤0.
```
To verify the velocity integral, insert this expression into
`4π√2 ∫_0^Ψ f(E)√(Ψ−E) dE` and use the beta integral
`∫_u^Ψ √(Ψ−E)/√(E−u) dE=π(Ψ−u)/2`. Integration twice
recovers the given profile. A function of the conserved particle
energy solves the stationary Vlasov equation, and the potential
above solves Poisson's equation for its own mass density.
[Eddington, The Distribution of Stars in Globular Clusters](https://doi.org/10.1093/mnras/76.7.572)

Take the base profile
```
ρ₀(r) = exp(−a log²(1+r²)−b log(1+r²)),
0<a<1/4, b>2a.
```
It is even and analytic near zero, and decays faster than every
power of `r` at infinity. Its positive logarithmic slope
`γ=−d log ρ₀/d log r` is increasing and satisfies
```
γ = 2 q (b+2a log(1+r²)),    q=r²/(1+r²),
d log γ/d log r = 2(1−q) + 4a q/(b+2a log(1+r²)) < 2.
```
Also `d log M₀/d log r ≥ 3−γ`. When `γ≥3` this is immediate.
When `γ<3`, monotonicity of `γ` gives
`ρ₀(s)≤ρ₀(r)(r/s)^γ(r)` for `0<s<r`. Integrating yields
`M₀(r)≤4πρ₀(r)r³/(3−γ(r))`. Consequently
```
d log[r²(−ρ₀')/M₀]/d log r
  = 1−γ + d log γ/d log r − d log M₀/d log r < 0.
```
The ratio inside the derivative, divided by `G`, equals
`ρ̃₀'(Ψ(r))`. Since `Ψ'(r)<0`, the augmented density is
strictly convex. In addition, `(−r²ρ₀')'<0` for all sufficiently
large radii, since `γ→∞` and `d log γ/d log r<2`.

## Exterior changes that preserve every moment

For a cutoff `c>R` in that outer region and an integer `n≥1`,
use the perturbation
```
φ_(c,n)(r) = exp(−log²(r−c)) sin(2π n log(r−c))/(r−c)   for r>c,
φ_(c,n)(r) = 0                                           for r≤c.
```
It is flat at `c` and smooth everywhere. For each integer
`k≥0`, substitute `u=log(r−c)` in the `k`th moment in
`r−c`. The integral is the imaginary part of
`√π exp((k+2πin)²/4)`, which vanishes because
`sin(πnk)=0`. The binomial expansion gives the same conclusion
for every nonnegative integer moment in `r`. Integrating a
Cartesian monomial in spherical coordinates reduces its
spatial mass change to an angular factor times the radial
moment of degree two larger, so all such mass moments are
unchanged. This is the shifted lognormal Stieltjes
perturbation. [Heyde, On a Property of the Lognormal Distribution](https://academic.oup.com/jrsssb/article/25/2/392/7035281)

For any linear combination `φ` of these exterior perturbations
write `u(r)=4π∫_0^r s²φ(s)ds`. Its center and tail vanish,
and the core potential shift is
`G∫_c^∞ u(s)s⁻²ds=4πG∫_c^∞ sφ(s)ds=0` by integration by
parts and the degree-one moment. The force and mass density
also agree in the core. Outside the core the enclosed mass
change cannot vanish identically unless `φ=0`.

Each fixed finite linear combination admits all sufficiently
small real amplitudes `ε` for which
`ρ=ρ₀+εφ>0`, `ρ'<0` for `r>0`, and
`(−r²ρ')'<0` beyond its cutoff. Indeed the perturbation
and the finitely many derivatives in these inequalities
decay faster than the corresponding nonvanishing base
terms, as its logarithmic Gaussian exponent is 1 and
the base exponent is `4a<1`. The relevant relative ratios
are therefore bounded on the tail and on compact
subintervals extending down to the cutoff. Inside the cutoff
the density and enclosed mass are unchanged. Beyond it
`−r²ρ'>0` is decreasing while `M>0` is increasing.
Thus in the perturbed system `ρ̃''>0` on the interior
of the potential range.

The profiles and all their radial derivatives decay faster
than any power. Since `Ψ∼GM(∞)/r` and
`d/dΨ=−r²/(GM)d/dr`, their augmented densities are flat at
`Ψ=0`. Near the center the unperturbed analytic even profile
gives `Ψ(0)−Ψ(r)` analytic in `r²` with positive leading
coefficient. Hence the augmented density is smooth up to
`Ψ(0)`. The Abel integral defining `f` is flat at zero
and smooth up to `Ψ(0)`, by writing it as an integral of
`ρ̃''(E−w) w^(-1/2)` and differentiating using flatness at
zero. A smooth local extension of the augmented density
at the upper endpoint supplies a smooth extension of the
integral there. Therefore the resulting phase-space density
is smooth, including at the escape-energy boundary and
at the center. The common finite escape bound and the
rapid density decay make the integrals below finite.

## Match total energy while separating core pressure

Let `U` be the signed gravitational potential energy
and `P` the velocity pressure, equal to `ρ` times the
variance of any velocity component in these isotropic
systems. Their expressions are
```
U = −G/2 ∫_0^∞ M(r)² r⁻² dr,
P(0) = G/(2π) ∫_0^∞ M(r)² r⁻⁵ dr.
```
For the first identity, sum the gravitational work of adding
spherical shells, `−G∫ M M'/r`, and integrate by parts.
For the second, differentiation of the defining isotropic
velocity integral gives `dP/dΨ=ρ`. Thus the Jeans pressure
gradient is `P'=−GρM/r²`, with zero pressure at infinity.
Insert `ρ=M'/(4πr²)` in its integral from zero and
integrate by parts. The associated total kinetic energy
`K=(3/2)∫ P dx` satisfies `2K=−U` by integrating the
same pressure gradient against `4πr³`.
[Baes et al., SpheCow: Flexible Dynamical Models for Galaxies and Dark Matter Haloes](https://doi.org/10.1051/0004-6361/202141281)

For any fixed cutoff `c`, take the three perturbations
with `n=1,2,3`. Their profiles are linearly independent
by independence of the sine frequencies, and their
enclosed-mass perturbations are also independent. Choose a
nonzero member `u_1` of their span satisfying the two
linear constraints
```
∫_0^∞ M₀(r)u_1(r) r⁻² dr = 0,
∫_0^∞ M₀(r)u_1(r) r⁻⁵ dr = 0.
```
Rescale to `∫u_1²r⁻²=1`. Its value
`J_1=∫u_1²r⁻⁵` is positive. Now repeat the same procedure
at a second cutoff `c'>c` large enough that
`(c')⁻³<J_1`. Its normalized perturbation `u_2`
satisfies `J_2=∫u_2²r⁻⁵≤(c')⁻³<J_1` by its support.
Use the same sufficiently small nonzero `ε` for these two
fixed perturbations, below both positivity thresholds.

For `M_i=M₀+εu_i`, the energy linear terms are zero
and the energy quadratic terms are equal. Thus `U_1=U_2`
and `K_1=K_2` exactly. The pressure linear terms are
also zero, but
`P_1(0)−P_2(0)=G ε²(J_1−J_2)/(2π)>0`.
By the common core density and gravity, the pressure
derivatives agree inside `R`. The displayed pressure
difference is therefore constant throughout that core.
These are matching statements for spatial moments and
total energies. They do not match local velocity moments
or the complete phase-space measures.

If one measure is supported inside radius `A`, its even radial
moments are bounded by its total mass times `A^(2k)`. The same
bound for the second measure rules out any positive mass beyond
`A` by taking `k` to infinity. Polynomial approximation on a
common compact box then implies equality of the measures.
Both profiles in the construction have positive tails that
decay faster than every inverse power.

## Precedents and draw

The scalar lognormal moment phenomenon is classical, including
in astrophysical statistics. Eddington inversion and the
Jeans and virial identities are also standard. The exact
joint constraints here match the core potential and all
spatial moments and total energies while separating local
velocity variances in smooth isotropic self-consistent equilibria.
The targeted search did not establish priority for that
combination. [Carron, Incompleteness of the Moment and
Correlation Function Hierarchy as Probes of the Lognormal Field](https://doi.org/10.1088/0004-637X/738/1/86),
[An et al., Phase-Space Consistency of Stellar Dynamical Models](https://users.ugent.be/~mbaes/MyPapers/An%20et%20al.%202012.pdf).

The physical-page draw used `pdftotext -layout msc2020.pdf -`,
split at form feeds, collected anchored five-character leaves
and excluded the terminal 99. The 4,969 eligible leaves span
63 two-digit families. Use `random.Random("msc2020-eighth-lacquer")`
to sample eight sorted families and choose one sorted leaf
of each in order with the same generator.

| Code | Page | Description |
|---|---|---|
| 22F30 | 64 | Homogeneous spaces {For general actions on manifolds or preserving geometrical structures, see 57M60, 57Sxx; for discrete subgroups of Lie groups, see especially 22E40} |
| 78M05 | 194 | Method of moments applied to problems in optics and electromagnetic theory |
| 65D18 | 170 | Numerical aspects of computer graphics, image analysis, and computational geometry [See also 51N05, 68U05] |
| 00A72 | 4 | General theory of simulation |
| 76M50 | 191 | Homogenization applied to problems in fluid mechanics |
| 85A05 | 205 | Galactic and stellar dynamics |
| 03E70 | 10 | Nonclassical and second-order set theories |
| 42B20 | 113 | Singular and oscillatory integrals (Calderón-Zygmund, etc.) |

The retained crossing takes moment data as a potential limitation
on exact simulation of an equilibrium. A second crossing asked
whether averaging a periodic subpixel phase before evaluating a
high-frequency oscillatory field preserves diffraction. For a
sinusoidal phase the Jacobi–Anger formula gives the ordinary
zeroth Bessel coefficient and shifted sidebands, so that trial
reduces to established diffraction. A third crossing asked
if rotating a finite image sample over a homogeneous sphere
can preserve all low-degree moment integrals. That is
the existing spherical-design problem. The second-order
set-theory draw suggested asking whether a countable
description of the density moments leaves observable dynamics
underdetermined. It contributed no additional set-theoretic
assumption. [NIST DLMF, Jacobi–Anger expansions](https://dlmf.nist.gov/10.12),
[Delsarte, Goethals, and Seidel, Spherical Codes and Designs](https://doi.org/10.1007/BF03187604)

Run the numerical diagnostic with
`.venv/bin/python -B geometry-physics/matched-moment-equilibria/check.py`.

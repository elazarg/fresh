# Third draw from MSC2020

Three independent draws from the local [MSC2020 PDF](sources/msc2020.pdf) produced three retained constructions. Their common question is how far local rules can constrain a larger experiment.

- **Elastic collisions.** A three-particle rearrangement in a three-row integer velocity strip takes an unbounded number of borrowed particles if only binary collisions are allowed and the borrowed population must be returned. The move lattice already contains the rearrangement. The obstruction comes from nonnegative population counts. [Catalyst proof and finite paths](geometry-physics/collision-catalysts/NOTES.md)
- **Erased words.** In a planar binary array with a local parity rule, a decoder allowed \(b\ge2\) reads needs \(\log R=\Theta(p^{-b/(b-1)})\) for any fixed confidence at visibility density \(p\), for each fixed \(b\). In particular a third read changes the exponent from \(2\) to \(3/2\). [Witness sets, probability and lower bound](geometry-physics/dyadic-erasure/NOTES.md)
- **Periodic drives.** For every prescribed record horizon, two drives with the same fixed frequencies and slot durations have identical random-phase frequency records through that horizon. One drive gives bounded motion, while the other has an amplitude growth rate bounded below independently of the horizon. [Floquet matrices and block-count proof](geometry-physics/periodic-oscillator-blocks/NOTES.md)

## Initial draws

The rows below preserve the order originally drawn. Page numbers count physical PDF pages from one. Labels follow the PDF. Cross-references are omitted for readability.

| Seed suffix | Order | Code | PDF page | Label |
| --- | ---: | --- | ---: | --- |
| Aurora | 1 | 19D23 | 55 | Symmetric monoidal categories |
| Aurora | 2 | 34E18 | 86 | Methods of nonstandard analysis for ordinary differential equations |
| Aurora | 3 | 76P05 | 192 | Rarefied gas flows, Boltzmann equation in fluid mechanics |
| Aurora | 4 | 83C80 | 204 | Analogues of general relativity in lower dimensions |
| Aurora | 5 | 11R80 | 25 | Totally real fields |
| Aurora | 6 | 51H30 | 135 | Geometries with algebraic manifold structure |
| Aurora | 7 | 46E22 | 120 | Hilbert spaces with reproducing kernels (= (proper) functional Hilbert spaces, including de Branges–Rovnyak and other structured spaces) |
| Aurora | 8 | 13B35 | 30 | Completion of commutative rings |
| Brine | 1 | 44A40 | 115 | Calculus of Mikusiński and other operational calculi |
| Brine | 2 | 31B05 | 73 | Harmonic, subharmonic, superharmonic functions in higher dimensions |
| Brine | 3 | 54A20 | 142 | Convergence in general topology (sequences, filters, limits, convergence spaces, nets, etc.) |
| Brine | 4 | 70K28 | 182 | Parametric resonances for nonlinear problems in mechanics |
| Brine | 5 | 11H31 | 22 | Lattice packing and covering (number-theoretic aspects) |
| Brine | 6 | 85A05 | 205 | Galactic and stellar dynamics |
| Brine | 7 | 53C42 | 141 | Differential geometry of immersions (minimal, prescribed curvature, tight, etc.) |
| Brine | 8 | 78M31 | 194 | Monte Carlo methods applied to problems in optics and electromagnetic theory |
| Cinder | 1 | 68W32 | 178 | Algorithms on strings |
| Cinder | 2 | 46H25 | 121 | Normed modules and Banach modules, topological modules (if not placed in 13-XX or 16-XX) |
| Cinder | 3 | 82C43 | 202 | Time-dependent percolation in statistical mechanics |
| Cinder | 4 | 52A10 | 137 | Convex sets in 2 dimensions (including convex curves) |
| Cinder | 5 | 32D20 | 76 | Removable singularities in several complex variables |
| Cinder | 6 | 83C47 | 204 | Methods of quantum field theory in general relativity and gravitational theory |
| Cinder | 7 | 20J06 | 60 | Cohomology of groups |
| Cinder | 8 | 30C85 | 70 | Capacity and harmonic measure in the complex plane |

## Crossings and closed routes

| Draw | Concrete question | Outcome |
| --- | --- | --- |
| Aurora | A rarefied gas supplies elastic pair relations. Treat the relations as a presentation under addition of populations. Does equality in the resulting integer quotient control how many particles must be borrowed to realize a change? **76P05, 19D23, 83C80** | The strip has exactly the four integer mass, momentum and triangular-energy moments. Three-particle states at separation \(D\) can require \(\Omega(\log D/\log\log D)\) returned spectators. A separate family has \(2^m\) frozen states in one shell of \(3m\) particles. Normality and the distinction between lattice generation and fiber connectivity are classical. The contribution here is the explicit separation and growing returned-catalyst lower bound. [Proof and prior work](geometry-physics/collision-catalysts/NOTES.md) |
| Aurora | Can a local idempotent be lifted to a globally small algebraic integer if different split completions ask for different precision? **11R80, 13B35** | Closed as a classical application. For a totally real field of degree \(d\), a fixed completely split prime \(p\), precisions \(n_i\), and local bits including an active zero and an active one, put \(S=\sum n_i\). CRT gives an ideal coset of index \(p^S\). Its minimum house, \(\min_{\alpha}\max_\sigma|\sigma(\alpha)|\), is \(p^{S/d+o(S)}\). The upper bound is uniform ideal-lattice covering from Minkowski's successive minima and norm divisibility. The lower bound applies the number-field \(S\)-adic Subspace Theorem to \((\alpha,1)\), with local forms \(X-e_iY,Y\) at split places and \(X,Y\) at infinity. Each exceptional line supplies at most one fixed \(\alpha\), and no such value fits an unbounded precision sequence with both bits active. Diagonal determinant-one scaling of the lattice gives the same sufficient bound for arbitrarily shaped real boxes with volume comparable to \(p^S\). [Ideal-lattice estimate](https://academic.oup.com/imrn/article/2017/23/7190/2374125) · [Subspace theorem and decomposable-form antecedents](https://arxiv.org/abs/1708.08290) |
| Aurora | Could lower-dimensional thin shells make an impulsive geodesic transfer law recoverable from planar geometry? **83C80, 34E18, 51H30** | Prompt only. No metric or shell junction law was specified well enough to separate it from the ordinary jump equation. The reproducing-kernel code also did not enter a retained proof. |
| Brine | Can two periodic frequency schedules that give exactly the same local record laws give bounded motion and parametric amplification? **70K28, 54A20, 11H31, 85A05** | Yes for the scalar oscillator. Identity spacer blocks pack arbitrarily large equal record windows on each side of a noncommuting reorder. The stability result remains at the oscillator, where the mode matrices and times are explicit. [Proof, checks and antecedents](geometry-physics/periodic-oscillator-blocks/NOTES.md) |
| Brine | Does the inverse of a causal convolution vary continuously with a vaguely convergent delayed measure? Can intrinsic harmonic values be sampled by successive ambient sphere exits on an immersed manifold? **44A40, 54A20, 31B05, 53C42, 78M31** | The common positive delay makes convolution inversion a locally finite Neumann sum. The harmonic experiment on ordinary Euclidean domains is walk-on-spheres. No justification was found for replacing intrinsic mean-value neighborhoods by ambient spheres on immersed manifolds. [Closed alternatives and sources](geometry-physics/periodic-oscillator-blocks/NOTES.md#pdf-draw-and-alternatives) |
| Cinder | Treat a missing symbol as a removable singularity in a planar algebraic word. Does one extra allowed read change the radius at which a sparse mask permits repair? **68W32, 82C43, 32D20** | Yes. Disjoint dyadic triangle witnesses give the exact two-read failure law. A splitting tree and the Derksen–Masser bound for nondegenerate unit equations give the sharp \(\log R_b=\Theta(p^{-b/(b-1)})\) for each fixed \(b\ge2\). On the infinite lattice, independent refresh admits recovery simultaneously at all times, while some deterministic periodic masks hide a symbol even as visible density tends to one. [Proof, checks and antecedents](geometry-physics/dyadic-erasure/NOTES.md) |
| Cinder | If only the rotational coboundary of a planar body's support function is available, when does it determine the body stably? **52A10, 20J06** | Closed at the familiar circle cohomological equation and its small-divisor obstruction. A bounded-variation quadrature approach was considered. It was secondary to the erasure result and no priority claim is made. The capacity, module and quantum-field codes did not enter a retained proof. [Closed alternative](geometry-physics/dyadic-erasure/NOTES.md#draw-and-scope) |

The dyadic counting argument was checked against the full four-term classification of Arenas-Carmona, Berend and Bergelson and against Theorem 3(2) of Derksen and Masser for general budgets. The latter review covers normalization at the target, cancellation between large Frobenius exponents, and the radius threshold. The collision proof was independently checked for axis moves, transfer of vertical energy between clusters, and cancellation of the returned spectator counts. Targeted literature checks in the notes separate classical mechanisms from the specific combinations proved here.

## Reproduce the PDF samples

Run from the directory containing this note with Python 3 and Poppler installed. Parse each physical page separately to keep leaves beginning a page. Match a line-leading two-digit, one-letter, two-digit code. Aurora and Cinder excluded codes ending in 99, which gives 4,969 candidates. Brine kept them, giving 5,503 candidates. All three used the resulting 63 sorted two-digit classes, sampled eight different classes, and used the same seeded generator to select one sorted code within each chosen class. The extraction prints each label's first line. The table above joins any wrapped label text.

~~~python
import random
import re
import subprocess

pattern = re.compile(r"^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)", re.MULTILINE)
layout = subprocess.check_output(
    ["pdftotext", "-layout", "sources/msc2020.pdf", "-"], text=True
)
all_codes = {
    code: (page, label.strip())
    for page, lines in enumerate(layout.split("\f"), start=1)
    for code, label in pattern.findall(lines)
}
expected = {
    "aurora": "19D23 34E18 76P05 83C80 11R80 51H30 46E22 13B35",
    "brine": "44A40 31B05 54A20 70K28 11H31 85A05 53C42 78M31",
    "cinder": "68W32 46H25 82C43 52A10 32D20 83C47 20J06 30C85",
}
for branch, order in expected.items():
    codes = {code: value for code, value in all_codes.items()
             if branch == "brine" or not code.endswith("99")}
    families = sorted({code[:2] for code in codes})
    rng = random.Random(f"msc2020-third-{branch}")
    draw = [
        rng.choice(sorted(code for code in codes if code.startswith(family)))
        for family in rng.sample(families, 8)
    ]
    assert draw == order.split()
    print(branch, len(codes), len(families))
    for code in draw:
        print(code, *codes[code], sep="\t")
~~~

## Reproduce the finite checks

~~~sh
python3 -B geometry-physics/collision-catalysts/check.py
python3 -B geometry-physics/dyadic-erasure/check.py
python3 -B geometry-physics/periodic-oscillator-blocks/check.py
~~~

All three checks passed. They verify small catalyst searches and gap certificates, the erasure relations and split masks at finite radii, and the oscillator's exact matrix products and cyclic block counts. The notes give proofs of the unrestricted statements.

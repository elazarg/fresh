# Second draw from MSC2020

**Can an error become invisible by being spread too thin to measure?** Put a phase difference on every edge of a tiled sphere. Locally, adding those differences around each tile gives a tiny discrepancy. Globally, ask how closely a single setting of all the vertex clocks could explain the edges. On a cube subdivided into 600 squares, a discrepancy of just \(0.6^\circ\) on every square can force an \(89.85^\circ\) error on one edge, even with the best clock settings. Erasing any one edge reading in that example drops the optimum to \(59.8^\circ\). This is the first possible full turn of flux. Its sharp cost and the behavior immediately below it are calculable. [Sphere proof and examples](geometry-physics/square-circulations/spheres.md) · [Unsubdivided cube and exact check](geometry-physics/square-circulations/NOTES.md) · [Figure](geometry-physics/square-circulations/phase_error.pdf)

## The draw and the questions it suggested

We sampled 20 different two-digit MSC classes, then one eligible code uniformly in each selected class. This favors breadth across subjects. The table keeps the original order, including codes that contributed only a prompt. The questions and models were chosen after seeing the draw. [Local MSC2020](sources/msc2020.pdf)

| Codes, in draw order | Transfer or question | What survived |
| --- | --- | --- |
| **43A62** hypergroup harmonic analysis · **41A60** asymptotic approximation · **03D75** abstract computability · **54E25** semimetric spaces | Let a distance report a distribution over distances. What if an observer can afford to remember only its likeliest intermediate explanation? | Exact addition of Hamming distances in this sense is the known Hamming scheme convolution. Keeping the largest contribution makes the two bracketings disagree already in four bits. The worst logarithmic disagreement grows as \(\Theta(\log n)\), yet on the entropy scale the operation is associative again. [Proof and finite counterexample](algebra/hamming-composition/NOTES.md) |
| **58E15** extremal variational problems · **08C10** axiomatic model classes · **83C40** gravitational conservation laws · **28A75** length and area | Treat each square as a local consistency axiom. How much does repairing an entire world cost if discrepancies add like area? Then let the instrument forget whole turns. | For real readings the answer comes from cubical filling and a weighted graph on the coordinate directions. For circular readings one turn changes the worst repair cost discontinuously. A subdivision drives the local threshold to zero while its edge cost tends to a right angle. [Anisotropic real criterion](geometry-physics/square-circulations/real.md) · [Circle-valued result](geometry-physics/square-circulations/spheres.md) |
| **31B05** harmonic functions · **55R25** sphere and vector bundles · **19A49** algebraic \(K_0\) · **82D05** statistical mechanics of gases | Do to a gas's slow fluctuation what transporting a real eigenvector does around a Möbius strip. Which equilibrium distributions allow the fluctuation to change sign? | A family of ordinary reversible three-state chains can have a Möbius slow line. With fixed equilibrium, the ratio of fast to slow rates must be less than 3 on such a loop. By varying equilibrium we can prescribe **any** ratio above 1. The line survives when only occupation counts of independent particles are observed. [Construction, general fixed-equilibrium threshold and check](geometry-physics/mobile-equilibria/NOTES.md) |
| **80A25** combustion · **85A05** galactic and stellar dynamics · **11G20** curves over finite and local fields · **39A60** applications of difference equations | Imagine stars that share heat only when their paths line up. Can opening a shutter at different times erase the last hot spot or turn it into a cold spot? What if the shutter misses a frame? | Five exposures leave 16 of 17 particles equally warm and the seventeenth cold. The intact distribution reduces to signed subset sums. An alternating sequence of increments makes the damage from losing *any* exposure exactly equal to the unavoidable endpoint loss. [Optimality, same-meetings comparison and check](geometry-physics/collision-averaging/NOTES.md) |
| **33D60** basic hypergeometric integrals · **20F22** subgroup chains · **47N70** systems and control · **13F25** formal power series | Do to a nested sequence of forgotten distinctions what an impulse response does to a circuit. Which special functions can a local probe actually read? | Finitely supported probes on a single chain have reciprocal integer ratios of spectral tails at every sufficiently deep level. A local probe realizes the Jackson beta response only on the geometric parameter slice. Parallel positive mixtures enlarge that slice under an exact integer criterion. [Classification, alternatives and checks](algebra/subgroup-filters/NOTES.md) |

## Where the familiar explanations end

- On a tree, prescribed edge differences always integrate along the unique paths. Introducing square faces gives a real repair problem with a classical uniform cubical filling constant. Switching the readings to angles introduces the known lattice monopole. The calculation retained here asks how much of that charge an optimal choice of vertex phases must leave on **one** edge. Below the first charge the exact answer on a sphere is the face error divided by dual edge expansion. At the charge threshold it comes from a max-flow/min-cut calculation. [Real repair](geometry-physics/square-circulations/real.md) · [Sharp threshold](geometry-physics/square-circulations/spheres.md)
- Merely forgetting which intermediate Hamming weight occurred is ordinary associative probability. The four-bit witness discriminates between *summing* that hidden weight and choosing the single most probable explanation. The entropy limit is conditional gluing. The finite defect survives at the smaller logarithmic scale. [Witness and asymptotic bounds](algebra/hamming-composition/NOTES.md)
- The intact heat profile forgets the order of the increments. A missed interior exposure merges its two neighboring increments, so their order becomes detectable. The full round-robin problem with a possible missed exposure is still open in these notes. [Erasure calculation](geometry-physics/collision-averaging/NOTES.md)
- Choosing unrestricted square-summable probes makes it possible to synthesize any distribution on the spectral layers of the subgroup filter. Finite spatial support is exactly where the tail-index obstruction enters. [Finite-probe obstruction](algebra/subgroup-filters/NOTES.md)

The proofs and finite checks are in the linked folders. The calculations do not establish publication priority for the exact formulations.

## Reproducing the sample

Run the following in the workspace root with Python 3 and Poppler installed. Including letters Y and Z gives 4,903 eligible line-leading codes across 63 two-digit classes. Entries ending in 99 are excluded as in the first draw. [First draw](sources/msc-draws/msc_draw_one.md)

```python
import random
import re
import subprocess

layout = subprocess.check_output(["pdftotext", "-layout", "sources/msc2020.pdf", "-"], text=True)
entries = {
    code: label
    for code, label in re.findall(r"^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)", layout, re.MULTILINE)
    if not code.endswith("99")
}
rng = random.Random(20261126)
classes = sorted({code[:2] for code in entries})
for chapter in rng.sample(classes, 20):
    code = rng.choice(sorted(code for code in entries if code.startswith(chapter)))
    print(code, entries[code])
```

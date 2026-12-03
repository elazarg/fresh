# Sixth draw from MSC2020

The three draws used the local [MSC2020 PDF](sources/msc2020.pdf). Page numbers count physical PDF pages from one. Each seed selected eight distinct two-digit families and one eligible leaf from each family. The original order is preserved, with no redraws.

## Original draws

### Ambergris

| Code | PDF page | Label |
|---|---:|---|
| 19A31 | 54 | K0 of group rings and orders |
| 90C33 | 208 | Complementarity and equilibrium problems and variational inequalities (finite dimensions) (aspects of math- |
| 94A40 | 218 | Channel models (including quantum) in information and communication theory [See also 81P47] |
| 40A10 | 109 | Convergence and divergence of integrals |
| 93A05 | 215 | Axiomatic systems theory |
| 47D07 | 127 | Markov semigroups and applications to diffusion processes {For Markov processes, see 60Jxx} |
| 11F68 | 21 | Dirichlet series in several complex variables associated to automorphic forms; Weyl group multiple Dirichlet |
| 14H20 | 36 | Singularities of curves, local rings [See also 13Hxx, 14B05] |

### Basalt

| Code | PDF page | Label |
|---|---:|---|
| 70E50 | 180 | Stability problems in rigid body dynamics |
| 35K91 | 95 | Semilinear parabolic equations with Laplacian, bi-Laplacian or poly-Laplacian |
| 16E30 | 43 | Homological functors on modules (Tor, Ext, etc.) in associative algebras |
| 05C75 | 13 | Structural characterization of families of graphs |
| 33C90 | 82 | Applications of hypergeometric functions |
| 52C35 | 138 | Arrangements of points, flats, hyperplanes (aspects of discrete geometry) [See also 14N20, 32S22] |
| 58J10 | 158 | Differential complexes [See also 35Nxx]; elliptic complexes |
| 42B15 | 113 | Multipliers for harmonic analysis in several variables |

### Opaline

| Code | PDF page | Label |
|---|---:|---|
| 28A12 | 67 | Contents, measures, outer measures, capacities |
| 05A30 | 12 | q-calculus and related topics [See also 33Dxx] |
| 46M05 | 123 | Tensor products in functional analysis [See also 46A32, 46B28, 47A80] |
| 86A04 | 206 | General questions in geophysics |
| 13D30 | 31 | Torsion theory for commutative rings [See also 13C12, 18E40] |
| 08C20 | 17 | Natural dualities for classes of algebras [See also 06E15, 18A40, 22A30] |
| 76A02 | 188 | Foundations of fluid mechanics |
| 26D07 | 66 | Inequalities involving other types of functions |

Two Ambergris labels continue onto the following PDF line. The full endings are “aspects of mathematical programming” for 90C33 and “Weyl group multiple Dirichlet series” for 11F68.

## Outcomes

- **Ambergris.** Exact finite convolution of prescribed subgroup averages gives a five-gate Heisenberg library that mixes in five steps. Deleting any one gate preserves generation and asymptotic mixing under a fixed repeated sweep, while ruling out every finite exact schedule. A seed translation criterion tests each fixed word and gives a finite graph criterion for arbitrary gate reuse with a scalar center. The curve-singularity and integral-convergence trial asked whether the integrability cutoff of \(|f|^{-2s}\) determines a plane branch. Its first Puiseux exponent already controls that cutoff, so the branches \(x=t^4,\ y=t^6+t^7\) and \(x=t^4,\ y=t^6+t^9\) close this formulation with the same cutoff \(5/12\) and different later exponents. The complementarity and Markov-generator trial framed stabilization at a per-vertex cap as \(\rho=\rho_0-Lu\le1,\ u\ge0,\ u(1-\rho)=0\). For a symmetric graph Laplacian with a sink this is the standard divisible sandpile obstacle problem. [Finite Heisenberg mixing](geometry-physics/finite-heisenberg-mixing/NOTES.md) · [Plane-branch threshold](https://arxiv.org/abs/1211.6274) · [Divisible sandpile](https://arxiv.org/abs/1501.07258)
- **Basalt.** For high powers of a graph Laplacian, the first negative cumulative spectral projection and any preceding run of zeros determine the last-negative-time asymptotics. The triangular prism has a logarithmic shift inside a time scale of order \(\alpha\,3^{-\alpha}\), and explicit cospectral unweighted graphs have different exponential scales. The rigid-body and hyperplane arrangement trial reproduced the intermediate-axis criterion. Transferring heat through a graph differential complex preserves harmonic cohomology by the standard Hodge intertwining. [High-order heat and closed branches](geometry-physics/polyharmonic-sign-time/NOTES.md)
- **Opaline.** In toroidal Euler–Zeitlin dynamics, a sine interaction coefficient can vanish before modular wave-number wrap is possible. At every odd square \(N\ge25\), the first false stationary state occurs at Fourier radius \(\sqrt{N+1}\). The Kelvin-period and torsion trial reduced to the ordinary real-period versus flat-character distinction. The reversible local-exchange trial failed the ordinary equal-parameter braid relation in an elementary three-site sector. [False matrix equilibria and closed branches](geometry-physics/sine-euler-threshold/NOTES.md)

The notes distinguish the retained results from established antecedents. The searches did not establish priority for these particular results.

## Reproduction

Run the following Python from this directory with Poppler’s `pdftotext` on PATH. The parser uses line-leading leaf codes, excludes those ending in `99`, and preserves the first physical line of each label.

```python
import random
import re
import subprocess

pages = subprocess.check_output(["pdftotext", "-layout", "sources/msc2020.pdf", "-"], text=True).split("\f")
families = {}
for page, contents in enumerate(pages, start=1):
    for code, label in re.findall(r"^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)", contents, re.M):
        if not code.endswith("99"):
            families.setdefault(code[:2], {})[code] = (page, label.strip())
assert len(families) == 63
assert sum(map(len, families.values())) == 4969
for suffix in ("ambergris", "basalt", "opaline"):
    rng = random.Random("msc2020-sixth-" + suffix)
    print(f"### {suffix.capitalize()}\n\n| Code | PDF page | Label |\n|---|---:|---|")
    for family in rng.sample(sorted(families), 8):
        code = rng.choice(sorted(families[family]))
        page, label = families[family][code]
        print(f"| {code} | {page} | {label} |")
    print()
```

Run the finite checkers from this directory. The graph heat check uses the workspace virtual environment.

```sh
python3 -B geometry-physics/finite-heisenberg-mixing/check.py
.venv/bin/python -B geometry-physics/polyharmonic-sign-time/check.py
python3 -B geometry-physics/sine-euler-threshold/check.py
```

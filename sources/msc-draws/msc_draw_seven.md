# Seventh draw from MSC2020

All entries come from the local [MSC2020 PDF](sources/msc2020.pdf). Page numbers count physical PDF pages from one. Each seed selected eight distinct two-digit families and one eligible leaf from each family. The original order is preserved, with no redraws.

## Original draws

### Carmine

| Code | PDF page | Label |
|---|---:|---|
| 12F20 | 28 | Transcendental field extensions |
| 68N25 | 176 | Theory of operating systems |
| 01A17 | 5 | History of Babylonian mathematics |
| 18G80 | 52 | Derived categories, triangulated categories |
| 83C55 | 204 | Macroscopic interaction of the gravitational field with matter (hydrodynamics, etc.) |
| 46H25 | 121 | Normed modules and Banach modules, topological modules (if not placed in 13-XX or 16-XX) |
| 97F50 | 221 | Real numbers, complex numbers (educational aspects) |
| 40J05 | 110 | Summability in abstract structures [Should also be assigned at least one other classification number from |

### Glass

| Code | PDF page | Label |
|---|---:|---|
| 28B20 | 68 | Set-valued set functions and measures; integration of set-valued functions; measurable selections [See also |
| 86A70 | 206 | Vulcanology; magma and lava flow |
| 93D20 | 217 | Asymptotic stability in control theory |
| 53Z05 | 142 | Applications of differential geometry to physics |
| 43A75 | 115 | Harmonic analysis on specific compact groups |
| 68N20 | 176 | Theory of compilers and interpreters |
| 35B34 | 91 | Resonance in context of PDEs [See also 34F15, 70J40, 70K28, 70K30, 81U24] |
| 74N15 | 187 | Analysis of microstructure in solids |

### Sedge

| Code | PDF page | Label |
|---|---:|---|
| 00A22 | 4 | Formularies |
| 22E47 | 64 | Representations of Lie and real algebraic groups: algebraic methods (Verma modules, etc.) [See also 17B10] |
| 86A70 | 206 | Vulcanology; magma and lava flow |
| 42A10 | 112 | Trigonometric approximation |
| 62F40 | 165 | Bootstrap, jackknife and other resampling methods |
| 05C69 | 13 | Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.) |
| 80A05 | 195 | Foundations of thermodynamics and heat transfer |
| 90B40 | 207 | Search theory |

Two labels continue on the next physical PDF line. For 40J05 the continuation is “Section 40] [See also 43A55, 46A35, 46B15]”. For 28B20 it is “26E25, 54C60, 54C65, 91B14]”.

## Outcomes

- **Carmine.** The crash-safe basis exchange model gives a sharp change when residue tests are combined. One field needs no spare, any two fields need at most one, and the three fixed primes \(2,3,5\) can force a linear spare budget even for uniformly sparse, bounded integer matrices and inverses. For monomial reductions the exact budget is directed vertex separation. The Babylonian reciprocal trial closes at ordinary Pell arithmetic: for Newton approximation of \(\sqrt2\) from \(3/2\), the successive Pell numerators \(3,17,577,\ldots\) obey \(u\mapsto2u^2-1\). Once a prime divides one numerator it cannot divide a later one, and all numerators after the first avoid \(2,3,5\). The Banach summability trial closes at the classical strong versus uniform mean-ergodic distinction. For the diagonal contraction \(T e_j=(1-1/j)e_j\) on \(\ell^2\), Abel averages tend strongly to zero and retain norm one. The range of \(I-T\) is dense with nonzero algebraic quotient. [Arithmetic spare slots](algebra/arithmetic-spare-slots/NOTES.md) · [Newton arithmetic](https://arxiv.org/abs/1003.1236) · [Uniform Abel ergodicity](https://doi.org/10.1090/S0002-9939-1974-0417822-8)
- **Glass.** Parallel horizontal and vertical lamination of \(n\ge4\) diagonal wells can require \(n\) rounds and never requires more. The returning arm construction has an output that uses all \(n\) wells and must repeat a leaf. The lava and switching trial reduced to finite-time extinction for a scalar dry-friction rule with subthreshold forcing. The compact-group and compiler trial reduced to the ordinary projection onto zero total weight. [Planar laminate depth and closed branches](geometry-physics/planar-laminate-depth/NOTES.md)
- **Sedge.** Restricting membership queries to independent sets gives sharp worst-case bounds of \(d(d+1)/2\) queries in one round and \(2d-\lfloor(1+\sqrt{8d-7})/2\rfloor\) in two, among instances with adaptive depth \(d\). One dyadic complete multipartite graph is extremal for every fixed round count. Bootstrap at independent-set ties reduced to directional differentiability, tensor weight resampling to Weyl-chamber walks, and Fourier independence to the standard orthogonal-representation relaxation. [Independent-set search and closed branches](complexity/independent-set-search/NOTES.md)

The notes distinguish the retained results from established antecedents. The searches did not establish priority for these formulations.

## Reproduction

Run this Python from the workspace root with Poppler's `pdftotext` on PATH. The parser uses line-leading leaf codes, excludes those ending in `99`, and preserves the first physical line of each label.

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
for suffix in ("carmine", "glass", "sedge"):
    rng = random.Random("msc2020-seventh-" + suffix)
    print(f"### {suffix.capitalize()}\n\n| Code | PDF page | Label |\n|---|---:|---|")
    for family in rng.sample(sorted(families), 8):
        code = rng.choice(sorted(families[family]))
        page, label = families[family][code]
        print(f"| {code} | {page} | {label} |")
    print()
```

Run the finite checkers from this directory.

```sh
python3 -B algebra/arithmetic-spare-slots/check.py
python3 -B geometry-physics/planar-laminate-depth/check.py
python3 -B complexity/independent-set-search/check.py
```

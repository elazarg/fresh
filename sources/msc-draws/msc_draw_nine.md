# Ninth draw from MSC2020

On 9 December 2026 we drew four groups of four subjects before selecting problems. Each group samples four distinct two-digit families and one eligible leaf per family. The 96-bit seed came from the operating system. The table gives the original draw order and short labels from the local [MSC2020 classification](../msc2020.pdf).

| Draw | First | Second | Third | Fourth |
|---|---|---|---|---|
| 1 | 19F15 · arithmetic symbols in K-theory | 40H05 · functional analytic methods in summability | 52B40 · matroids in convex geometry | 33C50 · multivariate orthogonal polynomials from one-variable functions |
| 2 | 26B25 · multivariate convexity | 81T60 · supersymmetric field theory | 70F20 · holonomic systems | 51E21 · blocking sets, ovals, k-arcs |
| 3 | 33C60 · hypergeometric integrals | 46L67 · quantum groups | 62R30 · statistics on manifolds | 14H05 · algebraic functions and function fields |
| 4 | 65D07 · numerical splines | 86A60 · geological problems | 35K70 · ultraparabolic and pseudoparabolic equations | 37K15 · inverse spectral and scattering methods |

## What came out of the draw

1. **Randomly shortened zonotopes.** The sum of weighted spanning trees is both a Laplacian determinant and a zonotope volume. Two graphs on the same number of vertices and edges, both 3-connected and of maximum degree four, can differ in just the destination of one edge. The probability that the determinant is at most $t$ changes by a factor of order $(\log(1/t))^L$ for any prescribed $L\ge1$. The proof identifies the logarithm power by counting nested matroid rank constraints that tie for the slowest decay. [Proof and graph pair](../../geometry-physics/zonotope-volume-tails/NOTES.md)
2. **An almost empty bridge in a quantum chain.** Force a zero mode to have squared overlap at least $1-\varepsilon$ with an equal superposition at the endpoints. At fixed total squared hopping strength $W$, the largest possible gap on $2m+1$ sites is asymptotic to $\sqrt{2W\varepsilon}/m^{3/2}$ as $m\to\infty$ and $\varepsilon\to0$. Attaining the constant forces the small interior mass to spread asymptotically uniformly over the occupied interior sites. [Optimization and seven-site example](../../geometry-physics/chiral-chain-gap/NOTES.md)
3. **Two traces of the same random matrix.** Powers 97 and 101 of a single $SU(2)$ matrix jointly retain the full distinction between Haar measure and a uniform eigenangle, although all polynomial tests of total degree through 97 have the same expectation. At degree 98 the difference is exactly $1/4$ for an explicit bounded test. Along the family $n-4,n$, the standard deviation of independent Gaussian errors must stay of order $1/n$ or smaller to retain a nonvanishing distinction. [Moment theorem and noise bounds](../../observation/rotation-power-traces/NOTES.md)
4. **Two inverse problems.** Reflected power from a lossless stratified medium reveals which gaps share an interface when the travel-time subset sums are distinct. Equal travel times can instead hide exponentially many strictly increasing impedance profiles. In a separate pseudoparabolic diffusion model, a single final profile with surviving spline knots determines both the initial spline and the distribution of smoothing scales. [Layer reconstruction and its equal-time obstruction](../../geometry-physics/layer-power-inversion/NOTES.md) · [Spline diffusion history](../../geometry-physics/spline-diffusion-history/NOTES.md)

The groupings supplied starting points. Each note identifies the mathematical assumptions it actually uses.

## Replay

Run the following from the workspace root with Python 3 and Poppler's `pdftotext`.

```python
import random
import re
import subprocess

rng = random.Random("0de8c5d51b899c9648795a57")
pages = subprocess.check_output(
    ["pdftotext", "-layout", "sources/msc2020.pdf", "-"], text=True
).split("\f")
families = {}
for page, contents in enumerate(pages, 1):
    for code, label in re.findall(r"^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)", contents, re.M):
        if not code.endswith("99"):
            families.setdefault(code[:2], {})[code] = (page, label.strip())
for _ in range(4):
    print([rng.choice(sorted(families[f])) for f in rng.sample(sorted(families), 4)])
```

# Bit arithmetic / lib

1. Reduction to polynomials on disjoint bit patterns makes fixed-width equality decidable with a finite test set. A chosen set of points can be reused at different widths. [mbatool.py](mbatool.py) · [universal.py](universal.py)

2. The simplifier checks every replacement for all-width equality, so its heuristic search can affect length without invalidating the replacement. [simplify.py](simplify.py) · [Simplifier evaluation](../SIMPLIFY.md)

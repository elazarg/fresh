# Ramsey degrees of stochastic observations

Start with independent fair bits in sign notation. Each tick flips each bit independently with probability $(1-\rho)/2$, $0<\rho<1$. A deterministic observation is an exact quotient if from every starting configuration its next output has the specified transition law determined solely by its present output. Call the $n$-bit chain $X_n$. Count a binary observation and its negative as one unlabelled observation.

Color all binary quotients of $X_n$ with correlation $\rho^2$ in any fixed number of colors. Can we find a quotient $X_n\to X_m$ (same $\rho$) such that all its own binary quotients of correlation $\rho^2$, pulled back to $X_n$, have one color? More generally, how many colors can be forced to suffice, independently of the initial number?

**Answer.** For $m\ge4$ the least number is **13**. This is a baseline deduction from ordinary finite Ramsey theory and the elementary structure of quadratic Boolean functions. The label of a color can depend on the full observation map even though the output processes all have exactly the same law at stationarity.

## Proof

Write $x_S=\prod_{i\in S}x_i$. These monomials are a basis and have eigenvalues $\rho^{|S|}$ under one noise step by independence. A binary quotient with correlation $\rho^k$ is exactly a sign-valued homogeneous polynomial of degree $k$ in this basis: the conditional expectation determines the law on two signs. Its mean is zero. At level one such a function is a signed coordinate, by squaring and comparing cross terms. Thus a quotient onto $X_m$ selects distinct signed coordinates, since repeated coordinates would contradict the required independent transitions.

At level two write $f=\sum_{i<j}a_{ij}x_ix_j$, with symmetric coefficient notation. For each relevant $i$ the half-difference in that coordinate is $\sum_{j\ne i}a_{ij}x_j$ and takes only values $-1,0,1$. Its maximum is one, and flipping one term from the maximum shows each nonzero absolute coefficient is $1/2$ or 1. A coefficient of absolute one accounts for the entire squared norm. Otherwise each relevant vertex has two incident edges of weight $1/2$ in absolute value, and the squared norm condition gives four edges. They form a four-cycle. The four term signs must have product $-1$ and this suffices, since exactly an odd number of the four terms must be negative to sum to $\pm1$ after division by two.

On increasing lists of relevant coordinates this gives one pair type plus three choices of four-cycle times four sign patterns up to simultaneous negation. All 13 occur on every $m$-coordinate set. Coloring by these types forces the lower bound, since arbitrary sign changes and permutations of the selected coordinates still give the full collection. For the upper bound color each four-set by the vector of the twelve colors and each pair by its color. Apply the finite Ramsey theorem successively to obtain an $m$-set homogeneous for both vector colorings. Its coordinate projection suffices.

## Where the easy reduction ends

For background see [Filmus on quadratic Boolean functions](https://yuvalfilmus.cs.technion.ac.il/Manuscripts/Degree2.pdf) and [Kechris, Sokić and Todorcevic on Ramsey properties of finite measure algebras](https://pma.caltech.edu/documents/5619/KechrisSokicTodorcevic01.pdf). Here the observation maps must commute with the dynamics as well as preserve the stationary measure.

**Resolved in the first round.** The [integer-speed theorem](../../observation/emergent-observability/ramsey.md) answers the following speed-two question for every positive integer speed. The degree remains 13. [Current status](../../research/README.md)

Now let the intermediate quotient run **twice as fast**, with correlation $\rho^2$, and its binary quotients have correlation $\rho^4$ as seen from the original chain. Disjoint pairs of bits give one construction of the intermediate quotient. Nonlinear quadratic observations on disjoint four-sets give another. Can mixing the two types reduce the unavoidable colors? What is the degree for general finite reversible chains under independent products?

A more demanding version allows an error $\epsilon$ in total variation in every one-step conditional law. Specify whether the coloring is arbitrary or Lipschitz in stationary disagreement probability. Do the optimal degrees jump when $\epsilon$ leaves zero? A theory would have to combine stability of approximate Markov quotients with structural Ramsey theory.

# Eleventh draw from MSC2020

On 10 December 2026 an operating-system random seed gave four groups of four subjects before the problems were chosen. The table preserves the draw order and gives abbreviated labels from the [MSC2020 classification](../msc2020.pdf).

| Group | First | Second | Third | Fourth |
|---|---|---|---|---|
| 1 | 01A35 · late antique and medieval European mathematics | 62A09 · graphical methods in statistics | 44A60 · moment problems | 08B20 · free algebras |
| 2 | 15A80 · max-plus algebras | 33E50 · special functions in characteristic $p$ | 76E05 · parallel shear flows | 13J07 · analytical algebras and rings |
| 3 | 60J65 · Brownian motion | 51N35 · classical algebraic geometry | 70H25 · Hamilton's principle | 82B10 · quantum equilibrium statistical mechanics |
| 4 | 78A46 · inverse problems in optics and electromagnetism | 41A17 · inequalities in approximation | 46M10 · projective and injective objects in functional analysis | 42B10 · Fourier and Fourier–Stieltjes transforms |

## Results

1. **How far can moment-matched samples move?** Sort two lists of $n$ points in $[0,1]$ and match them by rank. If the first $n-1$ moments agree, the largest possible average transport distance is exactly $1/n$. Chebyshev polynomials give all extremizers. Rational data attain the maximum exactly for $n\le3$. At $n=6$ a rational construction gets arbitrarily close, with one example achieving $216489/216500$ of the maximum after normalizing the range. [Transport bound, extremizers and arithmetic constructions](../../observation/empirical-moment-transport/NOTES.md)
2. **A cycle with arbitrarily many levels of accumulation.** Count closed walks with waits on a $b$-cycle, discarding each score whose multiplicity is zero modulo a prime $p$. The limiting fractions of score lost are all rational. If $c$ is the factor of $b$ left after removing every factor $p$, taking accumulation points $c$ times leaves only zero. For instance at $p=2$, cycles with 3, 6 and 12 vertices have exactly the same limiting fractions. [Digit construction, limit classification and proof of sharpness](../../algebra/cycle-walk-cancellation/NOTES.md)
3. **Disjoint stars with the same Brownian exit moments.** At a junction, give each Brownian excursion a fresh randomly chosen arm and stop it when it reaches that arm's outer end. There are uncountably many countable stars, with pairwise disjoint arm-length sets, whose exit times have the same moments of every order. For any two of them and any fixed factor, arbitrarily short deadlines favor the first star by more than that factor, and other arbitrarily short deadlines favor the second. The exact exit-time law determines the weighted arm lengths. For at most $r$ distinct lengths, $2r-1$ moments suffice and this is sharp. [Inverse formula, finite threshold and alternating early-exit probabilities](../../observation/brownian-star/NOTES.md)
4. **How many pictures determine a periodic wave?** One reference intensity and four propagation times $\pi/5,\pi/7,\pi/8,\pi/9$ recover every complex Fourier wave with at least three occupied frequencies among $0,\ldots,100$, up to overall phase. At width 101 there is an explicit three-frequency collision even if one takes every rational multiple of $\pi$ with denominator at most ten. A general pair-sum criterion explains both results. It also gives an explicit optical design attaining the best possible order of phase separation for a fixed number of masks. [Reconstruction, first ambiguous widths and optimal phase separation](../../observation/phase-mask-fringes/NOTES.md)

## Replay

Run the [ninth draw's Python script](msc_draw_nine.md#replay) from the workspace root, substituting the seed string `92e37207c53a6c39e86a6aed`. Keep all four iterations of its outer loop.

"""Two small computations behind NOTES.md, section "Why the crossover is galactic".

(a) The recursion of Anthropic's ETH paper (eth/paper.pdf, eqs. (9) and Table 1):
        K_0 = 64,  K_l = 9 K_{l-1}^16,   e_0 = 1,  e_l = (11/12 + 2/K_{l-1}) e_{l-1} + 5/K_{l-1}.
    Level l runs in time 2^(e_l S) on K_l nodes.  The saving per level is a fixed factor 11/12 while
    the number of nodes is raised to the 16th power, so e ~ (log K)^(-0.0314).

(b) The 'predict, then repair' step of the OpenAI ETH proof and of the Fourier upper bound
    (O'Donnell's exposition, Section 5.3): a polynomial of degree d in x_1+...+x_l equals the parity
    x_1...x_l on d+1 consecutive Hamming weights centred at l/2.  The repair has rank
    2^l * P(weight outside the window).  We print the least d for which that probability is at most
    l^(-c), and the ratio d/l that enters the exponent.  The ratio falls like sqrt(log l / l).

Usage:  python amplification.py
"""
import math


def recursion(levels=6):
    print("(a) one finite identity, amplified:  K_l = 9 K_{l-1}^16,  e_l ~ (11/12)^l")
    print("    level   log10(nodes K_l)     exponent e_l    (11/12)^l   -log e / log log2 K")
    log2K, e = math.log2(64), 1.0
    for l in range(levels + 1):
        slope = "" if l < 2 else f"{-math.log(e) / math.log(log2K):.4f}"
        print(f"    {l:5d}   {log2K * math.log10(2):18.6g}   {e:12.6f}   {(11/12) ** l:10.6f}   {slope}")
        K_inv = 2.0 ** (-log2K) if log2K < 1000 else 0.0
        e = (11 / 12 + 2 * K_inv) * e + 5 * K_inv
        log2K = math.log2(9) + 16 * log2K
    print(f"    limit of the last column: log(12/11)/log(16) = {math.log(12/11)/math.log(16):.4f}")


def log_binom_tail_outside(l, d):
    """log of P(Bin(l,1/2) outside the window of d+1 consecutive values centred at l/2)."""
    lo = (l - d) // 2                      # window is lo .. lo+d
    hi = lo + d
    logs = []
    # lower tail k < lo and upper tail k > hi; sum the 400 largest terms of each (rest negligible)
    for rng in (range(lo - 1, max(-1, lo - 401), -1), range(hi + 1, min(l + 1, hi + 401))):
        for k in rng:
            logs.append(math.lgamma(l + 1) - math.lgamma(k + 1) - math.lgamma(l - k + 1) - l * math.log(2))
    if not logs:
        return -math.inf
    m = max(logs)
    return m + math.log(sum(math.exp(x - m) for x in logs))


def least_degree(l, c):
    target = -c * math.log(l)
    lo, hi = 0, l
    while lo < hi:                         # the tail is monotone in d
        mid = (lo + hi) // 2
        if log_binom_tail_outside(l, mid) <= target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def predictor():
    print()
    print("(b) parity on l bits = polynomial of degree d in the sum, except on a fraction l^-c of the cube")
    print("            l     c=2: d    d/l     c=100: d    d/l    sqrt(2c ln(l)/l) for c=100")
    for l in (16, 64, 256, 1024, 4096, 2 ** 14, 2 ** 16, 2 ** 20, 2 ** 24):
        d2, d100 = least_degree(l, 2), least_degree(l, 100)
        print(f"    {l:9d}   {d2:8d}  {d2 / l:6.3f}   {d100:9d}  {min(1.0, d100 / l):6.3f}   "
              f"{min(1.0, math.sqrt(200 * math.log(l) / l)):6.3f}")
    print("    In the algorithm l = log n / log log n: the ratio d/l is the factor saved in the exponent,")
    print("    and with c = 100 it first drops below 1 near l = 1000, i.e. log2 n of order 10^5 and more.")


if __name__ == "__main__":
    recursion()
    predictor()

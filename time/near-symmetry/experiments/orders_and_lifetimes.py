"""Theorem 1 data: order k of the first nonzero effective coefficient, the spectral gap 1-lambda_2(eps)
(fitted slope ~ k), lifetimes of the raw charge f and of the dressing F_k, and the bounds of Theorem 1.

usage: python orders_and_lifetimes.py            (writes ../out/orders_and_lifetimes.txt)
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "lib"))
import nearsym as ns  # noqa: E402

lines = []


def say(s=""):
    print(s)
    lines.append(s)


def gap(P):
    ev = np.sort(np.abs(np.linalg.eigvals(P)))[::-1]
    return 1 - ev[1]


def study(name, Pbar, Q, f, epss, eta=0.25):
    Pi, R, V = ns.charge_projection(Pbar)
    assert ns.vnorm(Pbar @ f - f) < 1e-12, "f must be an exact charge"
    coeffs = ns.effective_coeffs(Pi, R, Q, V, 8)
    k = ns.first_order(Pi, R, Q, V, 8)
    say(f"== {name}: n={Pbar.shape[0]}, dim K={V.shape[1]}, ||R||={ns.norm(R):.3f}, "
        f"||L_j|| j=1..8: " + " ".join(f"{c:.2e}" for c in coeffs) + f"  -> k={k}")
    gaps = []
    for eps in epss:
        P = Pbar + eps * Q
        assert P.min() > -1e-15
        g = gap(P)
        gaps.append(g)
        rho = eps * ns.norm(R)
        F = ns.dressed(f, R, Q, eps, k)
        Tmax = int(min(4e6, 20 / g))
        Tf = ns.lifetime(P, f, eta, Tmax)
        TF = ns.lifetime(P, F, eta, Tmax)
        # Theorem 1(i) bound on the drift rate of F_k: eps * rho^(k-1) * ||f||
        lam = eps * rho ** (k - 1)
        Tbound = eta / lam          # guaranteed lifetime lower bound (drift <= lam t)
        say(f"  eps={eps:.4g}: 1-|l2|={g:.3e}  T(f)={Tf}  T(F_k)={TF}  guaranteed T(F_k)>={Tbound:.3g}"
            f"  ||F_k-f||={ns.vnorm(F - f):.3e} (bound {rho/(1-rho):.3e})")
        assert TF >= Tbound - 1
    sl = np.polyfit(np.log(epss), np.log(gaps), 1)[0]
    say(f"  fitted slope of log(1-|lambda_2|) vs log(eps): {sl:.3f}   (predicted k={k})")
    return k, sl


epss = [0.02, 0.01, 0.005, 0.0025]
study("two classes, direct leak", *ns.two_class(), epss)
for h in (1, 2, 3):
    k, sl = study(f"ladder h={h}", *ns.ladder(h), [0.08, 0.04, 0.02, 0.01] if h < 3 else [0.16, 0.08, 0.04, 0.02])
    assert k == h + 1 and abs(sl - k) < 0.25

(HERE.parent / "out" / "orders_and_lifetimes.txt").write_text("\n".join(lines) + "\n")

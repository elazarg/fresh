"""Generators of Int(D_2) as a filtered binomial ring (ring closed under delta(f) = f(f-1)/2).

Int(D_r) is a binomial ring (f integer valued => C(f,n) integer valued).  For a set of SEEDS let
G be the delta-closure (seeds, delta(seed), delta(delta(seed)), ...; deg delta(f) = 2 deg f) and
G_d the Z_(2)-span of monomials in G of total degree <= d.  G_d is inside Int_d, with equality
iff the parities of those monomials span V_d = Int_d/2 (Nakayama), which is an F_2 rank computed
on a V_d-faithful sample.  Seeds are added greedily, degree by degree, whenever the rank falls
short; the NUMBER of seeds per degree does not depend on the choices (see NOTES).
Caveat (Codex): this is generation inside the degree filtration.

usage: gens.py d
"""
import sys
import numpy as np
from core import *

def run(d, r=2, L=4, verbose=True, probe=None):
    B = Basis(r, d)
    zero = (0,) * r
    sample = list(dict.fromkeys(B.P + [zero] + [child(p, c) for c in range(r + 1) for p in B.P]))
    Cv = cvals_limbs(sample, B.idx, d, L)
    par, dens, exps, pivrow, cols = saturate(Cv, return_cols=True)
    assert set(sample[t] for t in pivrow) <= set(sample), "pivots left the certified sample"
    assert set(sample[t] for t in pivrow) == set(B.P)
    K = 64 * L - max(dens) - 2
    assert K > 3 * d.bit_length() + 8
    S = len(sample)
    def exact(k):
        v = np.zeros(S, dtype=object)
        for l in range(L):
            v += cols[k, l].astype(object) << (64 * l)
        return v
    full = (1 << S) - 1
    basis = {}                       # echelon basis of the span of all monomials so far
    def reduce(x):
        while x:
            low = x & -x
            if low in basis:
                x ^= basis[low]
            else:
                return x
        return 0
    span = {0: [full]}               # span[e]: independent parity masks first reached at degree e
    basis[full & -full] = full
    gens = {}                        # degree -> list of (mask, name)
    seeds = []
    def add_gen(vals, prec, deg, name):
        """register generator and its delta-iterates"""
        while deg <= d and prec >= 2:
            m = int("".join("1" if (int(x) & 1) else "0" for x in vals[::-1]), 2)
            gens.setdefault(deg, []).append((m, name))
            vals = (vals * (vals - 1)) >> 1
            prec -= 1
            vals = vals & ((1 << prec) - 1)
            deg *= 2
            name = f"d({name})"
    nk = [B.n(k) for k in range(d + 1)]
    count = []
    for deg in range(1, d + 1):
        def sweep():
            new = []
            for e in range(1, deg + 1):
                for m, _ in gens.get(e, []):
                    for t in range(0, deg - e + 1):
                        for f in span.get(t, []):
                            x = reduce(m & f)
                            if x:
                                basis[x & -x] = x
                                new.append(m & f)
            return new
        span[deg] = sweep()
        nseed = 0
        if probe and deg in probe:
            # is the given F_2 function (a callable on points) outside the span of the monomials
            # of filtered degree <= deg built from seeds of lower degree?
            m = int("".join("1" if probe[deg](p) else "0" for p in sample[::-1]), 2)
            inV = True                     # membership in V_deg: check against the basis parities
            vb = {}
            for k in range(nk[deg]):
                x = int("".join("1" if b else "0" for b in par[::-1, k]), 2)
                while x:
                    low = x & -x
                    if low in vb: x ^= vb[low]
                    else: vb[low] = x; break
            y = m
            while y:
                low = y & -y
                if low in vb: y ^= vb[low]
                else: break
            print(f"   probe at degree {deg}: in V_{deg}: {y == 0}; outside the span of lower seeds: {reduce(m) != 0}")
        # add seeds of this degree until rank is N_deg
        for k in range(nk[deg - 1], nk[deg]):
            if len(basis) == nk[deg]:
                break
            m = int("".join("1" if b else "0" for b in par[::-1, k]), 2)
            if reduce(m):
                add_gen(exact(k) & ((1 << K) - 1), K, deg, f"s{deg}.{nseed}[{B.idx[k]}]")
                seeds.append((deg, B.idx[k], exps[k]))
                nseed += 1
                span[deg] += sweep()
        assert len(basis) == nk[deg], (deg, len(basis), nk[deg])
        count.append(nseed)
        if verbose:
            print(f"degree {deg:2d}: new seeds {nseed}   (leading monomial, exponent e_k): "
                  f"{[(s[1], s[2]) for s in seeds if s[0] == deg]}", flush=True)
    return count, seeds

if __name__ == "__main__":
    d = int(sys.argv[1])
    # probes: the shifted rainbow rho(c_j, c_j+1, c_j+2) at degree 2^(j+1)+1
    def shifted_rainbow(j):
        return lambda p: len(set(to_string(p, j + 3)[j:j + 3])) == 3
    probe = {2 ** (j + 1) + 1: shifted_rainbow(j) for j in range(0, 5)}
    count, seeds = run(d, probe=probe)
    print("seeds per degree 1..d:", count)

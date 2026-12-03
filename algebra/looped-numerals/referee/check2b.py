"""Follow-up on pairs in different blocks not separated by the fixed Mersenne moduli:
search general moduli for a separation."""
import random, itertools, sys
from ref import S, TooBig
from check2 import famrand, MERS


def first_sep(s, a, b, top=6000):
    for m in range(2, top):
        y = s.Y(m)
        if y[a] != y[b]:
            return m
    return None


def main():
    unresolved = 0
    notsep = 0
    seps = {}
    shown = 0
    for (c, mu) in famrand(11, 20000):
        try:
            s = S(c, mu)
        except TooBig:
            continue
        U = s.U
        if len(U) < 2:
            continue
        blk = s.blocks()
        Ym = {}
        for a, b in itertools.combinations(U, 2):
            if blk[a] == blk[b]:
                continue
            sep = False
            for n in MERS:
                if n not in Ym:
                    Ym[n] = s.Y(n, mersenne=True)
                if Ym[n][a] != Ym[n][b]:
                    sep = True
                    break
            if sep:
                continue
            notsep += 1
            m = first_sep(s, a, b)
            if m is None:
                unresolved += 1
                print("UNRESOLVED", c, mu, a, b)
            else:
                seps[m] = seps.get(m, 0) + 1
                if shown < 4:
                    shown += 1
                    print("pair", a, b, "of", c, mu, "first separated modulo", m)
    print(f"pairs in different blocks not separated by 2^n-1, n in {MERS}: {notsep}; "
          f"separated by a small general modulus: {notsep - unresolved}; unresolved: {unresolved}")
    print("first separating moduli:", dict(sorted(seps.items())))


if __name__ == "__main__":
    main()

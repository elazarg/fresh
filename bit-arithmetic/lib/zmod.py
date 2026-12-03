"""Linear algebra over Z/2^n used by the test-set checks."""


def _echelon_mod(rows, n):
    """row echelon form over Z/2^n (pivot = entry of least 2-adic valuation)"""
    mod = 1 << n
    rows = [r[:] for r in rows if any(x % mod for x in r)]
    ncol = len(rows[0]) if rows else 0
    ech = []
    v2 = lambda x: (x & -x).bit_length() - 1
    for c in range(ncol):
        while True:
            cand = [r for r in rows if r[c] % mod]
            if not cand:
                break
            piv = min(cand, key=lambda r: v2(r[c] % mod))
            rows.remove(piv)
            pv = v2(piv[c] % mod)
            inv = pow((piv[c] % mod) >> pv, -1, mod)
            piv = [(x * inv) % mod for x in piv]            # leading entry 2^pv
            new = []
            for r in rows:
                if r[c] % mod:
                    f = (r[c] % mod) >> pv
                    r = [(x - f * y) % mod for x, y in zip(r, piv)]
                new.append(r)
            # the pivot row times 2^(n-pv) may still be a nonzero row with zero in column c
            tail = [(x << (n - pv)) % mod for x in piv]
            rows = [r for r in new if any(r)] + ([tail] if any(tail) else [])
            ech.append((c, pv, piv))
    return ech


def _in_span(ech, row, n):
    mod = 1 << n
    row = [x % mod for x in row]
    v2 = lambda x: (x & -x).bit_length() - 1
    for c, pv, piv in ech:
        if row[c]:
            if v2(row[c]) < pv:
                return False
            f = row[c] >> pv
            row = [(x - f * y) % mod for x, y in zip(row, piv)]
    return not any(row)

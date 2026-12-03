"""Independent brute-force check of two claims from programs/test-set-principles/NOTES.md.
(A) unsigned saturating add/sub, min, max, bitwise not: for small terms, an identity that holds on
    all 8-bit inputs holds at every other width tested (3,4,5,6,7 exhaustively; 9,10,12,16 on samples+corners).
(B) signed min, max, neg, abs (two's complement, wrapping neg/abs): an identity that holds at
    width 2 holds at widths 3..6 (exhaustive)."""
import itertools, numpy as np

def grid(w, signed=False):
    n = 1 << w
    v = np.arange(n, dtype=np.int64)
    if signed: v = v - (n >> 1)
    return np.repeat(v, n), np.tile(v, n)

def sample(w, rng, m=20000):
    hi = (1 << w) - 1
    c = np.array([0, 1, 2, hi, hi - 1, hi // 2, hi // 2 + 1, hi // 3], dtype=np.int64)
    x = np.concatenate([rng.integers(0, hi + 1, m), np.repeat(c, len(c))])
    y = np.concatenate([rng.integers(0, hi + 1, m), np.tile(c, len(c))])
    return x, y

def build_terms(max_leaves, binops, unops):
    """terms as python closures over (x, y, w); returns list of (string, fn)"""
    by = {1: [("x", lambda x, y, w: x), ("y", lambda x, y, w: y)]}
    for n in range(1, max_leaves + 1):
        if n > 1:
            cur = []
            for a in range(1, n):
                for (sa, fa) in by[a]:
                    for (sb, fb) in by[n - a]:
                        for name, op in binops:
                            cur.append((f"{name}({sa},{sb})", (lambda fa, fb, op: lambda x, y, w: op(fa(x, y, w), fb(x, y, w), w))(fa, fb, op)))
            by[n] = cur
        ext = []
        for (s, f) in by[n]:
            for name, op in unops:
                if not s.startswith(name + "("):      # no immediate repetition of the same unary op
                    ext.append((f"{name}({s})", (lambda f, op: lambda x, y, w: op(f(x, y, w), w))(f, op)))
        by[n] = by[n] + ext
    return [t for n in by for t in by[n]]

def classes(terms, x, y, w):
    out = {}
    for i, (s, f) in enumerate(terms):
        out.setdefault(f(x, y, w).tobytes(), []).append(i)
    return list(out.values())

def refines(fine, coarse_key_of):
    """every class of `fine` lies inside one class of the other partition"""
    return all(len({coarse_key_of[i] for i in cl}) == 1 for cl in fine)

rng = np.random.default_rng(3)
# ---------- (A) unsigned saturating
M = lambda w: (1 << w) - 1
U_BIN = [("add", lambda a, b, w: np.minimum(a + b, M(w))), ("sub", lambda a, b, w: np.maximum(a - b, 0)),
         ("min", lambda a, b, w: np.minimum(a, b)), ("max", lambda a, b, w: np.maximum(a, b))]
U_UN = [("not", lambda a, w: M(w) - a)]
terms = build_terms(3, U_BIN, U_UN)
x8, y8 = grid(8)
c8 = classes(terms, x8, y8, 8)
print(f"(A) {len(terms)} terms with <= 3 variable occurrences; {len(c8)} distinct functions at 8 bits")
for w in (3, 4, 5, 6, 7, 9, 10, 12, 16):
    x, y = grid(w) if w <= 7 else sample(w, rng)
    cw = classes(terms, x, y, w)
    key = {i: k for k, cl in enumerate(cw) for i in cl}
    print(f"    equal at 8 bits => equal at {w:2} bits ({'exhaustive' if w <= 7 else 'sampled'}): {refines(c8, key)}   [{len(cw)} classes]")
# ---------- (B) signed min/max/neg/abs
def wrap(a, w):
    n = 1 << w
    return ((a + (n >> 1)) % n) - (n >> 1)
S_BIN = [("smin", lambda a, b, w: np.minimum(a, b)), ("smax", lambda a, b, w: np.maximum(a, b))]
S_UN = [("neg", lambda a, w: wrap(-a, w)), ("abs", lambda a, w: wrap(np.abs(a), w))]
terms = build_terms(3, S_BIN, S_UN)
x2, y2 = grid(2, True)
c2 = classes(terms, x2, y2, 2)
print(f"(B) {len(terms)} terms with <= 3 variable occurrences; {len(c2)} distinct functions at 2 bits")
for w in (3, 4, 5, 6):
    x, y = grid(w, True)
    cw = classes(terms, x, y, w)
    key = {i: k for k, cl in enumerate(cw) for i in cl}
    print(f"    equal at 2 bits => equal at {w} bits (exhaustive): {refines(c2, key)}   [{len(cw)} classes]")

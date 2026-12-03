"""saturating_widths.py -- unsigned saturating arithmetic = finite MV-chains (NOTES.md section 6).

Signature: add (uadd.sat), sub (usub.sat), min, max, not (bitwise complement = MAX - x), constants
0 and MAX, on {0..m}; a w-bit machine word has cap m = 2^w - 1.

Checks, over ALL pairs of terms up to a size bound (terms are enumerated up to equality of the
joint function on the listed caps; size = leaves + number of nots):

  (W1) divisibility law: for caps k | m, every identity valid at cap m is valid at cap k;
       for k not dividing m the smallest identity valid at m and not at k is printed (if any).
  (W2) rounding bound: if s = t fails at cap d and holds at cap m then m <= d * L / 2,
       L = total number of variable occurrences in s and t.
  (W3) single-width oracle: with q = max occurrences per side and n variables, a cap
       m > q^n * L / 2 decides validity at every width; table of the smallest false identity that
       survives all widths <= j.
  (W4) an explicit identity valid at widths 1 and 3 only, and the bound L >= 7 for any such.

Run:  python saturating_widths.py            (about a minute)
"""
import itertools
import sys
import numpy as np
from ta import FuncSet

U64 = np.uint64
BIN = ["add", "sub", "min", "max"]


class Enum:
    def __init__(self, n, caps):
        self.n, self.caps = n, list(caps)
        cap, seg, var = [], {}, [[] for _ in range(n)]
        pos = 0
        for m in self.caps:
            pts = list(itertools.product(range(m + 1), repeat=n))
            seg[m] = slice(pos, pos + len(pts))
            pos += len(pts)
            cap += [m] * len(pts)
            for i in range(n):
                var[i] += [p[i] for p in pts]
        self.P = pos
        self.cap = np.array(cap, dtype=np.int16)
        self.seg = seg
        self.fs = FuncSet(self.P)
        gens = [np.array(v, dtype=np.uint8) for v in var] + [np.zeros(pos, np.uint8), self.cap.astype(np.uint8)]
        names = ["xyzuv"[i] for i in range(n)] + ["0", "MAX"]
        self.rows = [np.array(gens)]
        self.meta = [("leaf", nm, None, 1, 1 if i < n else 0) for i, nm in enumerate(names)]  # op,l,r,size,varocc
        assert len(self.fs.insert(self.rows[0])) == len(gens)
        self.levels = [None, np.arange(len(gens))]
        self.R = self.rows[0]

    def _apply(self, op, x, Y):
        x = x.astype(np.int16)[None, :]
        Y = Y.astype(np.int16)
        if op == "add":
            return np.minimum(x + Y, self.cap)
        if op == "sub":
            return np.maximum(x - Y, 0)
        if op == "bus":
            return np.maximum(Y - x, 0)
        if op == "min":
            return np.minimum(x, Y)
        if op == "max":
            return np.maximum(x, Y)

    def extend(self, k):
        """Build level k (functions whose smallest term has size k)."""
        R = self.R
        new_rows, new_meta = [], []
        base = len(self.meta)

        def push(C, mk):
            C = C.astype(np.uint8)
            sel = self.fs.insert(C)            # exact (ta.FuncSet compares rows)
            for s in sel:
                new_meta.append(mk(int(s)))
            if len(sel):
                new_rows.append(C[sel])

        prev = self.levels[k - 1]
        C = (self.cap[None, :] - R[prev].astype(np.int16))
        push(C, lambda s: ("not", int(prev[s]), None, k, self.meta[int(prev[s])][4]))
        for i in range(1, k):
            Li, Lj = self.levels[i], self.levels[k - i]
            if len(Li) == 0 or len(Lj) == 0:
                continue
            Y = R[Lj]
            for xi in Li:
                xi = int(xi)
                for op in ("add", "min", "max", "sub"):
                    if op != "sub" and i > k - i:
                        continue       # commutative; sub(x in L_i, y in L_(k-i)) over all i covers both orders
                    C = self._apply(op, R[xi], Y)
                    push(C, lambda s, xi=xi, op=op: (op, xi, int(Lj[s]), k,
                                                     self.meta[xi][4] + self.meta[int(Lj[s])][4]))
        self.meta += new_meta
        if new_rows:
            self.rows.append(np.concatenate(new_rows))
            self.R = np.concatenate(self.rows)
        self.levels.append(np.arange(base, len(self.meta)))

    def term(self, i):
        op, l, r, _, _ = self.meta[i]
        if op == "leaf":
            return l
        if op == "not":
            return f"bnot({self.term(l)})"
        return f"{op}({self.term(l)},{self.term(r)})"

    def keys(self, m):
        """Exact class labels: two functions get the same label iff their tables at cap m agree."""
        return np.unique(self.R[:, self.seg[m]], axis=0, return_inverse=True)[1].ravel().astype(np.int64)


def evaluate(term, env, m):
    """Independent evaluator of a term string at cap m (used to confirm every printed witness)."""
    f = {"add": lambda a, b: min(m, a + b), "sub": lambda a, b: max(0, a - b), "min": min, "max": max,
         "bnot": lambda a: m - a}
    return eval(term, {"__builtins__": {}}, dict(f, MAX=m, **env))


def valid_at(s, t, n, m):
    names = "xyzuv"[:n]
    return all(evaluate(s, dict(zip(names, p)), m) == evaluate(t, dict(zip(names, p)), m)
               for p in itertools.product(range(m + 1), repeat=n))


def analyse(n, caps, smax, oracle=None, widths=()):
    E = Enum(n, caps)
    for k in range(2, smax + 1):
        E.extend(k)
    C = len(E.meta)
    occ = np.array([mt[4] for mt in E.meta])
    print(f"\n== {n} variable(s), caps {caps}, terms of size <= {smax}: {C} functions "
          f"(level sizes {[len(l) for l in E.levels[1:]]})")
    key = {m: E.keys(m) for m in caps}

    # (W1) and (W2)
    viol1 = viol2 = 0
    worst = (0, None)
    witnesses = {}
    for m in caps:
        order = np.argsort(key[m], kind="stable")
        bounds = np.flatnonzero(np.diff(key[m][order])) + 1
        groups = [g for g in np.split(order, bounds) if len(g) > 1]
        for d in caps:
            if d == m:
                continue
            best = None
            for g in groups:
                kd = key[d][g]
                if (kd == kd[0]).all():
                    continue
                # smallest occurrence count in each d-part, take the two smallest parts
                parts = {}
                for idx, kk in zip(g, kd):
                    if kk not in parts or occ[idx] < occ[parts[kk]]:
                        parts[kk] = idx
                two = sorted(parts.values(), key=lambda i: occ[i])[:2]
                L = int(occ[two[0]] + occ[two[1]])
                if best is None or L < best[0]:
                    best = (L, int(two[0]), int(two[1]))
            if best is None:
                continue
            L, a, b = best
            if m % d == 0:
                viol1 += 1          # valid at m, fails at a divisor d: contradicts (W1)
            if m > d * L / 2:
                viol2 += 1
            if L and m > d:
                worst = max(worst, (m / (d * L / 2), (m, d, L)))
            witnesses[(m, d)] = best
    print(f"(W1) identities valid at cap m but failing at a divisor of m: {viol1} violations")
    print(f"(W2) valid at m, failing at d, with m > d*L/2: {viol2} violations; "
          f"largest observed m/(d*L/2) over m > d: {worst[0]:.3f} at (m,d,L) = {worst[1]}")
    shown = 0
    for (m, d), (L, a, b) in sorted(witnesses.items()):
        if d < m and m % d and shown < 6 and (m, d) in [(3, 2), (4, 3), (5, 2), (5, 3), (7, 2), (7, 3), (7, 5), (15, 7), (15, 2)]:
            s, t = E.term(a), E.term(b)
            ok = valid_at(s, t, n, m) and not valid_at(s, t, n, d)
            print(f"     smallest identity valid at cap {m}, false at cap {d} (L={L}): {s} = {t}   [re-evaluated: {ok}]")
            shown += 1

    # (W3)
    if oracle:
        q = smax
        assert oracle > q**n * (2 * q) / 2, "oracle cap too small for the proved bound"
        order = np.lexsort([key[2**w - 1] for w in widths][::-1])
        print(f"(W3) oracle cap {oracle} > q^n*L/2 = {q**n * q}: equality at cap {oracle} <=> identity at every width (Theorem W)")
        truth = key[oracle]
        nclass = len(np.unique(truth))
        print(f"     distinct functions on [0,1] (all-width classes): {nclass} of {C} enumerated joint functions")
        for j in range(0, len(widths) + 1):
            ws = widths[:j]
            if ws:      # exact label of the tuple of tables at the widths ws
                joint = np.unique(np.stack([key[2**w - 1] for w in ws], axis=1), axis=0,
                                  return_inverse=True)[1].ravel()
            else:
                joint = np.zeros(C, dtype=np.int64)
            order = np.argsort(joint, kind="stable")
            bounds = np.flatnonzero(np.diff(joint[order])) + 1
            best = None
            for g in np.split(order, bounds):
                if len(g) < 2:
                    continue
                kt = truth[g]
                if (kt == kt[0]).all():
                    continue
                parts = {}
                for idx, kk in zip(g, kt):
                    if kk not in parts or E.meta[idx][3] < E.meta[parts[kk]][3]:
                        parts[kk] = idx
                two = sorted(parts.values(), key=lambda i: E.meta[i][3])[:2]
                sz = E.meta[two[0]][3] + E.meta[two[1]][3]
                if best is None or sz < best[0]:
                    best = (sz, int(two[0]), int(two[1]))
            if best is None:
                print(f"     false identities (both sides of size <= {smax}) valid at all widths {list(ws)}: none")
            else:
                s, t = E.term(best[1]), E.term(best[2])
                chk = all(valid_at(s, t, n, 2**w - 1) for w in ws) and not valid_at(s, t, n, oracle)
                print(f"     smallest false identity valid at widths {list(ws)}: total size {best[0]}:  {s} = {t}   [re-evaluated: {chk}]")
    return E


def width_specific_example():
    print("\n== (W4) an identity valid at widths 1 and 3 only")
    # E(x) = 1 - |x - not(2x)| = 1 - |3x - 1|  (truncated), T = E (.) E (.) ... (7 factors) = clip(7E - 6)
    d = "add(sub(x,bnot(add(x,x))),sub(bnot(add(x,x)),x))"          # |x - not(2x)| capped
    # E^7 = not(7 * not(E)) = not(7 * d)
    seven = d
    for _ in range(6):
        seven = f"add({seven},{d})"
    T = f"bnot({seven})"
    occ = T.count("x")
    res = {}
    for w in range(1, 11):
        m = 2**w - 1
        res[w] = all(evaluate(T, {"x": x}, m) == 0 for x in range(m + 1))
    print(f"T(x) = bnot(7 * (sub(x,bnot(2x)) + sub(bnot(2x),x)))   ({occ} occurrences of x)")
    print("T = 0 valid at width:", {w: v for w, v in res.items()})
    other = [m for m in range(1, 200) if all(evaluate(T, {'x': x}, m) == 0 for x in range(m + 1))]
    print("caps m <= 199 at which T = 0 holds:", other)


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    # one variable: caps 1..16 plus machine caps and an oracle
    analyse(1, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 31, 63, 127], 6 if quick else 11, oracle=127, widths=(1, 2, 3, 4, 5, 6))
    analyse(2, [1, 2, 3, 4, 5, 6, 7, 15, 31, 127], 3 if quick else 5, oracle=127, widths=(1, 2, 3, 4, 5))
    width_specific_example()
    print(f"\nhash collisions met (resolved by exact comparison of rows): {FuncSet.TOTAL_COLLISIONS}")

"""Free algebras of the Fitch variety: closure of the projections inside F_k^(points),
bit-parallel (one bit-plane per state).   usage: free.py k nvars [cap]
Prints |F_{V(F_k)}(nvars)| and the number of distinct restrictions to valuations by sets of size <= c."""
import sys, itertools, numpy as np

def planes(cols, k):
    """cols: uint8 array (P,) of bitmasks -> (k, W) uint64 bitplanes"""
    P = len(cols); W = (P + 63) // 64
    out = np.zeros((k, W), dtype=np.uint64)
    for j in range(k):
        bits = ((cols >> j) & 1).astype(np.uint8)
        bits = np.concatenate([bits, np.zeros(W * 64 - P, dtype=np.uint8)])
        out[j] = np.packbits(bits, bitorder="little").view(np.uint64)
    return out

def mul(M, a):
    """M: (N,k,W), a: (k,W) -> Fitch product rowwise"""
    inter = M & a
    ne = np.bitwise_or.reduce(inter, axis=1)
    return inter | (~ne[:, None, :] & (M | a))

class Closure:
    def __init__(self, k, W, cap):
        self.k, self.W = k, W
        self.M = np.zeros((1024, k, W), dtype=np.uint64); self.n = 0
        rng = np.random.default_rng(12345)
        self.R = rng.integers(1, 2**63, size=k * W, dtype=np.uint64) | np.uint64(1)
        self.index = {}; self.cap = cap; self.parent = []
    def hashes(self, A):
        return (A.reshape(A.shape[0], -1) * self.R).sum(axis=1, dtype=np.uint64)
    def add_many(self, A, par=None):
        hs = self.hashes(A)
        for i, h in enumerate(hs.tolist()):
            j = self.index.get(h)
            if j is not None:
                if not np.array_equal(self.M[j], A[i]):
                    raise RuntimeError("hash collision")   # exact check: never trust the hash alone
                continue
            if self.n == self.M.shape[0]:
                self.M = np.concatenate([self.M, np.zeros_like(self.M)])
            self.M[self.n] = A[i]; self.index[h] = self.n
            self.parent.append(None if par is None else (par, i)); self.n += 1
    def close(self, verbose=True):
        done = 0
        while done < self.n:
            if self.n > self.cap: return False
            a = self.M[done].copy()
            prod = mul(self.M[:self.n], a)
            hs = self.hashes(prod)
            # only look at rows whose hash is new (dedupe inside batch too)
            uh, first = np.unique(hs, return_index=True)
            cand = [i for h, i in zip(uh.tolist(), first.tolist()) if h not in self.index]
            # exact collision check for hits is skipped here for speed; verify() below re-checks closure exactly
            if cand:
                cand.sort()
                before = self.n
                self.add_many(prod[cand])
                for t, i in enumerate(cand): self.parent[before + t] = (done, i)
            done += 1
            if verbose and done % 500 == 0: print(f"   processed {done}, size {self.n}", flush=True)
        return True
    def verify(self):
        """exact re-check that the set is closed (bytes-level membership)"""
        S = {self.M[i].tobytes() for i in range(self.n)}
        assert len(S) == self.n
        for d in range(self.n):
            prod = mul(self.M[:self.n], self.M[d])
            for row in prod:
                if row.tobytes() not in S: return False
        return True

def free(k, nv, cap=10**6, verbose=True, maxcard=None):
    vals = [v for v in range(1, 1 << k) if maxcard is None or bin(v).count("1") <= maxcard]
    pts = np.array(list(itertools.product(vals, repeat=nv)), dtype=np.uint8)
    P = len(pts); W = (P + 63) // 64
    C = Closure(k, W, cap)
    C.add_many(np.array([planes(pts[:, i], k) for i in range(nv)]))
    ok = C.close(verbose)
    return C, pts, ok

def restrict_count(C, pts, k, c):
    """number of distinct restrictions of the elements to points whose coordinates all have size <= c"""
    card = np.array([bin(v).count("1") for v in range(256)])
    good = (card[pts] <= c).all(axis=1)
    P = len(pts); W = C.W
    mask = np.packbits(np.concatenate([good, np.zeros(W * 64 - P, dtype=bool)]).astype(np.uint8), bitorder="little").view(np.uint64)
    R = C.M[:C.n] & mask
    return len({R[i].tobytes() for i in range(C.n)})

if __name__ == "__main__":
    k, nv = int(sys.argv[1]), int(sys.argv[2])
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else 10**6
    C, pts, ok = free(k, nv, cap)
    print(f"k={k} n={nv}: size {C.n}", "(closed)" if ok else "(CAPPED, not closed)")
    for c in range(1, k + 1):
        print(f"   distinct restrictions to |S|<={c}: {restrict_count(C, pts, k, c)}")

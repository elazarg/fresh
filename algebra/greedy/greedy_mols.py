"""Lexicographically-first Latin squares orthogonal to earlier ones (row-major greedy), size N."""
import sys
from nim import nim_mul

def greedy_family(N, count):
    squares = [[[i ^ j for j in range(N)] for i in range(N)]]   # L_1 = nim addition (greedy Latin square)
    for s in range(1, count):
        L = [[None] * N for _ in range(N)]
        rows = [set() for _ in range(N)]
        cols = [set() for _ in range(N)]
        pairs = [set() for _ in squares]     # (value in earlier square, value here)
        ok = True
        for i in range(N):
            for j in range(N):
                v = 0
                while True:
                    if v not in rows[i] and v not in cols[j] and all(
                            (sq[i][j], v) not in pairs[t] for t, sq in enumerate(squares)):
                        break
                    v += 1
                L[i][j] = v
                rows[i].add(v); cols[j].add(v)
                for t, sq in enumerate(squares):
                    pairs[t].add((sq[i][j], v))
        squares.append(L)
    return squares

if __name__ == "__main__":
    N = int(sys.argv[1]); count = int(sys.argv[2])
    sq = greedy_family(N, count)
    for s, L in enumerate(sq):
        mx = max(max(r) for r in L)
        col0 = [L[i][0] for i in range(N)]
        row0 = L[0]
        lin = all(L[i][j] == L[i][0] ^ L[0][j] for i in range(N) for j in range(N))
        # is column 0 = c (x) i for a nim constant c?
        cands = [c for c in range(1, 4 * N) if all(nim_mul(c, i) == col0[i] for i in range(min(N, 64)))]
        print(f"square {s+1}: max entry {mx}, row0 identity: {row0 == list(range(N))}, additive: {lin}, col0[:16]={col0[:16]}, nim multiplier: {cands}")

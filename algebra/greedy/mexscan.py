"""Scan 'genetic' (mex) definitions  f(a,b) = mex( union of chosen excludent families )  and classify.
Families (a'<a, b'<b):
  R: f(a',b)   C: f(a,b')   D: f(a',b')
  X: f(a',b)^f(a,b')^f(a',b')  (Conway)   Y: f(a',b)^f(a,b')   P: f(a',b)+f(a,b')
  S: f(a',b)^f(a',b')   T: f(a,b')^f(a',b')   Q: f(a',b)+f(a,b')-f(a',b')
"""
import itertools, sys
from nim import nim_mul
N = 32
FAMS = "RCDXYPSTQ"

def table(fams):
    f = [[0] * N for _ in range(N)]
    for a in range(N):
        for b in range(N):
            ex = set()
            if 'R' in fams: ex.update(f[x][b] for x in range(a))
            if 'C' in fams: ex.update(f[a][y] for y in range(b))
            for x in range(a):
                fxb = f[x][b]
                for y in range(b):
                    fay = f[a][y]; fxy = f[x][y]
                    if 'D' in fams: ex.add(fxy)
                    if 'X' in fams: ex.add(fxb ^ fay ^ fxy)
                    if 'Y' in fams: ex.add(fxb ^ fay)
                    if 'P' in fams: ex.add(fxb + fay)
                    if 'S' in fams: ex.add(fxb ^ fxy)
                    if 'T' in fams: ex.add(fay ^ fxy)
                    if 'Q' in fams: ex.add(fxb + fay - fxy)
            v = 0
            while v in ex: v += 1
            f[a][b] = v
    return f

KNOWN = {
    "0": lambda a, b: 0, "a": lambda a, b: a, "b": lambda a, b: b,
    "a^b": lambda a, b: a ^ b, "a(x)b": nim_mul, "min": min, "max": max,
    "a+b": lambda a, b: a + b, "a*b": lambda a, b: a * b, "a&b": lambda a, b: a & b, "a|b": lambda a, b: a | b,
    "[a>0][b>0]": lambda a, b: int(a > 0 and b > 0), "min(a,b)>0?..": lambda a, b: min(a, b),
}

def classify(f):
    for name, g in KNOWN.items():
        if all(f[a][b] == g(a, b) for a in range(N) for b in range(N)):
            return name
    props = []
    K = 8
    if all(f[a][b] == f[b][a] for a in range(N) for b in range(N)): props.append("comm")
    mx = max(f[a][b] for a in range(K) for b in range(K))
    if mx < N:
        if all(f[f[a][b]][c] == f[a][f[b][c]] for a in range(K) for b in range(K) for c in range(K)): props.append("assoc")
    if all(f[a][b ^ c] == f[a][b] ^ f[a][c] for a in range(16) for b in range(16) for c in range(16)): props.append("right-xor-linear")
    if all(f[a ^ c][b] == f[a][b] ^ f[c][b] for a in range(16) for b in range(16) for c in range(16)): props.append("left-xor-linear")
    if all(len(set(f[a][:N])) == N for a in range(N)): props.append("rows-injective")
    return "? " + ",".join(props) + " | row1=" + str(f[1][:12]) + " row2=" + str(f[2][:12]) + " row3=" + str(f[3][:12])

seen = {}
for r in range(1, 4):
    for fams in itertools.combinations(FAMS, r):
        f = table(fams)
        c = classify(f)
        print("".join(fams).ljust(5), c)

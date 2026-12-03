"""Search (inside F_2 = sign algebra {-1,0,1}, x*y = sign(x+y)) for the 'OR of equalities' combiner of the hardness
reduction:  (S,T) -> (Q(S,A)*Q(T,B), Q(S,B)*Q(T,A))  with Q a binary polynomial using the constants f=+1, g=-1.
Wanted: a set D of pairs (S,T), S != T, closed under the map for every clause pair (A,B) in Cset."""
import itertools
V = (-1, 0, 1)
sgn = lambda x: (x > 0) - (x < 0)
mul = lambda x, y: sgn(x + y)
pts = [(s, a) for s in V for a in V]
# binary polynomials with constants +1, -1 (0 = (+1)*(-1)); keep a term for each
polys = {}
def add(tab, term):
    if tab not in polys: polys[tab] = term; return True
    return False
add(tuple(s for s, a in pts), "S"); add(tuple(a for s, a in pts), "A")
add(tuple(1 for _ in pts), "f"); add(tuple(-1 for _ in pts), "g")
changed = True
while changed:
    changed = False
    items = list(polys.items())
    for t1, n1 in items:
        for t2, n2 in items:
            if add(tuple(mul(x, y) for x, y in zip(t1, t2)), f"({n1}{n2})"): changed = True
print(len(polys), "binary polynomials of F_2 (of", 3**9, "functions)")
for Cset in ([(1, 0), (0, -1), (1, -1)], [(0, 1), (-1, 0), (-1, 1)], [(1, 0), (-1, 0)], [(0,1),(0,-1)], [(1, 0), (0, -1)]):
    found = []
    for tab, name in polys.items():
        Q = dict(zip(pts, tab))
        step = lambda S, T, A, B: (mul(Q[S, A], Q[T, B]), mul(Q[S, B], Q[T, A]))
        D = {(S, T) for S in V for T in V if S != T}
        while True:
            D2 = {d for d in D if all(step(*d, A, B) in D for A, B in Cset)}
            if D2 == D: break
            D = D2
        if D: found.append((len(name), name, sorted(D)))
    found.sort()
    print("clause pairs", Cset, ":", len(found), "combiners")
    for f in found[:5]: print("    Q(S,A) =", f[1], " invariant pairs:", f[2])

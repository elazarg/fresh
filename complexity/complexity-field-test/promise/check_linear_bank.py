"""TM23–24. Exact minor certificates and simultaneous shifts on small banks."""
from itertools import combinations
from random import Random


def balanced(m, n):
    # Entries are numerators with a common denominator 10^9.
    rng = Random(57)
    v = [[rng.randrange(-10**6, 10**6) for _ in range(n)] for _ in range(m-1)]
    v.append([-sum(col) for col in zip(*v)])
    assert all(sum(col) == 0 for col in zip(*v))
    assert max(abs(a) for row in v for a in row) < 10**9
    return v


def rank_checks():
    # A scaled-down N=4 check. A primitive 64th root in F_p realizes
    # the cyclotomic relation z^32+1=0. A nonzero minor after reduction
    # certifies a nonzero minor over the algebraic numbers.
    p = 998244353
    z = pow(3, (p-1)//64, p)
    assert pow(z, 32, p) == p-1
    v = balanced(16, 2)
    rows = []
    for j in range(16):
        c = [(pow(z, d*(2*j+1), p) + pow(z, -d*(2*j+1), p))*pow(2, -1, p) % p
             for d in range(4)]
        a = [(int(j % 2 == i) + v[j][i]*pow(den, -1, p)) % p
             for i, den in enumerate((4*10**9, 10**59))]
        rows.append(c+a)
    count = 0
    for selected in combinations(rows, 6):
        mat = [r.copy() for r in selected]
        for i in range(6):
            pivot = next(j for j in range(i, 6) if mat[j][i])
            mat[i], mat[pivot] = mat[pivot], mat[i]
            scale = pow(mat[i][i], -1, p)
            for j in range(i+1, 6):
                factor = mat[j][i]*scale % p
                mat[j] = [(x-factor*y) % p for x,y in zip(mat[j],mat[i])]
        count += 1
    print("TM23: nonsingular mixed minors", count)


def det(a):
    if len(a) == 1:
        return a[0][0]
    if len(a) == 2:
        (a,b),(c,d) = a
        return a*d-b*c
    (a,b,c),(d,e,f),(g,h,i) = a
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def shifts():
    n = 8
    l = n//2
    v = balanced(64, n)
    den = 2*n*10**9
    a = [[int(j % n == i)*den + row[i] for i in range(l)] for j,row in enumerate(v)]
    b = [[x-row[-1] for x in row[:-1]] for row in a]
    count = 0
    for h in range(1,l):
        for chosen in combinations(range(64), h):
            mat = [b[j][:h] for j in chosen]
            divisor = det(mat)
            assert divisor
            for s in range(l,n):
                # epsilon = 10^-50. Scale the equations by den, then
                # cancel the 10^9 in V. Check Cramer's rule without rounding.
                rhs = [4*n*v[j][s] for j in chosen]
                nums = [det([r[:i]+[x]+r[i+1:] for r,x in zip(mat,rhs)]) for i in range(h)]
                assert sum(map(abs,nums))*16**3 <= abs(divisor)*10**50
                assert all(sum(c*d for c,d in zip(row,nums)) == x*divisor
                           for row,x in zip(mat,rhs))
                count += 1
    print("TM24: simultaneous menu shifts", count)


if __name__ == "__main__":
    rank_checks()
    shifts()

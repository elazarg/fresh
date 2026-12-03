"""(i) residues: recursion vs exact big-integer iteration (rigorous cases only),
vs chain simulation of the integer iteration, coherence, three exponent modes; digits."""
import random, sys
from ref import S, TooBig, ord2, v2, crt

random.seed(20261130)


def rand_system(nmax=4, mumax=2, cmax=3, p=0.45):
    n = random.randint(1, nmax)
    c = [random.randint(0, cmax) if random.random() < 0.5 else 0 for _ in range(n)]
    mu = [{w: random.randint(1, mumax) for w in range(n) if random.random() < p} for _ in range(n)]
    return c, mu


def chain(m):
    ch = [m]
    while ch[-1] != 1:
        x = ch[-1]
        ch.append(ord2(x >> v2(x)))
    return ch


LIM = 400000  # largest exponent we are willing to shift by


def exact_iter(s):
    """exact iterates x^(0)=0, x^(1), ... as long as feasible."""
    xs = [[0] * s.n]
    while True:
        cur = xs[-1]
        if max(cur) > LIM:
            break
        if len(xs) > 12:
            break
        xs.append([s.c[v] + sum(k << cur[w] for w, k in s.mu[v].items()) for v in range(s.n)])
    return xs


def stab_time(s, xs, m):
    """rigorous t0 with x^(t) == solution mod m for all t>=t0, or None if not certifiable
    from the exact iterates we have."""
    ch = chain(m)

    def sfirst(a):
        for t, x in enumerate(xs):
            if all(x[v] == s.val[v] for v in range(s.n) if s.g[v]) and all(x[a_] >= a for a_ in s.U):
                return t
        return None

    t = 0  # for modulus 1
    for mj in reversed(ch[:-1]):
        a = v2(mj)
        sf = sfirst(a)
        if sf is None:
            return None
        t = max(t, sf) + 1
    return t


def run_bigint(nsys=1500, mmax=260):
    cases = 0
    systems = 0
    for _ in range(nsys):
        c, mu = rand_system()
        try:
            s = S(c, mu)
        except TooBig:
            continue
        xs = exact_iter(s)
        last = xs[-1]
        tau1 = len(xs)  # index of the iterate we can get mod m only
        used = False
        for m in range(2, mmax):
            t0 = stab_time(s, xs, m)
            if t0 is None:
                continue
            if t0 <= len(xs) - 1:
                it = [x % m for x in last]
            elif t0 <= tau1:
                it = [(s.c[v] + sum(k * pow(2, last[w], m) for w, k in s.mu[v].items())) % m for v in range(s.n)]
            else:
                continue
            r = s.res(m)
            if it != r:
                print("MISMATCH bigint", c, mu, m, it, r)
                sys.exit(1)
            cases += 1
            used = True
        systems += used
    print(f"bigint iteration: {cases} rigorous (system, modulus) cases on {systems} systems, all agree")


CAP = 1 << 64


def simulate(s, m, steps):
    """exact residues of the integer iterates modulo every modulus in the chain of m."""
    ch = chain(m)
    J = len(ch)
    n = s.n
    cap = [0] * n
    res = [[0] * n for _ in ch]
    hist = []
    for t in range(steps):
        ncap = []
        for v in range(n):
            x = s.c[v]
            for w, k in s.mu[v].items():
                if cap[w] >= 64:
                    x = CAP
                    break
                x += k << cap[w]
            ncap.append(min(x, CAP))
        nres = []
        for j, mj in enumerate(ch):
            if mj == 1:
                nres.append([0] * n)
                continue
            a = v2(mj)
            mp = mj >> a
            pa = 1 << a
            assert a < 64
            row = []
            for v in range(n):
                r2 = s.c[v]
                ro = s.c[v]
                for w, k in s.mu[v].items():
                    if cap[w] < a:
                        r2 += k << cap[w]
                    if mp > 1:
                        ro += k * pow(2, res[j + 1][w], mp)
                row.append(crt(r2 % pa, pa, ro % mp if mp > 1 else 0, mp))
            nres.append(row)
        cap, res = ncap, nres
        hist.append(list(res[0]))
    return hist


def run_sim(nsys=400):
    mods = [10 ** 40, 3 ** 30 * 7 ** 5, 2 ** 20 * 3 ** 5 * 5 ** 7 * 11 ** 2, 1000003, 999983 * 1000003,
            2 ** 61 - 1, 720720, 97 ** 6, 6 ** 20, 127 * 8191 * 131071]
    cases = 0
    for _ in range(nsys):
        c, mu = rand_system(nmax=5, mumax=3, cmax=5)
        try:
            s = S(c, mu)
        except TooBig:
            continue
        for m in mods:
            J = len(chain(m))
            steps = J + 50
            hist = simulate(s, m, steps)
            r = s.res(m)
            # after J + 45 steps every 2-adic threshold is long passed (values grow >= 1 per cycle length)
            if hist[-1] != r or hist[-2] != r or hist[-3] != r:
                print("MISMATCH sim", c, mu, m)
                sys.exit(1)
            for mode in ("lam", "phi"):
                if s.res(m, mode) != r:
                    print("MODE MISMATCH", c, mu, m, mode)
                    sys.exit(1)
            cases += 1
    print(f"chain simulation of integer iteration: {cases} (system, modulus) cases agree; lam/phi modes agree")


def run_coherence(nsys=300):
    cases = 0
    for _ in range(nsys):
        c, mu = rand_system(nmax=5, mumax=3, cmax=5)
        try:
            s = S(c, mu)
        except TooBig:
            continue
        for _ in range(30):
            m = random.randint(2, 5000)
            q = random.randint(2, 400)
            rn = s.res(m * q)
            rm = s.res(m)
            if [x % m for x in rn] != rm:
                print("INCOHERENT", c, mu, m, q)
                sys.exit(1)
            cases += 1
    print(f"coherence m | n: {cases} cases ok")


def digits():
    T = S([0], [{0: 1}])
    M = S([1], [{0: 1}])
    ab = S([0, 0], [{0: 1, 1: 1}, {0: 1}])
    print("T mod 10^40", T.res(10 ** 40)[0])
    print("M mod 10^40", M.res(10 ** 40)[0])
    r = ab.res(10 ** 20)
    print("a,b mod 10^20", r)
    assert str(T.res(10 ** 40)[0]) == "8696872600159853338098615075353432948736"
    assert str(M.res(10 ** 40)[0]) == "3151204278682718987244605110580823457793"
    assert str(r[0]) == "79554776519784005632" and str(r[1]) == "45129766590974263296"
    # independent: tall tower 2^^k mod 10^40 by direct recursion on phi
    from sympy import totient

    def tower(h, m):
        if m == 1:
            return 0
        if h == 0:
            return 1 % m
        a = v2(m)
        mp = m >> a
        e = tower(h - 1, int(totient(mp))) if mp > 1 else 0
        # exponent is huge (>= a) for h large
        lo = 0
        hi = pow(2, e, mp) if mp > 1 else 0
        return crt(lo, 1 << a, hi, mp)

    print("tower 2^^200 mod 10^40", tower(200, 10 ** 40))
    assert tower(200, 10 ** 40) == T.res(10 ** 40)[0]
    print("digits ok")


if __name__ == "__main__":
    digits()
    run_bigint(nsys=300)
    run_sim()
    run_coherence()

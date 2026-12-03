"""Claim 2 side-check for complexity/algorithm-first/normalization: "finite" is not "bounded".

Compatible ranks terminate for every input, but the number of passes in a fixed
dimension is unbounded (Siegel 1983 for low-median polish).  This script

 1. finds, with the exact accelerated iterator fast_orbit, compatible-rank
    tables of distinct powers of two whose termination takes very many passes;
 2. re-counts the passes of a few of them by an independent plain iteration
    (a tiny C program compiled on the fly, int64 arithmetic, no acceleration;
    pure Python when the count is small) and compares the count and the final
    table exactly;
 3. shows the growth of the pass count along a one-parameter family in fixed
    dimension.

Usage:  slow_examples.py            (search + verification up to ~4e9 passes)
        slow_examples.py --big      (also brute-force the 6.6e10-pass example)
"""
import os
import random
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from norm_common import (fast_orbit, intervals_meet, is_simul,
                            passes_to_fixed, report)

C_SRC = r"""
/* plain, unaccelerated iteration; M, N (shape) and K, L (ranks) are compile-time constants */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef int64_t I;
static I a[M][N];
/* r-th smallest of v[0..len-1], 1-based, ties with multiplicity */
static inline __attribute__((always_inline)) I kth(const I *v, const int len, const int r) {
    if (r == 1) { I x = v[0]; for (int j = 1; j < len; j++) x = v[j] < x ? v[j] : x; return x; }
    if (r == len) { I x = v[0]; for (int j = 1; j < len; j++) x = v[j] > x ? v[j] : x; return x; }
    if (r == len - 1) {
        I hi = v[0], se = INT64_MIN;
        for (int j = 1; j < len; j++) { I t = v[j]; I nh = t > hi ? t : hi; I lo = t > hi ? hi : t; se = lo > se ? lo : se; hi = nh; }
        return se;
    }
    if (r == 2) {
        I lo = v[0], se = INT64_MAX;
        for (int j = 1; j < len; j++) { I t = v[j]; I nl = t < lo ? t : lo; I hi = t < lo ? lo : t; se = hi < se ? hi : se; lo = nl; }
        return se;
    }
    for (int c = 0; c < len; c++) {
        int lt = 0, le = 0;
        for (int j = 0; j < len; j++) { lt += v[j] < v[c]; le += v[j] <= v[c]; }
        if (lt <= r - 1 && le >= r) return v[c];
    }
    abort();
}
int main(int argc, char **argv) {
    for (int i = 0; i < M; i++) for (int j = 0; j < N; j++) if (scanf("%ld", &a[i][j]) != 1) return 2;
    unsigned long long passes = 0, cap = strtoull(argv[1], 0, 10);
    I col[M];
    for (;;) {
        I any = 0;
        for (int i = 0; i < M; i++) {
            I p = kth(a[i], N, K);
            any |= p;
            for (int j = 0; j < N; j++) a[i][j] -= p;
        }
        for (int j = 0; j < N; j++) {
            for (int i = 0; i < M; i++) col[i] = a[i][j];
            I p = kth(col, M, L);
            any |= p;
            for (int i = 0; i < M; i++) a[i][j] -= p;
        }
        if (!any) break;                /* a full pass that changes nothing */
        passes++;
        if (passes > cap) { printf("CAP\n"); return 1; }
    }
    printf("%llu\n", passes);
    for (int i = 0; i < M; i++) { for (int j = 0; j < N; j++) printf("%ld ", a[i][j]); printf("\n"); }
    return 0;
}
"""


def c_count(tab, k, ell, cap):
    """plain (unaccelerated) iteration in C; returns (passes before the fixed table, fixed table)."""
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "polish.c")
        exe = os.path.join(d, "polish")
        with open(src, "w") as f:
            f.write(C_SRC)
        m, n = len(tab), len(tab[0])
        subprocess.run(["gcc", "-O3", "-march=native", f"-DM={m}", f"-DN={n}", f"-DK={k}", f"-DL={ell}",
                        "-o", exe, src], check=True)
        inp = "\n".join(" ".join(str(x) for x in row) for row in tab) + "\n"
        out = subprocess.run([exe, str(cap)], input=inp, capture_output=True, text=True)
        lines = out.stdout.strip().splitlines()
        if lines[0] == "CAP":
            return None, None
        fin = tuple(tuple(int(x) for x in ln.split()) for ln in lines[1:])
        return int(lines[0]), fin


BIG = ((5, 4, 4, 4), ((137438953472, 65536, 2, 8796093022208), (4, 8192, 67108864, 34359738368),
                      (274877906944, 2147483648, 140737488355328, 68719476736),
                      (1, 4096, 256, 4398046511104), (134217728, 32768, 281474976710656, 1024)))


def main():
    ok = True
    rng = random.Random(13)
    found = []
    t0 = time.time()
    for trial in range(60000):
        m, n = rng.randint(2, 5), rng.randint(2, 5)
        k, ell = rng.randint(1, n), rng.randint(1, m)
        if not intervals_meet(m, n, k, ell):
            continue
        E = rng.choice((24, 32, 40))
        if m * n > E:
            continue
        ex = rng.sample(range(E), m * n)
        tab = tuple(tuple(2 ** ex[i * n + j] for j in range(n)) for i in range(m))
        f = fast_orbit(tab, k, ell, pmax=8, max_steps=20000)
        if f["status"] != "cycle" or f["period"] != 1 or not is_simul(f["cycle"][0], k, ell):
            ok = False
            print("   UNEXPECTED:", (m, n, k, ell), tab, f["status"], f["period"])
            continue
        found.append((f["preperiod"], (m, n, k, ell), tab, f["cycle"][0]))
    found.sort(reverse=True)
    print(f"   info: {len(found)} compatible-rank tables of distinct powers of two (exponents < 24/32/40), "
          f"search time {time.time() - t0:.0f}s; largest exact pass counts (accelerated):")
    for cnt, key, tab, fin in found[:6]:
        print(f"      {cnt} passes, (m,n,k,l)={key}, logs={tab}")
    ok &= report(ok, "every compatible-rank table in the search terminated at a simultaneously normalised table "
                 "(exact accelerated iteration)", f"{len(found)} tables")
    # independent recount of some slow ones by plain iteration in C
    checked = 0
    agree = 0
    lines = []
    for cnt, key, tab, fin in found:
        if not (10 ** 5 <= cnt <= 2 * 10 ** 9):
            continue
        c, cfin = c_count(tab, key[2], key[3], 5 * 10 ** 9)
        checked += 1
        good = (c == cnt and cfin == fin)
        agree += good
        lines.append(f"{key}: accelerated {cnt} vs plain C {c}")
        if checked >= 5:
            break
    ok &= report(checked > 0 and agree == checked, "accelerated pass counts and final tables agree with plain "
                 "unaccelerated int64 iteration (C)", "; ".join(lines))
    # plain python cross-check of mid-size ones
    checked = agree = 0
    for cnt, key, tab, fin in found:
        if 2000 <= cnt <= 200000:
            t, pf = passes_to_fixed(tab, key[2], key[3], 300000)
            checked += 1
            agree += (t == cnt and pf == fin)
            if checked >= 25:
                break
    ok &= report(checked > 0 and agree == checked, "accelerated pass counts agree with plain Python iteration",
                 f"{agree}/{checked} tables with 2e3..2e5 passes")
    # explicit one-parameter families in fixed dimension: logs = base + N * mask
    fams = [
        ("5x5 median polish (k=l=3)", 3, 3,
         ((1, 3, 4, 9, 0), (3, 5, 7, 3, 2), (9, 3, 4, 0, 8), (4, 0, 9, 2, 6), (5, 8, 1, 4, 8)),
         ((0, 0, 1, 1, 0), (0, 1, 0, 1, 1), (0, 0, 1, 1, 1), (1, 0, 1, 1, 1), (0, 0, 1, 0, 1)),
         lambda N: 2 * N - 23),
        ("4x4 low-median polish (k=l=2)", 2, 2,
         ((2, 7, 5, 0), (6, 7, 4, 8), (2, 0, 1, 1), (1, 3, 5, 3)),
         ((1, 1, 1, 0), (1, 0, 1, 0), (1, 0, 1, 0), (1, 0, 1, 1)),
         lambda N: 2 * N - 13),
        ("4x3, row minimum / column 2nd smallest (k=1, l=2)", 1, 2,
         ((1, 1, 7), (8, 7, 0), (0, 4, 0), (8, 7, 3)),
         ((1, 1, 1), (1, 1, 0), (1, 1, 0), (0, 0, 1)),
         lambda N: 2 * N + 1),
    ]
    for name, k, ell, base, mask, formula in fams:
        m, n = len(base), len(base[0])
        assert intervals_meet(m, n, k, ell)
        good = True
        shown = []
        for N in (50, 100, 1000, 3000, 10 ** 6, 10 ** 9, 10 ** 12):
            tab = tuple(tuple(base[i][j] + N * mask[i][j] for j in range(n)) for i in range(m))
            f = fast_orbit(tab, k, ell, pmax=8, max_steps=20000)
            fine = f["status"] == "cycle" and f["period"] == 1 and is_simul(f["cycle"][0], k, ell) \
                and f["preperiod"] == formula(N)
            if N <= 3000:        # recount by plain iteration
                t, fin = passes_to_fixed(tab, k, ell, 10 ** 5)
                fine = fine and t == f["preperiod"] and fin == f["cycle"][0]
            if N == 10 ** 6:     # recount by plain C iteration
                c, cfin = c_count(tab, k, ell, 10 ** 8)
                fine = fine and c == f["preperiod"] and cfin == f["cycle"][0]
            good &= fine
            shown.append(f"N={N}: {f['preperiod']}")
        ok &= report(good, f"family {name}: logs = base + N*mask terminates after exactly "
                     f"{'2N-23' if name.startswith('5x5') else '2N-13' if name.startswith('4x4') else '2N+1'} "
                     f"full passes (plain Python recount for N<=3000, plain C recount for N=1e6, accelerated beyond)",
                     f"base={base}, mask={mask}; " + ", ".join(shown))
    # the monster
    (key, tab) = BIG
    f = fast_orbit(tab, key[2], key[3], pmax=8, max_steps=20000)
    good = f["status"] == "cycle" and f["period"] == 1 and is_simul(f["cycle"][0], key[2], key[3])
    ok &= report(good and f["preperiod"] == 66486471510,
                 "5x4 table, ranks (4,4) (compatible), distinct powers of two <= 2^48: terminates, simultaneously "
                 "normalised, after exactly 66,486,471,510 full passes (accelerated count)", f"logs={tab}")
    if "--big" in sys.argv:
        t1 = time.time()
        c, cfin = c_count(tab, key[2], key[3], 10 ** 11)
        ok &= report(c == f["preperiod"] and cfin == f["cycle"][0],
                     "plain C iteration of that table agrees with the accelerated count",
                     f"plain count {c}, {time.time() - t1:.0f}s")
    print("ALL PASS" if ok else "SOME FAIL")


if __name__ == "__main__":
    main()

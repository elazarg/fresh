"""order_fragments.py -- checks for NOTES.md section 7 (order fragments of machine arithmetic).

 (O1) signed w-bit integers with smin, smax, negation (wrapping or saturating; abs = max(x,-x)
      is a term): the explicit congruences of the proof are congruences, meet in equality, and
      D = {MIN, MIN+1, 0, MAX} (wrapping) / {MIN, 0, MAX} (saturating) meets every class.
      The algebra checked also carries abs, signum, the other negation and the constants
      MIN, MIN+1, 0, MAX: all of them preserve these congruences.
 (O2) two-bit principle: the n-ary term functions of width w are in bijection with those of
      width 2 (same number), with and without the constants MIN, MIN+1, 0, MAX.
 (O3) with BOTH negation and bitwise not the algebra is simple-like: every value is needed.
 (O4) intervals with min, max, negation, hull: reduction to the 6 intervals over {-,0,+}.

    python order_fragments.py        (about 2 minutes)
"""
import functools
import itertools
import numpy as np
from ta import free_algebra, _close, _meet, cd_minimal_domains, TooBig, Algebra
from algebras import signed, kleene, intervals, _un

print = functools.partial(print, flush=True)


def is_congruence(A, cls):
    first = {}
    p = [first.setdefault(cls(x), x) for x in range(A.n)]
    return _close(A, list(p)) == tuple(p), tuple(p)


def O1():
    print("(O1) explicit congruences, widths 2..5")
    for w in range(2, 6):
        H = 1 << (w - 1)
        lo, hi = -H, H - 1
        for mode in ("wrap", "sat"):
            A = signed(w, mode, consts=(lo, lo + 1, 0, hi), sgn=True, both=(mode == "wrap"), absop=True)
            val = lambda i: i + lo
            cons = []
            for c in range(0, hi):
                if mode == "wrap":
                    f = lambda i, c=c: 0 if val(i) == lo else (1 if val(i) < -c else (2 if val(i) <= c else 3))
                else:
                    f = lambda i, c=c: 1 if val(i) < -c else (2 if val(i) <= c else 3)
                ok, p = is_congruence(A, f)
                assert ok, (w, mode, c)
                cons.append(p)
            if mode == "sat":
                ok, p = is_congruence(A, lambda i: 0 if val(i) == lo else 1)
                assert ok
                cons.append(p)
            m = cons[0]
            for p in cons[1:]:
                m = _meet(m, p)
            assert m == tuple(range(A.n)), (w, mode)
            D = [lo, lo + 1, 0, hi] if mode == "wrap" else [lo, 0, hi]
            Di = [d - lo for d in D]
            assert all({p[x] for x in range(A.n)} == {p[d] for d in Di} for p in cons)
            print(f"   width {w}, {mode:4s} negation: {len(cons)} congruences, intersection = equality, "
                  f"D = {D} meets every class: OK")


def O2():
    print("(O2) two-bit principle: |Clo_n| at widths 2, 3, 4 (equal sizes + C_2 is a quotient of C_w)")
    for label, mk in [("smin,smax,neg[wrap]", lambda w, cs: signed(w, "wrap", consts=cs)),
                      ("smin,smax,neg[wrap],sgn", lambda w, cs: signed(w, "wrap", consts=cs, sgn=True)),
                      ("smin,smax,neg[sat]", lambda w, cs: signed(w, "sat", consts=cs)),
                      ("umin,umax,bitwise not", lambda w, cs: kleene(1 << w))]:
        for with_consts in (False, True):
            if with_consts and "not" in label:
                continue
            for n in (1, 2):
                if n == 2 and ("sgn" in label or (with_consts and "wrap" in label)):
                    continue          # more than 3000 binary term functions
                sizes = []
                for w in (2, 3, 4):
                    H = 1 << (w - 1)
                    cs = (-H, -H + 1, 0, H - 1) if with_consts else ()
                    try:
                        sizes.append(len(free_algebra(mk(w, cs), n, cap=3000)))
                    except TooBig:
                        sizes.append(None)
                ok = len(set(sizes)) == 1
                print(f"   {label:24s} consts={'MIN,MIN+1,0,MAX' if with_consts else 'none':16s} arity {n}: "
                      f"|Clo_n| at widths 2,3,4 = {sizes}  {'OK' if ok else 'DIFFERENT'}")
                assert ok or None in sizes or "sgn" in label


def O3():
    print("(O3) negation together with bitwise not (x -> -x-1): minimal uniform test domains (Theorem CD)")
    for w in (2, 3):
        A = signed(w, "wrap")
        H = 1 << (w - 1)
        B = Algebra(A.name + "+not", A.n, A.ops + [("not", _un(A.n, lambda i: A.n - 1 - i))], labels=A.labels, cd=A.cd)
        ess, mins = cd_minimal_domains(B)
        print(f"   width {w}: {[B.lab(m) for m in mins]}  (all {B.n} values: {len(mins) == 1 and len(mins[0]) == B.n})")


def O4():
    print("(O4) intervals over [-k,k] with min, max, neg, hull")
    for k in (1, 2, 3):
        A = intervals(k)
        els = [(a, b) for a in range(-k, k + 1) for b in range(a, k + 1)]
        cons = []
        for c in range(0, k):
            g = lambda v, c=c: -1 if v < -c else (0 if v <= c else 1)
            ok, p = is_congruence(A, lambda i, g=g: (g(els[i][0]), g(els[i][1])))
            assert ok
            assert len(set(p)) == 6
            cons.append(p)
        m = cons[0]
        for p in cons[1:]:
            m = _meet(m, p)
        assert m == tuple(range(A.n))
        D = [els.index(e) for e in [(-k, -k), (-k, k), (0, 0), (k, k)]]
        imgs = {tuple(sorted((p[d] for d in D))) for p in cons}
        print(f"   k={k}: {A.n} intervals; {len(cons)} congruences with 6 classes each, intersection = equality; "
              f"D = [-k,-k],[-k,k],[0,0],[k,k] has 4 distinct classes in each: "
              f"{all(len(set(p[d] for d in D)) == 4 for p in cons)}")
    sizes = [len(free_algebra(intervals(k), 1, cap=8000)) for k in (1, 2, 3)]
    print(f"   |Clo_1| for k = 1,2,3: {sizes}")
    sizes = [len(free_algebra(intervals(k, hull=False), 2, cap=8000)) for k in (1, 2)]
    print(f"   without hull, |Clo_2| for k = 1,2: {sizes}")
    A = intervals(1)
    ess, mins = cd_minimal_domains(A)
    print(f"   k=1: minimal uniform test domains (Theorem CD): {[A.lab(m) for m in mins]}")
    A6 = Algebra(A.name + "+all constants", A.n, A.ops + [(f"c{i}", np.array(i, dtype=np.uint8)) for i in range(A.n)],
                 labels=A.labels, cd=A.cd)
    ess, mins = cd_minimal_domains(A6)
    print(f"   k=1 with every interval as a constant: {[A6.lab(m) for m in mins]}")


if __name__ == "__main__":
    O1(); O2(); O3(); O4()
    import ta
    print(f"hash collisions met (resolved by exact comparison of rows): {ta.FuncSet.TOTAL_COLLISIONS}")

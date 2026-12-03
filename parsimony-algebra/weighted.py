"""Theorem 5 (NOTES): every weighted approval rule  W_w(x_1..x_n) = { states a maximising sum_i w_i [a in x_i] }
(w_i positive integers) is a Fitch term operation; in particular Hartigan's rule A_n = W_(1,..,1) of every arity.
term(w) builds the term by the recursion in the proof; the script checks it on all generic valuations (Prop. 3),
i.e. in every F_k, for all weight vectors with n <= 3, w_i <= 5 and n = 4, w_i <= 3, and checks the Product Lemma
on random integer cost functions."""
import itertools, random, sys
from functools import lru_cache
from fitchlib import fitch, generic_valuations

@lru_cache(maxsize=None)
def term(w):
    """w: tuple of non-negative integer weights, not all zero -> term over variables 0..n-1 (nested pairs / ints)"""
    odd = [i for i, x in enumerate(w) if x % 2]
    bump = lambda v, i, d: tuple(x + d * (j == i) for j, x in enumerate(v))
    if not odd: return term(tuple(x // 2 for x in w))                       # <2C> = <C>
    if sum(w) == 1: return odd[0]                                           # C = c_x
    E = tuple((x - (j in odd)) // 2 for j, x in enumerate(w))
    if len(odd) == 1: return (term(E), term(bump(E, odd[0], 1)))            # C = 2E + c_x:        <E> * <E + c_x>
    if len(odd) == 2: return (term(bump(E, odd[0], 1)), term(bump(E, odd[1], 1)))   # C = 2E + c_x + c_y:  <E + c_x> * <E + c_y>
    return (term(bump(w, odd[-1], -1)), term(bump(w, odd[-1], 1)))          # 2C = (C - c_x) + (C + c_x)

def show(t, names="xyzwuv"):
    return names[t] if isinstance(t, int) else f"({show(t[0], names)}{show(t[1], names)})"
def size(t): return 1 if isinstance(t, int) else size(t[0]) + size(t[1])
def evi(t, sets): return sets[t] if isinstance(t, int) else fitch(evi(t[0], sets), evi(t[1], sets))
def W(sets, w, k=15):
    sc = [sum(wi for S, wi in zip(sets, w) if (S >> a) & 1) for a in range(k)]; m = max(sc)
    return sum(1 << a for a in range(k) if sc[a] == m)

if __name__ == "__main__":
    random.seed(5); ok = True
    for _ in range(200000):                                   # Product Lemma on random cost functions
        k = random.randint(1, 6); C1 = [random.randint(0, 6) for _ in range(k)]
        D = {"a": (-1, 0, 1), "b": (0, 2), "c": (0, 1)}[random.choice("abc")]
        C2 = [c + random.choice(D) for c in C1]
        am = lambda C: sum(1 << a for a in range(k) if C[a] == min(C))
        ok &= fitch(am(C1), am(C2)) == am([p + q for p, q in zip(C1, C2)])
    print("Product Lemma on 200000 random cost functions:", ok)
    for n, top in ((1, 5), (2, 5), (3, 5), (4, 3)):
        names = "xyzw"[:n]; vals = [[e[v] for v in names] for e in generic_valuations(names)]; bad = cnt = biggest = 0
        for w in itertools.product(range(1, top + 1), repeat=n):
            t = term(w); cnt += 1; biggest = max(biggest, size(t))
            bad += sum(evi(t, sets) != W(sets, w) for sets in vals)
        print(f"n={n}: {cnt} weight vectors (w_i <= {top}), {len(vals)} generic valuations each, disagreements: {bad}; largest term {biggest} leaves")
        ok &= bad == 0
    for w in ((1, 1), (2, 1), (1, 1, 1), (1, 1, 2), (1, 1, 1, 1), (1, 1, 1, 1, 1)):
        s = show(term(w)); print(f"   W{w} [{size(term(w))} leaves] = {s if len(s) < 110 else s[:107] + '...'}")
    sys.exit(0 if ok else 1)

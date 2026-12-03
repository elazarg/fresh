"""Does the term semantics stay faithful on oriented graphs WITH cycles (infinite HK monoids)?
Compare, on all words up to length L, 'same state' with 'same Aragona-D'Andrea normal form up to commutation'."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools, random, sys
from hk_terms import Sem

def test(n, arrows, L):
    S = Sem(n, arrows)
    by_state = {}; by_key = {}
    for l in range(L + 1):
        for w in itertools.product(range(n), repeat=l):
            st = S.run(w); key = S.trace_key(S.reduce(w))
            a = by_state.setdefault(st, key)
            b = by_key.setdefault(key, st)
            if a != key or b != st:
                return False, (w, key, a)
    return True, (len(by_state), len(by_key))

if __name__ == "__main__":
    print("C3", test(3, [(0, 1), (1, 2), (2, 0)], 10))
    print("C4", test(4, [(0, 1), (1, 2), (2, 3), (3, 0)], 8))
    print("C3+chord-vertex", test(4, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 1)], 8))
    random.seed(5)
    for t in range(6):
        n = 4
        arrows = []
        for i in range(n):
            for j in range(i + 1, n):
                r = random.random()
                if r < 0.4: arrows.append((i, j))
                elif r < 0.8: arrows.append((j, i))
        print(arrows, test(n, arrows, 8))

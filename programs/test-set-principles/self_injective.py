"""self_injective.py -- Lemma S of NOTES.md (the "span" mechanism), brute force.

Over R = Z/p^k: for a module M of functions Omega -> R and X a subset of Omega,
    restriction to X is injective on M   <=>   every evaluation ev_a restricted to M is an
                                               R-linear combination of the ev_x, x in X.
Checked on random modules over Z/4 and Z/8 and all subsets X.  Over Z the equivalence fails
(example printed): this is why a width-independent test set needs a valuation ordering.

    python self_injective.py
"""
import itertools
import random


def span_module(gens, q):
    k = len(gens)
    return {tuple(sum(c * g[i] for c, g in zip(cs, gens)) % q for i in range(len(gens[0])))
            for cs in itertools.product(range(q), repeat=k)}


def check(q, omega, ngen, trials, rng):
    count = 0
    for _ in range(trials):
        gens = [tuple(rng.randrange(q) for _ in range(omega)) for _ in range(ngen)]
        M = span_module(gens, q)
        for r in range(omega + 1):
            for X in itertools.combinations(range(omega), r):
                inj = len({tuple(f[x] for x in X) for f in M}) == len(M)
                # is every ev_a a combination of ev_x on M?  (enough to test on the generators)
                span = True
                for a in range(omega):
                    target = tuple(g[a] for g in gens)
                    found = any(all(sum(c * g[x] for c, x in zip(cs, X)) % q == t for g, t in zip(gens, target))
                                for cs in itertools.product(range(q), repeat=len(X)))
                    if not found:
                        span = False
                        break
                assert inj == span, (q, gens, X)
                count += 1
    print(f"  Z/{q}: {trials} random modules of functions on {omega} points, {ngen} generators: "
          f"'injective <=> spanning' holds for all {count} (module, X) pairs")


if __name__ == "__main__":
    rng = random.Random(1)
    check(4, 5, 2, 150, rng)
    check(8, 4, 2, 60, rng)
    check(9, 4, 2, 40, rng)
    print("  Over Z: M = { (u, u+2v, u+v) } on Omega = {x1, x2, a}, X = {x1, x2}: restriction is injective, "
          "but ev_a = (ev_x1 + ev_x2)/2 is not an integer combination.")

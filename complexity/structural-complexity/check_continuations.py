"""Finite checks for DT95-98. Bit masks represent banks or variables."""
from itertools import combinations, product
from math import comb


def choice():
    # 0=A 1=B 2=C 3=D. Each history alone works, no common root.
    def roots(used, replies):
        return {a for a in (0, 1) if all({j, j+2} - used - {a} for j in replies)}
    assert roots({2}, range(2)) == {1} and roots({3}, range(2)) == {0}
    assert not roots({2, 3}, range(2))
    assert all(roots({2, 3}, [j]) for j in (0, 1))

    # Common feasibility for all positive 2-CNFs on three banks.
    atoms = range(1, 7)
    count = 0
    for f in range(64):
        good = {z for z in range(8) if all(z & a for a in atoms if f >> (a-1) & 1)}
        for group in range(1, 256):
            sets = [z for z in range(8) if group >> z & 1]
            common = 7
            for s in sets:
                common &= s
            assert (common in good) == all(x & y in good for x in sets for y in sets)
            count += 1
    return count


def or_chain(n, available, movable):
    # One guess for each input and binary OR result in a left fold.
    # Enumerate only choices meeting the physical input tests.
    for guessed in range(1 << n):
        if guessed & ~available:
            continue
        possible = {guessed & 1}
        for i in range(1, n):
            x = (guessed >> i) & 1
            possible = {c for a in possible for c in range(2)
                        if triple((a, x, 1-c), movable)}
        if 1 in possible:
            return True
    return False


def triple(free, movable):
    if movable:
        # On auxiliary wire literals availability is history independent.
        return any(sum(max(0, path.count(i)-free[i]) for i in range(3)) <= 1
                   for path in product((0, 1), (1, 2)))
    return any(choices.count(3) <= 2 and all(choices.count(i) <= free[i] for i in range(3))
               for choices in product(*[(i, 3) for i in range(3)]))


def projected(requests, paths, cap):
    # Signed integers are 1-indexed literals. Bank 0 is designated.
    clauses = set()
    for i, row in enumerate(requests, 1):
        if len(row) == 1:
            clauses.add(frozenset([i]))
    for path in paths:
        for i, j in combinations(path, 2):
            for a, b in product(range(len(requests[i])), range(len(requests[j]))):
                if requests[i][a] == requests[j][b] != 0:
                    clauses.add(frozenset([(i+1)*(2*a-1), (j+1)*(2*b-1)]))
    for i, row in enumerate(requests, 1):
        if 0 in row:
            continue
        plus = [c-{i} for c in clauses if i in c]
        minus = [c-{-i} for c in clauses if -i in c]
        clauses = {c for c in clauses if i not in c and -i not in c}
        for a, b in product(plus, minus):
            if not any(-z in b for z in a):
                clauses.add(a | b)
    assert all(0 < z for c in clauses for z in c)

    def visit(selected):
        if any(sum(i+1 in selected for i in path) > cap for path in paths):
            return False
        for c in clauses:
            if not c & selected:
                return any(visit(selected | {z}) for z in c)
        return True
    return visit(set())


def tree_tests():
    paths = [(0, 1, 2), (0, 1, 3), (0, 4)]
    menu = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2)]
    count = 0
    for r in product(menu, repeat=5):
        for cap in (1, 2, 3):
            direct = any(all(sum(m[i] == b for i in p) <= (cap if b == 0 else 1)
                             for p in paths for b in range(3)) for m in product(*r))
            assert projected(r, paths, cap) == direct
            count += 1
    return count


def covers():
    count = 0
    for n in range(1, 10):
        for f in range((n+1)//2):
            words = range(1 << n)
            volume = sum(comb(n, j) for j in range(f+1))
            masks = [sum(1 << y for y in words if (x ^ y).bit_count() <= f) for x in words]
            enc = {}
            remaining = (1 << len(words))-1
            names = []
            while remaining:
                best = max(words, key=lambda i: (masks[i] & remaining).bit_count())
                hit = masks[best] & remaining
                assert hit.bit_count()*len(words) >= remaining.bit_count()*volume
                for y in words:
                    if hit >> y & 1:
                        enc[y] = len(names)
                names.append(best)
                remaining ^= hit
            assert len(names) <= ((n+1)*len(words)+volume-1)//volume
            for y in words:
                assert (names[enc[y]] ^ y).bit_count() <= f
                count += 1
    return count


if __name__ == "__main__":
    print("Pair comparisons", choice())
    for n in range(3, 10):
        for mask in range(1 << n):
            for movable in (False, True):
                assert or_chain(n, mask, movable) == bool(mask)
    print("All OR chain intersections through nine inputs passed")
    print("Projected and direct placements", tree_tests())
    print("Block encoder round trips within radius", covers())

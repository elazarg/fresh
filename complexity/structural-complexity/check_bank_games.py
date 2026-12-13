"""DT85-86. Check raw games, highest-degree intersections and assignment games."""
from functools import cache
from itertools import product, combinations
from collections import Counter


def raw_game(rows, target, banks):
    """Bitmask minimax. All raw variables are eligible at every step."""
    @cache
    def win(active, available):
        if not active & target or not active & ~target:
            return True
        for i, options in enumerate(rows):
            yes = active & masks[i]
            no = active ^ yes
            if not yes or not no:
                continue
            for b in options:
                if available >> b & 1:
                    left = available ^ (1 << b)
                    if win(yes, left) and win(no, left):
                        return True
        return False

    masks = input_masks(len(rows))
    answer = win((1 << (1 << len(rows)))-1, (1 << banks)-1)
    win.cache_clear()
    return answer


@cache
def input_masks(size):
    return tuple(sum(1 << x for x in range(1 << size) if x >> j & 1)
                 for j in range(size))


def one_feedback():
    # Four banks, two controls, two data bits in each alternative.
    p, q, a, b, c, d = input_masks(6)
    target = (p ^ q) & (c ^ d) | ~(p ^ q) & (a ^ b)
    split = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    score = Counter()
    # Each of the three batches is a perfect partition. Also try arbitrary
    # pairs of singleton control supports alongside these data partitions.
    controls = split + [((i,), (j,)) for i, j in product(range(4), repeat=2)]
    for pre, left, right in product(controls, split, split):
        feasible = any(len(set(ab)) == 2 and
                       all(any(len(set(ab+cd)) == 4 for cd in product(*block))
                           for block in [left, right]) for ab in product(*pre))
        assert feasible == raw_game(pre+left+right, target, 4)
        score[feasible] += 1
    assert not raw_game(sum(split, ()), target, 4)
    print("One-bit raw games", dict(score))


def chain_game():
    # One pair and no clause selector. Include singleton tests to make
    # negative games even on this very small instance.
    y, a, b, c, d, *data = input_masks(11)
    aux = (y & b) | (~y & a)
    end = (aux & d) | (~aux & c)
    target = (end & (data[3] ^ data[4] ^ data[5]) |
              ~end & (data[0] ^ data[1] ^ data[2]))
    score = Counter()
    for test in product(((0,), (1,), (2,), (3,), (0, 1), (2, 3)), repeat=2):
        rows = [(0, 1), (3,), (2,), (5,), (5,)]
        for group in test:
            rows.extend([group, (0, 1, 4), (2, 3, 4)])
        result = raw_game(rows, target, 6)
        assert result == any(all({x, 2+y} & set(g) for g in test for y in (0, 1))
                             for x in (0, 1))
        score[result] += 1
    print("Routing raw games", dict(score))

def polynomial(n, bits):
    # Expand the entire multilinear polynomial after every routing prefix.
    n *= 2
    length = n+bits+1

    def path(word):
        return [(i, word[i-1] if i else 0) for i in range(length)]

    def address(word):
        return word[n:n+bits], word[-1]

    def expand(prefix):
        ans = Counter()
        for tail in product((0, 1), repeat=length-len(prefix)):
            word = prefix+tail
            terms = {frozenset(): 1}
            for bit, var in zip(tail, path(word)[len(prefix):]):
                extra = {key | {var}: val if bit else -val for key, val in terms.items()}
                if bit:
                    terms = extra
                else:
                    terms.update(extra)
            for size in range(1, n+2):
                for subset in combinations(range(n+1), size):
                    data = frozenset(("data", address(word), j) for j in subset)
                    for key, val in terms.items():
                        ans[key | data] += val*(-2)**(size-1)
        lead = [s for s, v in ans.items() if v and len(s) == length-len(prefix)+n+1]
        assert len(lead) == 2**(length-len(prefix))
        assert frozenset.intersection(*lead) == {(len(prefix), prefix[-1] if prefix else 0)}

    for h in range(length):
        for prefix in product((0, 1), repeat=h):
            expand(prefix)
    return 2**length-1


def assignment_games():
    # Each clause is (first sign, second sign, optional universal literal).
    options = list(product(range(2), range(2), (None, (0, 0), (0, 1), (1, 0), (1, 1))))
    score = Counter()
    @cache
    def matches(free, clause):
        a, b, lit = clause
        special = (a, 2+b) + (() if lit is None else (4+2*lit[0]+lit[1],))
        rows = (special,) + tuple((i, i+1, 8) for i in range(0, 8, 2))
        return any(len(set(slots) & free) == 5 for slots in product(*rows))

    for clauses in combinations(options, 4):
        def game(i, free):
            if i == 2:
                return all(matches(free, c) for c in clauses)
            return any(all(game(i+1, free-{bank, 4+2*i+(1-bit)}) for bit in (0, 1))
                       for bank in range(2*i, 2*i+2))

        def cnf(x, y):
            return all(x[0] == a or x[1] == b or (lit is not None and y[lit[0]] == lit[1])
                       for a, b, lit in clauses)
        # Enumerate all 8 Skolem strategies rather than reuse the game recursion.
        truth = any(all(cnf((x, (u, v)[i]), (i, j)) for i, j in product(range(2), repeat=2))
                    for x, u, v in product(range(2), repeat=3))
        assert game(0, frozenset(range(9))) == truth
        score[truth] += 1
    assert score[True] and score[False]
    print("Quantified games", dict(score))


def clauses():
    # Exhaust every conjunction of positive unit/pair clauses on four
    # banks and every single- or double-option predecessor.
    config = range(16)
    atoms = [a for a in config if a.bit_count() in (1, 2)]
    def step(w, move):
        joined = {0}
        for bit in [1 << i for i in range(4) if move >> i & 1]:
            if bit in w:
                continue
            units = {bit} | {a ^ bit for a in w if a & bit}
            joined = {a | b for a in joined for b in units}
        return w | joined

    count = 0
    for mask in range(1 << len(atoms)):
        w = {a for j, a in enumerate(atoms) if mask >> j & 1}
        ok = {z for z in config if all(a & z for a in w)}
        for move in atoms:
            formula = step(w, move)
            assert all(a.bit_count() <= 2 for a in formula)
            pre = {z | b for z in ok for b in [1, 2, 4, 8] if move & b and not z & b}
            assert pre == {z for z in config if all(a & z for a in formula)}
            count += 1
    print("Two-replica predecessor formulas", count)


def balls(r, e):
    universe = range(1 << r)
    full = (1 << len(universe))-1
    masks = [sum(1 << y for y in universe if (w ^ y).bit_count() <= e) for w in universe]
    # Some ball can be centered at zero by translation.
    @cache
    def feasible(uncovered, k):
        if not uncovered:
            return True
        if uncovered.bit_count() > k*masks[0].bit_count():
            return False
        bit = uncovered & -uncovered
        return any(feasible(uncovered & ~m, k-1) for m in masks if m & bit)
    return next(k for k in range(1, len(universe)+1) if feasible(full ^ masks[0], k-1))


if __name__ == "__main__":
    assert balls(3, 1) == 2 and balls(5, 1) == 7
    print("Cover sizes", [balls(r, 1) for r in range(1, 6)])
    clauses()
    one_feedback()
    chain_game()
    print("Expanded prefix polynomials", sum(polynomial(n, b) for n in (1, 2)
                                               for b in (0, 1, 2)))
    assignment_games()

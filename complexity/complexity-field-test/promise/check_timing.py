"""Small exact checks for timing.md, fractional.md and private.md."""
from fractions import Fraction as F
from itertools import product

import z3


def parity(x, y):
    return (x & y).bit_count() % 2


def nine_bits():
    for z, x, y, a, b in product(range(2), *([range(4)] * 4)):
        q, t = parity(x, y), parity(a, b)
        if z or q == t:
            yield f"{z}{x:02b}{y:02b}{a:02b}{b:02b}", z | q


def timing():
    words = list(nine_bits())
    for i in range(1, 9):
        answers = {}
        suffix_labels = {}
        for word, out in words:
            # The sender has the completed blocks and the flag.
            prefix, suffix = word[:i], word[i:]
            msg = int(prefix[0])
            if i >= 5:
                msg |= parity(int(prefix[1:3], 2), int(prefix[3:5], 2))
            assert answers.setdefault((msg, suffix), out) == out
            suffix_labels.setdefault(suffix, set()).add(out)
        assert any(len(labels) == 2 for labels in suffix_labels.values())

    # Fold unrestricted layers between checkpoints into one lookup.
    for a, b in [(4, 4), (5, 2), (2, 5)]:
        solver = z3.SolverFor("QF_BV")
        first = [z3.BitVec(f"u{i}", 3) for i in range(8)]
        second = [[z3.BitVec(f"v{i}_{j}", 3) for j in range(16)] for i in range(a)]
        # A final state is named by its four-bit response to the last two bits.
        responses = [z3.BitVec(f"r{i}", 4) for i in range(b)]
        for state in first:
            solver.add(z3.ULT(state, a))
        for row in second:
            for state in row:
                solver.add(z3.ULT(state, b))
        # Name the first encountered state zero at each checkpoint.
        solver.add(first[0] == 0, second[0][0] == 0)
        for word, out in words:
            prefix, middle, tail = int(word[:3], 2), int(word[3:7], 2), int(word[7:], 2)
            for i in range(a):
                good = [z3.And(second[i][middle] == j,
                               z3.Extract(tail, tail, response) == out)
                        for j, response in enumerate(responses)]
                solver.add(z3.Implies(first[prefix] == i, z3.Or(*good)))
        assert solver.check() == (z3.sat if max(a, b) >= 5 else z3.unsat)
    print(f"TM1: {len(words)} legal words, 8 one-bit cuts, checkpoint caps (4,4) fail, (5,2) and (2,5) work")


def partitions(n):
    if n == 0:
        yield ()
        return
    for parts in partitions(n-1):
        yield parts + ((n-1,),)
        for j, part in enumerate(parts):
            yield parts[:j] + (part + (n-1,),) + parts[j+1:]


def affinity():
    for n in (2, 4, 8):
        count = 0
        for parts in partitions(n):
            sums = [sum(sum((-1)**parity(x, y) for x in group)**2
                        for y in range(1, n)) for group in parts]
            mean = sum(F(total, len(c)) for total, c in zip(sums, parts))/(n*(n-1))
            assert mean == F(len(parts)-1, n-1)
            count += 1
        print(f"TM2: squared bias formula on all {count} partitions of {n} addresses")


def private():
    for n in (2, 4, 8, 16):
        for x, a in product(range(n), repeat=2):
            dot = sum((-1)**(parity(x, y)+parity(a, y)) for y in range(n))
            assert dot == n * (x == a)
    # A weak 3/5 vs 2/5 computation amplified without a stored counter.
    trials, length = 100, 8
    assert (1-F(3, 5)**length)**trials < F(1, 3)
    assert trials*F(2, 5)**length < F(1, 3)
    print("TM3: Hadamard orthogonality through 16, 100 trials of 8 words amplify 3/5 success")


if __name__ == "__main__":
    timing()
    affinity()
    private()

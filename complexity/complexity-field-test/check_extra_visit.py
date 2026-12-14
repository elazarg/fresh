"""TM52–53. Exhaustive two-entry examples, with and without consistency."""
from itertools import product
from math import log, sqrt


def bit(word, i):
    return word >> i & 1


def score(x, y):
    return bit(y >> 1, bit(x, y & 1))


def check_total():
    count = 0
    # X,s | Y,Y',t | X' with low bits first inside each field.
    for x, s, y, yy, t, xx in product(range(4), range(2), range(8), range(8), range(2), range(4)):
        valid = x == xx and y == yy
        target = valid and s ^ t == score(x, y)
        for cut in range(1, 12):
            # The two disjoint triples X,s,Y and Y',t,X' each occupy six bits.
            flip = score(x, y) if cut >= 6 else score(xx, yy)
            assert target == (valid and (s ^ t ^ flip) == 0)
        # Every possible public program for the two linear checks.
        hits = 0
        disagreement = (x ^ xx) | ((y ^ yy) << 2)
        j = y & 1
        saved = 0
        for i in range(2):
            if i == j:
                saved ^= bit(xx, i)
        output = 0
        for i in range(2):
            if saved == i:
                output ^= bit(y, i+1)
        assert output == score(xx, y)
        for u, v in product(range(32), repeat=2):
            if ((disagreement & u).bit_count() | (disagreement & v).bit_count()) & 1:
                continue
            hits += (output == s ^ t)
        assert hits == 1024 if target else hits <= 256
        count += 1
    return count


def optimum(a, b):
    """Maximize success, letting the reader know P,j for free, uniform valid inputs."""
    best = 0
    for p in product(range(1 << a), repeat=4):
        correct = 0
        # For each P,j the reply map w -> Q can be optimized independently.
        for message, j in product(set(p), range(2)):
            options = []
            for reply in product(range(1 << b), repeat=4):
                wins = 0
                for x, px in enumerate(p):
                    if px != message:
                        continue
                    for q in set(reply):
                        answers = [bit(w, bit(x, j)) for w in range(4) if reply[w] == q]
                        wins += max(answers.count(0), answers.count(1))
                options.append(wins)
            correct += max(options)
        best = max(best, correct)
    assert best/32 <= 0.5 + sqrt(log(2)/4)*(sqrt(a)+sqrt(b))
    return best


if __name__ == "__main__":
    print("All total inputs:", check_total())
    scores = {(a, b): optimum(a, b) for a, b in product(range(3), repeat=2)}
    print("Best scores out of 32 on the distribution:", scores)
    assert scores[0, 0] == 16 and scores[1, 1] < 32
    assert scores[0, 2] == scores[2, 1] == 32

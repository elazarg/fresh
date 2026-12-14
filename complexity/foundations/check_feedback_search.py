"""Exact transcript, shortest path, and composition checks for FC39–41."""
from itertools import combinations


def span(basis):
    points = [0]
    for h in basis:
        points += [x ^ h for x in points]
    return points


def experiment():
    n = 8
    unit = [1 << i for i in range(n)]
    kernel = [sum(1 << (int(c)-1) for c in s+'8') for s in ('123', '145', '246', '167')]
    basis = kernel[:]
    for h in unit:
        if h not in span(basis):
            basis.append(h)
    vectors = span(basis)
    coord = {x: i for i, x in enumerate(vectors)}
    assert len(coord) == len(vectors) == 256
    points = range(256)

    def q(x):
        k = x.bit_count()
        return k*(k+1)//2 % 2

    def bil(x, y):
        a, b = coord[x], coord[y]
        return sum((b >> j & 1)*(
            q(basis[j])*(a >> j & 1) + sum(
                q(basis[j] ^ basis[k]) ^ q(basis[j]) ^ q(basis[k])
                for k in range(j) if a >> k & 1))
            for j in range(4, 8)) % 2

    linear = [sum(bil(h, x) << i for i, h in enumerate(unit)) for x in points]
    assert {x for x in points if linear[x] == 0} == set(span(kernel))
    assert all(q(x) == (x & linear[x]).bit_count() % 2 for x in points)
    changed = [linear[x] ^ sum(((x == 255) ^ ((x ^ h) == 255)) << i
                                for i, h in enumerate(unit)) for x in points]
    for law, periods in [(linear, 16), (changed, 1)]:
        assert all((law[x] ^ law[x ^ h]) >> i & 1
                   for x in points for i, h in enumerate(unit))
        assert all((((law[x] ^ law[x ^ unit[i]]) >> j) ^
                    ((law[x] ^ law[x ^ unit[j]]) >> i)) & 1
                   for x in points for i, j in combinations(range(n), 2))
        assert sum(all(law[x] == law[x ^ h] for x in points) for h in points) == periods

    fixed = [(j & -j).bit_length()-1 for j in range(1, 256)] + [7]
    fixed = fixed[1:]

    def run(x, law, bits):
        u = 0
        answers, word = [], []

        def step(i):
            nonlocal u
            a = law[x ^ u] >> i & 1
            answers.append(a)
            word.append(i)
            vote = a ^ (linear[u] >> i & 1)
            u ^= 1 << i
            return vote

        if not bits:
            votes = [set() for _ in unit]
            for i in fixed:
                votes[i].add(step(i))
            assert any(len(v) == 2 for v in votes) == (law is changed)
        else:
            s = 0
            for i in range(n):
                votes = [step(i)]
                step(i)
                for j in ((i+1) % n, (i+2) % n):
                    step(j)
                    votes.append(step(i))
                    step(i)
                    step(j)
                s |= (sum(votes) >= 2) << i
            assert s == linear[x] and u == 0
            y = next(z for z in points if linear[z] == s)
            offset = coord[y] & (((1 << bits)-1) << 4)
            start = 255 ^ vectors[offset]
            rest = span(basis[4+bits:] + kernel)
            for j in range(len(rest)):
                pos = start ^ rest[j ^ (j >> 1)]
                for i, h in enumerate(unit):
                    if (u ^ pos) & h:
                        step(i)
            assert len(word) <= 2**(n-bits)-1 + 3*15 + 11*n
        return bytes(word), bytes(answers)

    for bits in range(5):
        first, second = [{run(x, law, bits) for x in points} for law in (linear, changed)]
        assert len({word for word, _ in first}) <= 2**bits
        assert {a for _, a in first}.isdisjoint(a for _, a in second)


def spaces(n):
    result = {frozenset([0])}
    for x in range(2**n):
        result |= {s.union(x ^ h for h in s) for s in result}
    return result


def weights(space):
    basis, generated = [], {0}
    for x in sorted(space, key=int.bit_count):
        if x not in generated:
            generated |= {v ^ x for v in generated}
            basis.append(x.bit_count())
    return basis


def formula(ws, m):
    return sum((m-1) >> sum(w <= r for w in ws)
               for r in range(max(ws, default=0)))


def brute(space):
    # Translate the first candidate to zero. Optimize over all orders of
    # the remaining visits by dynamic programming on subsets and endpoints.
    active = {(frozenset([0]), 0): 0}
    costs = [0]
    for _ in range(1, len(space)):
        nxt = {}
        for (seen, x), cost in active.items():
            for y in space - seen:
                key = (seen | {y}, y)
                nxt[key] = min(nxt.get(key, float("inf")), cost + (x ^ y).bit_count())
        active = nxt
        costs.append(min(active.values()))
    return costs


def travel():
    small = spaces(4)
    for space in small:
        ws = weights(space)
        if len(space) <= 8:
            assert brute(space) == [formula(ws, i+1) for i in range(len(space))]
        for partner in spaces(3):
            combined = {x | (y << 4) for x in space for y in partner}
            assert weights(combined) == sorted(ws + weights(partner))
        last = formula(ws, len(space))
        for t in range(1, 6):
            product = space.union(x | ((2**t-1) << 4) for x in space)
            cost = formula(weights(product), len(product))
            assert cost - last == 2**sum(w >= t for w in ws)
            last = cost
    for pair, joined in [([1, 30], 12), ([3, 12], 14)]:
        assert brute(set(span(pair)))[-1] == 6
        assert brute(set(span(pair + [96])))[-1] == joined
    return len(small)-1


if __name__ == "__main__":
    experiment()
    count = travel()
    print(f"Feedback: 256 starts on each device at 5 budgets, all prefixes for {count} spaces, product tests.")

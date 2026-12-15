"""Finite checks of ER192–195, using only the Python standard library."""
from itertools import permutations, product
from random import Random


def bit(x, i):
    return (x >> i) & 1


def orders(u, v):
    m = len(u)
    return tuple((i, m+i) for i in range(m)), tuple((m+j, i) for i, j in zip(u, v))


def truth(x, seqs):
    """Two answer bits from the original marked-bit definition."""
    m = len(seqs[0])
    result = 0
    for j, pairs in enumerate(seqs):
        a = bit(x, 2*m+j)
        p = 0
        for i in range(2*m, 2*m+3):
            a ^= bit(x, i) * p
            p ^= bit(x, i)
        for u, v in pairs:
            a ^= bit(x, u) * p
            p ^= bit(x, u)
            a ^= bit(x, v) * p
        result |= a << j
    return result


def buffered(x, seqs, b):
    """One sweep per order, with deferred corrections on the other sweep."""
    m = len(seqs[0])
    z = [bit(x, 2*m+i) for i in range(3)]
    q = sum(z) % 2
    leading = (z[0]*z[1]) ^ (z[1]*z[2]) ^ (z[0]*z[2])
    out = [leading ^ z[0], leading ^ z[1]]
    group = {v: i//b for pairs in seqs for i, (_, v) in enumerate(pairs)}
    size = (m+b-1)//b
    flags, totals = [0]*size, [0]*size
    layers = 3
    for j, pairs in enumerate(seqs):
        p = 0
        for i in range(0, m, b):
            pending = []
            for u, v in pairs[i:i+b]:
                value = bit(x, u)
                out[0] ^= q * value
                out[1] ^= q * value
                out[j] ^= p * value
                p ^= value
                pending.append((v, p))
                if j:
                    out[0] ^= flags[group[u]] * value
                else:
                    totals[group[u]] ^= value
            c = int(2*sum(t for _, t in pending) > len(pending))
            reads = [v for v, t in pending if t != c]
            assert len(reads) <= len(pending)//2
            layers += len(pending) + len(pending)//2
            for v in reads:
                out[j] ^= bit(x, v)
            if j:
                out[1] ^= c * totals[i//b]
            else:
                flags[i//b] = c
    assert layers <= 3*m+3
    return out[0] | (out[1] << 1)


def hardware(seqs, mask):
    """Cyclic schedule. Seven bits hold three leading bits, two parities, two answers."""
    m = len(seqs[0])
    n = 2*m+3
    finish = 3+4*m
    stop = finish+3*m+4
    offset = truth(mask, seqs)
    correction = [truth(mask ^ (1 << i), seqs) ^ truth(1 << i, seqs) ^ offset
                  for i in range(n)]
    instructions = [(2*m+i, None, False) for i in range(3)]
    for j, pairs in enumerate(seqs):
        for u, v in pairs:
            instructions.extend([(u, j, False), (v, j, True)])

    def step(state, x):
        pc, reg = state
        if pc >= finish:
            return (pc+1) % stop, reg
        i, j, optional = instructions[pc]
        value = bit(x, i)
        y = value ^ bit(mask, i)
        if optional:
            return pc+1, reg ^ (y << (5+j))
        reg ^= (correction[i] * value) << 5
        if pc < 3:
            prior = (reg & ((1 << pc)-1)).bit_count() % 2
            reg ^= 3 * prior * y << 5
            if pc < 2:
                reg ^= y << (5+pc)
            return pc+1, reg ^ (y << pc)
        reg ^= 3 * ((reg & 7).bit_count() % 2) * y << 5
        reg ^= (bit(reg, 3+j) * y) << (5+j)
        reg ^= y << (3+j)
        return pc+2-bit(reg, 3+j), reg

    def states():
        for pc, reg in product(range(stop), range(128)):
            if pc < finish:
                _, j, optional = instructions[pc]
                if optional and not bit(reg, 3+j):
                    continue
            yield pc, reg

    def run(x, budget):
        state = (0, offset << 5)
        visits = []
        for t in range(budget):
            if state[0] < finish:
                visits.append(instructions[state[0]][0])
            state = step(state, x)
        pc, reg = state
        if pc >= finish:
            assert reg >> 5 == truth(x, seqs)
        return pc >= finish, visits
    return step, states, run


def check_orders():
    count = 0
    for m in range(1, 4):
        for u, v in product(permutations(range(m)), repeat=2):
            seqs = orders(u, v)
            flip = (1 << seqs[0][0][0]) | (1 << seqs[1][0][0])
            runs = [hardware(seqs, r)[2] for r in (0, flip)]
            for x in range(1 << (2*m+3)):
                expected = truth(x, seqs)
                for b in range(1, m+1):
                    assert buffered(x, seqs, b) == expected
                finishes = [run(x, 3*m+3)[0] for run in runs]
                assert any(finishes)
                count += 1
    rng = Random(192)
    for m in (7, 12, 31):
        for _ in range(100):
            seqs = orders(rng.sample(range(m), m), rng.sample(range(m), m))
            x = rng.getrandbits(2*m+3)
            for b in (1, 3, 6, m):
                assert buffered(x, seqs, b) == truth(x, seqs)
    print(f"ER192–193: {count} exhaustive order/input checks and 300 sampled inputs")


def check_permutations():
    seqs = orders((1, 0), (0, 1))
    count = 0
    for mask in (0, 5):
        step, states, _ = hardware(seqs, mask)
        full = set(states())
        for x in range(128):
            # Includes all unused register values and idle positions.
            assert {step(s, x) for s in full} == full
            count += 1
    print(f"ER193: {count} permutations checked on all {len(full)} configurations")


def symbol(t):
    return t if t < 2 else 2 + t % 2


def check_counts():
    for outside in range(1, 101):
        for inside in (0, 1):
            total = symbol(outside + inside)
            assert inside == ((total - outside) & 1)
    for outside in range(101):
        assert (symbol(1 + outside) == 1) == (outside == 0)

    # For fixed B the entire optional visit pattern on B is recovered from A.
    # Give each step its own block so that no second visit is merged.
    m = 7
    seqs = orders(tuple(reversed(range(m))), tuple(range(m)))
    run = hardware(seqs, 0)[2]
    for b in range(1 << m):
        words = set()
        for a in range(1 << m):
            done, visits = run((b << m) | a, 4*m+3)
            assert done
            words.add(tuple(symbol(visits.count(i)) for i in range(m, 2*m)))
        assert len(words) == 1 << m
    print("ER194: shared-address recovery and all 128 patterns at each fixed B")


def check_counter():
    """ER195. A mod-three emission and a common mask on both lists."""
    m = 4
    orders = ([2, 0, 1, 3], [3, 2, 0, 1])
    for x in range(1 << (2*m)):
        answers = []
        counts = []
        for mask in (0, 1):
            out = [0, 0]
            extra = 0
            for j in range(2):
                residue = 0
                for i, other_index in enumerate(orders[j]):
                    u = bit(x, j*m+i)
                    residue = (residue + u) % 3
                    out[1-j] ^= mask * u
                    if (residue == 0) ^ mask:
                        extra += 1
                        out[j] ^= bit(x, (1-j)*m + other_index)
                out[j] ^= int(residue == 2)
            answers.append(out)
            counts.append(extra)
        assert answers[0] == answers[1]
        assert sum(counts) == 2*m
    print("ER195: complementary mod-three schedules on 256 inputs")



if __name__ == "__main__":
    check_orders()
    check_permutations()
    check_counts()

    check_counter()

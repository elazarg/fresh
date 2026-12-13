"""DT10, DT13–15. Exact online replacement cost and independent finite checks.

A device has one answer per possible input. Each probe is an integer
price and a tuple of replies in the same input order. Unit prices give
the model in online.md. The same recursion supports weighted requests.
"""
from dataclasses import dataclass
from functools import cache
from itertools import product, combinations, permutations
from math import inf


@dataclass(frozen=True)
class Device:
    answers: tuple
    probes: tuple

    def __post_init__(self):
        assert self.answers
        rows = {}
        for cost, probe in self.probes:
            assert len(probe) == len(self.answers)
            assert isinstance(cost, int) and cost > 0
        for i, y in enumerate(self.answers):
            signature = tuple(p[i] for _, p in self.probes)
            assert rows.setdefault(signature, y) == y


def indexed(device):
    """Cache the partitions induced on each remaining input set."""
    masks = []
    for price, row in device.probes:
        parts = {}
        for i, item in enumerate(row):
            parts[item] = parts.get(item, 0) | (1 << i)
        masks.append((price, tuple(parts.values())))

    @cache
    def moves(u):
        out = []
        for cost, parts in masks:
            kids = tuple(s & u for s in parts if s & u)
            if len(kids) > 1:
                out.append((cost, kids))
        return tuple(out)

    @cache
    def labels(u):
        return frozenset(y for i, y in enumerate(device.answers) if u >> i & 1)

    return (1 << len(device.answers))-1, moves, labels


def replacement_cost(a, b):
    """Maximum client cost increase on substituting b for a."""
    x, first, labels_a = indexed(a)
    y, second, labels_b = indexed(b)
    if labels_a(x) != labels_b(y):
        raise ValueError("replacement requires the same possible answers")

    @cache
    def game(u, v):
        if not labels_b(v) <= labels_a(u):
            return inf
        if len(labels_b(v)) == 1:
            return 0
        return max([0]+[pending(branches, v)-cost for cost, branches in first(u)])

    @cache
    def pending(branches, v):
        best = min(game(child, v) for child in branches)
        for price, parts in second(v):
            if price < best:
                best = min(best, price+max(pending(branches, t) for t in parts))
        return best

    result = game(x, y)
    game.cache_clear()
    pending.cache_clear()
    return result


def direct_game(a, b, allowance):
    """Boolean feasibility using explicit tuples and a running bank."""
    def split(inputs, row):
        return [tuple(i for i in inputs if row[i] == r)
                for r in {row[j] for j in inputs}]

    @cache
    def win(u, v, bank):
        if not {b.answers[i] for i in v} <= {a.answers[i] for i in u}:
            return False
        for cost, row in a.probes:
            choices = split(u, row)
            if len(choices) < 2:
                continue

            def respond(w, left):
                if any(win(t, w, left) for t in choices):
                    return True
                for price, query in b.probes:
                    if price <= left:
                        parts = split(w, query)
                        if len(parts) > 1 and all(respond(t, left-price) for t in parts):
                            return True
                return False

            if not respond(v, bank+cost):
                return False
        return True

    ok = win(tuple(range(len(a.answers))), tuple(range(len(b.answers))), allowance)
    win.cache_clear()
    return ok


def tensor(a, b):
    pairs = tuple(product(range(len(a.answers)), range(len(b.answers))))
    outputs = tuple((a.answers[i], b.answers[j]) for i, j in pairs)
    return Device(outputs, tuple((price, tuple(row[p[k]] for p in pairs))
                                 for k, d in enumerate((a, b)) for price, row in d.probes))


def fixtures():
    labels = (0, 1, 2, 2)
    devices = []
    for pair in combinations(range(1, 8), 2):
        questions = tuple((1, tuple(mask >> i & 1 for i in range(4))) for mask in pair)
        if any(labels[i] != labels[j] and all(q[i] == q[j] for _, q in questions)
               for i, j in combinations(range(4), 2)):
            continue
        devices.append(Device(labels, questions))
    devices += [Device(labels, ((c, labels),)) for c in (1, 2, 3)]
    count = 0
    for a, b in product(devices, repeat=2):
        delta = replacement_cost(a, b)
        assert direct_game(a, b, delta)
        assert not delta or not direct_game(a, b, delta-1)
        count += 1
    print("DT10:", count, "ordered pairs checked against explicit prefix budgets")
    small = devices[::4]
    for a, b, c, d in product(small, repeat=4):
        assert replacement_cost(tensor(a, c), tensor(b, d)) == (
            replacement_cost(a, b)+replacement_cost(c, d))
    print("DT15:", len(small)**4, "product equalities")


def minimax(device):
    start, moves, labels = indexed(device)

    @cache
    def cost(u):
        if len(labels(u)) == 1:
            return 0
        return min(price+max(map(cost, children)) for price, children in moves(u))

    result = cost(start)
    cost.cache_clear()
    return result


def trit_devices(n):
    # Enumerate the first word. For a smaller online game, use the parity
    # block equivalence in DT9 to price access to the second word.
    grid = tuple(product(range(1 << n), range(2)))
    outputs = tuple(x.bit_count() % 3 for x, _ in grid)
    ordinary = tuple((1, tuple(x >> i & 1 for x, _ in grid)) for i in range(n))
    ordinary += ((n, tuple(u for _, u in grid)),)
    flag = tuple(y if y != 2 else u for y, (_, u) in zip(outputs, grid))
    return Device(outputs, ordinary+((1, flag),)), Device(outputs, ordinary)


def examples():
    for n in range(2, 6):
        a, b = trit_devices(n)
        assert replacement_cost(a, b) == n-1
        assert replacement_cost(b, a) == 0
        address = Device(tuple(range(4)),
                         tuple((n, tuple(i == j for i in range(4))) for j in range(4)))
        for inp, want in ((a, 2*n+1), (b, 3*n)):
            both = tensor(inp, address)
            out = tuple((y == 0, y == 1, False, True)[j] for y, j in both.answers)
            assert minimax(Device(out, both.probes)) == want

        # Unrestricted, independent parity blocks. At y=2 both orders
        # compute AND. For the other residues the truth tables diverge.
        bits = tuple(product(range(2), repeat=2))
        raw = Device(bits, tuple((n, tuple(z[i] for z in bits)) for i in (0, 1)))
        for inp, want in ((a, 2*n+1), (b, 3*n)):
            both = tensor(inp, raw)
            out = tuple((not u or v, not v or u, u and v)[y]
                        for y, (u, v) in both.answers)
            assert minimax(Device(out, both.probes)) == want
    pairs = tuple(product(range(2), range(4)))
    labels = tuple(y for _, y in pairs)
    for h in range(2, 11):
        partial = tuple((i, y >> (1-i) & 1) for i, y in pairs)
        b = Device(labels, ((2*h, labels), (h, partial)))
        a = Device(labels, b.probes+((1, tuple(i for i, y in pairs)),))
        assert replacement_cost(a, b) == h-1
        assert replacement_cost(b, a) == 0
    print("DT14: exact residue and preview costs, both substitution directions")
    print("DT17: unrestricted two-parity witness for n = 2 through 5")


def check_unrestricted():
    # Three labels. The two binary questions isolate 0 and 1 respectively.
    base = Device((0, 1, 2), ((1, (1, 0, 0)), (1, (0, 1, 0))))
    m, w = 2, 5
    grid = tuple(product(range(2), repeat=5))
    # Three AND inputs, then two parity tails indexed by support size.
    prices = (w, w, w, 2*w-m, w-m)
    ext = Device(grid, tuple((c, tuple(z[i] for z in grid)) for i, c in enumerate(prices)))
    tested = 0
    seen = set()
    for masks in product(range(1, 8), repeat=3):
        if masks in seen:
            continue
        # Quotient by flag permutations and by exchanging labels 0 and 1.
        for order in permutations(range(3)):
            i, j, k = (sum(((mask >> t) & 1) << order[t] for t in range(3))
                       for mask in masks)
            seen.update(((i, j, k), (j, i, k)))
        legal = tuple(tuple(i for i in range(3) if mask >> i & 1) for mask in masks)
        pairs = tuple((y, i) for y in range(3) for i in legal[y])
        source = Device(tuple(y for y, _ in pairs),
                        tuple((c, tuple(row[y] for y, _ in pairs)) for c, row in base.probes)
                        + ((1, tuple(i for _, i in pairs)),))
        e = 0 if masks[0] & masks[1] & masks[2] else (
            1 if masks[0] & masks[2] or masks[1] & masks[2] else 2)
        assert replacement_cost(source, base) == max(e-1, 0)
        for device, target in ((source, min(1, e)), (base, e)):
            instance = tensor(device, ext)
            answer = []
            for y, z in instance.answers:
                choices = legal[y]
                if len(choices) < 3 and all(not z[i] for i in choices):
                    answer.append(z[2+len(choices)])
                else:
                    answer.append(int(all(z[:3])))
            assert minimax(Device(tuple(answer), instance.probes)) == 3*w+target
        tested += 1
    assert len(seen) == 343
    print("DT18:", tested, "symmetry classes cover all 343 three-label reply systems")


def packet(fields, token):
    triple = tuple(x for x in fields for _ in range(3))
    return triple+((sum(triple)+token) % 2,)


def decode(bits):
    return tuple(int(sum(bits[j:j+3]) >= 2) for j in range(0, len(bits)-1, 3)), sum(bits) % 2


def check_packets():
    count = 0
    for fields in product(range(2), repeat=6):
        for token in range(2):
            bits = packet(fields, token)
            assert decode(bits) == (fields, token)
            # Every possible unread coordinate allows the opposite
            # logical token with the fields unchanged at this address.
            for j in range(len(bits)):
                alt = bits[:j]+(bits[j] ^ 1,)+bits[j+1:]
                assert decode(alt) == (fields, 1-token)
                count += 1

    # Source device reads the two coordinates of a pair. Exhaust
    # scripts of length 0, 1 and 2 including all legal reply chains.
    paths = [()]
    for i, r in product(range(2), repeat=2):
        paths.append(((i, r),))
        for t in range(2):
            paths.append(((i, r), (1-i, t)))
    m = 2
    price = 2*m+1
    L = len(packet((0,)*6, 0))
    total = (m+1)*price*L+2*m
    runs = 0
    for path in paths:
        j = len(path)
        for row in product(range(2), repeat=12):
            word = row[:2]
            tokens = row[2:5]
            route = row[5:7]
            b = row[7] ^ row[8]
            w = row[9]
            pad = row[10:]
            outside = any(word[i] != r for i, r in path)
            want = (sum(tokens)+b+sum(pad[:m-j])+w*outside) % 2

            def read(layer, address):
                r = path[layer-1][1] if 1 <= layer <= j else 0
                missed = False
                if layer:
                    e, guess = address
                    assert e == route[layer-1]
                    if layer > j:
                        assert guess is None
                    else:
                        missed = guess != r
                q = path[layer][0]+1 if layer < j else 0
                e = route[layer] if layer < m else 0
                fields = (q >> 1, q & 1, e, r, b*missed, w*missed)
                return decode(packet(fields, tokens[layer]))

            addr = None
            spent = seen = parity = 0
            script = []
            escaped = None
            for layer in range(m+1):
                info, t = read(layer, addr)
                spent += price*L
                parity ^= t
                high, low, e, r, mask, secret = info
                if layer and addr[1] is not None:
                    script.append((previous, r))
                    if addr[1] != r and escaped is None:
                        escaped = (mask, secret)
                q = high*2+low
                guess = None
                if q:
                    previous = q-1
                    if escaped is None:
                        guess = word[previous]
                        spent += 1
                    else:
                        guess = 0
                    seen += 1
                addr = (e, guess)
            spent += m-seen
            parity ^= sum(pad[:m-seen]) % 2
            if escaped is None:
                spent += m
                got = parity ^ b
                assert not outside
            else:
                spent += m
                mismatch = any(word[i] != r for i, r in script)
                got = parity ^ escaped[0] ^ (escaped[1]*mismatch)
            assert seen == j and got == want and spent <= total
            runs += 1
    print("DT13:", count, "single-coordinate flips and", runs, "canonical script evaluations")


if __name__ == "__main__":
    fixtures()
    examples()
    check_unrestricted()
    check_packets()

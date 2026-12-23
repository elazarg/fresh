"""Reprice the pinned nine-part trial and verify the weighted growth criterion.

See rate.md for dependencies and reproduction. Run from the patched anc
directory with the path to the prepared trial60 directory as the argument.
"""
from functools import cache
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import runpy
import sys

DEN = 10**30
G = 10**45
TRIAL = 3258852543150110448 * 10**12
SCALE = 10**35


def check_products(tree, target, parts, rows, rules, edges, full):
    """Equivalent to trial60's tiles.check, with bit sets and tree recursion."""
    import tiles
    root = tiles.shape(tree, parts)
    alphabet = set('ADNXY*')
    assert target in ('X', 'Y') and rows and len(edges) == len(parts)
    assert all(len(row) == len(parts) and set(row) <= alphabet for row in rows)
    required = {b for a, b in full if a == target} | {a for a, b in full if b == target}
    assert required == set('AV' if target == 'X' else 'DH')
    masks = [{x: 0 for x in alphabet} for _ in parts]
    for j, row in enumerate(rows):
        for y, e, m in zip(row, edges, masks, strict=True):
            for x in alphabet:
                if x+y in e:
                    m[x] |= 1 << j
    for i, row in enumerate(rows):
        covered = (1 << (i+1))-1  # only j > i is tested in the original
        for x, m in zip(row, masks, strict=True):
            covered |= m[x]
        assert covered == (1 << len(rows))-1

    # A rule gives a Cartesian product. An unseparated product exists
    # precisely when both children have an unseparated expansion.
    @cache
    def separated(node, label):
        if type(node) is int:
            return sum(1 << j for j, row in enumerate(rows)
                       if row[node]+label in edges[node])
        left, right = node
        bits = (1 << len(rows))-1
        for a, b in rules[label]:
            bits &= separated(left, a) | separated(right, b)
        return bits
    for label in required:
        assert separated(root, label) == (1 << len(rows))-1


def check(tags, candidate, V, c):
    # V[s] contains the aggregate numerator followed by 72 demand numerators.
    assert len(tags) == len(set(tags)) == 72
    assert len(V) == 1045 and set(V) == set(c)
    assert all(tags[i ^ 1] == (k, 1-a) for i, (k, a) in enumerate(tags))
    assert all(len(s) <= 2 and set(s) <= set(tags) for s in V)
    assert all(type(w) is int and w > 0 for w in c.values())
    assert all(len(row) == 73 and row[0] > 0 and min(row) >= 0 for row in V.values())
    assert all(type(v) is int for row in V.values() for v in row)
    assert candidate['numerator'] == TRIAL
    # Same serialization as the blockwise expansion with demand sorted by type.
    table = [[[tags.index(t) for t in s], hex(row[0]),
              [[i, hex(v)] for i, v in enumerate(row[1:]) if v]]
             for s, row in sorted(V.items())]
    digest = sha256(json.dumps(table, separators=(',', ':')).encode()).hexdigest()
    assert digest == 'bbf76bf7803fbe5c5d6df457749c7571645f37dc43196471bc4d51510e0b9630'
    weights = {s: c[s]*row[0] for s, row in V.items()}
    Z = sum(weights.values())
    offered = {t: sum(s.count(t)*w for s, w in weights.items()) for t in tags}
    assert min(offered.values()) > 0 and sum(offered.values()) < 2*Z
    for i, t in enumerate(tags):
        assert offered[t] == sum(c[s]*row[i+1] for s, row in V.items())

    x = dict(zip(tags, candidate['x'], strict=True))
    assert min(x.values()) > 0
    total = 0
    margins = []
    for s in V:
        num = Z*prod(DEN*offered[t] for t in s)
        den = c[s]*G**6*prod(x[k, a]*(offered[k, 0]+offered[k, 1]) for k, a in s)
        # log(num / den) >= 1 - den / num. Round DOWN even if negative.
        lower = ((num-den)*SCALE)//num
        total += weights[s]*lower
        margins.append(((num-den)*SCALE)//den)
    floor = total//Z
    assert min(margins) < 0 < max(margins)
    assert floor == 1035679169419817953 > 10**18
    print("Balanced types", len(tags), "signatures", len(V))
    print("Negative margins", sum(m < 0 for m in margins))
    print("Minimum relative gain floor", min(margins))
    print("Weighted log lower bound", floor, "/", SCALE)
    print("Total checksum", sha256(hex(Z).encode()).hexdigest())
    print("Conditional threshold", TRIAL, "/", DEN)


def main(folder):
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    def digest(name):
        return sha256((folder/name).read_bytes()).hexdigest()
    assert digest('verify.py') == '1d492b90eb84a8fe243b9aa02aebf31c7f81e71322f9ee7168f041017bdfaf37'
    assert digest('schedule.json') == '4f13c29862fe228e839568b18a6f41ae81000f9f6a377918aa3936c690080683'
    assert digest('base.json') == 'c678b5f20d1df7fb5b68497ec36bde7343bc787ae94c5a13f607d76dd989cd03'
    sys.path.insert(0, str(folder))
    assert digest('tiles.py') == 'd18edf0a95a91d02434246e243e1673fbefb3afa07c2d95ac36027f394802904'
    import tiles
    tiles.check = check_products
    api = runpy.run_path(str(folder/'verify.py'))
    data = json.loads((folder/'schedule.json').read_bytes())
    assert data['numerator'] == 325885254315 * 10**19
    data['numerator'] = TRIAL
    variants = data.pop('variants')
    candidate, masses = api['validate'](data)
    candidate['variants'] = variants
    used = {api['policy'][i] for i in masses}
    assert all(h not in used for h, _, _, _ in variants)
    v4 = api['v4']
    assert v4.DEN == DEN and v4.G == G
    v4.sum_orders = api['add_omissions'](v4.sum_orders)
    api['check_pairs'](set(api['local']))
    api['check_pairs'](set(masses))
    V = api['compute'](candidate, masses)
    try:
        import gmpy2  # optional acceleration of the 72-variable solve
    except ImportError:
        pass
    else:
        api['fast']()
    c, _ = v4.rebalance(V, candidate)
    check(list(api['types']), candidate, V, c)


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve())

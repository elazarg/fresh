"""FC80. Exact trial probabilities including compressed seeds and silent resets."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from check_folding import model


def trial(k, r, h, twist, reset):
    _, lamps, edge = model(k, r)
    P = 1+2*r
    length = k-P
    assert length >= 3 and 1 <= h <= (k+(1 << r)-1) >> r
    d = max(1,(h-1).bit_length())
    fiber = 1 << (h-1).bit_length()
    seeds, words = range(2*fiber), range(1 << d)
    # Trace the actual line through the uncompressed graph.
    u, = edge[P].keys() & edge[P-1].keys()
    line = {}
    for t in range(length):
        line[u] = t
        u = edge[P+t][u]
    assert lamps[u] is None
    cells, port, light = defaultdict(list), {}, {}
    for v in lamps:
        if v in line:
            t = line[v]
            c = (t//h,t % 4)
            light[c] = (0,1,0,"word")[t % 4]
        else:
            c = v
            light[c] = lamps[v]
        port[v] = c, fiber+len(cells[c])
        cells[c].append(v)
        assert len(cells[c]) <= h

    def sign(seed, form):
        return (seed & form).bit_count() % 2

    for vs in cells.values():
        for a,b in combinations(vs,2):
            pairs = Counter((sign(s,port[a][1]),sign(s,port[b][1])) for s in seeds)
            assert len(pairs) == 4 and set(pairs.values()) == {fiber//2}

    lookup = defaultdict(dict)
    for i, moves in edge.items():
        for v,w in moves.items():
            c,f = port[v]
            e,g = port[w]
            swap = 0
            if i >= P:
                for z in (v,w):
                    if z in line and line[z] % 4 == 3:
                        swap = (line[z]//4) % d
            assert c != e and c not in lookup[i]
            lookup[i][c] = e,f,g,swap
    for i, table in lookup.items():
        for c,(e,f,g,j) in table.items():
            assert table[e] == (c,g,f,j)

    def read(c,s,z):
        if c == -1:
            return 0
        b = light[c]
        if b is None:
            return sign(s,fiber)
        return z & 1 if b == "word" else b

    # Uniform initial preparation with one disabled copy, lumped into darkness.
    start = Counter(product(cells,seeds,words))
    start[-1,0,0] = len(start)
    n = sum(start.values())
    # Physical cell, seed, word, initial lamp, current tree side, observed word prefix.
    mass = Counter({(c,s,z,read(c,s,z),0,()): v for (c,s,z),v in start.items()})
    den = n
    for i in range(k):
        first = 0 < i < P and i % 2
        second = 0 < i < P and not i % 2
        next_mass, fresh = Counter(), Counter()

        def take(c,s,z,b,side,seen,old,value):
            new = read(c,s,z)
            if first and new == old:
                return
            if i == k-1 and new == b:
                return
            if P <= i+1 < k:
                t = i+1-P
                if t % 4 != 3:
                    if new != int(t % 4 == 1):
                        return
                elif len(seen) < d:
                    seen += (new,)
                elif seen[(t//4) % d] != new:
                    return
            next_mass[c,s,z,b,side,seen] += value

        for (c,s,z,b,side,seen),v in mass.items():
            old = read(c,s,z)
            side = old if first else side if second else 0
            label = i + (side if first else -side if second else 0)
            if reset:
                fresh[b,side,seen,old] += v*fiber
            if c not in lookup[label]:
                take(c,s,z,b,side,seen,old,v*n*fiber)
                continue
            e,f,g,j = lookup[label][c]
            target = sign(s,f) ^ (twist and label == k-1)
            zz = z ^ ((1 << j) | 1) if (z ^ (z >> j)) & 1 else z
            for ss in seeds:
                if sign(ss,g) == target:
                    take(e,ss,zz,b,side,seen,old,v*n)
        for record,v in fresh.items():
            for state,weight in start.items():
                take(*state,*record,v*weight)
        den *= n*fiber*(2 if reset else 1)
        mass = next_mass
    return Fraction(sum(mass.values()),den), Fraction(1 << r,2*len(cells))


if __name__ == "__main__":
    for k,r,h in ((14,0,7),(16,1,8),(19,2,5),(23,3,2),(31,4,2),(32,5,1),
                  (40,1,16),(41,2,9),(48,3,6),(64,5,1)):
        for reset in ([0,1] if k <= 23 else [0]):
            base,prob = trial(k,r,h,0,reset)
            alt,_ = trial(k,r,h,1,reset)
            assert base > 0 if reset else base == 0
            assert alt-base == prob / ((1 << k) if reset else 1)
    print("Compressed physical trials passed for 10 state/order budgets, including four exact reset mixtures")

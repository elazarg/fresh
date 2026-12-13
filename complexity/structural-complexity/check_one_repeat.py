"""DT92-94. Terminal matchings and independent small request games."""
from functools import cache
from itertools import combinations, product


def terminal():
    # Compute minimum overflow by trying every endpoint of every edge.
    for free in product(range(2), repeat=3):
        t = sum(free)
        trues, falses = (0, 1, 2), (3, 4, 5)
        residual = free + tuple(1-b for b in free)
        edges = tuple((i, i+1) for i in (0, 1, 3, 4))
        paired = tuple((i, 6) for i in trues)+tuple((i, 7) for i in falses)
        def extra(options, capacity):
            return min(sum(max(0, choice.count(i)-c) for i,c in enumerate(capacity))
                       for choice in product(*options))
        assert extra(edges, residual) == max(0, 2-t)+max(0, t-1)
        assert (extra(paired, residual+(2, 1)) == 0) == (t == 1)

    def nae(*bits):
        return len(set(bits)) > 1
    for a, b, c, f in product(range(2), repeat=4):
        assert any(nae(a,b,s) and nae(1-s,c,f) for s in range(2)) == nae(a,b,c,f)
        assert any(sum(w) == 1 and all(v+(1-t)+s == 1
                   for v,t,s in zip(w,(a,b,c),slack))
                   for w,slack in product(product(range(2), repeat=3), repeat=2)) == bool(a or b or c)
    # Half units in the two terminal paths. End vertices receive their
    # residual amounts, leaving the rest of the two edges at the middle.
    for triple in product(range(3), repeat=3):
        if triple.count(1) >= 2:
            excess = [max(0,4-sum(s)) for s in (triple,tuple(2-u for u in triple))]
            assert sum(excess) == 2


def strategy_tests():
    # x1, y1, x2, y2. The selector chooses among the listed signed triples.
    triples = [(indices, signs) for indices in combinations(range(4), 3)
               for signs in product(range(2), repeat=3)]
    count = [0, 0]
    for fixed in (False, True):
        @cache
        def batch(available, test):
            names, values = test
            pos = [2*i+v for i,v in zip(names,values)]
            neg = [j ^ 1 for j in pos]
            other = next(i for i in range(4) if i not in names)
            edges = [(2*other,2*other+1)]
            if fixed:
                edges += [(j,8) for j in pos]+[(j,9) for j in neg]
            else:
                edges += [(j[0],j[1]) for j in (pos,neg)]
                edges += [(j[1],j[2]) for j in (pos,neg)]
            for choices in product(*edges):
                extra = sum(max(0, choices.count(i)-c) for i,c in enumerate(available))
                if extra <= int(not fixed):
                    return True
            return False

        def play(i, available, tests):
            if i == 4:
                return all(batch(available, t) for t in tests)
            def take(bank):
                v = list(available)
                v[bank] -= 1
                return play(i+1, tuple(v), tests)
            return (any if i%2 == 0 else all)(take(2*i+j) for j in (0, 1))

        def good(assignment, test):
            names, values = test
            t = sum(assignment[i] == v for i,v in zip(names,values))
            return t == 1 if fixed else 0 < t < 3

        for tests in combinations(triples, 2):
            target = any(all(good((x,y,(u,v)[y],z), test)
                             for y,z,test in product(range(2),range(2),tests))
                         for x,u,v in product(range(2),repeat=3))
            assert play(0, (1,)*8+((2,1) if fixed else ()), tests) == target
            count[target] += 1
    assert min(count) > 0
    return count


def mark_tests():
    # A common two-request prefix, then one of two two-request suffixes.
    # Compare placements to erasing a possible extra use in each history.
    menu = [(0,), (1,), (2,), (0,1), (0,2), (1,2)]

    @cache
    def direct(pre, branch, fixed):
        for moves in product(*branch):
            w = pre + moves
            if fixed:
                if all(w.count(i) <= 1+(i == 0) for i in range(3)):
                    return True
            elif len(w)-len(set(w)) <= 1:
                return True
        return False

    @cache
    def marked(pre, branch, fixed):
        for j in range(len(branch)):
            if fixed and 0 not in branch[j]:
                continue
            for rest in product(*(branch[:j]+branch[j+1:])):
                if len(set(pre+rest)) == len(pre)+len(rest):
                    return True
        return False

    # A prefix marking has to apply on both branches, so never select
    # separate prefix marks when testing the two suffixes.
    count = 0
    for fixed, pre in product((False,True),product(range(3),repeat=2)):
        for left, right in product(product(menu,repeat=2),repeat=2):
            expected = all(direct(pre,b,fixed) for b in (left,right))
            later = len(set(pre)) == 2 and all(marked(pre,b,fixed) for b in (left,right))
            early = any(all(any(len(set((pre[1-j],)+x)) == 3 for x in product(*b))
                            for b in (left,right)) for j in (0,1) if not fixed or pre[j] == 0)
            assert expected == (later or early)
            count += 1
    return count


if __name__ == "__main__":
    terminal()
    print("Two-round games (false, true)", strategy_tests())
    print("Marking comparisons", mark_tests())

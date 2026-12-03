"""Verify a fixed-length promise separation by direct enumeration."""
from collections import defaultdict, deque
from functools import lru_cache
from itertools import combinations, product
from math import inf


def conflict_graph_at_cut(specification, cut):
    rows = defaultdict(dict)
    for word, answer in specification.items():
        rows[word[:cut]][word[cut:]] = answer
    edges = {prefix: set() for prefix in rows}
    for a, b in combinations(rows, 2):
        if any(rows[a][s] != rows[b][s] for s in rows[a].keys() & rows[b].keys()):
            edges[a].add(b)
            edges[b].add(a)
    return edges


def chromatic_when_at_most_two(edges):
    if not any(edges.values()):
        return 1
    color = {}
    for root in edges:
        if root in color:
            continue
        color[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in edges[u]:
                if v not in color:
                    color[v] = 1-color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    raise AssertionError("Conflict graph requires more than two colors")
    return 2


def least_cover(classes, domain):
    """Exact set cover of the finite legal first-block inputs by candidate states."""
    union = 0
    for c in classes:
        union |= c
    if union != domain:
        return inf
    by_element = [[] for _ in range(domain.bit_count())]
    for c in sorted(classes, key=int.bit_count, reverse=True):
        for bit in range(len(by_element)):
            if (c >> bit) & 1:
                by_element[bit].append(c)

    @lru_cache(maxsize=None)
    def cover(uncovered):
        if uncovered == 0:
            return 0
        bit = (uncovered & -uncovered).bit_length() - 1
        return 1 + min(cover(uncovered & ~s) for s in by_element[bit])

    return cover(domain)


def enumerate_tradeoff(m):
    # A candidate second-layer state is an arbitrary total response to y.
    # For each collection of states, enumerate every possible transition vector
    # from a first-layer state. Its compatible advice strings form a cover set.
    indices = range(m)
    advice_count = 1 << m
    full_domain = (1 << advice_count) - 1
    responses = range(1 << m)
    compatible = {}
    for x, response in product(indices, responses):
        mask = 0
        for advice in range(advice_count):
            for y in indices:
                expected = int(x == y)
                if (advice >> x) & 1 == expected and (response >> y) & 1 != expected:
                    break
            else:
                mask |= 1 << advice
        compatible[x, response] = mask

    best_width = [inf]*(advice_count+1)
    for width in range(1, m+1):
        for pool in combinations(responses, width):
            classes = {full_domain}
            for x in indices:
                classes = {mask & compatible[x, r] for mask in classes for r in pool} - {0}
            first_states = least_cover(classes, full_domain)
            if first_states != inf:
                for cap in range(first_states, advice_count+1):
                    best_width[cap] = min(best_width[cap], width)
    return best_width[1:]


def ternary_example():
    m = 3
    specification = {}
    for tag, x, y in product(range(3), repeat=3):
        if tag == 2 or (tag == 1) == (x == y):
            specification[tag, x, y] = int(x == 0) if tag == 2 else int(x == y)
    cuts = [chromatic_when_at_most_two(conflict_graph_at_cut(specification,c)) for c in range(4)]
    # Enumerate both first- and second-layer maps for width two. Once these
    # maps are fixed only the consistency of the terminal outputs remains.
    for first in product(range(2), repeat=3):
        for second in product(range(2), repeat=6):
            required = defaultdict(set)
            for (tag,x,y), answer in specification.items():
                q = second[3*first[tag]+x]
                required[q,y].add(answer)
            assert any(len(values)>1 for values in required.values())
    return cuts


def binary_words(m):
    def one_hot(index):
        return tuple(int(x == index) for x in range(m))
    words = {}
    for a in product(range(2),repeat=m):
        for x,y in product(range(m),repeat=2):
            if a[x] == (x == y):
                words[a+one_hot(x)+one_hot(y)] = a[x]
    return words


if __name__ == "__main__":
    print("Ternary example local widths", ternary_example(), "width-two transition tables rejected:", 2**9)
    for m in range(2,5):
        observed = enumerate_tradeoff(m)
        expected = [min(m,m-min(m,s.bit_length()-1)+2) for s in range(1,(1<<m)+1)]
        assert observed == expected
        print("m =",m, "best second width for each first cap:", observed)
    for m in range(2,6):
        words = binary_words(m)
        cuts = [chromatic_when_at_most_two(conflict_graph_at_cut(words,k)) for k in range(3*m+1)]
        assert max(cuts) == 2
        print("Binary m =",m, "legal words:",len(words),"cut widths:", cuts)

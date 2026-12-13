"""DT91. Finite checks of the paired runs and volume bound."""
from itertools import product
from math import comb


def route(offsets):
    v = 0
    replies = []
    for c in offsets:
        v ^= c
        replies.append(v)
    return replies


def paired_words(r):
    count = 0
    for x in product(range(2), repeat=r):
        original = [v for v in x for _ in range(2)] + [0]
        for last in range(len(original)):
            other = original.copy()
            other[last] ^= 1
            for branch, offsets in enumerate((original, other)):
                path = route(offsets)
                assert path[-1] == branch
                assert path[:-1:2] == [v ^ (branch and 2*i >= last)
                                       for i, v in enumerate(x)]
                # Reverse the response on the actual address only. Earlier
                # inputs are unchanged, so the altered address is reached.
                for j in range(len(path)):
                    altered = [path[j] ^ 1] + offsets[j+1:]
                    assert route(altered)[-1] != branch
            count += 1
    return count


# Local events on one pair. 0,1 are a raw address, 2..5 data block and replica.
def bank(event):
    return 1-event if event < 2 else event % 2


def traces():
    # A triple is (loads, actual addresses observed, first data replica per block).
    ans = set()
    for size in range(5):
        for seq in product(range(6), repeat=size):
            loads = tuple(sum(bank(i) == b for i in seq) for b in (0, 1))
            if max(loads) <= 2:
                ans.add((loads, frozenset(i for i in seq if i < 2),
                         tuple(next((bank(i) for i in seq if i//2 == j+1), -1)
                               for j in (0, 1))))
    return ans


def local():
    histories = traces()
    checked = [0]*4
    for prefix, x, flip in product(histories, range(2), range(2)):
        allowed = []
        for branch in (0, 1):
            summaries = set()
            for suffix in histories:
                loads = tuple(a+b for a, b in zip(prefix[0], suffix[0]))
                if max(loads) > 2:
                    continue
                if (x ^ (flip and branch)) not in prefix[1] | suffix[1]:
                    continue
                if prefix[2][branch] < 0 and suffix[2][branch] < 0:
                    continue
                summaries.add((loads.count(2), bool(suffix[1]), suffix[2][branch]))
            allowed.append(summaries)
        for a, b in product(*allowed):
            charge = a[0]+b[0]
            if prefix[1] and (a[1] or b[1]):
                # Non-last auxiliary level read again. The dedicated
                # y-level case costs a repeat by its own bank alone.
                kind, need = 0, 1
            elif min(a[2], b[2]) < 0:
                kind, need = 1, 1
            elif a[2] != b[2] ^ flip:
                kind, need = 2, 1
            else:
                kind, need = 3, 2*(a[2] != x)
            assert charge >= need
            checked[kind] += 1
    assert all(checked)
    return checked


def volume():
    table = [[sum(comb(r, j) for j in range(e+1)) for e in range(65)]
             for r in range(65)]
    cases = 0
    for r in range(1, 65):
        for e in range(r+1):
            for k in range(min(r, 2*e)+1):
                small = table[r-k][(2*e-k)//2]
                assert (1 << k)*small <= 2*table[r][e]
                cases += 1
    return cases


if __name__ == "__main__":
    print("Paired completions", sum(paired_words(r) for r in range(1, 10)))
    print("Pair charges by case", local())
    print("Volume inequalities", volume())

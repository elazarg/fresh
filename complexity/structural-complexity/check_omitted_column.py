"""DT162. Test the two ways of completing copies, the omissions and the delay."""
from itertools import combinations, product
from random import Random


def delayed_words():
    # Fix a small actual matrix family, then test every prescribed-zero set.
    n,L,d = 15,3,3
    rng = Random(162)
    matrices = [[rng.randrange(1 << L) for _ in range(n)] for _ in range(n)]
    for fixed in combinations(range(n),d):
        free = [i for i in range(n) if i not in fixed]
        for i in free[:2*L]:
            words = {0:1 << i}
            for j in free[2*L:]:
                words.update({v ^ matrices[i][j]: w | (1 << j) for v,w in words.items()})
            if len(words)==1 << L:
                break
        assert len(words)==1 << L
        for payload,w in words.items():
            assert all(not (w >> j & 1) for j in fixed)
            selector = (w & -w).bit_length()-1
            answer = 0
            for j in range(selector+1,n):
                if w >> j & 1:
                    answer ^= matrices[selector][j]
            assert answer == payload


def omit():
    # Two possible rows, two touches per all-miss path, five columns.
    # At each touch the A solver can ask either a word bit or a flag.
    count = 0
    for plan in product(range(5),repeat=4):
        missing = next(c for c in range(5) if c not in plan)
        for r in range(2):
            for row in range(32):
                legal = row >> missing & 1
                visible = row & ~(1 << missing)
                for step,c in enumerate(plan[2*r:2*r+2]):
                    assert c != missing
                    if visible >> c & 1:
                        # A late hit allows declaring all still-unseen columns hits.
                        old = set(plan[2*r:2*r+step])
                        assert c not in old and all(not (row >> i & 1) for i in old)
                        completion = sum(1 << i for i in range(5) if i not in old)
                        assert row & completion == row
                        break
                else:
                    assert all(not (row >> i & 1) for i in plan[2*r:2*r+2])
                    assert (visible | (legal << missing)) == row
                count += 1
    return count


def recovery():
    # Whenever the active label equals the helper, one of k+1 omissions hits.
    # Use k=2. Exhaust exceptional sets, helper choices and row reuse.
    count = 0
    for exc in product(range(-1,3),repeat=3):
        if -1 not in exc:
            continue
        for helper in product(range(3),repeat=3):
            if any(x>=0 and x!=y for x,y in zip(exc,helper)):
                continue
            for rows in product(range(3),repeat=3):
                queried = [helper[r] if helper[r]!=c else (c+1)%3 for c,r in enumerate(rows)]
                assert any(exc[r] in (-1,probe) for r,probe in zip(rows,queried))
                count += 1
    return count


def lower():
    # An active bank with one activated copy and several partial copies.
    # Use the last admissible exception outside every earlier column probe.
    count = 0
    for activated in range(5):
        for prior in product(range(5),repeat=4):
            partial = dict(zip((c for c in range(5) if c!=activated),prior))
            if any(missing == probed for missing,probed in partial.items()):
                continue
            unseen = next(c for c in range(5) if c not in prior)
            mandatory = {0:activated,1:unseen}
            for c in range(5):
                r = 0 if c==activated else 1
                touched = set(range(5))-{c} if r==0 else {partial[c]}
                assert mandatory[r] not in touched
            count += 1
    return count


def costs():
    for p in range(3,33):
        for b in (1,p):
            k = 1 << p
            R,C,L,U = k**9,k**18,13*p+k*(1+27*p),k**7
            D,T = 9*b*L,k*k*L
            assert L < k**4 and D < U and R*U < C
            assert T+k*k+1 < R and T < U and T < k**12-2
            assert 2*(U+4*L).bit_length() < L
            assert b*(5*L+4*L) <= D and b*4*L <= U


if __name__ == "__main__":
    delayed_words()
    costs()
    print("DT162 delay, parameters, omission plans, recovery, partial-copy completions:",
          omit(), recovery(), lower())

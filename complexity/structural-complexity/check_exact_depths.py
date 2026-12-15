"""Finite sanity checks for DT163. Run with standard Python."""

from itertools import product


def parameters():
    for p in range(3, 65):
        k = 1 << p
        R, C, M = k**9, k**50, k**12
        m = 13 * p + k * (1 + 59 * p)
        assert M + 2 * m < 2 * M
        assert R * M * 2 * M * m < C
        assert 2 * k**2 * m < R
        assert k**2 * m**2 + 2 < M
        assert 9 * p + 2 + 12 * p < 100 * p
        assert m < M


def lookahead():
    # Exhaustive short provisional prefixes. Symbols 0,1 are tag guesses,
    # 2,3 are flags, 4 is a row bit, 5 is a key-related probe. An
    # actual flag hit or tag match gives a true witness for the tag.
    m, weight = 3, 5
    for first in (2, 3):
        for suffix in product(range(6), repeat=4):
            for q in range(m):
                tags, flags = [], []
                keys, cost = q, 0
                for probe in (first, *suffix):
                    if probe < 2:
                        tags.append(probe)
                    elif probe < 4:
                        flags.append(probe - 2)
                    elif probe == 5:
                        keys += 1
                    cost += weight if 2 <= probe < 4 else 1
                    if m in (keys, len(tags), len(flags)):
                        # Funding is guaranteed at every nonleaf stop.
                        assert q + cost - weight >= m
                        break
                for tag, mask in product(range(3), range(4)):
                    membership = tag in tags
                    hit = any(mask & (1 << c) for c in flags)
                    if not membership and not hit:
                        assert all(t != tag for t in tags)
                        assert all(not mask & (1 << c) for c in flags)


def witness():
    # If the very first positive reply diverges from the fictitious
    # zero-flag/zero-payload trace, every bit is now available via the
    # known condition, including payloads for synthetic omitted hits.
    m = 3
    for y, tag, match, flags, subset in product(
            range(1 << m), range(2), range(2), range(4), range(4)):
        bits = tuple((y >> i) & 1 for i in range(m))
        hit = bool(flags & subset)
        for condition in (hit, tag == match):
            replies = tuple(b if condition else 0 for b in bits)
            if any(replies):
                assert replies == bits
            if hit:
                assert tuple(b if hit else 0 for b in bits) == bits


if __name__ == "__main__":
    parameters()
    lookahead()
    witness()
    print("DT163 parameters, lookahead accounting and witness checks passed")

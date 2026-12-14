"""FC57 / FC60. Recover pair scores with only a bound on weighted degree."""
from functools import cache

from count_decoder import colors, edge, parts, weigh


def compatible_batches(left, right, score):
    """Partition left so that singleton scores against right add exactly."""
    alpha = {a: score(right | {a}) for a in left}
    batches = []
    for a in sorted(left):
        if not alpha[a]:
            continue
        for group in batches:
            if score(group | {a} | right) == sum(alpha[x] for x in group) + alpha[a]:
                group.add(a)
                break
        else:
            batches.append({a})
    return alpha, batches


def locate_conflicts(group, right, score, alpha, code):
    """Return exactly the sources that undercount their edges into right."""
    bad = set()
    tests = [(label, parts(right, label)) for label in code]

    def gain(s, blocks):
        return sum(score(set(s) | b) for b in blocks) - sum(alpha[a] for a in s)

    def find(s, blocks):
        if len(s) == 1:
            bad.update(s)
            return
        split = len(s)//2
        for child in (s[:split], s[split:]):
            if gain(child, blocks) > 0:
                find(child, blocks)

    while True:
        best, plan = 0, []
        for label, blocks in tests:
            cells = [(s, gain(s, blocks)) for s in parts(group-bad, label)]
            value = sum(x for _, x in cells)
            if value > best:
                best = value
                plan = [(sorted(s), blocks) for s, x in cells if x > 0]
        if not plan:
            return bad
        for s, blocks in plan:
            find(s, blocks)


def learn_scores(n, d, oracle, *, fallback=True):
    """Names are 0,...,n-1. Query the score of a frozenset of names.

    Return a map (smaller name, larger name) -> positive pair score.
    d bounds the sum of incident pair scores at each name. See hidden-degrees.md.
    Disable fallback to exercise the full partition and detection proof on
    small examples, where direct search in independent classes may be cheaper.
    """
    assert n >= 8 and d >= 1
    size_cap = n//4

    class BudgetReached(Exception):
        pass

    limit = n*n.bit_length() if fallback else None
    calls = 0

    @cache
    def read(s):
        nonlocal calls
        if len(s) < 2:
            return 0
        assert len(s) <= n-4
        if limit is not None and calls >= limit:
            raise BudgetReached
        calls += 1
        return oracle(s)

    def score(s):
        return read(frozenset(s))

    def certify(classes, code):
        bad, work = set(), []
        for a in classes:
            for b in classes:
                if a is b:
                    continue
                alpha, batches = compatible_batches(a, b, score)
                for batch in batches:
                    bad |= locate_conflicts(batch, b, score, alpha, code)
                    work.append((batch, b))
        return bad, work

    def independent(names):
        classes = []
        for x in sorted(names):
            for group in classes:
                if len(group) < size_cap and not score(group | {x}):
                    group.add(x)
                    break
            else:
                classes.append({x})
        return classes

    def direct():
        answer = {}

        def locate(a, pool):
            w = score({a, *pool})
            if not w:
                return
            if len(pool) == 1:
                answer[edge(a, pool[0])] = w
                return
            j = len(pool)//2
            locate(a, pool[:j])
            locate(a, pool[j:])

        classes = independent(range(n))
        for i, source in enumerate(classes):
            for target in classes[:i]:
                for a in sorted(source):
                    locate(a, sorted(target))
        return answer

    def decode():
        left = set(range(n))
        answer = {}
        while left:
            m = len(left)
            code = colors(sorted(left), d)
            classes = independent(left)
            # The direct partition often works already. Otherwise maximize W.
            bad, work = certify(classes, code)
            if 2*len(bad) > m:
                def weight(groups):
                    return sum(score(a | b) for i, a in enumerate(groups) for b in groups[:i])

                candidates = ([p for a in classes for p in parts(a, label)] for label in code)
                chosen = max(candidates, key=weight)
                bad, work = certify(chosen, code)
            assert 2*len(bad) <= m

            for batch, target in work:
                good = batch-bad
                if not good:
                    continue
                # Every subrectangle of good x target has its full additive score.
                pools = {frozenset(p) for label in code for p in parts(good, label)}
                possible = {b: good.copy() for b in target}
                for pool in sorted(pools, key=sorted):
                    values = weigh(sorted(target), d, lambda y: score(pool | y))
                    for b, value in values.items():
                        if not value:
                            possible[b].difference_update(pool)
                for b, neighbors in possible.items():
                    for a in neighbors:
                        weight = score({a, b})
                        assert weight > 0
                        answer[edge(a, b)] = weight
            left = bad
        return answer

    try:
        return decode()
    except BudgetReached:
        # The direct procedure costs O_d(n log n). If we get here the
        # main procedure would already spend n ceil(log2(n+1)) queries.
        limit = None
        return direct()

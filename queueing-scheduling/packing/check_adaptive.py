"""Small exact checks of the finite planning and hidden-decode execution steps."""

from fractions import Fraction
from functools import cache
from itertools import product


def make_planner(token_cap, request_cap, duration):
    @cache
    def plan(prompts, placeholders):
        """Return optimal planned time and the first (prompt widths, decode count)."""
        if not any(prompts) and placeholders == 0:
            return 0, None
        best = None
        for widths in product(*(range(min(p, token_cap) + 1) for p in prompts)):
            tokens = sum(widths)
            used = sum(w > 0 for w in widths)
            for decodes in range(min(placeholders, request_cap - used, token_cap - tokens) + 1):
                if tokens + decodes == 0:
                    continue
                after = tuple(p - w for p, w in zip(prompts, widths))
                tail, _ = plan(after, placeholders - decodes)
                candidate = duration(tokens + decodes) + tail, (widths, decodes)
                if best is None or candidate < best:
                    best = candidate
        assert best is not None
        return best

    return plan


def run_pair(plan, prompts, guess, old_jobs, next_token, duration, token_cap, request_cap):
    """next_token(job_id) reveals only whether the job finished on this operation."""
    elapsed = 0
    active = list(old_jobs)
    while any(prompts) or guess:
        _, (widths, wanted) = plan(prompts, guess)
        selected = active[:wanted]
        tokens = sum(widths) + len(selected)
        assert len(selected) + sum(w > 0 for w in widths) <= request_cap
        assert tokens <= token_cap and all(w <= p for w, p in zip(widths, prompts))
        if tokens:
            elapsed += duration(tokens)
        completed = {job for job in selected if next_token(job)}
        active = [job for job in active if job not in completed]
        guess -= wanted
        prompts = tuple(p - w for p, w in zip(prompts, widths))

    repairs = 0
    for job in active:
        while True:
            elapsed += duration(1)
            repairs += 1
            if next_token(job):
                break
    return elapsed, repairs


def check_blocks():
    token_cap, request_cap = 4, 2

    def duration(b):
        return 1 + (b + 1) // 2

    plan = make_planner(token_cap, request_cap, duration)
    trials = 0
    for prompts in product(range(1, 5), repeat=2):
        for guess in range(2, 9):
            planned, _ = plan(prompts, guess)
            for lengths in product(range(1, 5), repeat=2):
                remaining = list(lengths)

                def next_token(job):
                    assert remaining[job] > 0
                    remaining[job] -= 1
                    return remaining[job] == 0

                elapsed, repairs = run_pair(plan, prompts, guess, range(len(lengths)),
                                            next_token, duration, token_cap, request_cap)
                assert not any(remaining)
                assert elapsed <= planned + repairs * duration(1)
                assert repairs <= max(0, sum(lengths) - guess) + (request_cap - 1) * max(lengths)
                trials += 1
    return trials


def check_memory():
    for k in range(2, 41):
        memory = 3 * k
        rare = Fraction(1, memory - 2)
        avg_output = (1 - rare) + rare * (memory - 1)
        avg_charge = (1 - rare) * 2 + rare * memory * (memory - 1)
        assert avg_output == 2 and avg_charge == memory + 3
        upper = memory / avg_charge
        fixed = Fraction(k, 6)
        assert fixed / upper == Fraction(memory + 3, 18)
        if memory == 24:
            assert fixed == Fraction(4, 3) and upper == Fraction(8, 9)
            print(f"Cache of {memory} tokens: fixed-output capacity {fixed}, mixed-output upper bound {upper}")


if __name__ == "__main__":
    print(f"Checked {check_blocks()} block plans against hidden decode outcomes.")
    check_memory()

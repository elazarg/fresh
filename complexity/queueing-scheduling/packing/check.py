"""Exact certificates for the two-request, eight-token batching example."""

from fractions import Fraction


def batch_time(token_count):
    assert 1 <= token_count <= 8
    return 1 + (token_count + 3) // 4


def token_rate(prefill_tokens, decode_tokens):
    duration = batch_time(prefill_tokens + decode_tokens)
    return Fraction(prefill_tokens, duration), Fraction(decode_tokens, duration)


def check_hull():
    a, c, d = token_rate(8, 0), token_rate(3, 1), token_rate(0, 2)
    weights = [Fraction(n, 25) for n in (3, 7, 15)]
    assert all(w > 0 for w in weights) and sum(weights) == 1
    area_twice = (c[0]-a[0])*(d[1]-a[1]) - (d[0]-a[0])*(c[1]-a[1])
    assert area_twice != 0
    point = tuple(sum(w*p[i] for w, p in zip(weights, [a, c, d])) for i in (0, 1))
    assert point == (Fraction(37, 50), Fraction(37, 50))
    return point


def cohort_schedule(size):
    for current in range(size):
        predecessor_decode = [(current-1, 0, 1)] if current else []
        yield [(current, 3, 0), *predecessor_decode]
        yield [(current, 0, 1), *predecessor_decode]
    yield [(size-1, 0, 1)]
    yield [(size-1, 0, 1)]


def verify_schedule(size):
    prompt_left = [3] * size
    decode_left = [3] * size
    elapsed = 0
    for batch in cohort_schedule(size):
        assert 1 <= len(batch) <= 2
        assert len({job for job, _, _ in batch}) == len(batch)
        tokens = 0
        for job, prompt, decode in batch:
            assert 0 <= job < size
            assert 0 <= prompt <= prompt_left[job]
            assert 0 <= decode <= min(1, decode_left[job])
            assert not (decode and prompt_left[job])
            assert prompt + decode > 0
            prompt_left[job] -= prompt
            decode_left[job] -= decode
            tokens += prompt + decode
        elapsed += batch_time(tokens)
    assert not any(prompt_left) and not any(decode_left)
    assert elapsed == 4*size+4
    return elapsed


if __name__ == "__main__":
    point = check_hull()
    request_rate = Fraction(37, 150)
    prompt_law = [(1, Fraction(7, 8)), (17, Fraction(1, 8))]
    mean_prompt = sum(p * prob for p, prob in prompt_law)
    visit_rate = request_rate * sum(((p+7)//8 + 3) * prob for p, prob in prompt_law)
    assert mean_prompt * request_rate == point[0] and 3 * request_rate == point[1]
    assert visit_rate == Fraction(629, 600) > 1
    assert 2*point[0] == Fraction(37, 25) > 1
    elapsed = verify_schedule(100)
    assert Fraction(100, elapsed) > request_rate
    print(f"Strict interior point ({point[0]}, {point[1]})")
    print(f"Mixed prompt law requires {visit_rate} visits per slot, capacity 1")
    print(f"Fixed prompts complete 100 requests in {elapsed} slots, rate {Fraction(100, elapsed)} > {request_rate}")

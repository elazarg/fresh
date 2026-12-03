"""Compile a binary-output DFA to an optimal associative XOR–AND merge.

States are numbered from zero, the initial state. Transitions is a sequence of
letter transition tables. Matrix rows in the result are bitsets with column
zero in the least significant bit. Matrix multiplication composes summaries.
Subtract the identity (XOR on the diagonal) to use the sparse merge grammar.
"""

from collections import deque


def compile_merge(transitions, outputs):
    if not outputs or outputs[0] != 0 or any(x not in (0, 1) for x in outputs):
        raise ValueError("Expected binary outputs with zero on the empty word")
    if any(len(step) != len(outputs) or any(q < 0 or q >= len(outputs) for q in step)
           for step in transitions):
        raise ValueError("Each letter must map every state to a valid state")

    states = [0]
    reachable = {0}
    for q in states:
        for step in transitions:
            nxt = step[q]
            if nxt not in reachable:
                reachable.add(nxt)
                states.append(nxt)
    index = {q: i for i, q in enumerate(states)}
    steps = [[index[step[q]] for q in states] for step in transitions]
    out = [outputs[q] for q in states]

    def prepend_linear(col, step):
        initial = (col >> step[0]) & 1
        return sum((((col >> q) & 1) ^ initial) << i for i, q in enumerate(step))

    defects = [sum((out[nxt] ^ out[q] ^ out[step[0]]) << q
                   for q, nxt in enumerate(step)) for step in steps]

    # Basis of defect columns. Prepending a letter sends d_v to d_av
    # by adding that letter's defect to prepend_linear(d_v, step).
    basis = []
    pivots = {}

    def reduce_column(col):
        coeffs = 0
        for pivot in sorted(pivots, reverse=True):
            if col & (1 << pivot):
                j = pivots[pivot]
                col ^= basis[j]
                coeffs ^= 1 << j
        return col, coeffs

    def extend(col):
        residual, _ = reduce_column(col)
        if residual:
            pivots[residual.bit_length() - 1] = len(basis)
            basis.append(residual)

    for col in defects:
        extend(col)
    for col in basis:
        for step in steps:
            extend(prepend_linear(col, step))

    def coordinates(col):
        residual, coeffs = reduce_column(col)
        assert residual == 0
        return coeffs

    d = len(basis)
    last = 1 << (d + 1)
    matrices = []
    for step, defect in zip(steps, defects):
        top = 1 | (last * out[step[0]])
        top |= sum(((col >> step[0]) & 1) << (j + 1) for j, col in enumerate(basis))
        middle = [0] * d
        for j, col in enumerate(basis):
            images = coordinates(prepend_linear(col, step))
            for i in range(d):
                middle[i] |= ((images >> i) & 1) << (j + 1)
        right = coordinates(defect)
        for i in range(d):
            middle[i] |= last * ((right >> i) & 1)
        matrices.append((top, *middle, last))
    return d, matrices


def verify_all_words(transitions, outputs, matrices):
    """Traverse the DFA together with the reachable top rows of the compiler."""
    pending = deque([(0, 1)])
    seen = set(pending)
    while pending:
        state, row = pending.popleft()
        for step, mat in zip(transitions, matrices):
            new_row = 0
            for j, mat_row in enumerate(mat):
                if row & (1 << j):
                    new_row ^= mat_row
            new_state = step[state]
            assert new_row >> (len(mat) - 1) == outputs[new_state]
            pair = (new_state, new_row)
            if pair not in seen:
                seen.add(pair)
                pending.append(pair)
    return len(seen)


if __name__ == '__main__':
    from itertools import product

    # All two-letter, three-state DFAs with zero output on the empty word.
    count = 0
    for transition_values in product(range(3), repeat=6):
        transitions = [transition_values[:3], transition_values[3:]]
        for bits in product((0, 1), repeat=2):
            outputs = [0, *bits]
            d, matrices = compile_merge(transitions, outputs)
            assert verify_all_words(transitions, outputs, matrices) <= 3
            count += 1
    print(f'Compiled and verified all {count} three-state binary DFAs.')

    for m in range(2, 33):
        transitions = [[(q + 1) % m for q in range(m)]]
        outputs = [int(q == 1) for q in range(m)]
        d, matrices = compile_merge(transitions, outputs)
        assert d == m - (1 if m % 2 else 2)
        assert verify_all_words(transitions, outputs, matrices) == m
    print('Verified exact direct-predicate budgets through modulus 32.')

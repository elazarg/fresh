"""Independent comparisons for the fixed-cut degree dichotomy."""

from itertools import combinations, product

from cut_width import apply_columns, compile_projected_cnf, evaluate_anf, quadratic_profile


def check_quadratics():
    cases = 0
    for past_size, future_size in ((0, 2), (2, 0), (2, 2), (3, 2), (4, 1)):
        edges = list(combinations(range(past_size), 2))
        for cross in product(range(1 << future_size), repeat=past_size):
            for edge_mask in range(1 << len(edges)):
                selected = [e for i, e in enumerate(edges) if edge_mask & (1 << i)]
                edge_terms = [(1 << u) | (1 << v) for u, v in selected]
                for linear in range(1 << past_size):
                    shapes = {}
                    for x in range(1 << past_size):
                        offset = evaluate_anf(edge_terms, x) ^ ((x & linear).bit_count() % 2)
                        shapes.setdefault(apply_columns(cross, x), set()).add(offset)
                    profile = quadratic_profile(cross, selected, linear)
                    assert profile.width == sum(map(len, shapes.values()))
                    assert profile.single_offset_shapes == sum(len(v) == 1 for v in shapes.values())
                    cases += 1
    return cases


def directly_count_projections(p, w, clauses):
    def clause_true(assignment, clause):
        return any(bool(assignment & (1 << (abs(lit) - 1))) == (lit > 0) for lit in clause)

    projections = set()
    for assignment in range(1 << (p + w)):
        if all(clause_true(assignment, clause) for clause in clauses):
            projections.add(assignment % (1 << p))
    return len(projections)


def check_compiler():
    # These cases include multiple witness extensions, contradictions, an
    # empty clause, a tautology, no projected bits, and a vacuous CNF.
    cases = [
        (1, 1, [(1, 2), (-2,)]),
        (1, 1, [(1, 2)]),
        (1, 1, [(2,), (-2,)]),
        (1, 1, [(2, -2)]),
        (2, 0, [(1,), (2,)]),
        (0, 1, [(1,), (-1,)]),
        (1, 0, [()]),
        (2, 1, []),
    ]
    for p, w, clauses in cases:
        compiled = compile_projected_cnf(p, w, clauses)
        width = len({compiled.residual(h) for h in range(1 << compiled.past_bits)})
        assert compiled.projected_count_from_width(width) == directly_count_projections(p, w, clauses)
    return len(cases)


def width_from_satisfied_clauses(p, w, clauses):
    """Count the attainable block patterns by their set of nonzero blocks."""
    block = 1 << (p + len(clauses).bit_length())
    total = 0
    for visible in range(1 << p):
        satisfied_masks = []
        for witness in range(1 << w):
            assignment = visible | (witness << p)
            mask = 0
            for i, clause in enumerate(clauses):
                if any(bool(assignment & (1 << (abs(lit) - 1))) == (lit > 0)
                       for lit in clause):
                    mask |= 1 << i
            satisfied_masks.append(mask)
        total += sum(
            (block - 1) ** nonzero.bit_count()
            for nonzero in range(1 << len(clauses))
            if any(nonzero & ~mask == 0 for mask in satisfied_masks)
        )
    return total


def check_rounded_thresholds():
    p, w = 2, 1
    clauses_to_test = [
        [(1, 3), (-3,)], [(1,), (2,)], [(3,), (-3,)], [(1, -1)],
        [(1, 2), (3,)], [(1, 3), (2, -3)],
    ]
    count = 0
    for original in clauses_to_test:
        solutions = directly_count_projections(p, w, original)
        for threshold in range(1, (1 << p) + 1):
            # For this tiny test express the comparator using forbidden values.
            # In the proof a binary comparison circuit is used for large p.
            selector = p + 1
            padded = [
                [selector] + [lit if abs(lit) <= p else lit + (1 if lit > 0 else -1)
                              for lit in clause]
                for clause in original
            ]
            for forbidden in range((1 << p) - threshold, 1 << p):
                padded.append([-selector] + [
                    -(i + 1) if forbidden & (1 << i) else i + 1 for i in range(p)
                ])
            exponent = (p + 1 + len(padded).bit_length()) * len(padded)
            width = width_from_satisfied_clauses(p + 1, w, padded)
            bits = (width - 1).bit_length()
            assert (bits > exponent + p) == (solutions >= threshold)
            count += 1
    return count


def stream_widths(monomials, order):
    """Successively restrict the ANF, identifying equal actual remaining functions."""
    rows = {frozenset(monomials)}
    widths = [1]
    for variable in order:
        bit = 1 << variable
        following = set()
        for row in rows:
            zero = frozenset(t for t in row if not t & bit)
            switched = frozenset(t ^ bit for t in row if t & bit)
            following.update([zero, zero ^ switched])
        rows = following
        widths.append(len(rows))
    return widths


def check_peak_embedding():
    n = 3
    order = list(range(n))
    k = n + 1
    u = list(range(n, n + k))
    v = list(range(n + k, n + 2 * k))
    pairs = {(1 << a) | (1 << b) for a, b in zip(u, v)}
    count = 0
    for polynomial_code in range(1 << (1 << n)):
        terms = {term for term in range(1 << n) if polynomial_code & (1 << term)}
        original = stream_widths(terms, order)
        for cut, width in enumerate(original):
            padded_order = order[:cut] + u + v + order[cut:]
            actual = stream_widths(terms | pairs, padded_order)
            assert max(actual) == (1 << k) * width
            count += 1
    return count


if __name__ == "__main__":
    print(f"Compared {check_quadratics():,} quadratic profiles with direct enumeration.")
    print(f"Checked cubic width recovery on {check_compiler()} explicit compiled formulas.")
    print(f"Checked {check_rounded_thresholds()} projected-count comparisons using rounded bits.")
    print(f"Verified {check_peak_embedding():,} cuts embedded into whole streams.")

"""Exact fixed-cut profiles of quadratic Boolean functions and a cubic compiler.

All masks use bit 0 for the first variable. A suffix-linear function is
specified by its vector of coefficient polynomials in the past variables.
"""

from dataclasses import dataclass


def image_and_kernel(columns):
    """Return image pivots and a kernel basis for a linear map over F_2."""
    pivots = {}
    kernel = []
    for index, column in enumerate(columns):
        value = column
        witness = 1 << index
        while value:
            lead = value.bit_length() - 1
            if lead not in pivots:
                pivots[lead] = (value, witness)
                break
            old_value, old_witness = pivots[lead]
            value ^= old_value
            witness ^= old_witness
        else:
            kernel.append(witness)
    return {lead: value for lead, (value, _) in pivots.items()}, kernel


def belongs(vector, pivots):
    while vector:
        lead = vector.bit_length() - 1
        if lead not in pivots:
            return False
        vector ^= pivots[lead]
    return True


def apply_columns(columns, mask):
    result = 0
    while mask:
        bit = mask & -mask
        result ^= columns[bit.bit_length() - 1]
        mask ^= bit
    return result


def evaluate_anf(monomials, assignment):
    """Evaluate a sum of squarefree monomials modulo two."""
    return sum((assignment & term) == term for term in monomials) % 2


@dataclass(frozen=True)
class QuadraticProfile:
    cut_rank: int
    single_offset_shapes: int

    @property
    def width(self):
        return 2 * (1 << self.cut_rank) - self.single_offset_shapes

    @property
    def bits(self):
        return (self.width - 1).bit_length()


def quadratic_profile(cross_columns, past_edges=(), linear_mask=0):
    """Profile a cut given each past variable's suffix-linear contribution.

    past_edges lists the distinct quadratic terms as pairs of past indices.
    linear_mask is the coefficient vector of the linear terms in the past.
    An arbitrary function of the suffix alone leaves this profile invariant.
    """
    size = len(cross_columns)
    if linear_mask < 0 or linear_mask >> size or any(c < 0 for c in cross_columns):
        raise ValueError("Invalid variable mask")
    adjacency = [0] * size
    monomials = [1 << i for i in range(size) if linear_mask & (1 << i)]
    for i, j in past_edges:
        if not (0 <= i < j < size):
            raise ValueError("Supply terms with indices 0 <= i < j < number of past bits")
        adjacency[i] ^= 1 << j
        adjacency[j] ^= 1 << i
        monomials.append((1 << i) | (1 << j))

    shape_image, kernel = image_and_kernel(cross_columns)
    rank = len(shape_image)
    polar_columns = [
        sum(((neighbors & k).bit_count() % 2) << j for j, k in enumerate(kernel))
        for neighbors in adjacency
    ]
    if any(apply_columns(polar_columns, k) for k in kernel):
        return QuadraticProfile(rank, 0)

    offset = sum(evaluate_anf(monomials, k) << j for j, k in enumerate(kernel))
    polar_image, _ = image_and_kernel(polar_columns)
    if not belongs(offset, polar_image):
        return QuadraticProfile(rank, 0)
    return QuadraticProfile(rank, 1 << (rank - len(polar_image)))


@dataclass(frozen=True)
class SuffixLinearPolynomial:
    """F(h,y) = sum_j coefficient_j(h) y_j over F_2."""
    past_bits: int
    coefficients: tuple
    block_exponent: int

    def residual(self, past):
        return sum(evaluate_anf(terms, past) << j for j, terms in enumerate(self.coefficients))

    def projected_count_from_width(self, width):
        return width >> self.block_exponent


def compile_projected_cnf(projected_bits, witness_bits, clauses):
    """Compile projected model counting to one exact cubic cut width.

    Literals are signed 1-based indices, with projected variables first.
    Returns explicit coefficient polynomials. The compiler itself never
    evaluates the exponential truth table.
    """
    if projected_bits < 0 or witness_bits < 0:
        raise ValueError("Variable counts must be nonnegative")
    clauses = [tuple(clause) for clause in clauses]
    inputs = projected_bits + witness_bits
    if any(lit == 0 or abs(lit) > inputs for clause in clauses for lit in clause):
        raise ValueError("Unknown literal")
    block_length = projected_bits + len(clauses).bit_length() if clauses else 0
    coefficients = [(1 << i,) for i in range(projected_bits)]
    next_variable = inputs
    for clause in clauses:
        for _ in range(block_length):
            terms = []
            for literal in clause:
                switch = 1 << next_variable
                next_variable += 1
                variable = 1 << (abs(literal) - 1)
                terms.append(switch | variable)
                if literal < 0:
                    terms.append(switch)
            coefficients.append(tuple(terms))
    return SuffixLinearPolynomial(next_variable, tuple(coefficients), block_length * len(clauses))

# Two deductions about growing parameters

Status: proved deductions, not claims of literature priority. The first is conditional on the stated uniform ETH-refutation theorem. The second is an elementary theorem about the recurrence model in the user's notes, not an algorithm for a concrete computational problem.

## 1. Superconstant clause width is already covered

The Anthropic statement gives a single deterministic exact counter with one absolute constant C for every clause width k:

    T(n,k) <= 2^{C k^2 n log log n / sqrt(log n)}

for its specified duplicate-free encoding (and an additional clause-count bound). Reading and normalizing another reasonable explicit input encoding contributes polynomial input time.

Source: https://github.com/anthropics/formal-math/blob/main/eth/MainResults.lean . This is a reading of the theorem statement; the underlying proof has not been reverified here. That source file defines the main claims and explicitly contains no proof of them.

Put

    R(n) = (log n)^(1/4) / sqrt(log log n).

Then the exponent divided by n is at most C (k/R(n))^2. Consequently, for every width function k(n)=o(R(n)), this is a 2^{o(n)} exact counting algorithm. This covers growing width; it does not cover arbitrary CNF width or settle SETH/OV consequences beyond what reductions actually imply.

For example, k(n)=floor((log n)^beta) with fixed 0 <= beta < 1/4 gives

    T(n,k(n)) <= 2^{O(n log log n / (log n)^(1/2-2 beta))}.

The expression at beta=1/4 is not subexponential by this bound: the extra log log n matters. At the boundary one needs a further divisor tending to infinity in k/R(n).

### Boolean constraint satisfaction

The same conclusion holds for exact counting of explicitly tabulated Boolean constraints of arity at most k. Replace a constraint R on r<=k distinct variables by one width-r clause for each forbidden assignment. The clause for a forbidden assignment a contains x_i when a_i=0 and not-x_i when a_i=1. Its only falsifying assignment is a. No new variables are introduced, and the satisfying assignments are preserved bijectively.

The conversion takes polynomial time in the explicit table input length L, after which repeated clauses can be removed. Thus

    time <= L^{O(1)} + 2^{O(k^2 n log log n / sqrt(log n))}.

For k=o(R(n)) this is L^{O(1)}+2^{o(n)}. This is an immediate corollary, not a new mechanism. Succinctly represented constraint tables require a separate access-cost analysis.

## 2. Exact criterion for a polynomial saving with varying gains

Fix a>1, N0>1, and b>0. Let sizes be N_t=N0^(a^t). Suppose the logarithmic gain at level j is b times the product g_1 ... g_j, where 0<g_j<=a. Define the cumulative multiplicative saving

    S_t = exp(-b sum_{j=0}^t product_{i=1}^j g_i),

with the empty product equal to 1. This explicitly specifies which quantity is a gain; a saving in an exponential runtime's rate is a different interpretation and must be labeled separately.

Let q_j=product_{i=1}^j(g_i/a). Since q_j is decreasing and bounded below by zero, it converges to q_infty. Then

    lim [-log S_t / log N_t]
      = [b/log N0] [a/(a-1)] q_infty.

**Proof.** Divide the cumulative logarithmic gain by a^t log N0. The resulting sum is

    [b/log N0] sum_{h=0}^t a^(-h) q_(t-h).

For each fixed h, q_(t-h) tends to q_infty; every term is bounded by a^(-h), and that geometric series is summable. Splitting into a finite initial segment and a uniformly small tail proves the displayed limit.

The limiting exponent is strictly positive if and only if

    sum_j [1-g_j/a] < infinity.

Indeed, the infinite product of the positive ratios g_j/a is positive exactly when the sum of their negative logarithms is finite. For ratios tending to one, negative log and one minus the ratio are bounded by constant multiples of each other; otherwise both relevant series diverge.

### Two exact examples

1. g_j=a*j/(j+1). Every g_j is below a and increases to a, but q_j=1/(j+1). The cumulative saving is N_t^{-Theta(1/t)}, equivalently N_t^{-Theta(1/log log N_t)}. It never yields a fixed positive exponent asymptotically.

2. g_j=a*[1-1/(j+1)^2]. Again every g_j<a, but

       q_j = (j+2)/(2(j+1)) -> 1/2.

   The saving is N_t^{-c+o(1)} for c=ba/[2(a-1)log N0]>0.

Thus the user's constant-g table has a precise extension: approaching the critical growth factor from below may or may not produce a polynomial saving. The summability of the relative shortfall is decisive. This is a theorem about the model only; no real algorithm with these gains has been constructed.

## Verification

Run `python3 check.py`. It checks both telescoping products using exact rational arithmetic, verifies the normalized exponent numerically without constructing enormous N_t, and exhaustively checks the Boolean-constraint-to-CNF conversion for all predicates of arity at most three.

# N10 pilot: a longer witness and a ranked cut bound

Write a pair of lists as $A_i,B_i$, and call it hollow when its
trace difference vanishes on all proper ordered subwords and is
nonzero on the full word. The following results leave a gap
between linear and quadratic length.

## A real witness of length \(2d-1\)

For any $d\ge2$, put
$$
X=\sum_{i=1}^{d-1}E_{i,i+1},\qquad
\Delta=E_{d-1,1}-E_{d,2},\qquad Y=E_{d,1}.
$$
Use the list
$$
(\Delta,\underbrace{X,\dots,X}_{d-2},Y,
 \underbrace{X,\dots,X}_{d-1})
$$
and replace only $\Delta$ by zero in the comparison list.
A subword omitting $\Delta$ agrees automatically. If it uses
$\Delta$ but omits $Y$, only exactly $d-2$ copies of $X$ could
give a diagonal contribution; at that count the two terms
in $\Delta$ cancel in trace. If it uses both special factors,
diagonal offset shows it needs all $2d-3$ copies of $X$:
$X$ raises the column index offset by one per copy, while
$\Delta,Y$ lower it by $d-2,d-1$. On the full word the product
is $-E_{d,d}$, so the difference is nonzero.

There is also a real length-six example in dimension three.
Take $A=\mathrm{diag}(1,2,3)$ and a three-cycle permutation
matrix $B$. Compare the word $(A,A,B,A,B,B)$ to its positionwise
transpose. One or two selected $B$ factors always give trace
zero, and zero selected $B$ factors agrees. With all three $B$
factors, the selected $A$ factors determine their exponents
in the three cyclic gaps. When fewer than three $A$ factors
are selected, reversing cyclic orientation preserves the
exponent pattern up to rotation. On the full word the pattern
is $(2,1,0)$, and the two cyclic sums differ by a nonzero
Vandermonde product.

## A boundary-rank upper bound

Choose any contiguous cyclic block of $k$ positions, and write
its ordered products as $C$ and $D$ in the two lists. Rotate
the lists so that this block is at the end. Factoring its
products as $C=UV$ and $D=\widetilde U\widetilde V$, with
inner dimensions $r_C,r_D$, turns the remaining word into a
paired matrix-coefficient problem. In particular the states
$$
(VA_1\cdots A_j,\ \widetilde V B_1\cdots B_j),
\qquad 0\le j\le n-k,
$$
lie in a space of dimension $d(r_C+r_D)$. They are linearly
independent. In a relation ending at index $j$, multiply by
the remaining suffix and pair with $U,\widetilde U$ using
the trace difference. Only its last term retains every
position. Thus
$$
n-k+1\le d(r_C+r_D).
$$

Simultaneously replacing one position's two matrices by
$A_i-\lambda I$ and $B_i-\lambda I$ preserves hollowness and
the full difference by multilinearity. For $n\ge2$ work over
the complex numbers if needed, choose $\lambda$ to make the
first matrix at a chosen position singular, and make the
second matrix at the next position singular by another common
shift. Their adjacent two-position block has both product ranks
at most $d-1$, giving the general bound
$$
n\le 2d^2-2d+1.
$$
This applies to real input because the proof can extend scalars
without changing the trace equalities. For a low-rank boundary
the same result gives linear bounds, e.g. $n\le d$ if the lists
only differ at one rank-one discrepancy: replace that position's
two matrices by their difference and zero.

## Two subcases with exact linear bounds

For $d=2$ the longest hollow pair has length three. For $n>3$
use the common trace at each position to subtract half that
trace times the identity from both factors. All factors are
then traceless. For any traceless $2\times2$ matrices,
$$
ABC=\tfrac12\big(\operatorname{tr}(AB)C-
 \operatorname{tr}(AC)B+\operatorname{tr}(BC)A+
 \operatorname{tr}(ABC)I\big).
$$
Indeed polarization of Cayley–Hamilton gives
$AB+BA=\operatorname{tr}(AB)I$, which evaluates $ABC+CBA$.
The adjugate of $ABC$ is $-CBA$, so the adjugate formula
evaluates $ABC-CBA$. Replacing the first three positions by
the identity above then taking the full trace expresses it
using only proper ordered traces. The length-three witness
attains equality.

If \(A_i\) are entrywise nonnegative and \(B_i\) differ only by
entrywise sign changes, then \(n\le d\), with equality attained
by a simple directed cycle of matrix units with one sign flip.
For each subword, the trace difference sums nonnegative
contributions from negative signed closed walks. A negative
walk at full length cannot revisit a vertex other than its
closing return. Otherwise split at the repeated vertex into
two nonempty proper cyclic subwalks; one has negative sign.
That produces a nonzero proper trace difference. Thus an
improvement beyond \(d\) needs cancellation beyond this
nonnegative-versus-sign model.

## Relation to standard bounds

The standard matrix-algebra length and simultaneous-conjugation
separation questions permit arbitrary orders and repetition of
generators. An equality on all short words in that stronger
experiment gives hollow witnesses from any shortest distinguishing
word. In the other direction a short algebra basis word can
reorder or repeat positions, so those bounds do not directly
control this deletion-only experiment. Related primary work:
[Shitov on matrix-algebra length](https://arxiv.org/abs/1807.09310) ·
[Derksen and Makam on orbit-closure separation](https://arxiv.org/abs/1801.02043).
The targeted check did not settle priority for the ordered bounds
or whether superlinear real hollow pairs exist.

Run `python3 -B /tmp/math-call06-LQZ9TYzD/pilot_trace_check.py`
to verify every subword of both concrete examples through dimension six.

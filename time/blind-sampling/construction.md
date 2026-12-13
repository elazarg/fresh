# Prescribing blind clocks and the first visible order

**BS3.** Given $m$ positive real periods $T_j$ and any $b\ge2$, a
stationary finite continuous-time chain with one deterministic binary
sensor can have exactly

$$
                \bigcup_{j=1}^m T_j\mathbb N_{>0}
$$

as its blind steps. On every other regular clock the first difference
from time reversal uses exactly $b+1$ readings, allowing skipped ticks.
Every subset of at most $b$ readings at arbitrary real times has the
same law in either direction. The generator is real normal with uniform
stationarity, strictly positive off-diagonal rates, and dimension at
most $16b\,2^{m/b}$. See [the converse and lower bound](classification.md).

The construction arranges $b$ orthogonal spaces in a line between two
components of the measured sign. Waiting evolves a vector within each
space. A reading moves it between spaces. Reversing time changes the
sign of a passage through the whole line. A blind clock blocks at least
one passage, at every multiple of its tick.

## 1. The spaces for waiting

Space $j$ has perpendicular unit vectors $p_j,q_j$, real normal generator
$C_j$, and transfer
$g_j(t)=p_j^\top e^{tC_j}q_j$. We need a reflection in the following
broad sense. It is an orthogonal map fixing $p_j$, sending $q_j$ to
$\epsilon_j q_j$, and conjugating every $e^{tC_j}$ to its transpose.
In particular the reverse transfer is $\epsilon_j g_j(t)$.
We will have $\prod_j\epsilon_j=-1$.

For $m>0$ distribute the periods as evenly as possible over the $b$
spaces. Within one space take the tensor product of the following
evolutions, with $p_j,q_j$ the respective tensor products of endpoints.
The generator is the sum acting on individual tensor factors. The
transfer and reflection signs multiply.

* **Ordinary period $T$.** Take
  $R(\pi t/T)$, where $R(\theta)$ has first row
  $(\cos\theta,\sin\theta)$ and second row $(-\sin\theta,\cos\theta)$.
  Endpoints are the two coordinate vectors. The transfer is
  $\sin(\pi t/T)$. Negating the second coordinate gives sign $-1$.
* **One modified period if $m$ is even.** Replace one ordinary factor
  by $1\oplus R(2\pi t/T)$ on coordinates $e_0,e_1,e_2$. Use
  $(e_0+e_1)/\sqrt2,(e_0-e_1)/\sqrt2$ as endpoints. Negating $e_2$
  gives sign $+1$. The transfer is $(1-\cos(2\pi t/T))/2$.
* **Space with no assigned period.** Use the exponential of
  $t\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ with
  coordinate endpoints. The identity gives sign $+1$ and the transfer
  $\sinh t$ never vanishes for $t>0$.

At multiples of an assigned period its factor is scalar. In that
factor we may therefore change the reflection sign while still
conjugating all the sampled evolutions to their transposes. Use the
identity for an ordinary factor or an orthogonal reflection negating
just the second endpoint for the modified factor.

For the empty list $m=0$, use the empty-space rule except in the first
space. There take
$R(t)\oplus e^{-t}R(\sqrt2\,t)$, with endpoints the normalized sums of
the first and the second coordinates of the two planes respectively.
Reflect both second coordinates, giving sign $-1$. The transfer
$(\sin t+e^{-t}\sin(\sqrt2\,t))/2$ is never identically zero along
any positive-step grid. The two decay rates separate the sequences,
and the two sines cannot both vanish on the grid.

Finally subtract $10j I$ from each $C_j$, multiplying the corresponding
transfer by $e^{-10jt}$. Thus exponents in different spaces have disjoint
real parts, even with the extra real exponent shifts above. For any
step outside the specified union, each transfer sequence
$n\mapsto g_j(n\Delta)$ is nonzero as a sequence. The first and last
are linearly independent by their disjoint exponential bases, as proved
in the [classification](classification.md). This separation prevents
an extra blind step caused by a cancellation between two directions.

## 2. Realizing a single binary sensor

Adjoin orthogonal unit vectors $u,w$ to the direct sum of the spaces.
Write

$$
f=(p_1+q_b)/\sqrt2,\qquad v=(p_1-q_b)/\sqrt2.
$$

Define a symmetric involution $F$ by swapping the following pairs:

$$
 (u,f),\qquad(v,w),\qquad(q_j,p_{j+1})\quad(1\le j<b).
$$

On all directions within a space perpendicular to its endpoints use
$+I$. Add the same number of unused dimensions with $F=-I$ so the
two eigenspaces have equal size. Extend $C=\bigoplus C_j$ by zero
on $u,w$ and unused dimensions. If $d_j$ are the space dimensions,

$$
                    N=2+2b+2\sum_j(d_j-2).
$$

For $m>0$ each $d_j\le 2\cdot2^{\lceil m/b\rceil}$, and for $m=0$
each is at most four. This gives the stated dimension bound. With
one ordinary period in each space and $b$ odd we need only $2b+2$ states.

In a new orthonormal basis $F$ is a diagonal sign matrix and
$u=\mathbf1/\sqrt N$. To see this, the projections of $u$ onto the
two eigenspaces have equal norm $1/\sqrt2$ since $Fu=f\perp u$.
Rotate each eigenspace to make the corresponding coordinates equal
and positive. In that basis take

$$
                      Q=C-\lambda(I-uu^\top).
$$

Both $Cu$ and $C^\top u$ vanish. Therefore $Q$ has row and column
sums zero. Every off-diagonal entry is $\lambda/N+C_{ij}>0$ for
$\lambda>N\|C\|_2$ using the operator norm. Larger $\lambda$ makes
the relative rate differences as small as desired. The generator is
normal since $C$ is normal and commutes with the two projections.
The readout is now an ordinary deterministic sign of a state, balanced
under the stationary uniform distribution.

## 3. Why a blind step hides every moment

At a multiple of any prescribed period, change that factor's reflection
so the product of signs becomes $+1$. On space $j$ multiply the resulting
local reflection by the product of the preceding signs. The signs acting
on $q_j$ and $p_{j+1}$ then agree. Both $p_1$ and $q_b$ are fixed.
The direct sum of these maps, extended by the identity elsewhere, fixes
$u$, commutes with $F$ and conjugates every sampled transition to its
transpose. The common damping respects this conjugacy.

Insert this orthogonal change of coordinates into the stationary moment
formula $u^\top F e^{t_1Q}F\cdots e^{t_l Q}F u$. It leaves the moment
unchanged while reversing the dynamics. This works for every length
and all sampled gaps. Hence the **entire** sign process is reversible
on that grid. The orthogonal map need not permute the hidden states.

## 4. Why the first visible experiment has the specified size

Use the original product of signs $-1$. For any $j$ the same propagation
of signs, now starting at each end with $+1$, gives an orthogonal
conjugacy fixing $u$, commuting with waiting up to transposition, and
changing $F$ only by a minus sign on the swap $q_j\leftrightarrow p_{j+1}$
for $1\le j<b$. Equivalently, in the forward moment formula reversal can
be computed by negating any one such swap. Indeed propagate consistently
through every other swap, leaving the unique mismatch there. Both end
vectors $f,v$ remain fixed.

Expand a moment by choosing at each interior reading one of these swaps
or the part of $F$ on the remaining directions. The two exterior readings
give $f$ at both ends. A term with a reversal difference must use each
swap an odd number of times, in the following precise sense. Average
over all changes of swap signs with product $+1$ in the forward formula,
and all changes with product $-1$ in the reversed formula. The same
sign propagation gives these equalities since the end signs must agree.
For product $+1$ use scalar signs on each space with no transposition.
The averages cancel all patterns except those odd at every swap.
This also works with just one swap.

There are $b-1$ swaps. Fewer than $b+1$ observations cannot use them
all. At exactly $b+1$ observations each must be used once, with no
other interior operations. Waiting preserves each space, so the only
possible orders traverse the line from one end to the other. Each
traversal has endpoint weight $1/2$, and each changes sign on reversal.
The full moment difference is therefore

$$
\boxed{\displaystyle
M_Q(t_1,\ldots,t_b)-M_{Q^\top}(t_1,\ldots,t_b)
=e^{-\lambda\sum_i t_i}
\left(\prod_{j=1}^b g_j(t_j)
      -\prod_{j=1}^b g_j(t_{b+1-j})\right).}
$$

Here $g_j$ includes its $-10j$ shift. For any step outside the blind
set, the two tensor products of sequences cannot agree. They are
nonzero simple tensors with independent first and last factors. More
explicitly, fix the other indices with nonzero factors in the first
product and vary the first gap. Equality would make the first and last
sequences proportional. Thus a distinguishing experiment exists on
every such grid, completing the proof.

[Three clocks on eight states](sharing.md) · [Checks](check.py)

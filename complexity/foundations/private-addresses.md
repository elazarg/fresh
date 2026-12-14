# Can the data custodian see the borrowed strip?

[Foundations](README.md) · [Joint summaries](noisy-return.md) · [Checks](check_noisy_return.py)

The same noisy copy is kept in another room. The same data
have to move. The reviewer keeps the entire returned strip
and a $b$-bit summary of the shifted data. Which measurements
can be used when **writing** that summary?

* In [FC78](noisy-return.md), the writer sees both the shifted
  data and the returned auxiliary strip.
* Here the writer sees just the shifted data. The reviewer
  receives the three records together later.

With fixed positive noise, fixed positive correlation and a
fixed sufficiently small distinguishing tolerance, the two
minimum circuit depths are respectively
$$
 \Theta(\min\{n,\sqrt n+2^b\}),\qquad
 \Theta(\sqrt n+b),\qquad 0\le b\le n.
$$

A logarithmic record in the first experiment can cost as much
as a linear one in the second. The difference is **when two
parts of the output can be brought together**.

## FC79 · The cost of separating the two outputs before summarizing

Use the [FC78 model](noisy-return.md#what-may-the-reviewer-keep)
with $p_0\le p\le1/2$, $p_0>0$ and $\gamma=1-2p$.
Minimize over deterministic reversible local circuits with
the exact data shift $D'=SD$ on every input. For each circuit
maximize the total variation distance between
$(A',B,Y(D'))$ and $(A,B,Y(SD))$ over all $b$-bit summaries
of the shifted data. Let the resulting optimum at depth at
most $d$ be $U_b$.

**Theorem.** For any sufficiently small fixed $\epsilon>0$,
the least depth with $U_b\le\epsilon$ is
$$
             \Theta_{p_0,\epsilon}(1+\gamma\sqrt n+\gamma^2 b),
             \qquad 0\le b\le n,\quad n\ge2.
$$
For $256\le d\le n/12$ the proof gives
$$
 U_b \le C_{p_0}\min\{1,\gamma\sqrt{n/d^2+b/d}\}.
$$
There is a matching lower bound up to constants when $b=0$
or $b\ge4d$. We do not claim this variation formula is
tight throughout the intermediate budgets. The depth statement
holds at every budget.

### What a data summary can still reveal

The no-summary lower bound of FC78 remains. To locate a
change in the central $2d$ auxiliary positions of a window
one can send the $4d$ shifted data bits in their joint inverse
light cone. These positions are specified in advance. The
later reviewer already has all of $A'$, so the inverse circuit
on that band recovers the original auxiliary inputs there.
Select a changed position whenever possible. The reference
has not been used in this selection.

With $b\ge4d$ this gives $\Theta(b/d)$ tested positions,
using at most $\lfloor n/(6d)\rfloor$ disjoint windows and
$b\le n$. The [window and noisy count bounds](noisy-return.md#a-forced-change-in-every-window)
give $U_b\ge c\min\{1,\gamma\sqrt{b/d}\}$. For sufficiently
small $\epsilon$ the two lower bounds force
$d=\Omega(\gamma\sqrt n+\gamma^2 b)$, since $b<4d$ already
implies $\gamma^2b<4d$. The bounds from FC78 apply down to
depth 64 and the same window argument works from depth one.
Depth zero cannot shift the data for $n\ge2$. Depth above
$n/12$ satisfies the claimed lower bound directly.

### Choosing a moved position using both kinds of bits

Choose a power of two $s$ in $(d/256,d/128]$, hence $s\ge2$.
Use $M=\lfloor n/(6s)\rfloor$ successive blocks of length
$6s$, appending the remainder to the last. Apply the
[permutation construction of FC78](noisy-return.md#a-deterministic-way-to-hide-which-sites-moved)
using just the first $s$ auxiliary sites of each block for
the selection tree. The other auxiliaries in the block are
unchanged at the end.

Change the control bits of that tree as follows. Put $q=s-1$.
The $q$ data bits at the different midpoints of merges form
$W$. Use $q$ other data bits $X$ in the same block. From
$2q-1$ of the unchanged auxiliary sites take a string $T$.
Compute the control bits
$$
           H_T(W,X)_i = W_i + \sum_{j=0}^{q-1}T_{i+j}X_j,
                         \qquad 0\le i<q,
$$
over the binary field. After reversing the order of $X$ this
is the [modified Toeplitz family](https://arxiv.org/pdf/1101.0064)
up to the order of the two inputs. Replacing $W$ by these
bits is its own inverse for fixed $X,T$. Hash the controls before
the selection tree and restore them immediately afterwards.
After shifting the data and rotating the selected slots,
repeat these operations around the inverse selection tree
using the shifted data positions. Thus the net action still
changes only the selected auxiliary sites.

Here the hash seed $T$ is part of the returned strip. The
reviewer sees its entire value. Its job is to prevent the
writer from knowing in advance which features of the data
will identify the selected position.

### Implementing the hash in linear depth without extra storage

Use a temporary interval of $4s$ sites starting just after
the selection area. Number that interval locally from zero.
Take $T_h$ at its site $s+h$. Choose $X$ anywhere in the
first $5s$ sites disjoint from $W$. Route data wires by
a fixed permutation of these $5s$ sites to put $W_i$ at
$2i$ and $X_j$ at $2s+1+2j$. A fixed permutation is routable
in $5s$ layers by odd-even transposition sorting on the
known destinations. Only the predetermined swaps are applied.
The other data wires serve as occupied spacers.

Perform $2s$ layers of adjacent data swaps in the temporary
interval, starting with pairs whose left endpoints are even
and alternating parities. Each $W_i$ travels right and each
$X_j$ travels left through all their meetings. At layer
$\tau=s+j-i$ counting from zero they meet with $W_i$ on
the left at site $s+i+j$, exactly the position of $T_{i+j}$.
These meetings are interior, before either particle reaches
an end. At that swap add $T_{i+j}X_j$ to $W_i$, then exchange
the two data wires. This is a reversible two-site gate.
Undo all swaps in reverse order without additions, then undo
the routing. Total hash depth is at most $14s$.

After the shift use the identical data network translated
one site to the right. Temporarily exchange the auxiliary
seed bit with its right neighbor at each needed meeting
and restore it after the gate. In a layer these extra pairs
are disjoint. The buffer at the end of the block suffices.
This translated hash costs at most $18s$. The four hashes
therefore cost at most $64s$. The two selection trees cost
at most $6s+9$ as in FC78, and the boundary swaps and
block rotations cost at most $12s+3$. Hence the circuit
fits within depth $d$.

### Why a short data summary loses the addresses

For two distinct inputs $(w,x),(w',x')$, a uniform $T$
makes the hash outputs coincide with probability at most
$2^{-q}$. If $x=x'$ the probability is zero. Otherwise
the linear map from $T$ to the output difference has full
rank. For the least nonzero coordinate of $x+x'$, the
corresponding consecutive $q$ seed positions give a
triangular minor with ones on its diagonal.

We need the following elementary form of a hashing estimate.
Let $Q$ be any distribution on the $2q$ input bits, $U$
uniform on those bits and $U'$ uniform on $q$ bits. Then
$$
 \mathbb E_T\,{\rm TV}((H_T)_*Q,U')
             \le C(1+D(Q\Vert U))/s.                       \tag{1}
$$
Divergence uses natural logarithms. Discard atoms of $Q$
heavier than $2^{-3q/2}$. Their total mass $\delta$ satisfies
$D(Q\Vert U)\ge \delta (q/2)\log 2-\log 2$ by testing
membership in the discarded set, whose uniform probability
is at most $2^{-q/2}$. On the remaining subdistribution
of mass $1-\delta$, expand the expected squared Euclidean
distance of the hashed masses from $(1-\delta)U'$ as a
collision sum. Off-diagonal pairs contribute at most the
uniform term by the preceding hash property. The diagonal
sum is at most $2^{-3q/2}$. Cauchy–Schwarz now gives expected
half the sum of absolute differences at most $2^{-q/4}/2$.
Restoring the discarded mass proves (1).

Conditional on $A'=a'$, the actual data are still uniform.
We may identify the data with the original $D$ using the
known shift. The seeds are independent uniform in the
unconditional law of $a'$ and coincide with their input
values. In each block the selected address $I_j$ is computed
from the $q$ hash bits by following the tree. Uniform control
bits select a uniform address. The returned word $a'$ and
the addresses determine the original strip by inverse slot
rotation, even when the particular control words are unknown.

Let $Z_j=(W_j,X_j)$ denote the two data words of block $j$
and let $Y=Y(SD)$. The $Z_j$ are independent uniform before
conditioning on $Y$. Write $Q_j$ for the law of $Z_j$
conditional on $Y,Z_{<j}$. Crucially, these conditional
laws are independent of the seeds. Thus by (1) and
contraction under taking the selected address,
$$
 \begin{aligned}
 \sum_j \mathbb E\,{\rm TV}
   (\mathcal L(I_j\mid A',Y,I_{<j}),{\rm Unif}[s])
 &\le \sum_j C(1+\mathbb E D(Q_j\Vert U))/s\\
 &\le C(M+b\log 2)/s .
 \end{aligned}
$$
The first step uses convexity to condition on the preceding
data words instead of just their addresses. The second is
the chain rule for information with the single summary
$Y$, which may depend on all the data jointly.

### Passing the residual dependence through the noisy copy

Keep $A',Y$ fixed. Couple the actual address sequence
sequentially to independent uniform addresses. At stage
$j$ use a maximal coupling of the actual next conditional
law given its own preceding addresses and a fresh uniform
address. The expected number of address discrepancies,
averaged also over $A',Y$, is at most $C(M+b)/s$.

In the comparison law use these independent uniform
addresses to invert the rotation, then add fresh bit noise.
One address discrepancy affects at most four coordinates of
the inverted strip, since only its own block and one neighbor
can be affected. The relative entropy between bit-noise laws
on two fixed centers at distance $h$ is
$h\gamma\log((1-p)/p)\le C_{p_0}\gamma^2 h$.
Convexity under the coupling and Pinsker's inequality thus
bound the distance to this comparison law by
$C_{p_0}\gamma\sqrt{(M+b)/s}$.

The comparison law itself has distance at most
$C_{p_0}\gamma\sqrt{M/s}$ from ideal by the no-summary
calculation of FC78. The extra summary has no effect there
because the comparison addresses are fresh given $A',Y$.
This proves the upper bound. For the depth statement take
a sufficiently large multiple of $1+\gamma\sqrt n+\gamma^2b$,
switching to the $n-1$ layer data-only shift if that multiple
exceeds $n/12$.

## FC81 · How much of the auxiliary strip must the writer inspect?

There is also a sharp interpolation at fixed noise. Let the
writer of the $b$ bits see all the data and inspect at most $r$
individual positions of $A'$ before writing. The addresses may
be chosen adaptively from the data and earlier inspections.
Only the $b$-bit message survives, with no extra channel in
the addresses or timing. The final reviewer still sees all
of $A'$ and $B$ as well as the message.

**Theorem.** For fixed $0<p<1/2$, fixed sufficiently small
$\epsilon>0$, and $0\le b,r\le n$, the least depth with
worst-case total variation at most $\epsilon$ is
$$
         \Theta_{p,\epsilon}
           \big(\sqrt n + b + \min\{r,2^b\}\big).
$$

In particular, when $b=\lceil\log_2 n\rceil$, forcing linear
depth requires access to linearly many auxiliary positions
at summary time. Only one group address eventually has to be
written. The opportunity to **compute** it is a resource too.

The same order holds in a second model. Give $D'$ and $A'$
to two separate parties, allow any deterministic conversation
of at most $r$ bits between them, and keep just the data
party's final $b$-bit message. Each node of the protocol
tree specifies the speaker. This includes arbitrary functions
of an entire strip per communicated bit. In the first model
the choice of a probe address is free, so the two models
need separate upper bounds.

### Lower bound

The data-only lower bound still applies. If $r\ge4d$, the
writer can inspect all returned auxiliary sites in the inverse
light cone of one central band of length $2d$. With $D'$ this
suffices to locate a change in the band whenever there is one.
Using $b$ bits, report a group of size at most
$\lceil 2d/2^b\rceil$ containing a changed site, or choose
an arbitrary group if the band is unchanged. By FC78 the
resulting variation is at least
$c\gamma\min\{1,\sqrt{2^b/d}\}$.
Thus sufficiently small fixed tolerance forces $d=\Omega(2^b)$
in this case. When $r<4d$ we already have $d=\Omega(r)$.
As before, depths above $n/12$ satisfy the lower bound directly.
For a conversation the auxiliary party can send the same
$4d$ bits of the fixed band and its neighborhood.

### A hash bound for adaptively chosen seed bits

Use the same hashed selector as above. We show that if
$b,r\le d/65536$, its total variation stays of order at most
$\gamma\sqrt n/d$ with constants depending on $p_0$.
Fix one block $j$, condition on all the auxiliary output
except its seed $T$, and on preceding data words $Z_{<j}$.
The local input $Z=Z_j$ is still uniform on $2q$ bits and
independent of the $2q-1$ seed bits. Use $U$ for this input
law. For each message $y$ let
$$
        f_y(z,T)=\Pr(Y=y\mid Z=z,T)
$$
in this conditional experiment, integrating out other data.
For each fixed completion of the data the event is decided
by at most $r$ adaptive reads of the seed. Each leaf of
the decision tree is a product of at most $r$ bit indicators.
Hence after averaging,
$$
 f_y(z,T)=\sum_{|S|\le r} f_{y,S}(z)\chi_S(T),
 \qquad \chi_S(T)=(-1)^{\sum_{i\in S}T_i}.
$$
These characters are orthonormal for the uniform seed.
Therefore $\sum_{y,S}\mathbb E_U f_{y,S}^2\le1$ by
Parseval and $\sum_y f_y^2\le\sum_y f_y=1$.

For any signed real function $f$ on the local inputs write
$$
 F_{T,h}(f)=\mathbb E_U
          f(Z)\big(1_{\{H_T(Z)=h\}}-2^{-q}\big).
$$
Expansion of the square gives the exact identity
$$
 \begin{aligned}
 \mathbb E_T \sum_h F_{T,h}(f)^2
 &=2^{-4q}\left(\sum_{w,x} f(w,x)^2
             -2^{-q}\sum_x\left(\sum_w f(w,x)\right)^2\right)\\
 &\le 2^{-2q}\mathbb E_U f^2.
 \end{aligned}
$$
Indeed distinct inputs with different $x$ have collision
probability exactly $2^{-q}$ by the full-rank minor above,
and within each fixed $x$ only equal $w$ can collide.

Conditional on the seed, the signed difference of the joint
hash and message law from a uniform hash independent of the
message with its actual marginal, at $(h,y)$, is
$\sum_S \chi_S(T) F_{T,h}(f_{y,S})$.
Apply Cauchy–Schwarz over the
$N_r=\sum_{i=0}^{\min(r,2q-1)}\binom{2q-1}{i}$ possible
subsets. The expected squared Euclidean norm summed over
$h,y$ is at most $N_r 2^{-2q}$. A second Cauchy–Schwarz
over the $2^{q+b}$ outcomes bounds expected total variation by
$$
                     \frac12\sqrt{2^{b-q}N_r}.
$$
Since $q=s-1\ge s/2>d/512$,
we have $b,r\le q/128$. For $r\ge1$, the binomial bound
$N_r\le(2eq/r)^r$ gives $N_r\le 2^{q/8}$.
For $r=0$ the count is one. Thus the last variation is
$O(1/s)$.

Contract from hash to address and average over the variables
conditioned upon at the start of the proof. By convexity we
can replace $Z_{<j}$ in the conditioning by $I_{<j}$ once
$A'$ is known. We have just bounded the expected variation
of each actual next address from uniform, conditional on
$A',Y,I_{<j}$, by $O(1/s)$. The preceding sequential coupling
therefore gives the asserted bound on the noisy observation.
It still applies because the message never sees the noise.

### Why arbitrary communication gives the same depth

More generally suppose all functions
$A'\mapsto 1_{\{Y(A',d')=y\}}$ as $d',y$ vary have common
real span of dimension at most $K$. In the conditional
experiment above, fixing the other auxiliary bits and
averaging out other data preserves that dimension bound
for the dependence of $f_y(z,T)$ on $T$. Use an orthonormal
basis $\psi_i$ of that restricted span under uniform $T$.
Write $f_y=\sum_i f_{y,i}(z)\psi_i(T)$. Again
$\sum_{y,i}\mathbb E_U f_{y,i}^2\le1$.

The basis functions can be large pointwise. Instead sum the
absolute differences first. Twice the expected variation
is at most

$$
 \begin{aligned}
 \sum_{h,y,i}\mathbb E_T|\psi_i(T) F_{T,h}(f_{y,i})|
 &\le\sum_{h,y,i}\sqrt{\mathbb E_T F_{T,h}(f_{y,i})^2}\\
 &\le \sqrt{2^{q+b} K\,2^{-2q}} .
 \end{aligned}
$$

The first inequality uses the unit second moment of $\psi_i$.
The second uses the signed hash identity. For a conversation
there are at most $2^r$ leaves. Each leaf specifies a product
set of possible strips since every sent bit constrains only
its sender given the transcript. For fixed data, the message
is constant on each such leaf. The auxiliary sides of the
leaves therefore supply the required spanning indicators,
so $K\le 2^r$. As above, $b,r\le d/65536$ suffice. In fact
the same bound works under the dimension constraint alone.
The lower bound protocol sending $4d$ raw bits obeys that
constraint whenever $r\ge4d$.

### Choosing the circuit

When $r\le 2^b$ use the hashed construction at depth a large
enough multiple of $\sqrt n+b+r$. Otherwise use the unrestricted
joint-summary construction of FC78 at depth a large enough
multiple of $\sqrt n+2^b$. Use the direct data-only shift
whenever these bounds exceed $n/12$. This proves the theorem.

# What one distant record can prevent

[The thought experiment](../what-is-returned.md) · [Physics and computation](../physical-computation.md) · [Finite checks](check_one_record.py)

**Proof draft.** The cost here is the time to perform a transformation
between preparation and a possible later comparison. The record already
exists. Neither writing nor comparing it is included.

[A noisy copy of the whole strip](../foundations/noisy-return.md)
uses the same window bound. [Changing access to the two outputs](../foundations/private-addresses.md)
changes how informative a logarithmic record can be.

## ER171 · Two locally indistinguishable records

Take a ring of $n=6m$ sites with two bits $D_i,A_i$ per site. At each
step apply arbitrary reversible gates on disjoint single sites or
neighboring pairs. Gates may vary freely in space and time. There
are no spare wires. The input is available all at once. Allow a
mixture of such circuits selected independently of the input.

Move the data one step clockwise, $D'_i=D_{i-1}$, where coordinates
refer to fixed readers. Return the auxiliary strip $A$ so that
$$
                       R(A')=R(A).
$$
The circuit knows the function $R$ but has no access to the bit in
the notebook. Only the final return is tested. For the error bound,
$D,A$ are independent uniform strings and success requires *both*
conditions. Exact success means every input works.

With an exact data shift, $A\mapsto A'$ for each fixed $D$ is a
permutation by reversibility. This already preserves the uniform law
of the whole strip. Preserving its joint law with the untouched note
is equivalent to the displayed condition. Necessity follows from
support, and sufficiency from uniformity. The same argument applies
to mixtures with exact success.

### The records

Write $A$ as consecutive arcs $X,Y,Z$ of length $2m$, indexed from zero.
Over $\mathbb F_2$ take majority $M(x,y,z)=xy+xz+yz$ and put

$$
             R_\pi(A)=\sum_{i=0}^{2m-1} M(X_i,Y_{\pi(i)},Z_i).
$$

Use either the identity or the reflection $\rho$ within each half
of the middle arc, $\rho(jm+r)=jm+m-1-r$ for $j=0,1$ and $0\le r<m$.

* Both bits are fair. Any inspection of fewer than $2m$ auxiliary
  positions leaves an entire triple unread. Its majority is still
  independently fair. This works even if the positions are chosen
  adaptively, by conditioning on a transcript.
* Every transformation of the auxiliary strip alone supported on a
  single interval of at most $m$ sites, using only its contents, that
  preserves the note on all inputs must be the identity. Each triple
  has cyclic gaps at least $m+1$. Fix the local input. If any bits
  flip, the record changes by the sum of their companions' XORs,
  since flipping $x$ changes majority by $y+z$. These involve disjoint
  exterior variables, so cannot vanish identically. This argument
  even allows irreversible local maps.
* For the identity arrangement, shift $A$ counterclockwise by one.
  This permutes the triples and possibly their members. Swap $D_i$
  with $A_i$ at every site, then swap $A_i$ with $D_{i+1}$ on even
  and odd edges in turn. Fuse the onsite swaps into the first edge
  matching for a total of **two layers**.
* For either arrangement, $n-1$ successive adjacent swaps on the
  data alone suffice. Start by exchanging the last two data bits
  and work backwards along the line.

### What experiment reveals the arrangement?

Give a hypothetical experimenter the whole table of record values
for every possible setting of an interval of $s\le m$ sites, holding
its randomly chosen exterior fixed. This is much stronger than reading
the notebook once. The table in **either** arrangement is a uniformly
random affine function of the $s$ bits. Each slope is the XOR of a
different pair of exterior companions. At least one untouched triple
supplies an independent fair summand to the constant term, even
conditioned on all slope pairs. The original local bits are independent
of the table. Thus arbitrary repeated interventions confined to this
fixed interval, with fresh readouts of the same function and the
same exterior, have identical transcript laws.

Allow two sites $p\ne q$ anywhere and compare four readings instead.
For every base configuration $a$ the mixed difference

$$
 R(a)+R(a+e_p)+R(a+e_q)+R(a+e_p+e_q)
$$

is one precisely when $p,q$ belong to the same triple. All monomials
except $a_p a_q$ cancel. Thus this experiment reconstructs the
grouping from responses, even without identifying the function in
advance within this family. Repeating for pairs recovers all triples.
Access to repeated evaluations here is a diagnostic thought experiment.
It is unavailable to the shift circuit.

We next prove that the reflected arrangement requires linear depth.
The small local experiments agree even though the permissible returns
of the strip differ globally.

## ER172 · A lower bound from incompatible motions

For the reflected arrangement every circuit of depth $d\ge1$ satisfies

$$
 \Pr[\text{success}]
 \ \le\ \frac12+2^{-1-2\lfloor m/(6d)\rfloor}.
$$

In particular, success at least $2/3$ requires $d>m/6=n/36$.
At depth zero the data alone succeed with probability $2^{1-n}$.

**Idea.** A reversible local circuit moving the data right has to
leave room for information to move left. We count how much variation
can remain hidden from the right side of a cut. Two distant cuts
face opposite ways in the notebook. Hidden variations at the two
cuts can interact in the *input* record, but can no longer interact
in the *output* record.

### One window

Take $6d$ consecutive sites numbered clockwise from $-3d+1$ to $3d$.
Vary both input bits at sites $-d+1,\ldots,d$, freezing all others.
There are $2^{4d}$ choices. The cut is between $0$ and $1$.

```text
   d sites   d sites   d sites | d sites   d sites   d sites
   frozen    frozen     vary   |  vary     frozen    frozen
             <-------- outputs that can change --->
                               |<--- right half ----------->
```

Only outputs on $[-2d+1,2d]$ can change. They agree with the circuit
truncated to the window by dropping gates that cross its boundary
or lie outside. Even for a window filling the ring, delete the edge
between its endpoints. This follows by tracing the gates backwards at most
$d$ steps. Use the following label for each choice.

1. All output bits of the **truncated** circuit on sites $1,\ldots,3d$.
2. The $d-1$ input data bits on sites $-d+1,\ldots,-1$.

There are at most $2^{3d-1}$ labels. To see the saving, reverse the
truncated circuit. Its right outputs determine both input bits at
each site $d+1,\ldots,3d$. Those $4d$ input bits are frozen. Exactly
$2^{2d}$ of the $2^{6d}$ possible right output strings give this
pattern. Indeed, a uniformly random output of the full truncated
permutation has a uniform inverse, and the pattern depends only on
the right string. Restricting other inputs can only reduce the count.

Within one label, all actual output variation is on $[-2d+1,0]$.
Among choices satisfying the data shift, even the varying input
data are fixed. The missing inputs $D_0,\ldots,D_d$ can be read
from right outputs $D'_1,\ldots,D'_{d+1}$ since $d+1\le 2d$.
Thus the middle $2d$ auxiliary bits identify each such choice uniquely.

### Many windows and one bit

In each half of $X$ pack $\lfloor m/(6d)\rfloor$ disjoint windows
and use their reflected images in $Y$. There are
$t=2\lfloor m/(6d)\rfloor$ pairs. If $t=0$ the bound is trivial.
Independently vary the middle inputs of all $2t$ windows and fix
everything else. There are $2^{8dt}$ equally likely choices.

The data shift event $G$ factors across the windows, or is empty.
Every output that can vary depends only on its own window, and its
target data bit is also within that window. The tests outside all
affected bands are fixed. Likewise the labels are local to the
windows. In any joint label the good choices therefore form a
product $U\times V$ of sets of middle auxiliary words on the $X$
and $Y$ sides. Index the $Y$ words in reflected order. Each side
has $2dt$ bit positions.

Within that product we have, for some functions $f,g$,

$$
           R_\rho(A)+R_\rho(A')=u\cdot v+f(u)+g(v).
$$

Indeed, the input $XY$ terms give the inner product. All $Z$ bits,
including the outputs there, are fixed. In the output record the
only varying bits are on the left sides of cuts. Reflection sends
position $j$ in one window to $1-j$ in its partner, pairing each
left position with a fixed right position. No output monomial can
involve variations on both sides.

The matrix $W_{uv}=(-1)^{u\cdot v}$ on all $2dt$-bit words satisfies
$WW^\top=2^{2dt}I$ by cancellation. Applying it to the two signed
indicator vectors gives

$$
 \left|\sum_{U\times V}(-1)^{R_\rho(A)+R_\rho(A')}\right|
 \le 2^{dt}\sqrt{|U|\,|V|}.
$$

There are at most $2^{(6d-2)t}$ joint labels and the sizes of their
good sets sum to at most $2^{8dt}$. Cauchy–Schwarz over labels gives

$$
 \left|\mathbb E[1_G(-1)^{R_\rho(A)+R_\rho(A')}]\right|
 \le 2^{-8dt} 2^{dt}\sqrt{2^{(6d-2)t}2^{8dt}}=2^{-t}.
$$

This holds for every frozen input and every fixed circuit. Average
over both. Success has probability half the sum of $\Pr(G)$ and
this signed expectation, proving the claim. We never conditioned
the original uniform input on the value in the notebook.

## ER173 · When a linear record leaves room to move

On an arbitrary ring of $n\ge 2$ sites take a binary matrix $H$
and a record $R(A)=HA$, possibly many bits long. Let $\ell$ be the
length of the longest cyclic interval of linearly independent
columns of $H$, allowing the empty interval. The optimal depth is

$$
                        \Theta(1+\ell)
$$

both for exact success and for success at least $2/3$ on uniform
inputs. In particular **any single parity** costs bounded depth.
For $k$ rows the depth is $O(k+1)$, tight for a record copying
$k$ consecutive bits.

**Lower bound.** Depth zero cannot attain $2/3$. If $6d\le\ell$,
place one window of the previous proof inside an independent
interval. Compare two successful choices in the same label.
The difference of the auxiliary input changes and output changes
is killed by $H$ and supported in that window. It vanishes by
independence. Thus the input changes coincide with the output
changes and are confined to the left. Only $d$ middle auxiliary
bits can vary, and all middle data agree. Each label contributes
at most $2^d$ successes. With $2^{3d-1}$ labels among $2^{4d}$
choices this gives at most half, also after averaging.

**Upper bound.** The useful construction works whenever consecutive
blocks of at most $b$ sites each have one auxiliary slot which can
be made free by parallel reversible changes of coordinates of depth
$O(b)$ within blocks. Free means the record in these coordinates
ignores that slot for all inputs. Its value can be arbitrary.

Use the data-only shift if there is just one block. Otherwise place
the slot at the first site in each block. Across each block
boundary swap the preceding block's last data bit with the slot
of the following block. At most three layers suffice by coloring
the boundaries, even for singleton blocks. Now in each block
cyclically rotate the list

$$
           (\text{slot},D_1,\ldots,D_{\text{last}})
$$

one place to the right, by swapping from the end backwards. This
puts the next block's old slot in this slot, the preceding data
bit in $D_1$, and every other data bit in its target. Undo the
changes of coordinates. This costs $O(b)$ and preserves the record.

For $H$, use the direct data shift if $n<2(\ell+1)$. Otherwise
partition into blocks of length $\ell+1$, appending the remainder
to the last. In each block there is a nonzero kernel vector $v$
supported there. Choose a linear decoding circuit sending the first
basis vector to $v$. Sweep the first bit to the rightmost one of
$v$, leaving its coefficient behind wherever $v$ has a one. On an
incoming pair of coefficients $(1,0)$ use a swap for a zero and the invertible
map $(x,y)\mapsto(x+y,x)$ for a one. Stop at the last one. This
takes at most the block length in layers. Encode by its inverse.
Flipping the first encoded slot now adds $v$ after decoding,
as required.

## ER174 · Two individually easy returns can conflict

Keep two notes, the sums in ER171 restricted to **even** and **odd**
indices $i$, respectively. They are independent fair bits in both
arrangements. Each alone costs bounded depth even for reflection.
The unused triples supply at least one ignored position in every
four consecutive sites, since $X,Z$ and each half of $Y$ alternate
used and unused positions internally for $m\ge2$. For $m=1$ the
ring has only six sites. Cut blocks at the ignored positions and
apply the slot construction of ER173.

For the identity arrangement both notes together still cost bounded
depth. Cut two-site blocks at the even positions. Rotating the
even auxiliary bits alone one such block counterclockwise permutes
the even triples, leaving the odd ones untouched. The same boundary
swaps and rotations implement this while shifting all data.

For reflection, preserving both notes implies preserving their sum,
so ER172 forces linear depth even with error. Thus two independent
fair notes on disjoint sets of auxiliary bits can each admit a fast
return while their conjunction prevents it. The resource shared by
the two tasks here is the ability to move the *same* data strip.

## ER175 · Must a fast return move identifiable bits?

**Resolved for exact return.** [The proof](../foundations/transport.md)
derives a replacement by a permutation of physical bits with at
most a constant factor increase in depth. The proof also covers
triples with two nearby members. The question below is retained
in its original form.

For $R_\pi$ with arbitrary permutations of the middle arc, suppose
the data shift and exact return have bounded depth along a growing
family of rings. Must there also be a bounded-depth solution whose
final action on the auxiliary bits is a fixed permutation of sites,
independent of the data?

This asks whether a collective way to compensate the data motion
has to be visible as transport of preexisting parts. It allows
arbitrary reversible gates in both implementations. The linear
construction warns that a freely movable coordinate can be a
combination of physical bits. The majority records exclude even
that local construction whenever each short interval meets each
triple at most once. They still permit collective motion in ER171.

### Checks and scope

[Finite checks](check_one_record.py) exercise the two records,
the window count, the signed sum and the linear construction.
They do not enumerate all circuits or certify the asymptotic proofs.
For the relation to information flow in reversible systems see
[the literature comparison](../LITERATURE.md#local-transport-and-an-untouched-record).

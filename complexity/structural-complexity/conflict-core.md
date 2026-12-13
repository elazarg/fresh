# Which constraints on the helper matter?

**DT68.** The two helper theorems [DT64](helper-size.md) and
[DT65](helper-cube.md) combine by changing where we draw the
boundary of a device. As a result, a promise can involve an
arbitrarily long input and still be harmless if its role in
making the output unique can be localized.

Use the binary model, with a joint source tree of depth $t$.
Assume B probe addresses have length polynomial in $t$ and every
standalone Boolean function of polynomial cost on A has polynomial
cost on B, uniformly over functions. All polynomials refer to
the original cost parameter $t$. The conclusion will be
polynomial transfer for the entire unique output.

## Put part of the helper inside the device

Suppose helper inputs comprise a pair $(h,w)$, where $h$ ranges
over a promise $H$ with $\log_2 |H|$ polynomial in $t$, and $w$
is an unrestricted binary string. All pairs are legal and a probe
reads one coordinate of one part. The number of bits in either
part need not be polynomial.

Discard helper addresses unused by the source tree. At most $2^t$
remain, so their indices can be written in $O(t)$ bits. Keep
only distinct projected reply strings for $H$.

1. Bundle A and the $h$ probes as a device with label $(y,h)$.
   Bundle B and those same probes as its replacement. Every
   polynomial-cost **function** on this enlarged label has a
   polynomial-cost replacement by DT64 and
   [DT67](helper-cube.md#dt67--standalone-bits-already-suffice).
   This applies to every such function, including ones invented
   later while analyzing the outside caller. It is the uniform
   transfer bound we need at the new boundary.
2. The enlarged replacement still has polynomial address length.
   Its remaining helper is $w$, independent of the enlarged
   label and of every private representation. Apply DT65.

If different original helper inputs have the same used bits, the
source's result is necessarily identical on them at each label.
Thus projection does not change the task. Both applications
compose explicit polynomial bounds. No assumption about a
polynomial number of repeated applications is needed.

## A test on a particular source tree

Start instead with an arbitrary promise $Z$ on the used helper
positions $I$. Complete the source tree on unreachable branches
up to depth $t$ with arbitrary output leaves. For each leaf $i$
write $S_i$ for the set of labels of A inputs satisfying its A
replies. Write $p_i$ for the partial assignment of helper replies
there. Drop leaves with no A witness or internally inconsistent
helper assignments. Keep even those whose assignments violate
the promise. They may become reachable when we relax it.

Call a pair of leaves **conflicting** if

* their outputs differ,
* their label sets intersect, and
* their helper assignments are mutually consistent.

For each conflicting pair $i,j$, the combined assignment
$p_i\cup p_j$ must have no extension in $Z$. Otherwise two
private representations of the same label would produce different
answers on a single legal helper input.

Take any subset $P\subseteq I$. It suffices that

1. $\log_2|\pi_P Z|$ is polynomial in $t$, and
2. for each conflicting pair the restriction of $p_i\cup p_j$
   to $P$ still has no extension in $\pi_P Z$.

Indeed relax the helper to the product
$\pi_P Z\times\{0,1\}^{I\setminus P}$. The same completed tree
defines a unique function there. Any violation of uniqueness
would give a conflicting pair with a simultaneous extension on
$P$. Conversely any such extension would produce a violation,
by filling the unrestricted bits and choosing private witnesses
for a shared label. Thus the second test is exact for whether
**this completed tree** still defines a function on the product.
Apply the preceding argument to the enlarged domain and restrict
the resulting algorithm back to the original promise.

Only the promised behavior of the original task needs to be
specified. Values on the additional inputs are supplied by the
tree itself. A different completion or a different source tree
can change the test.

## Even a large global constraint can disappear

If the helper has just one prescribed parity across $M>2t$ bits,
every assignment on at most $2t$ positions extends to a legal
string. No conflicting pair can exist, since each pair mentions
at most $2t$ positions. Thus $P$ can be empty. More generally
the same holds for any promise whose projection to every set
of at most $2t$ used coordinates is full.

The test can also leave a nonempty small part. Suppose the first
two bits must agree and the remaining bits have prescribed parity
across more than $2t$ positions. A source can use a private choice
to read either of the first two bits. On the full cube this can
give opposite answers at one label. Keeping the first two bits
together suffices, even when the caller also uses the other bits.
In fact retaining just one of the repeated bits cannot preserve
that particular pair of paths.

[Finite checks](check_helpers.py) compare the pair test with
direct evaluation after all possible choices of $P$ on small
promises.

## The remaining obstruction

A counterexample to [DT60](helper-cube.md#remaining-question)
would need a promise that rules out incompatible private paths
in a way that cannot be captured by a short projection, for
**every** polynomial-cost source tree and completion. Failure
of this sufficient condition alone gives no lower bound.

[DT69](patches.md) and [DT70](graph-helper.md) now handle several
families with no global bound on description length. They exploit
the way a single path interacts with the constraints.

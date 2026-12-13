# When the helper has a short description

**DT64.** Suppose a depth-$t$ binary decision tree ($t\ge1$)
computes a unique output $F(y,z)$ by probing A and an independent
helper. The output depends on the label $y$ of A and the helper
input $z$. Any number of private A inputs can represent the same
label. Write $Z$ for the finite set of possible helper reply
strings, with **arbitrary promises** between their bits.

Replace A by B, keeping the label set. Suppose its binary probe
menu has size at most $2^L$. Define

$$
 u=t(1+4(t+1)),\qquad
 b=\max_{f:\ C_A(f)\le u} C_B(f),\qquad
 D=1+b(L+1),\qquad m=64(D+t+1)
$$

where $f$ ranges over standalone **functions** of any finite range,
and $C$ denotes optimal deterministic worst-case probe cost. Take
$L$ a nonnegative integer and assume $b$ finite.

Then the joint B cost is at most

$$
             O((mt+b)\log(2|Z|)+t).
$$

In particular [DT60](helper-cube.md#remaining-question) has a positive answer
whenever $\log |Z|$, the replacement address length and the
transfer cost above are polynomial in $t$. A polynomial number
of helper probes suffices for the size condition, since each
input is described by the vector of all replies. A polynomial
number of bits of private helper storage also suffices, no matter
how many questions can be asked of that storage. No assumption
on recognizing individual rows is needed.

[DT65](helper-cube.md) handles unrestricted bit strings even
when $\log |Z|$ is enormous. Both proofs allow free local work.
[DT67](helper-cube.md#dt67--standalone-bits-already-suffice)
reduces both hypotheses to transfer of Boolean functions alone.

## Settle helper inputs, then forget them

Keep every private B input still possible given its actual
transcript. Keep a separate list $U$ of helper inputs, initially
$Z$. Once an input $z$ on that list gives the same result for
every remaining B label, it can be dropped. We need not discover
whether it was the actual helper input. At the end pick any
remaining B label, fix a corresponding A representation and run
the source tree on the actual helper. This costs at most $t$.
It works because each discarded helper input either disagrees
with a real helper probe or has a result independent of the
remaining B label. Both guarantees persist.

Set $\epsilon=1/(mt)$. Whenever some helper probe splits the
uniform distribution on $U$ with both sides of mass at least
$\epsilon$, ask that probe and discard the inconsistent side.
Otherwise form a string $z_*$ of the majority replies on $U$.

## Agreement on a fictitious input

The majority string may violate the promise. Yet **any** set of
at most $2t$ specified majority replies holds simultaneously on
some member of $U$, by the union bound $2t\epsilon<1$.
Simulate the source with the real A input and the majority string.
It must terminate within $t$ steps because every prefix through
that many steps has a real helper witness.

Two A representations of one label may follow completely
different paths. Take the union of the helper positions on both.
A single legal $z$ agrees there with $z_*$. Replaying both paths
on $z$ proves their outputs equal, by uniqueness and independence.
Thus the majority simulation computes a **function** $g(y)$.

## Make one function do many tests

Draw $m$ independent samples $z_1,\ldots,z_m$ uniformly from $U$.
We will fix a list satisfying two conditions.

1. For every possible majority path in the source tree, at most
   $k=4(t+1)$ sample indices disagree with $z_*$ somewhere on the
   helper probes of that path.
2. Consider any B transcript of at most $b$ probes, including their
   addresses, and the set $V$ of labels compatible with it. Put
   $E(V)=\{z\in U:\exists y\in V,\ F(y,z)\ne g(y)\}$.
   If $|E(V)|\ge |U|/2$, more than $k$ sample indices land in $E(V)$.

For a fixed majority path, one sample disagrees with probability
at most $t\epsilon=1/m$. Thus the count $X$ of disagreements has
$\mathbb E[2^X]\le e$. There are at most $2^t$ paths. Failure
of condition 1 has probability at most $2^t e\,2^{-k}$.

There are fewer than $2^D$ transcripts of the given length across
**all** B algorithms. For a fixed large $E(V)$, the hit count $W$
has $\mathbb E[2^{-W}]\le(3/4)^m$. Failure of condition 2 has
probability at most $2^{D+k}(3/4)^m$. The two bounds sum to less
than one. The sampling proves existence. Choose a list by finite
search. Repeated samples count with multiplicity.

On A compute the function

$$
             y\mapsto (g(y),F(y,z_1),\ldots,F(y,z_m)).
$$

Run the majority path. Every sample agreeing on its probed helper
positions follows the same path. Run the source separately on
the at most $k$ other samples. This costs at most $u$, regardless
of which private A representation is used.

Run its B replacement at cost at most $b$. Every label consistent
with this new B transcript **even by itself** has exactly the same
vector. In particular at most $k$ sample indices disagree with
the first entry for any such label, and these are the same indices
for all of them. Condition 2 now implies $|E(V)|<|U|/2$.
For every $z$ outside $E(V)$ the output is the common first entry.
Discard those helper inputs.

There are $O(mt\log(2|Z|))$ individual splitting steps and
$O(\log(2|Z|))$ vector steps, since each action decreases the
list and vector steps more than halve it. This proves the bound.

## Scope

The controlling size is the number of distinct reply strings
of the unchanged helper, including all its private choices.
The proof does not assume that we can enumerate them efficiently.
The number of possible **labels** on the replaced side can be
arbitrarily large. The proof also works when the actual helper
was removed from $U$ early. Later queries can then even leave
an empty list.

[Finite checks](check_helpers.py) include majority strings outside
the promise and paths differing across private representations.

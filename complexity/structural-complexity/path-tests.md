# Agreement on one path at a time

[Hidden matching obstruction](matching-barrier.md) · [General question](helper-cube.md#remaining-question) · [Finite tests](check_path_tests.py)

A simulated helper may have to change a constant fraction of
its bits to obey a hidden matching. Yet almost every matching
can preserve the bits on any **one short path**. The completion
can depend on the path. How can we exploit this when the path
itself depends on the device's private representation?

## A sufficient condition

**DT76.** Keep the independent helper, private representations,
binary probes and free local work of [DT60](helper-size.md).
The source on A computes $F(y,z)$ at depth $t\ge1$. Assume
polynomial B address length and uniform polynomial transfer of
standalone Boolean functions. Let the helper promise be a union
of at most $2^s$ sets of solutions of 2-CNF formulas on the
same probes, $s$ polynomial in $t$. There is no need to know
which formula holds. The formulas may impose completely different
constraints.

For each reachable source leaf and formula take the nonempty
intersection $U$ of that formula's solutions with the leaf's
helper requirements. Write $c$ for the leaf output. Assume the
following standalone predicate has polynomial A cost, uniformly
over those records:

$$
                P_{U,c}(y)=[\,\forall z\in U,\ F(y,z)=c\,].
$$

Then the joint task transfers at polynomial cost. The output
may have any finite range, provided it is unique. The predicate
is on the device label alone. Its definition uses the original
record even after additional real helper probes.

The useful distinction is between **one completion per record**
that works on most paths, and a completion chosen separately for
each path. We only require the second. The price is testing the
predicate on a few exceptional records.

## Finding a base or discarding records

Retain only the at most $2^t$ helper positions the tree uses.
Existentially projecting out other bits preserves 2-CNF.
To eliminate one variable, keep clauses omitting it and resolve
every positive occurrence with every negative occurrence. The
new clauses exclude precisely the assignments that would force
both values. If $F$ is viewed on projected words its value is
well defined because the tree ignores all other bits.

A record also has the projected set $S$ of labels admitting the
private device side of its leaf. On $S$, $P_{U,c}$ is true by
independence. Keep records compatible on both sides with the
transcripts so far. Stop when their colors agree. Otherwise use
the [DT69 split](patches.md#termination-and-limits) into two
sides of colors, each with mass one half, uniform within a side.

Let $m$ be the sample size chosen below. For every unit or binary
clause, count the mass of records whose $U$ implies the clause.
Collect all clauses with mass at least $\alpha=1/(4mt^2)$.
Use *all implications*, even ones absent from the input formulas.

If the collected clauses are inconsistent, we can find a violated
clause of the actual helper with $O(t+1)$ probes. In the implication
graph there is a literal with paths to its negation and back.
Indeed if no component contained opposite literals, ordering the
components topologically and choosing the later of each pair of
opposites true would satisfy every implication. Read the starting
variable and choose a simple path going from true to false. Probe
its midpoint and retain a half with these endpoint values. In
logarithmically many probes a true-to-false edge exposes a violated
clause. This discards at least $\alpha$ mass.

Otherwise let $z_*$ satisfy the collected clauses. For **any**
specified $2t$ positions, all but at most $4t^2\alpha$ mass of
records can agree with $z_*$ there. In fact a failed extension
already fails on a singleton or pair by the projection argument.
That pattern would violate an implied clause, of mass below
$\alpha$ since the base satisfies the collected ones. Take a
union bound over the singleton and pair patterns of the base.

In particular any two source paths at the base have a legal
common helper witness for their probes. The frozen computation
is therefore a well-defined function $g(y)$ even for private
representations, as in [DT64](helper-size.md#agreement-on-a-fictitious-input).
The base need not match the actual helper transcript.

## What to compute on A

Draw $m$ records independently. For any given base path the
expected number unable to realize its helper replies is at
most one. Use $k=4(t+1)$. As in
[DT69](patches.md#why-b-must-eliminate-many-records), fix a list
such that every base path has at most $k$ such exceptions and
every B transcript of length at most $b$ meeting at least $1/4$
of original mass on a side through its possible labels hits more
than $k$ samples there.

For clarity, if the predicate costs at most $a$, bound by $p$
the B cost of a Boolean function of A cost at most $t+ka$.
For address length $L$ use
$b=p(t+k\lceil\log_2(m+1)\rceil)$ and take a polynomially large
power of two $m\ge64(2+t+(L+1)b)$. Such a choice exists by
logarithmic dependence on $m$. Failure probability is at most
$2^t e\,2^{-k}+2^{2+(L+1)b+k}(7/8)^m<1$, counting transcripts
across all algorithms.

Compute $g$ and the list of sampled indices $i$ for which

$$
                 c_i\ne g(y)\quad\text{and}\quad P_{U_i,c_i}(y).
$$

On A, run the base once. If $U_i$ can agree with that path,
some legal word in $U_i$ gives output $g(y)$ and hence the index
cannot belong to the list. Test just the exceptions. Although
the exceptions may depend on the private representation, the
**resulting list is canonical**. It has length at most $k$.
Encode the base by $t$ bits and the sorted list by padded indices.
Transfer those bits separately to B for cost at most $b$.

Every sampled record on the side opposite $g$ whose label set
meets the B transcript must appear on the list. An intersecting
label forces its predicate and all consistent labels have the
same list. Hence less than $1/4$ of original mass remains on
that side. The [pair count](patches.md#termination-and-limits)
now gives $O((t+s)/\alpha)$ rounds from at most $2^{t+s}$
records. This proves DT76.

## When the predicate is cheap

**DT77.** Keep the cost assumptions and polynomial $s$ of DT76.
Allow a union of at most $2^s$ signed matching
promises, with different matchings in every mode. Fixed bits,
including one-hot tags, and free unmatched bits are allowed.
For Boolean outputs suppose that on each mode, for every label,
the answer has degree at most a fixed $D$ over the binary field
in the free bits (one per unfixed pair or singleton).
Then transfer holds. More generally one can use any system of
bit equalities, disequalities and constants in each mode by
taking one free bit per unfixed connected component.

Indeed fixing a leaf imposes just additional constants under this
parametrization. With a private A input hardwired the helper
decision depth is at most $t$. There are at most $2^t$ relevant
free coordinates in the union over all labels for a fixed mode,
by counting nodes of the original tree. A nonzero multilinear
polynomial of degree at most $D$ is one on at least a $2^{-D}$
fraction of the cube. Fix all bits outside a maximum-degree
monomial. The coefficient of that monomial survives, so the
restricted truth table has at least one one. The constant case
is immediate.

Each relevant variable of a particular function has influence
at least $2^{1-D}$ when $D\ge1$, by applying this argument to
its nonzero derivative. Total influence is at most $t$ because
an input bit whose flip changes the answer must be queried on
that input. Thus each function uses at most $t2^{D-1}$ variables.
There are only $2^{O_D(t^2+t^D+1)}$ such polynomials, by listing
their variables and coefficients. For each record a polynomial
number of uniform points therefore hits the nonzero set of every
possible $F(y,\cdot)+c$ that is not identically zero, by a union
bound. Fix points by finite search and run the source at them.
This computes the predicate. Constant functions require just one
point.

A second sufficient condition, allowing unbounded degree, is
monotonicity in known signed coordinates on each mode for all
labels. Check the two extreme free assignments after fixing the
leaf. The signs may vary by mode. Another case is a source
reading only $O(\log t)$ free data bits once the mode is fixed.
Every violation contains a subcube fixed by that many bits, and
a polynomial sample hits all such patterns since there are only
$2^{O(t\log t)}$ of them.

## Test with an indispensable data probe

Use [DT75's tagged matchings](matching-barrier.md). The label
is $(i,u)$ and the source reads it, tests the tag at $i$ and
outputs zero on a miss. On a hit a private flag chooses between
$x_u$ and $y_{u+i}\oplus u\cdot(u+i)$. Either read is correct.
Flipping both endpoints of the selected pair changes the answer
on a hit. Every relaxation preserving this tree's uniqueness
still forces every equation at a positive tag by comparing the
two flag choices. The positive leaves have uniform $i$, so the
same Hadamard bound forces constant average disagreement with
any base. DT77 applies with $D=1$. Direct label transfer also
works here. The example tests the mechanism, without claiming
this simple task requires the full theorem.

## What remains expensive

Even on the cube, take a device label to be an arbitrary $N$-bit
table accessible by individual bits, $N=2^n$. One private flag
may certify that the whole table is zero. The ordinary flag is
also available on every label. A caller could use the certificate
to return zero immediately, otherwise read the helper's $n$-bit
address and the indicated table bit. The certificate leaf has
$U$ equal to the entire address cube. Its predicate costs $N$
on the ordinary representation by the all-zero adversary, whereas
the source depth is at most $n+2$. Removing the special case
gives a different tree with cheap predicates.

Can the predicate assumption be removed on signed matchings by
choosing a better tree or changing the test on exceptional paths?
The general DT60 question remains open.

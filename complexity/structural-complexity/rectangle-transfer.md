# What does a unique output buy?

**DT50.** Two devices can agree *exactly* on the cost of every
standalone search problem and still cost at most four probes versus at least
$N$ for an equality test with an independent input. The price depends
on how much information those four probes can return.

* For a unique bit, polynomially many **reply bits** on a source path
  suffice for polynomial transfer of standalone search bounds.
* For binary probes and constant-factor standalone transfer, the
  worst possible loss takes cost $t$ to order $t^2$.
* Allowing both bit values as correct on some inputs permits an
  exponential jump even with binary probes.

[DT58](#dt58--what-if-the-output-is-ambiguous) extends the upper
bound to any unique output and gives a sufficient condition for
ambiguous tasks. [DT56](private-paths.md) gives both binary examples
with exact agreement.

[Constructions and their costs](gates.md) · [Finite checks](check_rectangles.py)

## A bound that sees the computation

Use the deterministic worst-case probe model of [DT45](exclusion.md).
One device is replaced. A and B have the same answer set $Y$ of size
$q$, possibly with many private inputs for each answer. A standalone
search task specifies a nonempty set of allowed outputs for each
$y\in Y$. Write $b_*(t)$ for the largest optimal B cost among **all**
such tasks of A cost at most $t$. It suffices to keep at most one
output per subset of answers on which it is valid. Assume both devices
can identify the answer at finite cost.

Bundle all unchanged inputs into $z\in Z$. Their probes can be
interleaved arbitrarily with device probes. Every private device
input is possible with every $z$. The required bit $F(y,z)$ is
unique and independent of the private representation. Local work,
including finding strategies in finite tables, is free.

Take **any** cover of $Y\times Z$ by monochromatic rectangles
$S_i\times T_i$, with $M_0,M_1$ rectangles of the two colors.
They may overlap. If both colors occur and the source cost is at
most $t$, the B cost is at most

$$
 (1+\lfloor\log_2(M_0 M_1)\rfloor)\max\{t,b_*(t)\}.
$$

A constant needs no probes. Two immediate covers give different
interpretations of the logarithm.

1. For each $y$, split its row by output bit. Each color uses at most
   $q$ rectangles, regardless of how much the other inputs reveal.
2. At a reachable source leaf, consistency with the transcript imposes
   separate restrictions on the device input and on $z$. Project the
   former onto answers. Their product is monochromatic by correctness.
   The leaves therefore give a cover. If replies on a path take at most
   $L$ bits in a binary decision tree encoding (prefix codes conditional
   on the history suffice), there are at most $2^L$ leaves.

Thus the multiplier is $O(1+\min\{\log q,L\})$. For unit binary probes
$L\le t$. This is a bound for one replacement, also applicable to a
whole group **if** standalone transfer is known for that group jointly.
[DT78](many-devices.md) removes the joint assumption by charging
for the number of devices visited on one path, or by using
standalone search with deadlines.

## Proof by discarding rectangles

Keep active rectangles, initially all of them. At least one must
contain the actual pair. Stop when only one color remains. Otherwise
give each color total weight $1/2$, shared equally among its active
rectangles. We will safely remove weight at least $1/4$ per round.

Play a finite game on a fresh copy of A. Can a depth-$t$ strategy
force the set $S$ of answers still possible after its probes to be
disjoint from $S_i$ for at least $1/4$ of the weight?

**If yes**, this gives a standalone search task. Output *any* subset
$S$ containing the true answer and meeting that disjointness target.
The A strategy works on every input. Run its B replacement at cost at
most $b_*(t)$ and discard the rectangles disjoint on this side.
The task depends only on the current list, which is known.

**If no**, backward induction gives a strategy for answering A probes
that keeps $S$ intersecting more than $3/4$ of the weight, even if
the questioner stops early. Run the source computation with these
fictitious replies and real probes to the unchanged inputs. This costs
at most $t$. At its leaf, with bit $c$, every $y'\in S$ satisfies
$F(y',z)=c$. Indeed a private input witnessing $y'$ can be paired with
the actual $z$ and follows that very path.

Discard every opposite-color rectangle with $S_i\cap S\ne\varnothing$.
Such a rectangle cannot contain $z$ on its other side, by evaluating
$F$ at an intersecting answer. We can identify these rectangles from
the simulated transcript alone. They have weight greater than $1/4$
since color $c$ has only $1/2$ in all.

At least one color loses at least half its count. The product of
the counts thus halves each round until zero. This proves the bound.

The proof uses uniqueness exactly when two computations meet at
$(y',z)$. Different legal outputs at that point could justify both
colors. It also uses arbitrary standalone **relations** when asking
for a set $S$. Requiring a canonical such set would change that test.

## DT58 · What if the output is ambiguous?

For two output names, cover **only** the pairs forcing zero and
those forcing one. Require each rectangle to lie inside its forced
region. No coverage is needed where both are legal. DT50's bound
with these two counts holds verbatim. Keep all rectangles that
might contain the actual pair. Once one color disappears, returning
the other is safe even if no active rectangle contains the pair.
At a simulated leaf the output is legal for every answer in $S$,
which suffices to discard rectangles forcing its opposite.

In particular the $O(1+\log q)$ multiplier survives for **every**
two-output relation by splitting each row into its forced regions.
[DT52](gates.md#dt52--an-equality-test) is already sharp in this
parameter. What fails is the bound on cover size from transcript
length. A source leaf can contain both forced and ambiguous pairs.

On the [selected-bit board](gates.md#dt54--two-permissible-outputs)
each forced region needs **exactly $N^N$ rectangles**. Fixing the
column vector $k$ gives the upper bound. For each $k$ choose a
board with zeros exactly on its selected cells. The corresponding
pair forces zero. Pairing that board with any other vector loses
at least one selected zero, so no rectangle inside the forced-zero
region can contain two such pairs. Complement for forced one.
The binary source has paths of length $O(\log N)$.

### More than two names

For a relation with $h$ output names take, for each name $c$, a
rectangle cover of the pairs **forbidding** $c$. Write $M_c$ for
its size. Stop as soon as one list empties and return that name.
Otherwise give each list weight $1/h$ and play the same game at
threshold $1/(2h)$. In the simulation case the returned name
has intersecting rectangles in its own forbidden list of weight
at least $1/(2h)$. They can be discarded. In either case, if $f_c$
is the removed fraction of list $c$, then $\sum_c f_c\ge1/2$.
The product of the list sizes shrinks by a factor at most
$\prod_c(1-f_c)\le e^{-1/2}$. This gives at most
$1+2\sum_c\ln M_c$ rounds if all lists start nonempty, hence
$O(1+h\log q)$ by rows. For many names the earlier
[linear bound in $q$](exclusion.md) can be better.

For a **unique** output of any finite range we can avoid paying for
the number of names. Use the source leaf cover, colored by output.
Count unordered pairs of active rectangles of different colors.
If the count is positive, give a rectangle weight proportional to
its number of such partners. No color has weight above $1/2$,
since each pair has at most one endpoint of that color. Apply the
original quarter-weight game. Removing a quarter of the endpoint
weight destroys at least a quarter of the pairs. There are initially
at most $2^{2L}$ pairs, so $O(1+L)$ rounds suffice for the entire
answer. No separate simulation per output bit is needed.

## Questions left by the proof

[DT55](functions-only.md) answers the standalone-functions question
negatively even for equality. With short addresses on the replacement,
[DT61–62](short-equality.md) recover polynomial transfer for equality
and for tasks whose individual rows have cheap membership tests.
**DT60** asks whether the latter condition can be removed.

[DT56](private-paths.md) obtains exact agreement on all standalone
search costs and [DT57](compact-lists.md) retains the quadratic
gap even with polynomial address length. **DT63** asks about
logarithmic addresses.

The rectangle argument and the starting examples came from the
independent fresh-eye review. The examples are quantified in
the [companion note](gates.md).

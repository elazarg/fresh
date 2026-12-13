# When every helper bit string is legal

**DT65.** Keep the definitions $t,u,b,D,m$ of [DT64](helper-size.md)
and suppose the output is unique, with any finite range.
The helper has any finite number of binary coordinates and
every assignment is legal. Then
the joint B cost is at most

$$
                    O(t^2(mt+b)).
$$

There is no dependence on the number of helper coordinates, even
in the logarithm. The number of possible replacement probes still
enters through $D$. As before the hypothesis concerns only standalone
functions on labels.

The distinction from DT64 is how we measure progress. Even one
unfixed source leaf could stand for an enormous set of helper
inputs. We reduce the number of **unread helper positions** on
the leaves that could still matter.

## One round

Keep the actual B and helper transcripts. Retain source leaves
consistent on the helper side and whose possible A labels intersect
the remaining B labels. A leaf is a rectangle $S_i\times T_i$
on projecting the private A inputs to their labels. $T_i$ fixes
at most $t$ helper bits. At least one retained leaf contains the
actual pair. Stop if all retained leaves have the same color.

Choose any helper string $z_0$ agreeing with the helper transcript.
Transfer the standalone function $y\mapsto F(y,z_0)$ by freezing
the helper in the source. At cost at most $b$ we learn a bit $c$
common to every remaining B label at $z_0$.

Consider the retained leaves of any color other than $c$. For each
let $H_i$ consist of the positions where its helper requirements
differ from $z_0$. Each is nonempty since otherwise the leaf
contradicts the frozen answer. All are unread at the start of
this step. Write $z_i$ for $z_0$ flipped at exactly $H_i$.
This is **legal**, belongs to $T_i$, and on $S_i$ forces
$F(y,z_i)\ne c$. This use of independent bits is essential to
this proof.

We will buy at least one position on each of these leaves or
rule the leaf out by B probes. Do not charge newly arriving leaves.
All restrictions only remove leaves.

## Buying a position or eliminating many leaves

Work on the list of opposite leaves still retained and untouched
in this round. Set $\epsilon=1/(mt)$. If a coordinate belongs
to at least an $\epsilon$ fraction of the current $H_i$, ask it
of the actual helper. Remove the affected leaves from this round's
list regardless of the reply. Any such leaf that remains possible
has one fewer unread position. Keep the **original** $z_0$ for
the entire round even when real replies disagree with it.

Otherwise sample $m$ indices independently and uniformly from the
list. Apply the two counting bounds from DT64.

* A run with frozen $z_0$ has at most $t$ helper probes, so a
  sample's $H_i$ intersects that path with probability at most
  $1/m$. Choose the list of samples so that each such path is
  touched by at most $k=4(t+1)$ sample indices.
* For every B transcript of length at most $b$, let $V$ be its
  possible labels. If $V$ intersects at least half of the listed
  $S_i$, require more than $k$ samples from those intersected
  indices. This holds simultaneously with the first condition
  for some sample list by the same union bound.

Compute the vector of results at $z_0$ and the sampled $z_i$.
The source runs only on the base string and the at most $k$
sample positions touching that path. Its standalone B replacement
costs at most $b$. At most $k$ sampled entries differ from $c$.
Whenever the new transcript permits any label in a sampled $S_i$,
that entry **must** differ from $c$ by correctness at $z_i$.
Thus fewer than half of the listed leaves can still be possible.
Remove impossible leaves and continue.

## Termination

Each list starts with at most $2^t$ entries. This gives $O(mt^2)$
coordinate purchases and $O(t)$ vector steps per round. When the
list empties, every surviving opposite leaf has lost at least one
unread position since the beginning of this round. If leaves of two different colors
still survive, pick one of each. At every previous round at
least one of the two lost an unread position. They started with
at most $2t$ in total. Thus at most $2t+1$ rounds suffice,
independently of the number of output values.

The helper need not literally be a cube if its promise allows
the same flips to be made. For example, it works with independent
multi-valued coordinates encoded as separate fixed-length words
if each specified word can be completed consistently and one
charges the full word length when reading a touched coordinate.

## DT67 · Standalone bits already suffice

For **both** DT64 and DT65 it suffices to transfer Boolean functions
alone, even for a unique output with a larger finite alphabet.
A source tree has at most $2^t$ leaf values. In the vector computation
only $k=4(t+1)$ sampled entries can differ from the base answer.
Use $t$ bits for the base and $k$ pairs of an index and a value,
in increasing index order, padding unused slots with index zero.
This is a canonical encoding of the function's result, independent
of the private representation. It uses

$$
           r(m)=t+k(\lceil\log_2(m+1)\rceil+t)
$$

bits. Each bit can be computed on A in at most $u$ probes since
A can compute the whole vector. If $p$ bounds the cost on B of
every such Boolean function, reading the encoding costs at most
$b=p\,r(m)$. This budget covers an individual frozen answer too.

The sample list must be long enough to count the resulting B
transcripts. Choose $m$ a power of two large enough that

$$
           m\ \ge\ 64\big(2+t+(L+1)p\,r(m)\big).
$$

Such an $m$ is polynomial in $t,p,L$. For example
$\lceil\log_2(m+1)\rceil\le 2\sqrt m$ for powers of two,
so it suffices that
$\sqrt m\ge64(2+t+(L+1)p(t+k(t+2)))$.
Use $D=1+(L+1)b$ and this value of $m$ throughout the proofs.
The same sampling bounds hold. The counting argument covers
adaptive transcripts of the whole sequence of bit computations,
not just one test at a time.

## Remaining question

**DT60.** Can arbitrary promised helpers with more than polynomially
many bits of private information defeat transfer for a unique bit?
Neither many legal strings alone nor a promise on a short description
can do it. In particular any such counterexample with short B
addresses must use both large private information on the helper
side and constraints that prevent the local changes above.
[DT68](conflict-core.md) further shows why only constraints
that exclude conflicting pairs of paths need to be retained.

[Finite checks](check_helpers.py) test the elimination and
unread-position accounting on small decision trees.

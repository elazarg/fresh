# Equality with short addresses

**DT61.** In the [binary probe model](rectangle-transfer.md),
suppose every A input and every independent helper input carries
a label. Each label may have many private representations. Suppose
a joint A algorithm decides equality of the labels in $t\ge1$
probes. B replaces A with the same label set. Put

* $u=t(1+4(t+1))$,
* $b$ equal to the largest optimal B cost for a standalone
  **function** of A cost at most $u$,
* $2^L$ an upper bound on the size of the B probe menu, and
  $D=1+b(L+1)$.

Then B can decide equality with the helper in

$$
                 O\big((1+t)D\max\{t,b\}\big)
$$

probes. In particular polynomial transfer of functions suffices
for equality when B addresses have polynomial length in $t$.
There is **no** bound on the size of the A or helper menus,
or the number of private representations. The proof generalizes
the counting argument in [DT59](functions-only.md#dt59--why-a-short-address-changes-this-example).

## The possible common labels

Maintain a set $V$ containing every still possible label on which
the two inputs could agree. It need not contain either actual label
when they differ. Initially take the intersection of the two label
sets. It has size at most $2^t$. Indeed each accepting leaf of the
joint algorithm is a rectangle of private inputs. A nonempty
accepting rectangle can witness only one common label.

For any $v$ in the intersection we have the following tests.

1. Fix a helper representation of $v$ in the source tree. This
   tests $[y=v]$ on A for at most $t$ probes, hence on B for at
   most $b$.
2. Fix an A representation instead. This tests whether the helper
   label is $v$ in at most $t$ probes.

When $|V|\le 8D$ use these tests for each candidate and stop.
Otherwise write $s=|V|$.

## Either the helper shrinks the list …

Can an A-only tree of depth $t$ force the number of remaining
members of $V$ down to at most $s/(8D)$ on every path? Start
from the entire A input domain, including labels outside $V$.

If **no**, backward induction supplies fictitious A replies
keeping more than $s/(8D)>1$ candidates possible. Run the source
tree with these replies and actual helper probes. It cannot accept
since distinct surviving labels are compatible with the same helper.
On rejection none of the surviving labels can equal the actual
helper label. Remove them from $V$ at a cost of at most $t$ probes.

## … or a function does

If **yes**, take a witnessing A tree. We want to mark a set
$P\subseteq V$ with two properties.

* Every leaf of this tree still permits at most $4(t+1)$ marks.
* Every B transcript of length at most $b$ consistent with at
  least $s/2$ members of $V$ still permits a mark.

Mark each member independently with probability $p=8D/s$.
At a fixed A leaf the mark count $X$ has mean at most one and
$\mathbb E[2^X]\le e$. Thus the probability of violating the first
condition somewhere is at most $2^t e/2^{4(t+1)}$.
For the second there are fewer than $2^D$ transcripts, counting
addresses and replies, across **all** B algorithms of this depth.
Any specified large one misses all marks with probability at most
$\exp(-ps/2)=\exp(-4D)$. The two failure bounds sum to less than
one. The case of a menu with only one possible probe can also
be counted with $L=0$. A finite search finds a deterministic marking.

On A compute the function returning $y$ if $y\in P$ and a miss
symbol otherwise. Use the witnessing tree, then test each of the
remaining marked candidates individually. This costs at most $u$.
The function is total and independent of **which** private A path
was taken. Its B algorithm therefore costs at most $b$.

On a hit use the helper test for that label and finish. On a miss
intersect $V$ with all labels consistent with the new B transcript,
viewed even in isolation. None of them can be marked. Hence fewer
than $s/2$ candidates remain. Counting all transcripts was necessary
because the B algorithm could depend on the entire marking.

Every nonterminal round removes at least a $1/(8D)$ fraction.
Starting from at most $2^t$ labels gives the claimed bound including
the final scan. Local work such as finding trees and computing
consistent projections is free.

## Which part uses equality?

A mark has two jobs. It can be recognized on A by freezing one
helper input. Once it is recognized, the helper can settle the
whole task. Both facts hold on the entire domain. A general
Boolean matrix may have no column singling out a row, and a
positive rectangle may contain many rows.

**DT60 remains open for general unique bits.** A counterexample
with polynomial B addresses would have to go beyond equality.
The following extension covers sparse columns and more.

**Update.** [DT64](helper-size.md) and [DT65](helper-cube.md)
instead constrain the helper, dropping the recognition hypothesis
on rows. The [remaining case](helper-cube.md#remaining-question)
requires a large promised helper.

[Finite checks](check_transfer.py) include simultaneous marking
for overlapping projected leaves and private B representations.

## DT62 · Cheap recognition of individual rows

The argument extends to any finite **unique** output $F(y,z)$,
where $y$ is the device label and $z$ may be the full private
helper input. Identify labels with the same function $F(y,\cdot)$.
Call each equivalence class a row. Suppose that for each row $R$
the predicate $[y\in R]$ costs at most $a$ on A over its **whole**
domain. There is no assumption that A can efficiently identify
which row it holds.

Take $u=t+4(t+1)a$ and define $b,L,D$ as before with this budget.
If there are $q'$ rows, then the joint B cost is at most

$$
             O\big((1+\log q')D\max\{t,b\}\big).
$$

Moreover $q'<2^D$. For each row choose one accepting B transcript
of its membership test. No such transcript can serve two distinct
rows since its compatible private inputs are determined by the
addresses and replies alone. Consequently polynomial $a,b,L$ imply
polynomial joint cost regardless of the original size of the domain.

### Keep only rows whose result is still uncertain

Initially $V$ contains all rows. For every row removed we preserve
one of two guarantees.

* The row is impossible for the actual B input, or
* its output is fixed across all helper inputs consistent with the
  external probes made so far.

The second guarantee can be retained forever since future probes
can only narrow that set.

As before, ask whether a depth-$t$ A tree can force at most
$|V|/(8D)$ remaining rows from $V$. In the positive case repeat
the marking proof on rows. An A leaf has at most $4(t+1)$ marked
candidates to test at price $a$ each. Return the marked row or a
miss. On B a miss removes more than half the rows by impossibility.
On a hit freeze an A representative of that row and use the
actual helper to finish in at most $t$ probes.

In the negative case run the same fictitious A simulation on the
helper. For **every** surviving row from $V$ and **every** helper
input consistent with this run, pairing the corresponding private
inputs reproduces the same source leaf. Thus its output is fixed
on all these rows. Remove them under the second guarantee. It no
longer matters which output was observed.

When at most $8D$ rows remain, test each row individually on B,
finishing on a hit as above. If none matches, pick any helper input
consistent with the accumulated external probes and freeze it in
the source algorithm. This gives a standalone function on labels
of cost at most $t$ on A. Its B replacement returns the right
result since the actual row has the second guarantee. This final
step avoids testing membership in the union of all previously
settled rows.

### Consequences and the open case

For a Boolean task with at most $h$ distinct positive rows per
column, every nonzero row can be recognized in at most $ht$
probes on A. Choose a positive column, then for each of the at
most $h-1$ other positive rows there choose a column distinguishing
it from the target row. Test the prescribed bits by freezing the
corresponding helper inputs. A possible identically zero row can
be omitted from $V$ from the start since its result is fixed.
The transcript count then applies to the nonzero rows alone.
The same reasoning applies after exchanging the two colors.

More generally it suffices that each nonconstant row can be
singled out by a polynomial number of columns. A counterexample
to DT60 needs rows hard to recognize individually even though
their entry at any fixed column is cheap. The existence of such
rows by itself does not imply a gap. For example a vector of
$2^n$ independent bits has hard singleton predicates with direct
bit access, but a helper revealing its index in $n$ probes allows
immediate evaluation.

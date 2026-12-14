# A reversible machine can be forced to remember a previous answer

[Delay lower bound](delays.md) · [The conjecture](group-layers.md#er116--does-the-delay-bound-suffice-for-every-block-group) · [Error dependence](fork-products.md)

**ER116 is false.** A six-state language has delay height one, yet
requires $2\log_2 n+O(1)$ bits at **every** fixed simultaneous error
$\epsilon<1/2$. An individually requested answer takes bounded memory
at every fixed positive error. The missing cost appears when the machine
must remember which of two answers it gave *one tick ago*, even though
the current answers agree.

Use the [same model](random-classes.md). Each update conditional on
the tick, incoming letter and free random program is a permutation
on $W$ states, with padding if needed. For each fixed word of length
at most $n$, with probability at least $1-\epsilon$ every prefix answer
must be right. All inputs below are fixed independently of the program.

## ER117 · A six-state counterexample

Ignore blanks. The word must alternate an opening letter and the
common closing letter $a$. The opener is either $d$ or $e$, and must
be the **same** at every opening. Report yes throughout a valid run,
except while an $e$ is waiting to be closed. Any violation gives a
permanent no.

| State | $d$ | $e$ | $a$ | Report |
|---|---|---|---|---|
| Start | D | E | Dead | yes |
| Left | D | Dead | Dead | yes |
| Right | Dead | E | Dead | yes |
| D | Dead | Dead | Left | yes |
| E | Dead | Dead | Right | no |
| Dead | Dead | Dead | Dead | no |

The blank fixes every state. All six are reachable and minimal.
A prefix has a valid continuation to yes exactly when it is still
alive. The sets of letters that keep it alive distinguish Start,
Left, Right and Dead from one another and from the pending states.
The latter have different reports.

**Individual error.** Track whether the next nonblank should open
or close by parity. Before each toggle add a fresh independent uniform
field element to a register if the letter violates that expectation.
Keep two more random sums recording $d$ and $e$ occurrences. Reject
for a nonzero violation sum or if both letter sums are nonzero.
Otherwise reject only if pending with a nonzero $e$ sum. At a fixed
prefix every nonempty sum is uniform, so error is at most $3/p$ over
a field of prime size $p$. Undo the parity toggle before undoing the
sums. Thus the task belongs to the live block-group class by
[ER102](random-classes.md#er102--two-tests-determine-the-individual-error-class).

**The old bounds.** In the [exact graph](regular-classes.md) a path
can pay once entering an arm and once entering Dead. For instance
Start and Left both go to D on $d$, then D and Dead go to Dead on
$d$. So the exact degree is two. For a [delay](delays.md), a block
must send two states to the same one and fix that destination, with
different reports somewhere along the block. If the destination stays
alive then opening parity must agree at the start, and all opening
letters read must be compatible with both states. A common closing
letter cannot merge D and E. The only distinct live sources that
can coalesce alive are Start and one closed arm. They report the
same throughout any common valid merging block. Hence every delay
ends in Dead, and one is possible. The delay height is one.

### Two independent choices of time

Use $m$ two-tick slots, followed by $m$ ticks. Write $-$ for blank.
For each arm $x\in\{d,e\}$, start index $i=0,\ldots,m-1$, and
failure index $j=0,\ldots,m-1$, use
$$
              (--)^i (xa)^{m-i}\; -^j a^{m-j}.
$$
Here $(--)$ means two blanks. These $2m^2$ words have length $3m$.
For each fixed program call a word good if its **entire** run is
correct. Final states of good words with different $j$ are disjoint.
Undo the common suffix to just before the later failure. Only the
earlier run is dead. At fixed $j$, different arms are also disjoint.
Undo through the last closing $a$ of the slot section. The pending
answers were different.

Within one arm and one $j$, process the good words in increasing $i$.
Call a word a repeat if its final state occurred earlier in that list.
**At most one arm can repeat at any given $i$.** Indeed, a repeat
implies by undoing the common suffix that the all-blank state after
$i$ slots equals an earlier launched run's state there. At $i>0$,
that earlier run just read $a$. If both arms repeat, their earlier
runs meet in this same state after reading the same $a$. Inverting
that one step would force the two different pending answers to agree.

Thus for each $j$ at most $m$ good words can be repeats. With $G$
good words in total, $W\ge G-m^2$. Averaging over programs,
$$
              W\ge (1-2\epsilon)m^2 .
$$
Taking $m=\lfloor n/3\rfloor$ and using the exact upper bound proves
the claim. The argument never assumes a program is good on every word.

### What the group test detects

In a one-counter assignment of [ER115](group-layers.md#er115--use-what-the-sketch-actually-reports)
the live arms must share the starting level. Each arm needs a later
level for Dead. In either arm the crossing annotation on the initial
opener is also possible on that arm's internal opener, since Start
projects to the corresponding closed state. Thus each repeated pair
can carry a fixed annotated word $D'a$ or $E'a$, respectively, with
the closing symbol generic. A common positive power sends both pairs
to the group identity. Just before their last $a$, the group elements
must therefore be the same inverse, but the answers differ. The test
needs two levels of change, and here that extra cost is genuine.

## ER118 · Detecting this obstruction in other tasks

Here is a sufficient test on any complete minimal DFA. It also
works directly on residual states without the block-group hypothesis.

1. Find a state $u$ with a nonempty loop. Find two equal-length
   nonempty blocks $x,y$ which send $u$ to $p,q$ respectively and
   fix their respective endpoints. They must have a common nonempty
   suffix. At some aligned cut with this suffix still to read, the
   two steady runs from $p,q$ have different answers. It suffices to
   compare just before the identical closing letter.
2. Require $f(p)=f(q)$ and a common nonempty waiting block fixing both
   $p,q$. Find a common nonempty block $v$ taking $p,q$ to $s,t$ respectively
   and fixing $s,t$. Both pairs $p,s$ and $q,t$ must have opposite
   answers.

Then simultaneous width is $\Omega(n^2)$ at every fixed error below
one half. Repeat the first blocks so each launch includes at least
two copies, exposing the steady disagreement even on the very first
launch. Match waiting lengths by positive powers of the initial loop and
launch blocks. After the launch section use the common waiting block
before switching to $v$, again matching lengths by powers. The proof of ER117
then applies, with constant-length blocks and a fixed
prefix reaching $u$.

The [implemented test](group_layers.py) specializes to a shared idle,
two opener letters, a common closing letter, and a one-letter failure.
It certifies a lower bound whenever the pattern occurs, without
requiring the whole DFA to have six states. More general systems of
repeated choices lead to an [error-dependent hierarchy](fork-products.md).

[Checks](check_forks.py) · [Research overview](../GENERAL.md)

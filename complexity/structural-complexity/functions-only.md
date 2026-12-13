# Every function can agree and equality can still fail

**DT55.** Take deterministic worst-case binary probes, one device
replacement, an independent helper and free local computation as in
[DT50](rectangle-transfer.md). There are devices A and B on the
same private inputs with **identical optimal costs for every
single-valued function** of their answer, regardless of output size.
Yet a joint equality test costs $\Theta(\log N)$ on A and
$\Theta(N)$ on B. Thus even polynomial transfer for a unique bit
can require tests beyond all standalone functions.

## One extra hint

Let $N=2^n$ with $n\ge 2$. The labels $y$ comprise $N$ ordinary
groups $P_i$ of size $N$ and one common group $C$ of size $2N$.
An ordinary label is $(i,j)$. A hidden hint $i$ certifies that
$y\in P_i\cup C$. On a common label *every* hint is possible.

Both devices have a unit membership probe for every set containing
at most one label per group, counting $C$ as one group. This includes
singletons. Only A has access to the hint. It has a private
$m$-bit string $s$, where $m=n+1$.
A can read any bit of $s$. Given a proposed string $v$, it can
read any one bit of the hint if $v=s$, receiving zero otherwise.
Both kinds of probes cost one. Every string is legal independently
of the label and hint. The same hidden data can be present on B.

### Delaying a lucky guess

In simulating A keep a set of possible strings. On a string-bit
read choose a largest surviving side, breaking ties deterministically.
On a guess with at least two possibilities left, remove the guessed
string if present and answer zero. Each probe leaves at least half
the possibilities. Thus at least $m$ probes to this mechanism are
needed to reach a singleton. Every reply so far is consistent with
every legal hint. Once a single string remains, fix it. This is a
choice of hard private data along the run. It does not restrict
what an algorithm is allowed to ask.

## Why every function costs the same

B queries are available on A. For the converse take a depth-$t$
A algorithm for a function $f$. Run the string rule above. Follow
the path with all membership replies negative until either the tree
stops or the string becomes fixed. Pad impossible branches by
immediate leaves if needed.

**If the tree stops first**, B can follow that path, simulating
string operations for free. If a membership test actually returns
yes, at most $N+1$ labels remain. Follow the original algorithm
until termination or until the string first becomes fixed. In
the latter case at least $m$ probes have been saved. Since every
subset of the positive set is an allowed test, those savings
suffice to identify the label by binary splitting.

**If the string becomes fixed first**, continue the all-negative
membership path for each possible hint $i$. Use the fixed string
for all further string operations. Write $a_i$ for that path's
output. On the whole path, including the initial part, at most
$u=t-m$ membership tests occur. Each removes at most one element
of $P_i$ and at most one of $C$. Thus apart from at most $u$
exceptions **in each group**, $f$ is $a_i$ on $P_i$ and on $C$.
This holds even if no label survives a path.

* If $u<N$, any two surviving common sets intersect since
  $|C|=2N>2u$. Uniqueness forces all the $a_i$ to agree.
* If $u\ge N$, choose $a$ from any one negative path. At most $u$
  common labels differ from it, and each ordinary group has only
  $N\le u$ labels anyway.

Thus one default $a$ works with at most $u$ exceptions per group.
B lists the exceptions in each group. Test the first exception from
each group together, then the second from each, and so on. After
at most $u$ tests, either return the default or resolve one positive
set of at most $N+1$ labels. Binary splitting takes at most $m$
further bits. The total is at most $u+m=t$.

The argument counts exceptions on the original input domain.
Applying it only after the first string purchase could fail because
earlier tests may already have depleted the common group.

## A joint task

Let the independent helper hold an ordinary label $x=(i,j)$.
For a named group $h$ a binary probe tests $[i=h]$ or returns
one named bit of $j$ if $i=h$, zero otherwise. The caller must
return $[y=x]$. All pairs are allowed.

A reads the string and the whole hint, tests the indicated group
on the helper and, on a match, reads $j$ there and asks a singleton
test.
This costs at most $m+2n+2$. B needs at least $N$ probes.
Answer all queries negatively. An untouched helper group remains
and fewer than $N$ labels in that group were tested. Take $x=y$
there or change $y$ to an untested common label. Conversely B can
scan the helper groups, read the column and test the label in
$N+n+1$ probes. The same negative answers work on A for fewer
than $m$ probes by the string rule, proving its matching order.

The extra hint is itself a search task. Return any $i$ such that
$y\in C\cup P_i$. On B fewer than $N$ negative probes leave a
label from every ordinary group. At least two groups require
different replies. In this sense the search step in DT50 is
essential.

A membership address can list a different label for every group,
using $O(N\log N)$ bits. The separation concerns binary replies
with free addressing. [DT57](compact-lists.md) studies a different
question with short addresses and agreement even on search tasks.

[Finite checks](check_transfer.py) test the default argument and
compare optimal function costs directly on a small instance.

## DT59 · Why a short address changes this example

Keep A and the helper fixed. Allow **any** binary replacement B
whose menu has at most $2^L$ probes. Suppose B can compute the
following functions in at most $b\ge1$ probes. Mark one ordinary
label in each of any collection of groups. Return the actual
label if marked, and a common miss symbol otherwise. On A this
takes at most $m+n+1$ probes. Read the hint, then check the one
possible marked candidate by a singleton probe.

Then the joint equality task costs at most

$$
                  2nb+4D+n+b+1,\qquad D=b(L+1)+1.
$$

In particular, with constant-factor transfer of standalone functions
and a linear equality lower bound, the address length on B must be
$\Omega(N/\log N)$ in this example. The hint's own address length
on A is small. Its ability to select from a large family of cheap
**functions** is what puts pressure on the replacement menu.

### A function that shrinks many groups at once

Keep the private B inputs consistent with all probes so far. Let
$V_i$ be their projected labels in $P_i$. For each nonempty $V_i$
mark one uniformly random member, independently. Fix any possible
further transcript of at most $b$ probes, including addresses and
replies. Let $W_i\subseteq V_i$ remain after its restrictions.
The probability of missing all marks on those remaining labels is

$$
 \prod_{i:V_i\ne\varnothing}(1-|W_i|/|V_i|)
 \ \le\ \exp\left(-\sum_{i:V_i\ne\varnothing}|W_i|/|V_i|\right).
$$

There are fewer than $2^{b(L+1)+1}$ candidate transcripts, including
shorter ones. Thus some marking has the following property for
**every** transcript avoiding its marks.

$$
                       \sum_{i:V_i\ne\varnothing}|W_i|/|V_i| < D.
$$

This counts transcripts across all algorithms. It remains valid when
the chosen function determines which algorithm we run. Find such
a marking by finite search and run its B algorithm. If it returns
a label, compare it to the helper in at most $n+1$ probes. If it
returns a miss, every remaining label avoids the marks. The inequality
therefore applies.

Repeat for $2n$ misses. Each group still nonempty at the end can
have shrunk by a factor strictly greater than two on at most $n$
rounds, since it started with at most $2^n$ labels. Thus it
contributed at least $1/2$ on at least $n$ rounds. Summing the
displayed inequality leaves at most $4D$ ordinary groups. Ask
the helper about those groups. On a match read the column and
compute a singleton function on B. If none matches return zero.
This proves the bound. The random choices establish existence of
a deterministic strategy.

**DT60.** Does polynomial transfer of standalone functions suffice
for *all* unique Boolean clients when B addresses have polynomial
length in the source cost? DT59 uses one property beyond the
mere presence of a hint. We can freely choose a different marked
candidate in every group and still obtain a cheap function. In a
general overlapping family of hints these choices may be incompatible.
[DT61–62](short-equality.md) settle all equality tasks and a wider
class of functions with individually recognizable rows.

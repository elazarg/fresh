# Short addresses with identical standalone search costs

**DT57.** The quadratic gap for a unique bit survives a polynomial
bound on address length. For arbitrarily large $N$, binary devices
A and B agree exactly on every standalone search cost. With one
independent helper, equality costs $\Theta(N)$ versus $\Theta(N^2)$.
Each probe address has $O(N^2\log N)$ bits. Even the private inputs
can be restricted to polynomial length with polynomial-time probe
evaluation.

As in [DT50](rectangle-transfer.md), count deterministic worst-case
probes, with free work between probes. Writing a full address can
cost more than reading the reply. These bounds do not charge that
time. The [earlier exact example](private-paths.md) allowed a whole
decision tree in an address. We will need only a list.

## A private string as a clock

For each independently accessible $N$-bit string, consider two
operations. Read one bit, or submit a guess to enable a data probe.
A wrong guess may always be answered zero. As in
[DT55](functions-only.md#delaying-a-lucky-guess), answer bit reads
on a larger remaining side. Reject a guess if at least two strings
remain, discarding the guessed string. Fix ties by a public rule.
Every step leaves at least half the possibilities, so fixing a
string takes at least $N$ operations.

For a guess of several strings together, reject on just one unfixed
string whenever possible. If some fixed string already disagrees
there is nothing to do. All earlier rejections remain sound. A
successful joint guess of $i$ distinct strings therefore requires
at least $iN$ earlier operations on those strings. At the end the
remaining strings can be chosen independently.

## The two menus

Take $N$ a power of two at least 8. Use [DT52](gates.md)'s labels
and Boolean gates $G_y(r,j)$ for now. A variant with at most $10N$
label bits is given below. Every row has a one. A vector $v$ names
one column $v(r)$ for each of $N$ rows. A data probe specifies
a primary vector $v$, a mask $M\subseteq [N]\times[N]$ and a
payload $b$ equal to the constant one or one named label bit.
Its enabled reply on row $r$ is

$$
  G_y(r,v(r))\ b(y)\!
  \prod_{j:(r,j)\in M}G_y(r,j).
$$

An empty mask is allowed. The extra conjuncts make it possible to
continue a simulation after a positive reply.

**A** has a stable row $r$, an $N$-bit row string and one private
$N$-bit string per vector. Read a bit of any string for one probe.
To read one bit of the row, guess its string. To read one data bit,
guess the primary vector's string. Wrong guesses return zero.
All strings and rows are free choices conditional on $y$.

**B** has a table for every list $J=(v_1,\ldots,v_{3N})$. Each
table has its own row, row string, and $3N$ position strings of
$N$ bits each. Read a string bit or request a row bit as on A.
A data probe for position $i$ uses primary vector $v_i$ and supplies
guesses for the first $i$ position strings. The table privately uses
one of two rules, fixed across queries.

* Require the entire prefix to match.
* Require only the last string in the supplied prefix to match.

On success give the enabled bit, otherwise zero. All table choices
are independent given $y$. The second rule allows A to realize a
legal B input exactly. The lower bound will use the first rule alone.

## Exact agreement

**A simulates B.** Give all tables A's row and row string. For
position $i$ use A's string for $v_i$ and choose the last-string
rule. Every B probe now translates to a single A probe.

**B simulates a standalone A computation.** Fix an optimal A tree.
Its depth is at most $N(N+1)+10N\le 3N^2$. Indeed A can try each
constant column by reading its string and testing its gate, then
read the label through a successful gate. The tree can stop there
with any legal output. Remove repeated probes and stop impossible
branches immediately.

First prepare **one** list before interacting with B. For every
possible row $r$, run the tree privately with the following rules.

1. Apply the delaying rule to the row string. For a successful
   row guess, supply the requested bit of $r$.
2. For each vector string use the delaying rule. Record a vector
   when its string first becomes fixed. This happens at most $3N$
   times in total.
3. Return zero on every data test, even when the string is right.

The third rule is provisional. Record in $v_i(r)$ the column in
row $r$ of the $i$-th recorded vector on this run. Pad unused
entries arbitrarily. This defines $J$ across all possible rows.
The recorded **vectors** need not agree between runs. Just their
entries on the actual row will matter.

Now run the A tree on B, using this table.

* While A's row string is unfixed, apply the same delaying rule
  and buy one more bit of B's row string per operation. Return
  fixed string bits and reject wrong guesses for free thereafter.
  By the first successful row guess all $N$ actual table row-string
  bits are available. Use them to ask for the requested bit of
  the actual row.
* While an A vector string is unfixed, each operation on it buys
  one more bit of B's concatenated position strings, in order.
  Reply to A by the delaying rule. Fixed string bits and wrong
  guesses can be answered for free. By the time the $i$-th vector
  becomes fixed, at least $iN$ position bits have been read.
* For a correct data guess on a fixed vector, use its recorded
  rank $i$ and the actual prefix through $i$. Transfer the mask
  and payload unchanged. Until the first positive data bit the
  simulation follows the provisional run for the actual row.
  Hence the primary columns coincide on that row. All ranks so
  far are known from the simulated history even when the actual
  row is still partly unknown.

**After a positive bit** the provisional path no longer predicts
the tree. But the corresponding table position $i$ now has a known
prefix and a primary gate known to be one. Keep that position.
For every further enabled A data probe with primary vector $w$,
ask position $i$ with the original payload and with the graph
$\{(r',w(r')):r'\in[N]\}$ added to its mask. This gives exactly
the required bit. Continue the string rules locally, including
the separate accounting for the row string. No further position
strings are needed.

The resulting path is legal on A at the true $y$. Every simulated
probe costs at most one actual probe. The list was chosen using
only the standalone tree and public information. In a joint task
it could depend on helper replies still to come, which is exactly
where the simulation can fail.

## The joint equality test

Use the helper of DT52. Its independent input is $(x,k)$ with
$G_x(r,k_r)=1$ for every row. Equality guesses $[x=u]$ cost one
bit. Protect each column lookup with its own independent $N$-bit
string. Read a string bit or guess the string to obtain one bit
of the column, with zero for an incorrect guess.

A learns its row and the selected column there, paying for two
strings. It reads a third string for that constant column and
tests the gate. A miss rules out equality. A hit supplies the
label one bit at a time for an equality guess. This costs $O(N)$.
For fewer than $N$ probes the delaying rule prevents any enabled
read. Two tagged labels avoiding the equality guesses give opposite
completions. B has an $O(N^2)$ upper bound by standalone recovery.

**Lower bound on B.** Use the full-prefix rule everywhere. Against
cost below $N^2$ use the string adversary on all tables and lookups.
Activate a table or a lookup when its total number of probes reaches
$N$. Earlier guesses cannot enable a reply. Fewer than $N$ objects
activate in all.

On activation assign a table a row untouched by earlier activated
tables and lookups. Reserve for that row a column outside the first
$N-1$ primary columns on its list. An activated lookup takes the
reserved column if present and otherwise reserves any column in
its row. Return correct row and lookup bits on enabled reads.
Answer all equality guesses negatively and every data probe zero.

In each table let $i$ be the greatest position of any enabled data
probe, zero if none. At least $Ni$ earlier operations on its position
strings were required, so the sum of these maxima is below $N$.
Prescribe zero gates for the primary columns up through each such
maximum on its assigned row. These avoid the reserved columns.
Finish reserving one column per row and prescribe a one there.
There are fewer than $2N$ prescribed cells. Choose a matching
$x$ avoiding all guesses and a different matching label, possible
since $2^N>N^2+1$. With $y=x$ or with the alternative $y$ every
enabled test has a zero primary gate, regardless of its mask.
Both completions give the same transcript.

## Size of the representation

A list has $3N^2$ column entries. The mask and the longest guessed
prefix each cost $O(N^2)$ bits. All addresses therefore have
$O(N^2\log N)$ bits. Two further details let us dispense with large
private storage and a public exponential gate table.

**Sparse private data.** On each device allow at most $3N^2$
exceptions to fixed default records, one record per vector on A
and per list on B. Keep A's row and row string separately.
Any transcript of at most $3N^2$ probes touches at most that many
records. It extends to a sparse input by retaining just those
records. Thus at those depths a correct tree for sparse inputs is
correct on unrestricted inputs and conversely. Both devices can
identify the label within the cap, so all standalone optima and
the claimed joint bounds survive. A record and its address have
polynomial length.

**Explicit gate family.** Work with binary polynomials modulo an
arbitrary monic polynomial of degree $d=3N$. Store its $d$ lower
coefficients, a $d$-bit element $a$, a $d$-bit linear functional
$\lambda$ on coefficient vectors and an $N$-bit tag as the label.
For cell index $j$ from 0 to $N^2-1$, set the gate to
$\lambda(a^j)$, replacing any empty row by ones. This takes
polynomial time even for reducible moduli.

To realize prescribed cells choose an irreducible modulus of
degree $d$, so the quotient is a field. To recall existence, the
roots of $X^{2^d}-X$ in its splitting field are distinct and form
a field with $2^d$ elements. Elements of degree below $d$ lie in
subfields of proper divisor degrees, hence number at most
$\sum_{i=1}^{\lfloor d/2\rfloor}2^i<2^d$ by counting roots of
$X^{2^i}-X$. A remaining element has the required minimal polynomial.

On any specified set of
at most $2N$ indices the powers $a^j$ can be made linearly
independent over the binary field. Each nonempty subset gives
a nonzero polynomial of degree below $N^2$ whose roots are bad
choices for $a$. There are fewer than $2^{2N}N^2<2^{3N}$ bad
choices in total. Prescribe $\lambda$ on these independent
vectors, then extend linearly. Each row has a prescribed one
in the lower bound, so the repair does nothing. Tags give the
required multiplicity. This costs $10N$ label bits in all.

No efficient procedure for finding an optimal standalone tree
is assumed. [Checks](check_transfer.py) exercise the string
accounting, column selection and the finite-field construction.

## The next size threshold

**DT63.** Can identical costs for every standalone search task
still coexist with a quadratic gap for a unique bit when each
device, including the helper, has only polynomially many probes
in the source cost? This would give logarithmic addresses. Even
the option to submit an arbitrary $N$-bit string at once disappears
at this scale. Both the positive transfer argument and the
negative example currently allow arbitrary local computation.

[DT66](menu-size.md) gives an unbounded gap with polynomial
menus, even with some menus only slightly larger than linear.
It leaves the quadratic target open.

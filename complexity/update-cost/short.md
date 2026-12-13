# RU6 · What would a short-stream separation prove?

For total binary streams of polynomial length, eliminating one bit
of memory efficiently is equivalent to solving **two static problems**.
The first decides whether two histories disagree anywhere. The
second gives consecutive names to a set of known size without
requiring a particular order.

The equivalence also says where to search for a counterexample.
If a superpolynomial gap exists anywhere in this model, one exists
where **the spare bit is used at only one cut**.

## The equivalence

Use the [nonuniform gate model](README.md), with public position,
deterministic exact output and $s$ tending to infinity. A short
family has length polynomial in $s$. Efficient means polynomial
maximum gate count per tick. An $s$-bit implementation may be slow
unless explicitly called efficient.

The following three statements are equivalent.

1. **Removal.** Every short family computable with $s$ bits that has
   an efficient $(s+1)$-bit machine has an efficient $s$-bit machine.
2. **One cut.** The same assertion for length at most $2s+3$ when
   the efficient machine uses at most $s$ bits except just after
   input $s+1$, and that cut has exactly $2^s$ residuals.
3. Both of the following static assertions hold.
   * **Existence.** Circuit satisfiability has polynomial-size
     circuits, equivalently $\mathrm{NP}\subseteq\mathrm{P/poly}$.
   * **Numbering.** For every family of sets
     $S_s\subset\{0,1\}^{s+1}$ with exactly $2^s$ members and
     polynomial-size membership circuits, there are polynomial-size
     circuits giving a bijection $S_s\to\{0,1\}^s$ and its inverse.
     Values of the encoder outside the set are immaterial.

No independence of the two static assertions is claimed. Under
existence, any efficient injection in the numbering assertion also
has an efficient inverse by bitwise preimage search. Requiring
lexicographic ranks would be stronger than the numbering requirement
as stated. For the distinction between compression and ranking see
[Goldberg and Sipser](https://doi.org/10.1137/0220034). Here the
question is exact fixed-length numbering by nonuniform circuits.

Clearly 1 implies 2. We prove the other implications below.

## From two static solutions to a compiler

At any cut a physical name is an $(s+1)$-bit string, padding
shorter states if necessary. Reachability asks if some prefix
gives that name. Inequivalence of two states asks if some suffix
gives different answers. Both tests reduce to satisfiability by
unrolling the given efficient machine, whose total size is
polynomial in $s$. Under existence both therefore have small
circuits, as do their negations.

Mark a name exactly when it is reachable and no smaller reachable
name has the same future. This is another satisfiability test with
the previous circuits substituted. It also has small circuits.
The set of marked names has size at most $2^s$ since an $s$-bit
implementation exists. Extend it to exactly $2^s$ by adding an
initial segment of the unmarked names. One hardwired threshold
suffices, with a flag for adding none. No counting algorithm is
needed to *find* this threshold in the nonuniform model.

Apply numbering to the extended set at each cut. Decode the compact
input, run one large-machine update, then find the least reachable
name equivalent to the result. To find it, test existence of a
suitable name beginning with each successive candidate prefix.
This uses a polynomial number of calls to one satisfiability
circuit with a parameterized instance. Encode the chosen name for
the next cut. Totality guarantees that a representative works for
every next bit. The first state can be hardwired and the last
output computed directly.

There is no uniformity requirement across positions. A polynomial
size bound for all cuts of a given family follows by taking the
worst cut at each $s$. Its extended sets still have polynomial-size
membership circuits, so the numbering assumption applies to that
family. Thus 3 implies 1.

## From a single cut to satisfiability

Start with any polynomial-size verifier $V(x,z)$ on $n$ instance
bits and $w\ge1$ witness bits. Put $h(x)=\bigvee_z V(x,z)$.
We need **no verifier for no-instances**. Write
$$
          s=n+w+4,\qquad N=2^s,\qquad
          K=|\{x:h(x)=1\}|,\qquad B=N-K .
$$
Only the one integer $K$ is hardwired. We use this advice to
control the exact number of distinguishable histories.

Read an $s$-bit integer $i$, then a bit $t$. Put $j=\min(i,B-1)$.
Label $j$ by an $s$-bit string. Recall $B>2^n$. The suffix chooses
one of the following tests.

* A data test asks for any coordinate of $j$.
* A witness test with supplied $z$ answers
  $t[j<2^n]V(j,z)$, using the low $n$ bits as the instance.

For different $j$ the data tests separate the histories. For a fixed
$j$, toggling $t$ makes a second residual precisely for an accepting
instance. Therefore the total is $B+K=N$.

An efficient machine stores $i$ as it arrives and then $(j,t)$.
Here and below the following concrete suffix avoids a second large
cut. Read a bit choosing the low or high part of $j$, where the
low part has $n$ bits and the high part $s-n$ bits. Retain the
chosen part and its type, and a bit enabling the witness test only
for a low choice with $t=1$ and $j<2^n$. For $n\ge2$ this takes
at most $s$ bits. Read a second bit selecting data or witness.
For the data test read a mask and output its inner product with
the chosen part, padding by zeros. This includes coordinate tests.
For the witness test output zero if disabled and otherwise use the
first $w$ mask bits as $z$. A mask of length $\max(n,s-n,w)$ suffices.
After the second selector, the data branch stores the chosen part
in a common padded layout and one mode bit. The witness branch
stores $x,z$ and at most two control bits. Both fit in $s$ bits,
and the final predicate has a polynomial circuit. Including the
mask the length is at most $2s+3$.

Thus $s$ bits suffice abstractly, with the only large layer
compressible by naming its $N$ residuals. By 2 there is an efficient
$s$-bit machine. For each $x$, compare its physical states after
$(i=x,t=0)$ and $(i=x,t=1)$. Equality means no witness exists.
This is forced since all $N$ available names are occupied by
different residuals. Unrolling those two prefixes gives a polynomial
circuit for $h$. Take $V$ to be the usual polynomial-time check
of an assignment to a circuit of description length $n$, padding
witness lengths to $n$. The advice $K$ and all cut choices are
constants in the resulting nonuniform circuits. Unused parameter
lengths can be filled by the same construction with a trivial
verifier. This proves existence.

[Even exponentially many vacant names can be tolerated in this reduction.](slack.md)

## From a single cut to exact numbering

Let $S_s$ be as in assertion 3. Load $s+1$ bits $x$. At this cut
the desired state is $f(x)$ for any small circuit mapping the cube
onto $S_s$ and fixing every member. For example, send all nonmembers
to a single fixed member. Read one more bit selecting the high or
low half of $f(x)$, then a mask of length $\lceil(s+1)/2\rceil$
for its inner product with that half, padding the shorter half.
All $2^s$ members have distinct residuals. After the selector,
the chosen half fits in $s$ bits and its inner product can be
accumulated in place. Thus this task satisfies 2.

The small machine's state on $x\in S_s$ is an injective $s$-bit
encoding, hence a bijection. To decode any such name, start the
small machine in that state and run the suffix on each coordinate
test. The $s+1$ answers reconstruct the member. Both directions
use polynomial-size circuits. This completes 2 implies 3.

### The numbering obstruction can use a pure cache

If desired the larger machine in this last construction can be
made to distinguish exactly the residuals at **every** layer.
The only issue is before the $(s+1)$st input, since the simple
fallback might already have merged some residuals.

For each last bit $b$ choose a list of $O(s)$ translation masks
$A_b$ including zero. Send $x=(u,b)$ to the first $x\oplus a$
in $S_s$ with $a\in A_b$, zero mask first. Choose the lists with
two properties.

* Every input has a hit in its list.
* The sets of nonzero pairwise XORs within the two lists are disjoint.

Such lists exist for large $s$. Take $2s+4$ independent uniform
masks per list besides zero. The union bound for any missed word
is at most $2^{s+1}2^{-2s-4}$. A coincidence of nonzero differences
has probability at most $O(s^4)2^{-s-1}$ by independence across
lists, considering distinct index pairs. Fix good lists as advice.

Now if $u,u'$ have identical continuations for both last bits,
$u\oplus u'$ padded by a final zero belongs to both difference
sets or is zero. Hence $u=u'$. All earlier prefixes are also
distinguishable by completing them with common bits. After the
selector store precisely the chosen padded half and then the unused
coefficients and partial parity. Those are the exact residuals of
the inner product. This gives the strengthened property.

## Circuit consequences

If $\mathrm{PP}\subseteq\mathrm{P/poly}$, both static statements
hold. In fact a threshold on the number of accepting inputs of a
circuit is in PP. For a circuit on $m$ bits and threshold
$1\le k\le 2^m$, add a selector and accept $2^m-k$ inputs on the
extra branch, using the at-least-half convention. Adjust by one
for strict majority. Thus one can test nonemptiness and also rank
a member by counting smaller members and binary searching. The
inverse follows by binary search on the cumulative count.
See [the majority definition of PP](https://cs-people.bu.edu/~mbun/courses/535_F23/lectures/lec20.pdf).

Consequently a superpolynomial short-stream gap would imply
$\mathrm{PP}\not\subseteq\mathrm{P/poly}$. Conversely
$\mathrm{NP}\not\subseteq\mathrm{P/poly}$ already implies such
a gap. An exponential circuit lower bound for an $n$-bit predicate
with polynomial-size verification and $O(n)$ witness bits gives
an exponential gap in $s$ by the single-cut construction.
The superpolynomial gate separation remains conditional.

The [membership-access result](oracle-numbering.md) rules out one
route to the numbering assertion. Any fixed number of alternating
quantifier blocks fails for arbitrary tables, even with polynomial
advice. The issue for small, inspectable membership circuits is open.

[Checks](check_short.py) · [Overview](README.md)

# A polynomial length test on unrestricted bits

**DT16.** For every explicit device A and nonnegative integer
$p$ we can construct a single Boolean function $F_{A,p}(y,z)$.
Here $z$ ranges over **all** binary strings of a fixed length,
independently of the hidden input. Each external probe reads
one coordinate. For every replacement B,

$$
\min\{D_B(F_{A,p})-D_A(F_{A,p}),p+1\}
=\min\{\Delta(A,B),p+1\}.
$$

Length, construction time, and evaluation time **given** $y,z$
are polynomial in the A table size and $p$. Thus $p=0$ gives
one test for every zero-overhead comparison out of A. With
$p=|Q_B|$ the difference is exact. This does not bound the
cost of finding an optimal decision tree for the test.

The [search-to-bit transformation](unrestricted.md) allocates
space per possible output. A conversation may have exponentially
many transcripts. The trick is to name a row of A that replays
the conversation and to ensure the algorithm really read the
words it would have to report.

## The short search problem

Use the [conversation from DT10](online.md#the-external-input).
Write $m=|Q_A|$, $n=|X_A|$, $a$ for the maximum arity, and
$b=1+\lceil\log_2(m+1)\rceil$. The root and $m$ further
layers have in total $N=1+2m(a+1)$ entries. Each entry has
a routing bit and a request code, together $b$ fields. Each
next address consists of the preceding routing bit and a
reply index, or blank after stopping. The path always visits
$m+1$ entries, with $j$ active replies, $0\le j\le m$.
The caller stops at STOP or a nonsplitting request.

Add an independent **tag bit** to every entry. It has no
effect on routing. Price each field and tag respectively at

$$
W=m+p+1,\qquad H=(m+1)bW+m+p+1.
$$

As usual a price means the parity of that many unrestricted
coordinates. Keep the $m$ ordinary bits of DT10. Set

$$
P=(m+1)(H+bW),\qquad T=P+m.
$$

For any row $u\in X_A$, replay the path answering every
active question as $u$ would. Let $U$ be all rows consistent
with those replies. Require an output $(u,s)$ such that

* $y\in f_A(U)$, and
* $s$ is the parity of all visited fields and tags and the
  first $m-j$ ordinary bits.

There are just $2n$ names. The named row need not have
answer $y$. For example A follows its actual replies and at
the end names **any** row of the resulting $U$. It can do
this from its transcript, spending exactly $T$.

## Why the short output forces the entire transcript

Consider any solver within $T+p$, using the equivalent weighted
model. Fix a leaf and its output $(u,s)$. Every completion
follows a well-defined path when replayed on $u$.

1. Every tag on every such path was read. Flipping an unread
   visited tag preserves that path and changes the checksum.
2. Only one tag per layer was read. An additional tag would
   cost more than the entire remaining budget after paying for
   $m+1$ tags. Thus **all completions use exactly the same
   addresses**. The next addresses specify all replies and
   blanks, hence also $j$.
3. Every visited field was read. Otherwise flip it. The output
   row is fixed and the new completion must use the same
   addresses by step 2. The checksum then changes. The same
   argument forces all $m-j$ required ordinary bits.
4. No field of an unvisited entry was read, since $W>m+p$
   and the visited entries already cost $P$.

These arguments use independence of the external coordinates
from each other and from the device. The two different prices
matter. Merely taking the parity of the transcript would leave
open the possibility of moving to another path when a field
changes.

We can now recover the entire DT10 output at the leaf. Run
the [same extraction](online.md#why-a-fast-algorithm-must-commit-online).
A first touch of a new layer has to follow its predecessor's
routing bit, since a contrary setting could exclude the touched
address. The first touch commits the previous reply before
revealing any part of the new entry. The answer inclusion
test holds by the definition of $U$. An immediate STOP after
$i$ commitments costs $P+m-i$ externally, leaving at most
$i+k$ B probes under budget $T+k$ for $k\le p$.
An initial STOP forces $D_A=T$. This proves the threshold
formula for the short search problem.

## Finishing with a single bit

The number of external coordinates so far is $E=N(H+bW)+m$.
Apply [DT18](unrestricted.md#one-fixed-test-for-all-replacements)
with $2n$ names, original query bound $M=\max(E+m,T+p)$,
and block price $2M+1$. Use its shared tail. This adds less
than $4n(2M+1)$ coordinates and adds exactly $2n(2M+1)$ to
A's optimal cost. Any algorithm on B within $k\le p$ of this
new cost yields a search algorithm within $k$ of $T$.
The reverse implication follows by online simulation.
This proves the claim. $\square$

The function can be evaluated by replaying once per candidate
row and checking the two possible checksums, then applying
the DT18 formula. In particular it has a polynomial-size
Boolean circuit constructible from the table. No enumeration
of B, transcripts or optimal strategies is needed.

[Finite checks](check_composition.py) enumerate possible
certificates in a two-layer example, including certificates
that try to leave the route undecided.

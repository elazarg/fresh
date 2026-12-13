# How quickly can you learn something useful?

**DT6.** Consider two implementations that agree on the optimal
worst-case cost of computing **every single-valued function**
of their answer. Even the complete [return profiles](calls.md)
of all these functions agree. And returning the original answer
takes exactly the same optimal time on every input.

How much could they differ if the caller is prepared to accept
any correct piece of information?

## A trit hidden in a binary word

Let $n\ge2$. The input consists of two unrestricted binary
words of length $n$. The answer $y$ is the number of ones
in the first word, reduced modulo three. Let $u$ be the
parity of the second word. Both menus allow individual bit
reads on **both** words. The second menu adds a flag question

$$
q=\begin{cases}
0 & y=0,\\
1 & y=1,\\
u & y=2 .
\end{cases}
$$

The extra question is a resource. If questions must be coordinate
reads, store $q$ as a redundant coordinate with the indicated
promise. The input is otherwise unchanged.

| Request | Ordinary | With $q$ |
|---|---:|---:|
| Return $y$ | $n$ | $n$ |
| Any fixed nonconstant function of $y$ | $n$ | $n$ |
| Return any member of $\{0,1,2\}$ different from $y$ | $n-1$ | $1$ |

With two unread first-word bits, all three residues are possible
by varying their sum over $0,1,2$. With one unread bit two
residues remain. Thus every exact full-return tree costs at
least $n$ on each input, even with the extra question. Indeed
if fewer than $n$ probes include $q$, there are at least two
unread word bits and the reply $q$ is compatible with both
$y=q$ and $y=2$. At least one bit of the second word is
still free, so its parity can take either value. This is why
the construction uses a parity instead of one readable bit.

Reading the whole word attains $n$ simultaneously. Therefore
the only minimal full-return vector is $(n,n,n)$ for both
devices. In particular they agree under every prior and every
nondecreasing input-dependent time loss for full return.

For a nonconstant Boolean function of $y$, fix a reply
$q\in\{0,1\}$ such that the function differs between $q$ and
2. Suppose a tree has depth at most $n-1$. Omit repeated
questions. Reply arbitrarily on the second word. Before any
flag query, answer probes of the first word from a fixed
sequence of $n-1$ bits of sum $j$, where the residues $j$ and
$j+1$ have different Boolean answers. Such a $j\in\{0,1\}$
exists since the function is nonconstant. If the flag is
asked at any point, give the separating reply chosen above.
With at most $n-1$ total probes, at least two word positions
then remain free, so both separating residues are still possible.
Without a flag query complete the prescribed sequence and
use the two choices for the last position. This proves the Boolean lower bound. By DT2 both
output deadlines are $n$. Every function of a trit is constant,
a Boolean partition up to naming, or injective, exhausting
the possibilities.

Finally, to exclude one residue, read $n-1$ positions and
exclude the residue missing from the two possible completions.
Fewer cannot suffice in the ordinary menu. In the extended
menu return $1-q$ immediately. The problem is a relation, with
two valid replies per input. An arbitrary fixed rule selecting
one of the two replies as a function of $y$ would lose the
speedup. The caller can exploit **which certificate arrived**,
even when different certificates are valid for the same $y$.

## DT7 · A finite test for using partial information

Consider callers with an explicit change of phase. First probe
one device. Stop probing it whenever desired. Then work on
fresh independent inputs $z$ with their own questions, and
return any $a$ satisfying a specified relation $R(y,z,a)$.
The first input is now inaccessible except through the transcript.
All inputs are possible in combination. Allow arbitrary local
computation and retained transcripts. Measure worst-case queries.

At a leaf of a possibly unfinished tree let $S$ be the nonempty
set of still possible answers. Let $c(S)$ be the minimum cost
of the second phase required to work **simultaneously** for every
$y\in S$. Use infinity for impossibility. This function is
monotone under inclusion. The value of the caller is exactly

$$
V(c)=\min_T\max_{\text{leaves }i}\big(d_i+c(S_i)\big).
$$

Indeed every second-phase algorithm must handle the entire set
at its leaf. Conversely the optimal ones can be attached there.
The minimum includes stopping at the root.

**Every** nonnegative integer monotone $c$ can be realized.
Use a fresh string of $\max c$ unrestricted bits, available by
individual probes. A valid reply names a nonempty subset $U$
containing the true $y$, and gives the first $c(U)$ bits exactly.
At a leaf with possibilities $S$, validity requires $U\supseteq S$
for each fixed string. Thus at least $c(S)$ bits must be read,
and naming $S$ suffices. Infinite values can be implemented by
disallowing their sets.

There is a finite description even though penalties are
unbounded. For each partial tree retain

$$
p_T(U)=\max\{d_i:S_i\supseteq U\}
$$

for each nonempty $U$, with empty maximum $-\infty$. Keep the
coordinatewise minimal vectors from trees without repeated
questions. They suffice because for finite monotone costs

$$
\max_i(d_i+c(S_i))=\max_U(p_T(U)+c(U)).
$$

In the maximum omit absent coordinates. The same rule handles
infinite costs. To recover the vectors from caller values,
test an antitone proposed bound $b$ with entries in
$\{-1,0,\ldots,Q\}$ where $Q$ bounds both menu sizes. Use
$-1$ for forbidden coordinates and take $c(U)=Q-b(U)$.
The bound is achievable exactly when $V(c)\le Q$.
The vectors themselves are antitone, so these finite tests
recover the minimal set. This proves necessity and sufficiency
without enumerating external relations.

### What the phase boundary costs

This last description is for one change of phase. If the
second input tells you which first-input question to ask,
returning to the first device can matter. For example take a
word of $m$ bits as the first answer and a binary address as
the second input, with $m$ a power of two. Request the indexed
bit. In the prescribed order all $m$ bits must be determined
before seeing the address. Reading the address first and then
one bit uses $1+\log_2 m$ probes.

[DT9](returning.md) shows that identical partial-tree profiles
can still give arbitrarily different costs when the caller can
go back and forth between two independent inputs.

[Checks](check_calls.py) enumerate small examples, including
all Boolean functions of the trit and the exclusion request.

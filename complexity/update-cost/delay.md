# RU1 · Postpone a permutation

Use the [binary stream and fan-in-two gate model](README.md).
Put $N=2^s$, $M=N/2$, and let $P$ be an even permutation of the
$M$ words of length $s-1$. Write $Q(u,p)=(P(u),p)$ on $s$ bits,
with $p$ a single bit. Let $A,B$ flip the first and second bits of
$u$, respectively.

The input consists, in order, of

1. an $s$-bit word $x=(u,p)$,
2. three bits $a,b,t$ commanding $A^a$, then $B^b$, then $Q^t$,
3. $D$ bits whose parity flips $p$,
4. an $s$-bit word $y$.

Output the inner product modulo two of the resulting word with $y$.
Use $D=\Theta(s2^s/\log s)$ with a sufficiently large constant fixed
for the entire family. There are no promises. Each bit can affect the
answer for any nonidentity $P$. One can turn off the other commands
and use a coordinate test in $y$.

The exact minimum memory is $s$ bits. At the end of the initial word
there are $N$ different residuals, distinguished by choosing all
commands and parity inputs zero and selecting a differing coordinate.
The natural $s$-bit word suffices throughout. For the inner product,
the first arriving bit of $y$ frees the first stored coordinate, which
can hold the partial parity from then on.

## Why no choice of names avoids the cost

At every cut from the initial word through the three commands, the
current logical word has $N$ possibilities and distinct values give
distinct residuals. There are exactly $N$ physical state names with
$s$ bits. Thus each logical word has one name, common to all histories
reaching it, and the naming is bijective at every such cut.

Fix the three physical update circuits. Write $T_{abt}$ for their
combined action on physical states with those input bits, and $E,F$
for the unknown initial and final namings of the three-step window.
Then
$$
      T_{abt}=F Q^t B^b A^a E^{-1}.
$$
In particular $T_{000}^{-1}T_{100}$ and $T_{000}^{-1}T_{010}$ give
$EAE^{-1}$ and $EBE^{-1}$. The inverse is used only for counting
and need never be computed by a machine. If one naming $E$ works,
any other must equal $E$ composed with a permutation commuting with
both flips.

There are exactly
$$
                 4^{N/4}(N/4)!
$$
such permutations. The two flips partition the words into squares
of four. One may permute the squares and choose the image of one
corner in each. The two named flips then determine every other
corner. Finally $T_{000}^{-1}T_{001}=EQE^{-1}$ determines $P$ once
$E$ is fixed.

Hence even counting all namings, the number of permutations realizable
with at most $g\le N$ gates on each of the three updates is at most
$$
    2^{O((g+s)s)}\,4^{N/4}(N/4)! .
$$
The logarithm of the last factor is $(N/4)s+O(N)$, whereas
$\log(M!/2)=(N/2)s+O(N)$. For $g=cN$ with a sufficiently small
absolute $c>0$, the fraction of even permutations covered is
$2^{-\Omega(sN)}$. This proves the lower bound for almost every
$P$. The general circuit upper bound in the [model](README.md)
gives the matching $O(N)$ bound.

The lower bound concerns **one of three specified clock ticks**.
Giving the machine free arbitrary preprocessing of $x$, or free
computation throughout the suffix, cannot help.

## Why three gates suffice with one extra bit

Store the word. Each flip command uses one XOR. Store $t$ instead of
executing $Q^t$ immediately. On the $s$ wires $(u,t)$ we want the
permutation
$$
                      (u,t)\mapsto(P^t(u),t).
$$
It is even by construction. A known reversible synthesis bound,
[Zakablukov, Theorem 4](https://arxiv.org/pdf/1504.06876#page=7),
gives a circuit for every such permutation on these wires alone
with $O(s2^s/\log s)$ gates from NOT, controlled NOT and Toffoli.
This is the external step used to get the stated length.

Run one reversible gate per parity input, padding with identities.
Each uses at most two Boolean gates because a Toffoli replaces its
target $w$ by $w\oplus(v_1\land v_2)$. Simultaneously XOR the
incoming bit into the separate $p$ wire. This is the third gate.
Now discard $t$ and compute the final inner product with at most
two gates per bit. The programmed reversible gates never need to
know previous parity inputs.

The logical word already determined every future answer immediately
after the commands. The extra state distinguishes the two ways to
have obtained that word, retaining the decision to execute $P$.
The [retention theorem](retention.md) quantifies how long a cheap
machine has to keep that distinction. The [cache construction](cache.md)
avoids storing a single distinction of this kind.

[Checks](check.py) · [Overview](README.md)

# The cost of one missing visit

[Isomorphic partitions](total-cuts.md) · [A family with cheap simulation](three-blocks.md) · [Finite check](check_extra_visit.py)

The [rank law](three-blocks.md) transfers a total communication
bound to reversible memory with a constant factor for three blocks.
How badly can this transfer fail on other total Boolean tasks?

## TM52 · An exponential simulation bound

Let $C$ be worst-case public-coin communication in an interactive
binary protocol tree for three blocks, one per party. Let $B$ be
minimum bits of reversible memory for one visit to each block in
order, allowing a transition on the whole local block. Use the
same worst-case error on each fixed input. Then
$$
                      C/2\le B\le 2^{C+1}-1.
$$
Send the state twice for the first inequality. Conversely fix the
coins and reserve a zero bit for each node, including leaves. Each
party, during its visit, XORs its response at every node it owns
into that node's bit, including its output at any leaf where it
decides. Off-path responses can be completed arbitrarily. The
decoder follows the protocol from the root. This is reversible
even when the original protocol overwrote everything.

## TM53 · The exponential dependence is necessary

Let $N=2^l\ge2$. Alice's string $X$ is a table of $N$ arbitrary
addresses in $[N]$ (all tables allowed). Bob's string $Y$ consists
of an address $j$ followed by an $N$-bit table $w$. Consider
$$
                      f(X,Y)=w_{X_j}.
$$
Take the two-slot construction of [TM44](total-cuts.md), with
unequal field lengths allowed. Here are the three pieces.
$$
               (X,s)\quad|\quad(Y,Y',t)\quad|\quad X'.
$$
The answer is one exactly when $X=X'$, $Y=Y'$ and
$s+t=f(X,Y)$ modulo two. This is defined on every binary input.
Every single bit cut has the same table up to local permutations
as the easy task with zero in place of $f$. In fact the intact
pairs are $(X,s,Y)$ and $(Y',t,X')$.

At error $1/3$ the following hold.

| Access | Cost |
|---|---|
| Any one cut in isolation | At most three public-coin bits |
| Interactive communication on the three pieces | $\Theta(\log N)$ total bits |
| One scan, reversible or unrestricted updates | $\Theta(N)$ memory bits |
| Scan then revisit the middle piece, reversible updates | $\Theta(\log N)$ memory bits |

The streaming upper bounds work on individual bits. Alphabet
sizes here count addresses. Total binary input length is
$\Theta(N\log N)$. Even with very large local gates on whole
pieces the one-scan lower bound is unchanged.

**The obstruction.** Fix $s=0,t=1$ and the copies equal. Take
$X,j,w$ mutually independent and uniform. Fix all coins. On this
restriction a scan sends $P=P(X)$ of at most $a$ bits to Bob, who
sends $Q=Q(P,j,w)$ of at most $b$ bits to the final reader. We
can even reveal $P,j$ to the reader for free. Write $I=X_j$.
Independence of the entries of $X$ implies
$$
 I_{\rm bits}(I;P\mid j)=\frac1N\sum_i I_{\rm bits}(X_i;P)
 \le a/N .
$$
Consequently $(P,j,I)$ differs from the law with $I$ replaced by
an independent uniform address by total variation at most
$\sqrt{(\ln 2)a/(2N)}$, by Pinsker's inequality.

Given $P,j,I$ the reader's remaining data $X$ are independent of
$(w,Q)$. We may use the optimal predictor from $P,j,I,Q$ alone.
Replacing $I$ as above changes its success by at most the stated
distance, since the kernel generating $w,Q$ given $P,j$ is
unchanged. In the replaced experiment, independence of the bits
of $w$ gives, conditionally on $P,j$,
$$
              \frac1N\sum_i I_{\rm bits}(w_i;Q\mid P,j)\le b/N .
$$
Apply Pinsker again and average. A uniform random requested bit
can be predicted with advantage at most $\sqrt{(\ln 2)b/(2N)}$.
Thus in the original law, also after mixing the coins,
$$
       \Pr[\mathrm{correct}]\le \tfrac12+
           \sqrt{\tfrac{\ln 2}{2N}}(\sqrt a+\sqrt b).
$$
This forces $a+b=\Omega(N)$. The proof is a two-message instance
of the familiar [pointer chasing](../LITERATURE.md#streams-and-promises)
argument. The extra issue is what survives totalization and a change
of machine.

**Algorithms.** Use two fingerprints for all copy disagreements,
and XOR the tags. In one scan, save $j,w$ and pick out $X'_j$
as the final table arrives. XORing those addressed bits into zero
cells suffices. The decoder can read $w$ at the saved address.
With another visit omit $w$ from storage, then read the addressed
bit when $Y$ is seen again. Compute the fingerprints and tags
only on the first scan. Conditional on the letter and tick all
updates can be permutations, including on inconsistent words.
The extra visit can be part of a second full forward scan.

For interaction, Bob sends $j$, Alice replies with $X_j$, and
Bob obtains the bit. Check both copies and the tags with constant
additional communication. The matching logarithmic lower bound
follows from TM52 and the one-scan obstruction. Sending the state
three times then gives the logarithmic memory lower bound for the
extra visit.

So even among tasks invisible to every isolated cut there are two
behaviors. For [bilinear tests](three-blocks.md), each transfer can
pay its share of essentially the same total bill. Here the order
of access determines whether a party can ask for a particular
entry before losing access to the table.

[Question for group products](three-blocks.md#tm51--which-local-tests-have-to-agree-across-cuts)

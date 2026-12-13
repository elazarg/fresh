# One bit exposes the full price of replacement

**DT13.** The [online replacement theorem](online.md) remains
exact if every client must return **a single uniquely determined
bit**, and the external input offers only unit binary probes.
This is stronger than using a client that asks for a possible
transcript. A deterministic bit cannot depend on which strategy
the machine chose.

Fix A and a nonnegative threshold $p$. We give a Boolean client
$C$ depending only on A and $p$ such that for every B

$$
\min\{D_B(C)-D_A(C),p+1\}
   =\min\{d(A,B),p+1\}.
\tag{1}
$$

The external component is a finite promise input independent of
the device. Its size, its preparation from the parameters below
and the check of its answer from $y$ all have polynomial bounds
in the explicit A table and $p$. For zero overhead, **one fixed
Boolean test per source device** is complete against every
replacement. Taking $p$ equal to the number of B probes exposes
the exact gap. This construction does not require the answers
to the external probes to be mutually independent.

## The idea

The external input secretly specifies a possible conversation
with A, including the replies it expects. The machine chooses a
reply by the **address** it reads. On a mismatch the input gives
it some extra information that makes finishing easy. On a match
it can finish within budget only if the real answer $y$ remains
consistent with the conversation. A worst-case input can keep
matching every reply the machine chooses.

The final bit uses the secret conversation alone, regardless of
the choices made by the machine. All input data are fixed before
the computation. The adversary below is a way of exhibiting a
bad fixed input for each failed strategy.

## The secret conversation

Let $m$ be the number of A probes and $a$ their maximum arity
(use zero for an empty menu). Use a script with $j$ genuine
requests, $0\le j\le m$. Each request $q_i$ splits the current
A input set and has a prescribed legal reply $r_i$. Restrict
that set by each reply starting with the whole domain. After
$j$ steps let $S$ be the remaining **answer** set. Pad the
script to $m$ rounds with dummy requests and blank replies.
A script may end at any prefix. None of its choices depend
on the actual device input.

The external input also specifies

* an independent routing bit $e_i$ for each round $1\le i\le m$,
* one bit $t_i$ for each layer $0\le i\le m$,
* a secret bit $w$, a string of $m$ bits with parity $b$, and
  $m$ further bits $l_1,\ldots,l_m$.

The two strings are directly readable one bit at a time.
The other data are accessible only through the packets below.
The required answer is

$$
\boxed{\ \bigoplus_{i=0}^m t_i\ \oplus\ b\
  \oplus\bigoplus_{i=1}^{m-j}l_i\
  \oplus\big(w\land [y\notin S]\big).\ }
\tag{2}
$$

In particular a script inconsistent with $y$ is a legal input.
The machine then really needs the secret bit.

## Packets and the budget

There is one packet at layer zero and $2(a+1)$ possible packet
addresses per later layer. At layer $i\ge1$ the addresses are
$(e,r)$ for a routing bit and a reply index or blank.
An address is valid if $e=e_i$ and $r$ is a possible reply
to the scripted $q_i$ in the scripted A restriction. For a
dummy request the only allowed reply is blank. Invalid
packets are constant zeros. The root packet is always valid.

A valid packet at layer $i$ carries $t_i$. It also contains
the following fixed-length fields, padded when absent.

* The next request and routing bit, unless at the last layer.
* The actual scripted reply $r_i$, except at the root.
* On a mismatch $r\ne r_i$, both $b$ and $w$. On a match or
  at the root the two fields are constant zeros.

Thus even after a mismatch a machine can continue along the
**script's** restrictions. All valid packets in one layer
carry the same $t_i$.

### Making the whole price compulsory

The following encoding handles two possible shortcuts. A
machine might try several addresses cheaply, or try to infer
a packet's bit without reading the fields it already knows.

Let $s$ be the common number of field bits excluding $t_i$.
Repeat each field bit three times and append a last bit making
the parity of the $L=3s+1$ bits equal to $t_i$. Call this the
canonical packet. Also allow any single bit flip from a
canonical packet, with the convention that **the parity after
the flip** is the actual $t_i$. More precisely for fixed fields
and $t_i$, allow the canonical packet of that parity or a
single flip from the canonical packet of opposite parity.
Choose these variants separately at each valid address.
Majorities recover the fields. Every choice is legal as long
as actual parities agree within the layer.

On a fully canonical input an exact algorithm must read every
bit of **at least one** valid packet per layer. Otherwise at
that layer change one unread bit in each valid packet. All
field meanings and observed bits stay fixed, while $t_i$ and
therefore (2) flip. This works even when it has sampled many
different packets. It is the reason for the redundant encoding.

Price each packet bit at $W=2m+p+1$ probes, using the parity
of $W$ binary coordinates as in [DT10](online.md#the-external-input).
Every compatible sharing is allowed. The zero-until-last
simulation works also for a promise on the logical bits. Use
the weighted bit model below. There are at most

$$
WL(1+2m(a+1))+2m
$$

unit binary coordinates. Define $P=(m+1)LW$ and $T=P+2m$.

## A costs exactly T

Read the root. For each real request ask A, address the packet
by its reply, and continue with the next scripted request. If
a mismatch occurs, the packet gives $b,w$. From then on take
any valid address using the actual scripted restrictions. Read
all packets on this route and the first $m-j$ ordinary $l$ bits.

If all replies matched, $y\in S$. Read the $m$ bits for $b$.
The cost is $P+j+(m-j)+m=T$. After a mismatch use at most $m$
probes to recover $y$ by asking all A questions. The saved
cost of reading $b$ pays for this. This proves the upper bound
on every allowed encoding. For the lower bound use a canonical
empty script. There can be no mismatch, and both entire ordinary
strings are required by parity. The compulsory packet cost
gives $T$.

## Extracting an online simulator

Suppose B solves (2) within $T+k$ for $0\le k\le p$.
By the parity simulation we can work with weighted bits.
On **every fully canonical input**, the compulsory cost $P$
leaves less than $W$ for any additional packet bit. Hence the
algorithm touches exactly one valid address at each layer and
no invalid addresses. This statement is about the bits actually
read, irrespective of how much local processing was used.

On canonical inputs layers must be first touched in order.
If a layer is skipped, the routing bit in the untouched
predecessor can be set opposite to the guessed address.
This gives a canonical completion on which an invalid address
was touched. The predecessor is the only earlier layer that
carries that routing bit. The same argument forbids starting
away from the root. Reads from already touched packets may
be interleaved freely.

Run the purported algorithm, answering the ordinary strings
by zeros and using canonical packets. At the root install the
first online challenge as the next request. Take routing bits
and $t_i$ zero. At the **first access** to layer $i$ the
address names a legal choice $r$. It cannot be illegal, since
validity is already fixed by the preceding script and there
exists a canonical completion. Commit to $r$ online, put
$r_i=r$ in the script, and only then obtain the next request
or STOP from the challenger. Now fix the entire packet and
supply the requested bit. No earlier observation depends on
$r_i$ or the next request. Every prefix so built extends to
a static input, and a full run yields a single fixed script.

Consider the instant just after the $i$th commitment, before
giving any bit of that layer. We could end the script here.
All earlier choices matched and future dummy addresses cannot
mismatch. The single-packet budget forbids switching addresses.
On this completion the following two facts are forced.

1. Every still possible B input has an answer in the current
   A answer set. Otherwise take an outside input and vary $w$.
   The two canonical runs see identical responses at all usable
   addresses, although (2) changes. No second address is affordable.
2. The entire $b$ string and the first $m-i$ bits of the other
   string must be read, since there is no mismatch. Together
   with $P$ this leaves at most $i+k$ B probes, including all
   those already spent. The empty script gives the same check
   at the root.

Thus the online simulation satisfies both inclusion and the
credit bound at every reply. It can handle every continuation.
This proves $d(A,B)\le k$. The simulator upper bound from
[DT10](online.md#why-the-game-suffices) gives the other direction
and proves (1). $\square$

## What this does and does not compress

The number of candidate scripts can be exponential. The
external input only needs **one interacting script**, with
polynomially many coordinates. The theorem concerns deterministic
exact query cost. It uses the full worst-case domain, so we can
choose a script tailored to an algorithm. It does not give the
same lower bound against randomized algorithms with errors.

[Finite checks](check_online.py) test packet parity, the
information available on a matched path, and a small optimal
Boolean client. [DT16](short-test.md) gives a polynomial-length
test on **all** binary strings with ordinary coordinate reads.

[DT18](unrestricted.md) removes the promise for every fixed
pair if we allow a potentially exponential number of coordinates.
[DT17](replacement-cost.md#dt17--two-unrestricted-parities)
uses only two unrestricted blocks in the trit example.

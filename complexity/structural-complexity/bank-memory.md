# How much memory does a promise about the machine cost?

**DT90.** A stream of $r$ independent fair bits can become
entirely irrelevant to the remaining Boolean answer. Nevertheless
a controller may have to keep the entire stream. Allowing $e$
banks to be used twice gives an **exact** price at the cut in
terms of binary covering codes, and an asymptotically sharp price
throughout the run.

This strengthens [DT89](bank-games.md#dt89--remembering-where-the-reads-went).
It uses at most two replicas per bit, in the regime where
[feasibility is easy](bank-games.md#dt88--two-replicas-close-under-composition).

## A function and a placement

Use $D=3r+1$ probes as a hard time bound, $r\ge1$. As in
[DT86](bank-games.md#dt86--repeated-feedback), the $2r+1$
routing replies are
$$
              y_1,a_1,\ldots,y_r,a_r,b .
$$
The first raw bit has one address. Each later routing step uses
one of two independent raw bits, indexed by the immediately
preceding reply. Return the parity of $r$ fresh bits in block $b$.
All raw words are legal. All reads may be attempted in any order.

* Each $y_i$ step and the $b$ step have a dedicated bank per
  step, shared between the two possible addresses where applicable.
* The raw bit for $a_i$ addressed by $y_i$ is on bank
  $(i,1-y_i)$.
* Data bit $i$ in either block can be read at either $(i,0)$
  or $(i,1)$.

The controller sees the reply alone and has no external record
of the banks used. Count all retained information, including
history-dependent program positions. The tick may be public.
Allow unrestricted finite transitions and at most $e$ banks
read twice per run, $0\le e\le r$, with none read more often.
Time remains $D$ even as this cap varies.

The highest-degree intersection proof of DT86 applies verbatim.
Each routing word supplies a distinct full-degree monomial.
After each routing prefix, only the next routing bit belongs
to all highest-degree monomials. Thus every time-optimal exact
solver takes those steps in order, and then reads each selected
data bit once. Repeats of a known bit would waste a necessary
step. Choosing a bank for data bit $i$ is exactly predicting
$y_i$. A wrong prediction costs one repeated bank.

## Exact cut cost

Let $K(r,e)$ denote the smallest number of binary words of
length $r$ whose Hamming balls of radius $e$ cover the cube.
After $a_r$, for **each fixed value** of that reply, the
minimum number of possible states is exactly $K(r,e)$. With
both last replies included the minimum is $2K(r,e)$.

Indeed, fix all future raw bits to zero. From any one state,
the data read order and bank choices are now fixed, even if
on other inputs they depend on the parity accumulated so far.
The predicted word $w$ must satisfy $d_H(w,y)\le e$ for
every history reaching this state. Every $y$ is possible at
either final $a_r$. The two slices of states are disjoint
because their required next raw addresses differ.

Conversely store the last reply and the name of a covering
center within distance $e$. Use the last reply to find $b$,
then read the indicated block using the center's choices.
This construction prices the cut alone. It may store the
whole prefix before compressing it.

For $e=0$, all $2^r$ histories in a fixed slice have the same
remaining Boolean function, with the same unread data inputs.
They have distinct obligations. If bank reuse is unrestricted
within the time bound, a constant number of states at every
public tick suffices, by always using bank $(i,0)$ for the data.

## A min-entropy lower bound that really is useful

Under uniform independent raw inputs, $Y=(y_1,\ldots,y_r)$
is uniform even conditional on $a_r$. Write $S$ for the state
at the cut, and $V=\sum_{j=0}^e\binom rj$. For each value of
the last reply,
$$
 H_{\min}(Y\mid S,a_r=\text{fixed})\le\log_2 V,\qquad
 \log_2 K(r,e)\ge r-\log_2 V .
$$
Every posterior is supported on at most $V$ words, so its most
likely word has probability at least $1/V$. The second bound
also follows by counting the words covered. The important step
is proving that the feasible histories must lie in **one ball**
per state. Equal posterior sizes alone would not show this.

The volume bound can be strict even after rounding the number
of states. For $r=5,e=1$ it gives six centers, while the
[finite check](check_bank_games.py) gives seven. For $r=3,e=1$
the two antipodal centers suffice.

## Peak memory over time

For a fixed fraction $0\le\rho\le1/2$ and $e=\lfloor\rho r\rfloor$,
the least peak number of bits is
$$
                    r(1-h_2(\rho))+o(r).
$$
Above one half the rate is zero. The lower bound follows from
the volume estimate $\log_2 V=r h_2(\rho)+o(r)$ by the
binomial formula and Stirling's estimate. For a matching
upper bound, random uniform centers cover a length-$s$ cube
at radius $f$ with
$$
        \left\lceil (s\ln 2+1)2^s/V(s,f)\right\rceil
$$
centers for some choice. A fixed word is missed with probability
at most $e^{-1}2^{-s}$, so a union bound works.

Use consecutive blocks of length $\lfloor\sqrt r\rfloor$
and the appropriate shorter last block. After reading each
block of $y$ replies, encode it by one such center at radius
$\lfloor\rho s\rfloor$ for that block. Keep earlier codes,
the unfinished block and the last routing bit. The sum of
the radii is within budget. The unfinished block costs
$O(\sqrt r)$ bits. The sum of the code lengths is at most
$r(1-h_2(\rho))+o(r)$, including rounding. Decode in block
order at the end. For larger $\rho$ use the half-radius rate.
All tables can be found by finite search. Transition circuit
size is uncharged.

The ball estimates are classical [covering code bounds](https://pure.tue.nl/ws/files/2274131/425174.pdf#page=52).
The computational point is the forced prediction task in an
unrestricted exact decision tree. The order proof uses the time cap.
[DT91](last-level.md) removes it from the leading memory law.

## DT91 · Does a little extra time buy back memory?

**Resolved.** [The proof by comparing two continuations](last-level.md)
allows every extra read available under the bank rules. The
original question follows.

Allow $D+s$ probes and at most $e$ banks used twice, with none
used more. For $s>0$ the degree proof no longer forces the
same order. Is the leading peak memory rate unchanged when
$s=o(r)$ and $e=\lfloor\rho r\rfloor$ for $0<\rho<1/2$?
The endpoints are poor tests. When $e=0$ there are only $D$
available reads regardless of the clock, and at $\rho=1/2$
the original leading rate already vanishes.

# Synchronous midpoint growth with protected gaps

Let \(A_t\) be the marked integers at the start of round \(t\), with \(A_0\) the seeds. For an integer \(x\), write
\[
r_A(x)=\#\{(a,b)\in A^2:a<b,\ a+b=2x\}.
\]
The update is \(A_{t+1}=A_t\cup\{x:r_{A_t}(x)=1\}\). Every birth lies strictly between its endpoints, so the seed hull contains the entire process. Write \(A_\infty\) for the terminal set. Call a terminal hole protected when \(r_{A_\infty}(x)\ge 2\). This requires an actual collision and rules out holes that never have a representation. An all-round proof of a protected gap must show that each hole avoids a singleton count, including when its first pair appears. A hole can already have two seed pairs at round zero.

**Status.** There is an all-round construction reducing the question to a single-hull construction with long occupied endpoint runs and odd sumset coverage. Those hypotheses would yield gaps with a final collision at every site. The hypotheses and the original bounded-seed question remain unresolved here. A finite exhaustive search gives joint length seven with three seeds.

## Odd translates give an all-round reduction

**Lemma.** Take seeds \(S\subseteq[0,D]\cap\mathbb Z\), with \(0,D\in S\). If \(T>2D\) is odd, then the process from \(S\cup(T+S)\) has marked set exactly \(A_t\cup(T+A_t)\) at every round, where \(A_t\) is the process from \(S\).

**Proof.** Assume the identity at round \(t\). Representations using one point in each copy have the form \(\{a,T+b\}\) with \(a,b\in A_t\). If \(a=b\), the sum \(T+2a\) is odd. Otherwise swapping \(a\) and \(b\) gives the distinct pair \(\{b,T+a\}\) with the same sum. The copies are disjoint, so these unordered pairs are genuinely distinct. Thus every integer midpoint with a cross representation already has at least two cross representations.

Every cross midpoint lies strictly between \(D\) and \(T\), since \(T>2D\). Thus it cannot affect a count inside either copy. Each copy updates independently and no site in the gap is born. Induction gives the claimed identity. \(\square\)

Take \(T=2D+1\), so the gap has length \(D\). For \(D+1\le x\le 2D\), the terminal collision criterion is exactly
\[
2x-(2D+1)\in A_\infty+A_\infty.
\]
The whole gap is protected if the sumset contains every odd integer from \(1\) through \(2D-1\). Endpoint runs of length at least \(L\) cover the odd sums in \([0,2L-2]\) and \([2D-2L+2,2D]\). A proof of the middle sumset coverage and unbounded endpoint runs would complete this construction.

Taking a smaller odd \(T>D\) can shorten the target gap and narrow the required sumset coverage, but also allows cross representations inside the flanks. Even though a cross count cannot equal one while the copies agree, it can suppress a birth in a flank, after which the copies need no longer agree. The shorter shift can even create a birth in the gap. For \(S=\{0,1,8\}\) and \(T=11\), the first update of the two-copy process adds \(4,15\), and the second adds \(2,13,17\). At the second update the cross pairs \(\{0,12\}\) and \(\{1,11\}\) suppress \(6\), which is born in the isolated process from the pair \(\{4,8\}\). At the third update the gap site \(9\) has exactly one pair, \(\{1,17\}\), and is born.

## Dyadic scaling

For a general seed set \(S\), write \(B_t\) for the process on \(\mathbb Z\) from \(2^n S\). There are universal finite sets \(C_0=S,C_1,\ldots\) defined by
\[
C_{t+1}=2C_t\cup\{s\in\mathbb Z:\#\{(a,b)\in C_t^2:a<b,\ a+b=s\}=1\}.
\]
For \(0\le t\le n\), one has \(B_t=2^{n-t}C_t\). Inductively, when \(t<n\), every distinct pair \(2^{n-t}a,2^{n-t}b\) has the integer midpoint \(2^{n-t-1}(a+b)\), and this correspondence preserves representation counts at every candidate midpoint. In particular, \(B_n=C_n\). Subsequent rounds use the integer midpoint rule and need to be checked separately.

For \(S=\{0,1\}\), the first five \(C_t\), starting at \(t=0\), are
\[
\begin{aligned}
&\{0,1\},\\
&\{0,1,2\},\\
&\{0,1,2,3,4\},\\
&\{0,1,2,4,6,7,8\},\\
&\{0,1,2,3,4,5,8,11,12,13,14,15,16\}.
\end{aligned}
\]
For example, the sums \(3=0+3=1+2\) and \(5=1+4=2+3\) in \(C_2+C_2\) account for the two absent odd sites of \(C_3\). From that point, a new scale alone does not imply that every odd position is born.

Two elementary constraints further limit what scaling shows. First, if all seeds are congruent modulo an odd \(q>1\), all subsequent marks stay in that residue class, since \(2\) is invertible modulo \(q\). Second, from \(k\) seeds a bounded number of rounds gives a bounded number of marks, by \(|A_{t+1}|\le |A_t|+\binom{|A_t|}{2}\). Any bounded-seed construction with unbounded occupied intervals must allow unbounded round depth.

The companion script also checks the terminal sets for \(\{0,2^n\}\), \(1\le n\le12\). All odd sums from \(1\) through \(2^{n+1}-1\) occur for every even \(n\) checked and for \(n=1,3\). For the even \(n\ge4\) checked, both terminal endpoint runs have length \(6\). These computations give four-seed examples with gap lengths \(16,64,256,1024,4096\), each with occupied length-six flanks. The exponent check stops at \(12\).

## Finite search

The companion Python script checks all \(32{,}640\) triples \(\{0,s,D\}\) with \(2\le D\le256\) and \(1\le s<D\), which covers all three-seed sets up to translation in that diameter range. In every iteration it counts unordered distinct equal-parity pairs from a fixed snapshot, then adds all uniquely represented empty sites together. At the first unchanged update it has both the terminal set and the terminal representation counts.

| Quantity maximized in this range | Maximum | Witness seeds |
| --- | ---: | --- |
| Longest occupied run anywhere | \(30\) | \(\{0,98,207\}\) |
| Shorter of the two endpoint runs | \(18\) | \(\{0,52,154\}\) |
| Length of an entirely protected maximal gap | \(63\) | \(\{0,64,255\}\) |
| Minimum of protected gap length and the two immediately adjoining occupied run lengths | \(7\) | \(\{0,42,232\}\) |

The length-\(63\) gap is \([65,127]\) with neighboring runs of length \(6\) on each side. The joint-length-\(7\) witness has gap \([33,39]\) and neighboring runs of lengths \(7\) and \(8\). These bounds concern the stated finite search region.

## Related unique-representation growth

Finch's 1991 paper *Conjectures about \(s\)-additive sequences* studies the rule that adds the least integer above the current last term with precisely \(s\) distinct unordered sum representations. It identifies the \(s=1\) example with Ulam's sequence and cites Ulam. Kravitz and Steinerberger study extensions of Ulam growth to sets in higher dimensions. Their ordering of additions and their use of sums give different dynamics from the simultaneous midpoint rule here. These sources support the comparison by representation count. [Finch](https://www.fq.math.ca/Scanned/29-3/finch.pdf) · [Kravitz and Steinerberger](https://arxiv.org/abs/1705.01883)

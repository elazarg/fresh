# Who can tell which way time runs?

**BS4.** Prescribe any upward-closed family of authorized subsets of
a finite observer set, excluding the empty subset. One continuous-time
Markov chain, one binary sensor and one positive integer period per
observer suffice for the following rule.

Each observer reads the same bit periodically, starting at time zero.
A group pools its timestamped observations. The pooled law distinguishes
the forward and reverse dynamics exactly for the authorized groups.
The rule is unchanged if a group instead makes one record by waiting
the members' respective periods in **any repeating order** in which
every member occurs. No individual needs to control what the bit reads.

## The rule

If nobody is authorized use a reversible chain. Otherwise let
$B_1,\ldots,B_m$ be the maximal unauthorized groups. Assign them
distinct primes $T_1,\ldots,T_m$. Observer $a$ uses the period

$$
                       h_a=\prod_{j:\ a\in B_j} T_j .
$$

An empty product is one. For the [construction](construction.md)
take $b\ge\max(m,2)$, one period per space, using empty spaces for
any remaining positions. These primes give all the blind grids. Use
the modified factor for one prime when $m$ is even, as prescribed there.

Every unauthorized group is contained in some $B_j$. All its reading
times lie on the corresponding blind grid. This is the only place
that the shared time origin is needed for the pooled clocks.

Consider any authorized group. In either protocol its timestamp set
is periodic with an integer period $C>0$. For each $T_j$ the times
occupy at least two residues modulo $T_j$. Indeed some member has period
not divisible by $T_j$, so two of its successive readings, or the ends
of one of its waiting intervals, differ modulo $T_j$.

Starting at any available time, choose the next $b$ readings successively.
For the $j$th gap choose a later reading in a different residue for
the prime assigned to space $j$. If the space has no prime any later
reading works. Such times recur indefinitely. This makes the forward
product in the [moment difference](construction.md#4-why-the-first-visible-experiment-has-the-specified-size)
nonzero.

To exclude cancellation, translate all but the first chosen reading
forward by $nH$ where $H$ is a common multiple of $C$ and every $2T_j$.
This changes only the first gap and leaves every trigonometric factor
unchanged. As functions of $n$, the two terms then have disjoint
exponential bases from the distinct decay rates of the first and last
spaces. A possible $\sinh$ factor shifts a rate by at most one.
They cannot agree for every $n\ge0$. In fact $n=0,1,2,3$ suffice by
the Vandermonde determinant, since the difference has at most four
distinct exponential terms. This proves the rule, with the same first
distinguishing order $b+1$ for every authorized group.

The periods here are integer multiples of a common time unit. Thus
the state lower bound for independent reciprocal periods in [BS2](classification.md)
does not apply to the list of primes in this proof.

## Eight states

Use $T=(2,3,5)$ and $b=3$. The three rotation speeds are
$\pi/2,\pi/3,\pi/5$. Label physical states by the eight triples of
signs $(A,B,C)$. View each product of signs as a vector divided by
$\sqrt8$, writing $u$ for the constant unit vector. Observe $A$.

Use the orthonormal pairs

$$
(p_1,q_1)=((A+B)/\sqrt2,C),\qquad
(p_2,q_2)=(AC,BC),\qquad
(p_3,q_3)=(ABC,(A-B)/\sqrt2).
$$

The unused vector $w=AB$ has the role specified in BS3. Write $V_j$
for the matrix with columns $p_j,q_j$. An explicit generator is

$$
Q=-13(I-uu^\top)+
 \sum_{j=1}^3 V_j
 \begin{pmatrix}
 -j/100&\pi/T_j\\
 -\pi/T_j&-j/100
 \end{pmatrix}V_j^\top.
$$

This uses smaller decay shifts than the general proof. All three
remain distinct. The sum has operator norm at most $\pi/2+3/100<13/8$,
so all jump rates are positive. Multiplication by $A$ swaps
$u,A$ and $B,AB$ as well as $q_1,p_2$ and $q_2,p_3$.

* **All three required.** Give the observers periods $15,10,6$. Each
  pair shares a prime divisor and hence a blind grid. The pooled record
  contains $0,15,20,24$, giving gaps $15,5,4$. The reverse product
  vanishes since the first space receives gap four. The forward-minus-reverse
  fourth moment is exactly

$$
             e^{-312.37}\frac{\sqrt3}{2}\sin(\pi/5)>0.
$$

Here the exponent is $-13(15+5+4)-(15+2\cdot5+3\cdot4)/100$.
The [physical matrix calculation](check.py) evaluates the difference
as about $1.11\times10^{-136}$ using 190 decimal digits.

* **Any two suffice.** Give the very same observers periods $2,3,5$
  on the same system. Every single grid is blind. No pair shares any
  of the three primes, so the residue argument applies to every pair.

Each of the six individual clocks above still samples an **irreversible
hidden chain**, since at least one other rotation has a
nonzero sine there. Blindness of the bit is stronger than failure to
estimate an oscillation frequency. At steps divisible by 30 even the
hidden transition is symmetric.

## Limits and next question

The tiny contrast is a real limitation. Exact distinguishability does
not imply detectability from a practical number of repetitions.
The construction uses exact timestamps, stationarity and a shared
origin. Arbitrary clock offsets can invalidate an unauthorized group's
common-grid argument.

**Update.** [The shorter window and a new generator](contrast.md)
give a much larger signal and determine the exponential cost of a rate
floor. The optimal coefficient remains open.

**BS5.** For three observers with periods $15,10,6$ as above, how large
can the four-read contrast be over all eight-state chains realizing this
access rule, with no three-read signal? A bound that relates contrast
to a minimum jump rate would quantify how much signal this form of
hiding costs.

[An active version](../../complexity/foundations/coalitions.md)
replaces each clock by a control on the same hidden state.
Arbitrary authorization rules survive this change. The number
of controls required and the effect of a hidden reset admit
separate bounds.

[Checks](check.py) · [Overview](README.md)

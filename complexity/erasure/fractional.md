# Exactly three quarters costs two and a half logarithms

[Family and model](fork-products.md) · [Counting checks](check_fractional.py) · [General results](../GENERAL.md)

## ER121 · The first endpoint

For the **same 26-state language** with two copies in ER119,
the optimal simultaneous width at error exactly $1/4$ is
$$
                     W_{1/4}(n)=\Theta(n^{5/2}).
$$
The machine uses a free random program and clock. For each input
of length at most $n$, all prefix reports must be correct together.
Each update must be reversible given the program, tick and letter.

| Required success on each word | Leading coefficient of $\log_2 n$ bits |
|---|---:|
| strictly between $1/2$ and $3/4$ | 2 |
| exactly $3/4$ | 5/2 |
| above $3/4$ through 1 | 3 |

The outer rows are [ER119](fork-products.md). The supremum of success
at quadratic width is $3/4$, yet attaining it costs an extra half
logarithm. The lower bound compares runs that visit the two copies
in opposite orders. The upper bound spends the same amount of space
on two different jobs, depending on the input so far.

Recall the task. Ignore blanks. In each copy alternate an opener
and a close, using the same type of opener every time. Report yes
when an even number of copies have an unclosed $e$. Reject forever
on any violation or on a global failure letter.

## ER122 · A collision in one order costs success in the other

Let $m=\lfloor n/7\rfloor$. A slot has two ticks. A launch of arm
$a$ in slot $i$ means $i$ blank slots followed by repetitions of
that arm's opener and close to the end of the phase. In a phase of
length $t$ slots, $0\le i<t$. Slots start at zero. Call the copies
A and B. All words below are fixed independently of the random program.

* **Conflict test, one family for each $1\le t\le m$.** Launch A
  in a phase of $t$ slots, then pad by $m-t$ blank slots. Launch B
  in $m$ slots. In another $m$ slots launch A with the **opposite**
  opener to the first phase. It now fails permanently. There are
  $4tm^2$ choices, two arms for each of A and B and three launch
  times $i,s,u$.
* **Reverse test.** Leave the first $m$ slots blank. Launch B in
  $m$ slots, then A in $m$ slots. Append $m$ single ticks of blanks
  followed by one or more global failures, with $m$ choices of
  switch time. There are $4m^3$ words. Through the launch of A no
  failure has occurred.

Fix the entire program. A good prefix has answered correctly
throughout. Use [ER119's rule](fork-products.md#lower-bound-by-counting-how-often-arrival-creates-a-new-state)
on the first two genuine launches of each test separately. At the
phase end, a good prefix is **fresh** if its state has not occurred
for an earlier launch on that arm among good prefixes of this test.
For A in the conflict test classify at slot $t$, **before padding**.
For B classify over all the test's good incoming histories together.

For a fixed incoming history and slot, at most one arm is good
and nonfresh. Otherwise undoing both common tails to the launch slot
would put two earlier launches at the same state just after a common
close, despite opposite answers before that close. Conversely, from
a good phase-end state we can undo the last close to identify the
arm. If fresh, we can also recover the launch slot as the earliest
one and undo the phase. All other coordinates are closed at this cut.

### Success leaves little room for losses

For the conflict test let $N_t\le t$ count good nonfresh first
launches, and $M_t$ count failed words extending those launches
(including failures during padding). Write $W$ for width. The total
number of good words is at most
$$
      2m^2N_t-M_t + m^2(2t-N_t) + 2W .
$$
The first term with its subtraction accounts for the nonfresh first
launches. For fresh first launches at most one B arm per slot can
be good and nonfresh. For two fresh launches the final state and
the first arm suffice to reconstruct the word. Given that arm the
conflict time is unique. Undo the common suffix to just before the
later conflict, where only the earlier run is dead. Undo this last
phase and decode backwards through the two fresh launches and padding.

Use the same definitions $N_*,M_*$ for B first in the reverse test.
Here the corresponding bound has $t=m$ and just $W$ in place of
$2W$, since the global failure needs no arm information.
Taking expectations at success at least $3/4$ yields
$$
 \mathbb E[(t-N_t)m^2+M_t]\le 2W,\qquad
 \mathbb E[(m-N_*)m^2+M_*]\le W.                         \tag{1}
$$

### Many launches must share a state

Use the full conflict test $t=m$. Keep the good nonfresh A launches
with at least $3m^2/2$ good completions each. Their number $K$
satisfies
$$
       K\ge N_m-2M_m/m^2,\qquad \mathbb E K\ge m-4W/m^2.
$$
Group them by arm and state at the end of A. There are at most
$4W/m^2$ nonempty groups. Indeed pick one representative per group.
At least $m^2/2$ of its good completions have a fresh B launch,
since at most $m^2$ have a nonfresh one. From the final state and
A arm we can recover the conflict time, decode B, and thus recover
the group and its representative. So these completions across
representatives number at most $2W$.

Let $Z$ count pairs $i<j$ in the same group. By Cauchy–Schwarz,
$$
       Z\ge K^2m^2/(8W)-K/2 .                             \tag{2}
$$

### Every pair threatens the other order

For each such pair undo A back to slot $j$. The earlier run after
$j$ slots is in **exactly the state reached by all blanks**,
since the later run has yet to launch. In the conflict test with
$t=j$, the earlier launch $i$ is still good and nonfresh. Its
witness at $t=m$ was an even earlier launch of the same arm, so
the common suffix can be undone for that witness too.

In the reverse test call a pair of slots $(s,u)$ bad if there is
no good nonfresh B arm at $s$, or if for that arm either A choice
at $u$ fails through the end of A. The number $D$ of bad pairs obeys
$$
            mD\le (m-N_*)m^2+M_* .
$$
A failed prefix spoils every global failure time.

For every other $(s,u)$, take that nonfresh B arm and the A arm
opposite to the one in the collision. The conflict word starting
at $i$ with cut $j$ must fail. Its state at $j$ matches the blank
start in the reverse test and all remaining letters through A agree.
The required answers at the last close disagree. Each charge within
a fixed cut is to a distinct word, since $i$ and the initial arm
are part of it. Thus
$$
        Z(m^2-D)\le \sum_{t=1}^m M_t .
$$
Using $Z\le m^2$ and (1) gives $\mathbb E Z\le 3W/m$.
If $W\ge m^3/8$ we are done. Otherwise $\mathbb E K\ge m/2$,
and (2) gives
$$
             3W/m+m/2\ge m^4/(32W).
$$
This forces $W=\Omega(m^{5/2})$.

## ER123 · A small chance of saving both exceptions

Independently guess one default opener for each copy. Take
$h=\lceil 2\sqrt n\rceil$ for sufficiently large $n$. Select
uniformly $h$ special ticks without replacement. Use independent
uniform increments modulo $h$ for the two default sums at each
tick. A sum with at least one term is zero with probability $1/h$.

Track the two pending parities exactly by toggles. In addition to
these bits keep one of three kinds of record.

1. **No exception.** Two default sums, initially zero.
2. **One exception.** Its copy index, a positive count up to $n$
   of its nondefault openings, and the other copy's default sum.
3. **Two exceptions.** The first copy index, its positive count up
   to $n$, and a positive count up to $h$ of **special** openings
   in the second copy.

On a default opening add to its sum, or signal failure if that copy
is exceptional. On a nondefault opening in an exceptional copy
increment its count, counting only special ticks for the second
exception. To enter an exception require its default sum to be zero.
For the second entry also require a special tick. Remove the known
zero and start the count at one. Signal failure if a requirement is
missed, on count overflow, on a wrong parity, or on global failure.
Closes and blanks leave the record unchanged. Report from parity
and the exceptional set unless failure has been signaled.

**Reversibility.** For a fixed tick and letter the unsignaled
transitions are a partial injection. A new count of one is distinct
from any incremented positive count. When the second count stays
unchanged on a nonspecial tick no entry to that position is allowed.
The order of entries is stored. Each deleted sum is known to be zero.
The parity action is invertible. Complete to a permutation arbitrarily
and increment a separate counter modulo $n+1$ on the originally
undefined inputs. Inversion first recovers that input, then undoes
the counter increment. A positive counter forces permanent rejection
over the horizon. Width is
$$
           O((n+1)(h^2+nh))=O(n^{5/2}).
$$

**Success.** On the longest valid prefix, every choice with at most
one nondefault copy works, and with two exceptions it suffices that
the first opening in the second such copy lands on a special tick.
That tick is fixed by the word. If both copies are used, success
through the valid prefix is at least $3/4+h/(4n)$. Otherwise it
is one. At the first real violation only a change from default to
nondefault can escape detection, and only if a nonempty sum is
zero. For fixed defaults this has probability at most $1/h$.
The total success is at least $3/4$, since $h^2\ge4n$.
Use exact computation for small $n$.

[ER124](top-jump.md) extends this proof to the highest interior
threshold of every product by selecting prefixes that can be decoded
uniquely.

[Replay](check_fractional.py) · [Resource guide](../RESOURCES.md)

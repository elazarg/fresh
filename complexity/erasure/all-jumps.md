# Every denominator occurs at fixed error

[Model and family](fork-products.md) · [Two-copy proof](fractional.md) · [Checks](check_jumps.py) · [Near a threshold](reliability-window.md)

## ER125 · The price at every binomial threshold

For each fixed $g$ use the language in [ER119](fork-products.md).
A copy alternates opener and close, always using the same opener
$d$ or $e$. A blank does nothing. A violation in any copy or a
global failure causes permanent rejection. Otherwise answer yes
when an even number of copies have a pending $e$. Letters address
one copy at a time. All inputs are allowed.

For each fixed word of at most $n$ letters, every prefix report must
be correct on the same event of probability at least $\alpha$.
The clock and the input-independent random program are free. Given
both, each letter acts by a permutation on $W$ states. Readout is
passive. Let $W_\alpha(n)$ be the minimum width.

Put $F_r=2^{-g}\sum_{i=0}^r {g\choose i}$ and $k=g-r$.
For $1\le r<g$,
$$
 \boxed{\displaystyle W_{F_r}(n)=\Theta_g(n^{r+1+k/(k+1)}) .}
$$
In particular at four copies and success $11/16$ we get
$\Theta(n^{11/3})$. The memory is $\tfrac{11}{3}\log_2 n+O(1)$ bits.
Here is the leading coefficient for fixed success close to a jump.

| Copies | Success at jump | Just below | At jump | Just above |
|---:|---:|---:|---:|---:|
| 2 | $3/4$ | 2 | $5/2$ | 3 |
| 4 | $11/16$ | 3 | $11/3$ | 4 |
| 6 | $21/32$ | 4 | $19/4$ | 5 |
| 8 | $163/256$ | 5 | $29/5$ | 6 |

The outer columns follow from ER119. Taking $g=2k$ and $r=k$
gives success strictly above half and reduced denominator $k+1$
for every $k\ge1$. The language and the success requirement are
fixed before $n$ grows. This establishes fractions of the form
$1-1/q$ above an integer. Other numerators are a separate question.

The two competing demands at the threshold are easiest to state
in units of $n^{r+1}$ states. If the extra factor is $H$, the
fraction of extra successes available is at most order $H/n$.
Keeping losses that small requires space for $k$ successive
choices, each with order $n/H$ distinguishable possibilities.
Thus $H\gtrsim(n/H)^k$. We prove the two statements together below.

## ER126 · A prediction determined by the machine state

Fix a deterministic program including its randomness. A phase has
$m$ slots of two ticks each. A launch at slot $i$ means $i$ blank
slots, then repetitions of one opener and its close to the end of
the phase, with $0\le i<m$. Other copies are closed or unused.

At the launch slot **predict an arm** from the machine state.
If $i>0$, invert the addressed copy's closing letter at the
preceding tick and read the preceding pending report in the resulting
state. Predict $d$ for yes and $e$ for no. At $i=0$ predict $d$.
This is a mathematical test on a permutation even when the actual
preceding letter was blank. Give the launch label zero if predicted
and one otherwise. For fixed launch slots the labels are in bijection
with the arms by sequential decoding, even on incorrect runs.

Two properties are essential.

1. Among prefixes good throughout a phase and its past, the end
   state determines the arm by undoing the last close. If the launch
   had label one, the state also determines its slot. Indeed an
   earlier good launch with that same end state would agree at the
   later launch slot after undoing the common tail. It would have
   just closed the same arm, so the prediction there would be correct.
   Thus a label-one slot is the earliest possible good slot for
   this end state. With the slot we can invert the entire phase.
2. Matching machine states at the same time give identical predictions
   for later launches with the same schedule and copies. The label of
   a launch is also unchanged on cutting the phase shorter after it.
   These facts let us compare different experiments. Choosing labels
   by searching for earlier good launches separately in each
   experiment would require an additional consistency argument.

### Three tests and their loss budgets

Use $m=\lfloor n/(2g+3)\rfloor$. Each test has $g$ ordinary launches
on distinct copies and one timed failure. The first $k$ ordinary
copies will be the ones whose label-zero launches we study.

* **Full.** Launch the $g$ copies in order, one $m$-slot phase each.
  Finish with $m$ ticks of blanks followed by one or more global
  failures, allowing $m$ switch times.
* **Conflict at $\ell,t$.** For $1\le\ell\le k$ shorten phase
  $\ell$ to $t$ slots ($1\le t\le m$), then pad it with $m-t$
  blank slots. After all $g$ phases use one more $m$-slot phase
  instead of the global failures. Launch the opposite arm of copy
  $\ell$ there. It is invalid, and the first such opener kills the run.
* **Reordered at $\ell$.** Leave phase $\ell$ entirely blank.
  Launch copy $\ell$ for the first time in the extra phase, with
  either arm. Append the $m$ ticks with a global failure as in Full.
  The other copies keep their original positions.

In Conflict the extra arm is forced and has no label. In Reordered
the extra phase is one of the $g$ ordinary launches. In each test
a good word's final state determines the failure time, given also
the opposite arm in Conflict. Undo the common tail to just before
the later failure. The earlier run already rejects and the later
one is still closed and accepting.

For any fixed pattern with $j\ge r+1$ ones there are at most
$2W m^{g-j}$ good words. Supply the final state, the conflict arm
if needed and all zero-label slots. Decode the failure time, then
the ordinary phases backwards by property 1, undoing known padding.
Summing gives $O_g(Wm^{k-1})$ such words.

Suppose success is at least $F_r-\eta$ with $\eta\ge0$. For each
fixed schedule exactly a fraction $F_r$ of arm choices have at most
$r$ ones. Consequently, in **each** test the expected number of
failed words with at most $r$ ones is at most
$$
 O_g(\rho m^{g+1}),\qquad
 \rho=\eta+W/m^{r+2}+1/m .
$$
Indeed their losses can be paid for only by the good words above
the threshold or by the allowed shortfall. This bound uses $t\le m$
and is uniform in the cut. Expectations use the per-word guarantee
on the entire fixed test family. No adversary chooses the input
after seeing the random program.

## ER127 · How repeated collisions multiply the cost

For $0\le\eta\le (F_r-F_{r-1})/2$ we prove the quantitative bound
$$
                        W\rho^k=\Omega_g(m^{r+1}). \tag{1}
$$
For each program consider the $m^\ell$ possible slot tuples in the
first $\ell$ phases, using only label zero. We will retain many
histories while bounding their multiplicity at each state. Good
histories here are good through the current phase.

### Counting pairs with bounded incoming multiplicity

Suppose retained good histories at depth $\ell-1$ have multiplicity
at most $B$ per state, uniformly across programs. Extend each by
all $m$ slots using label zero, keeping good prefixes. Group by
phase-end state and arm. The arm is already determined by the state.
Let $Z$ count unordered pairs in the same group at **different**
slots $i<j$. We claim
$$
                   \mathbb E Z=O_g(B\rho m^{\ell+1}). \tag{2}
$$

For such a pair, undo the common tail of phase $\ell$ to slot $j$.
The earlier history at that point agrees with the later history
that has waited on blanks. Use Conflict with cut $t=j$ on the
earlier history and Reordered on the later history. Fill the
remaining $g-\ell$ ordinary phases with label zero at arbitrary
slots, and use the opposite of the common arm in the extra phase,
also at an arbitrary slot. These are $m^{g-\ell+1}$ comparisons
per pair. After the cut both machines see the same letters through
the last close, by property 2. At that close the required answers
are opposite. The conflict word has zero ones. The reordered word
has at most one, which is why we require $r\ge1$.

Charge a conflicting failure if that run errs, and otherwise charge
the reordered prefix that already errs before the global failures.
The following multiplicities hold for each program.

* At a fixed cut a charged conflict word determines the earlier
  history and $j$. Completing the earlier launch to full length
  determines the group. Inverting from that group with slot $j$
  determines the later incoming state. At most $B$ retained
  histories have that state. Sum over at most $m$ cuts.
* A reordered prefix fixes the later incoming history but leaves
  $i,j$ unknown. Each choice determines the later full launch by
  the prediction rule. Invert from its group with slot $i$.
  There are at most $B$ earlier histories, hence at most $m^2 B$
  uses. Each failed reordered prefix loses **all $m$** global
  failure times.

By ER126 the expected number of charges is therefore at most
$O_g(B\rho m^{g+2})$. Dividing by the comparisons per pair proves (2).

### Keeping many histories through all the phases

Start with $B_0=1$. At stage $\ell$ use $B=B_{\ell-1}$ and after
extension discard **all** groups larger than
$$
                   B_\ell=C B_{\ell-1}\rho m
$$
for a sufficiently large constant $C$ depending only on $g$.
Within a group at most $B$ members can use any one slot, by
inversion. Thus a discarded group of size $s$ contributes at least
$s(s-B)/2\ge s B_\ell/4$ pairs, since $\rho m\ge1$ and $C\ge2$.
By (2) the expected number discarded at this stage is at most
$O_g(m^\ell/C)$.

To account for bad prefixes and truncations together, count Full
words with labels $0^k1^r$. There are $m^{g+1}$ per program. Each
discarded prefix costs at most $m^{g+1-\ell}$ such words. Bad prefixes
are already included in the Full failure budget. Hence after all $k$
stages the expected number of good surviving words is at least
$$
           (1-O_g(\rho)-O_g(1/C))m^{g+1}.
$$
Choose $C$ large, then take $\rho$ sufficiently small. At least
half the words survive in expectation. Each final state recovers
the failure time and the last $r$ launches, leaving at most
$B_k=(C\rho m)^k$ histories. This proves (1). For $\rho$ bounded
away from zero, (1) also follows from the usual counting lower
bound since the success exceeds $F_{r-1}$ by a fixed positive
amount (use ER119 with $r$).

At $\eta=0$, $W=\Omega_g(m^{r+1})$ absorbs the $1/m$ term in
$\rho$. Substitution gives $W^{k+1}=\Omega_g(m^{(r+2)(k+1)-1})$.
This is the asserted exponent.

## ER128 · How to save an extra case without keeping the unused sums

Use independent fair default openers and the reversible records of
[ER123](fractional.md#er123--a-small-chance-of-saving-both-exceptions).
Choose integers $h=\lceil n^{1/(k+1)}\rceil$ and
$b=\lceil 2^g n/h\rceil$ for sufficiently large $n$.
Mark $b$ uniformly sampled ticks without replacement. Maintain the
two-state opening parity per copy and a permanent failure counter
modulo $n+1$. Until the extra case is entered, keep the following.

* Each copy using a nondefault opener is an exception. Keep their
  order of entry and positive counts up to $n$ for at most $r$
  exceptions. On entry require that copy's default sum to be zero.
* For each other copy keep its sum of independent uniform increments
  modulo $h$ on default openings. The empty sum is zero.

To admit exception $r+1$, require a marked tick and **all remaining
default sums zero**. Drop these known zeros. Count only marked
openings of this last exception, up to $b$. Other exceptions keep
their full counts. Copies still ordinary can now only use their
default opener and store no sum.

Signal failure on a violated requirement, a default opening on an
exception, count overflow, wrong parity or global failure. Report
from the parities and opener types until failure. For each letter
and tick the unsignaled map is a partial injection. New entries have
count one, whereas an old count increments to at least two whenever
entry is possible. On an unmarked tick the sampled count can remain
unchanged because new sampled entry is forbidden. Deleted sums are
known and all other sums translate. Complete the injection to a
permutation and increment the separate failure counter on originally
undefined transitions, as in ER123.

With $j\le r$ exceptions the record count is $O_g(n^j h^{g-j})$.
After extra entry it is $O_g(n^r b)$. Including failure gives
$$
                  W=O_g(n^{r+1}(h^k+b)).
$$

On the longest valid prefix, at least a fraction $F_r$ of default
choices require at most $r$ exceptions. If at least $r+1$ copies
open, one additional assignment makes precisely the **first**
$r+1$ active copies exceptional and every other copy ordinary.
At the first opening of the last exception, no remaining ordinary
copy has opened yet. The zero test is automatic. Thus the extra
assignment succeeds through the valid prefix with probability
$b/n$. With fewer active copies success through that prefix is one.

At the first violation only a switch from default to nondefault
can be missed. Before extra entry this requires a nonempty sum to
be zero, with probability at most $1/h$ for the fixed word and
defaults. After extra entry any such switch in an ordinary copy
is rejected outright. The bonus $2^{-g}b/n$ covers $1/h$. For
fewer than $r+1$ active copies use $1-F_r\ge2^{-g}$ instead.
Thus the guarantee holds on all words. Since $b=O_g(h^k)$,
the upper bound matches (1).

## ER134 · Which numerators can occur?

Can a binary regular language have a simultaneous coefficient with
fractional part $1/3$ at a fixed success probability above half?
Can it be irrational? [ER132](no-horizon.md) removes alphabet size
as a concern for constructions with an idle letter. The present
balance gives only $1-1/q$ for integers $q\ge2$. One way to escape
it would be to find a task where buying a small extra fraction of
success has a nonlinear cost even with the other storage fixed.

[Explore the thresholds](jumps.html) · [Exact calculator](check_forks.py) · [Changing the target with the horizon](reliability-window.md)

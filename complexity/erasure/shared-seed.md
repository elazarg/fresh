# Replaying the same randomness can cost a logarithm

[Model and minimax comparison](reuse.md) · [The family](fork-products.md) · [Checks](check_reuse.py)

## ER141 · The last threshold for a reused program

Consider $g\ge2$ copies of the fork language in ER119. Each of
$b$ runs starts from scratch, using the **same** random program.
All prefix reports on all $b$ words must be correct with joint
probability at least $\alpha$. The input list is independent of
the program. Width is measured per run. Put
$$
               \alpha_b=1-b/2^g,\qquad 1\le b\le 2^{g-1}.
$$
At fixed $g,b$ we have the following sharp last threshold.

| Required joint success | Optimal width |
|---|---|
| $\alpha_b-2^{-g}<\alpha<\alpha_b$ | $\Theta(n^g)$ |
| $\alpha=\alpha_b$ | $\Theta(n^{g+1/2})$ |
| $\alpha_b<\alpha\le1$ | $\Theta(n^{g+1})$ |

The first row specifies a neighborhood only. The last row
extends to every $b$ with $\alpha>\max(0,1-b/2^g)$, including $b>2^{g-1}$.

For example, take three copies and two runs. At joint success
$19/25=76\%$, independent programs need coefficient 3 because
$\sqrt{19/25}$ is strictly between $1/2$ and $7/8$.
Replay needs coefficient 4. At exactly $75\%$ replay needs $7/2$.
Both programs have the same free clock, read-only random choices
and width accounting. The difference is whether the two runs
can use different functions of the same input. Giving each run
its own index suffices to select independent tables, by ER135.

### Upper bounds

For $\alpha<\alpha_b$ use ER119 at individual run failure
$(1-\alpha)/b>2^{-g}$ and union bound. Throughout the first row
this gives width $O(n^g)$ (one can increase the individual success
slightly if necessary). At equality use ER124 in the same way.
Above use exact computation. For the first row we use a list lower bound
since $\alpha$ need not exceed $F_{g-2}$.

### Lists on which the failure events cannot overlap

Fix any of the Full, Conflict or Reordered experiments of
[ER126](all-jumps.md#er126--a-prediction-determined-by-the-machine-state).
Fix the schedule, including failure time. For a fixed program the
$2^g$ choices of ordinary arms correspond bijectively to the label
strings. Exactly one word has all ones. A list obtained by uniform
sampling without replacement of $b$ choices includes that word
with probability $b/2^g$, independent of the program. Even though
the special word depends on the program, the list distribution does
not. For $b\ge 2^g$ just take the entire set.

Averaged over Full schedules, the all-ones word is good with
probability at most $W/m^{g+1}$ since all its slots can be
recovered from the end state. Thus above the threshold a fixed
positive fraction of such words must be good and $W=\Omega(n^{g+1})$.

For the first row, take $b$ distinct strings uniformly among
the $2^g$. At most one of them is the all-ones string. To improve
the lower bound below $\alpha_b$, include also a sibling of that
string in label space, with only the last label zero. Both are
good on at most $O_g(Wm)$ schedules each, by supplying the last
slot if needed. The chance a list hits either string is
$$
            b/2^g + (b/2^g)(2^g-b)/(2^g-1).
$$
For $b\le2^{g-1}$ the second term is at least $2^{-g}$.
Success above $1-b/2^g-2^{-g}$ thus forces $W=\Omega(n^g)$.

### What happens at equality

Now choose a common first **ordinary arm** uniformly, then a uniform
$b$-subset of its $2^{g-1}$ completions. In Reordered the first
ordinary arm may follow a blank phase. In all three tests the first
prediction is fixed before the first arm is chosen. If the first
label is zero the whole list has first label zero. If the first label
is one the all-ones word may be included. These events are disjoint.

For a fixed schedule and program let $D$ count failed words whose
first label is zero. The probability of a failed list is at least
$$
 \frac{b}{2^g}\,\mathbf 1\{\text{all-ones word fails}\}
                 +\frac{D}{2^g}.
$$
Indeed the expected number of selected failed words in the zero
half is $bD/2^g$, and at most $b$ can be selected. At
$\alpha=\alpha_b$, averaging over programs and summing schedules
shows that the expected total of $D$ in **each** test is at most
$b$ times the expected number of good all-ones words, hence at most
$2bW$ by backward decoding. This holds separately at each cut in
Conflict.

Apply [ER127](all-jumps.md#er127--how-repeated-collisions-multiply-the-cost)
with $k=1$, $r=g-1$. Its only loss charges are on words with first
label zero. In Full it keeps the pattern $01^{g-1}$. Conflict uses
all zeros. Reordered uses zeros until the final ordinary launch,
and $g\ge2$. Thus the bound just proved suffices in place of ER126's
loss budget, with $\rho=O_g(W/m^{g+1}+1/m)$. The first-row bound
absorbs $1/m$. Hence $W\rho=\Omega_g(m^g)$ and
$W=\Omega_g(n^{g+1/2})$ as claimed.

## ER142 · When can a program simulate independent runs?

**Update.** [ER147–150](mistake-refresh.md) attain the upper endpoint
as a supremum in arbitrary order and give the complete two-run
curve. For [three runs](three-runs.md) only some cases are settled.
The original bounds follow.

At earlier thresholds several label strings are costly. The bijection from arms to labels can
depend on all preceding arms, but preserves their common prefixes.
Can one compute the exact success curve for $b$ reuses from this
tree constraint? The first test is two runs on four copies at
width $O(n^3)$. Independent runs have supremal joint success
$(11/16)^2$. With identical programs we can already narrow this to
$[3/8,7/16]$. The lower endpoint follows by union bound with ER120.
For the upper endpoint use Full with the same slots on both words.
Choose opposite first arms, then independent uniform remaining arms.
One first prediction is right and one wrong. Conditional on the
first arms, the remaining labels are independent uniform strings.
The probabilities of at most two ones in total are $7/8$ and $4/8$.
The chance either word is good with more ones is $O(1/n)$ by ER119.
Their joint success is at most $7/16+O(1/n)$. Is this bound sharp
when the caller can also change the order of the copies?

[General results](../GENERAL.md) · [Open questions](../FRONTIERS.md)

# When the controller has to start without the bit

[Explore delays](delay.html) · [Immediate feedback](one-bit.md) · [Model](feedback.md) · [Independent enumeration](check_delay.py)

**IS4.** On the hardest graphs of adaptive depth $d$, an unlimited
archive can save order $d$ tests if one feedback bit arrives
immediately. Delay that bit by $\lfloor d/2\rfloor$ test slots,
and an unlimited archive saves **at most one test** compared with
no archive. The delay does cost time. But many tests performed
while waiting can do two jobs, one for each possible instruction.

For example, take parts of sizes $16,8,4,2,1,1$ in a complete
multipartite graph. Tests are arbitrary subsets of a single part.
Identify the hidden vertex with one feedback bit and no archive.
If the bit takes one slot to arrive, nine tests suffice.

1. Ask about the entire 16 and about seven of the eight.
2. While waiting, ask about the omitted eighth vertex together
   with the four of those seven whose three-bit names $1,\ldots,7$
   start with one.
3. The bit reports whether either first test hit. On a hit, run
   four tests giving the binary name in the 16 and two giving
   the remaining bits in the seven. All seven have nonzero
   three-bit names. The all-zero answer belongs to the 16.
4. On a miss, the waiting test singles out the omitted vertex.
   Use six tests for the remaining $4,2,1,1$, with disjoint
   nonzero names of lengths $3,2,1$ and a zero for the last singleton.

Only the bit and the answers starting at step 2 reach the decoder.
We will see that nine is optimal, and asking only whole parts
in step 1 costs at least ten. [IS2](one-bit.md) shows that
whole parts always suffice with immediate feedback.

## Experiment and exact value

Keep the [IS1 experiment](feedback.md). After $q$ first tests
a controller computes one instruction bit and one of $B\ge1$
archive labels. A second batch runs for $t$ slots. Its first
$\ell$ tests are fixed before the bit arrives. The remaining
tests depend only on the bit. No second answer can affect a test.
The decoder gets the bit, archive label and second answers.
We count waiting slots even if empty, so $t\ge\ell$.
A single batch without feedback is also allowed.

Write $T_j=j(j+1)/2$ and $T=T_d$. The worst optimal number
of tests is the minimum of $T$ and

$$
 \min_{m,a}\left[m+\max\left\{\ell,\ T_{d-m}+a,\
 \left\lceil\frac{T+\ell-\min(m,B+a)}{2}\right\rceil\right\}\right],
 \tag{1}
$$

where $0\le m\le\lfloor d/2\rfloor$ and
$0\le a\le\min(\ell,(m-B)_+)$ are integers. For whole-part
first tests impose $a=0$ on the extremal graph. In a construction
$m$ counts first tests and $a$ counts parts where a shared test
replaces a separate archive label.

## Lower bound

As in [IS2](one-bit.md#why-partial-tests-cannot-help), use the
extremal graph with ordinary parts of weights $1,\ldots,d$,
sizes $2^{i-1}$, and an extra singleton of weight one. Every
other graph of adaptive depth at most $d$ embeds as a subgraph.
The instruction for a first miss on all tests is the default.

Set aside parts receiving at most one first test whose vertices
all get the default. The remaining $m$ parts each use at least
one first test. Put $r=q-m$. Let $a$ initially count remaining
parts with one first test, both instructions occurring and at
least one shared test in the part. Concatenating first tests
on the set-aside parts and their default second tests identifies
those vertices. At least $a$ second slots lie elsewhere, so

$$
              t+r\ge T_{\max(d-m,0)}+a .
$$

Concatenating all tests, counting shared slots once, gives
$q+2t-\ell\ge T$. We also claim

$$
             2q+2t-\ell\ge T+2m-B-a .
$$

Indeed for weight $i$, let $x$ be the number of first tests
and $y$ the number of distinct slots in the combined second
batches in that part. Then $x+y\ge i$ except for at most
one unit saved by a globally zero signature. In particular
the exceptional vertex has a zero first transcript and all
zero answers on the actual default branch. At most one vertex
can have this latter property, since the zero first transcript
also fixes its archive label. Thus $2x+y\ge i$
on set-aside parts and $\ge i+2$ for $x\ge2$, subject to that
exception. We can spare one unit for each of the $a$ parts
and for at most $B$ parts owning a zero second code on the
nondefault instruction, since their archive labels must differ.

For any other remaining part with $x=1$ we need $y\ge i$.
If the instruction is constant it is nondefault, so the first
test hits the entire part and all second codes must be nonzero.
If both instructions occur there are no shared tests on this
part. The two nonzero code capacities sum to at most
$(2^u-1)+(2^{y-u}-1)\le2^y-1$ for $u$ default slots.
Any zero under the default has a zero first transcript too,
so the capacity including this zero is at most $2^y$, giving
$y\ge i-1$ and using exactly the allowed global exception if
the inequality is tight. The sum of
weights is $T+1$, absorbing the global exception. This proves
the claim. With whole-part tests on the first batch, $a=0$.

Together these inequalities give (1) with $t+r$ bounding the
maximum from above. Reduce $a$ to $(m-B)_+$ if necessary.
To restrict $m$ to $h=\lfloor d/2\rfloor$ or below, replace
any larger $m$ by $h$ and truncate $a$ again. The last term
rises by at most $m-h$, since the subtracted minimum was
$\min(m,B+\ell)$ or smaller and truncation loses at most
$m-h$. At $h$ the last term dominates $T_{d-h}+a$ since
$2T_{d-h}+h+a\le T+1$ for $0\le a\le(h-1)_+$ by substitution,
and $\ell\ge a$. This proves the restriction (take $d=0$
separately).

## Construction

Let $D$ be the maximum in (1), $b=\min(m,B+a)$. Choose the
$d-m$ ordinary default parts with weight sum $S$ satisfying

$$
        S+a\le D,\qquad T-S-b\le D.
$$

Indeed all integer sums from $T_{d-m}$ to $T-T_m$ are possible
by shifting consecutive weights. The two target inequalities
overlap since $2D\ge T+\ell-b$. The lower endpoint meets the
first inequality and the upper endpoint meets the second since
$T_m\le T_{d-m}$. Keep the extra singleton for default zero.

Choose $a$ of the other $m$ parts of weight at least two
(possible since $B\ge1$ whenever $a>0$). In each ask about
all but one vertex first. On the other $m-a$ parts ask about
the entire part. Send the OR of these tests.

* On a hit, $b-a$ whole parts can use zero with distinct
  archive labels. Other whole parts use nonzero names. Each
  split part uses all nonzero names of length $i-1$. The
  total is $T-S-b$.
* On a miss the ordinary default parts use nonzero codes of
  total length $S$. In each split part one test gives the first
  bit of its nonzero name on hits and identifies the omitted
  vertex on misses. These $a$ tests serve both branches.

Execute these $a$ shared tests before the bit arrives. Each
branch needs at most $D-a$ others and together they need at
most $2D-\ell-a$. Move enough of each branch's own tests into
the $\ell-a$ remaining common slots to leave at most $D-\ell$
for either branch. This is possible by the two bounds. Ignore
answers intended for the other branch and pad if necessary.

## How delay changes the value of memory

If $\ell\ge\lfloor d/2\rfloor$, take an optimal $m$ for an
unlimited archive. With just one label take $a=(m-1)_+$.
The last term in (1) stays the same. If the default constraint
is too large, increase $m$ by one and set $a=m$ using the old
$m$. The triangular term drops by $d-m$ before the addition
of $a$, and the last term cannot grow. This costs at most one
more test. At $m=\lfloor d/2\rfloor$ no increment is needed
by the inequality at the end of the lower bound.

More generally, replacing $B$ by $B+\ell$ in the formula with
$a$ fixed to zero estimates the unrestricted cost from below
within **one test**. Use the same argument with
$a=\min(\ell,(m-B)_+)$ and after increment with
$a'=\min(\ell,(m+1-B)_+)$. This compares strategies at the
**same delay**. It makes precise how an early test can stand
in for one more archive label, even when its result never
reaches the controller.

## How long is waiting almost free?

**IS5.** Write $C_d(B,\ell)$ for (1) including the one-batch
option and $\rho=1-1/\sqrt2$. Uniformly for $0\le\ell\le d$
and any number $B$ of archive labels,

$$
 C_d(B,\ell)-C_d(B,0)=
       \tfrac12\big(\ell-(\rho d-B)_+\big)_+ + O(1).
$$

Thus with no archive, a delay of about $0.29d$ slots costs
only bounded extra work. With an unlimited archive the very
same delay costs about $0.145d$ additional tests. These are
increases from **different** initial costs. An archive never
makes the optimum worse.

To see this, use the one-test approximation above. Put
$J=B+\ell$ and $m_0=\lceil\rho d\rceil$. For large $d$ the
minimum with $a=0$ and $J$ labels occurs within a constant
of $m_0$. In fact at $m\le m_0-4$, $T_{d-m}$ exceeds
$(T+d)/2$ since $d-m\ge d/\sqrt2+3$. There the objective
$m+T_{d-m}$ decreases. At $m\ge m_0+4$,
$T_{d-m}\le(T-d)/2$ by substitution. There the ceiling
dominates and adding $m$ gives a nondecreasing function.
The ceiling term plus $m$ varies by at most one per step,
so it gives a lower bound at $m_0$ up to a constant, and
$m_0+4$ attains that bound up to a constant. The one-batch
option cannot improve it for large $d$. Hence

$$
 C_d(B,\ell)=(T+\ell)/2+\rho d-
                  \tfrac12\min(\rho d,B+\ell)+O(1).
$$

Subtracting the immediate case proves the formula. The [script](check_delay.py) evaluates (1) at $d=100$.

| Archive labels | Immediate | 25 slots late | Increase |
|---|---:|---:|---:|
| 1 | 2,555 | 2,555 | 0 |
| 100 (enough for every saving) | 2,540 | 2,553 | 13 |

## Next question

For several feedback bits arriving at specified slots, what
takes the place of $a$? A common test may serve many instructions
at different stages of the same computation.

[IS6–7](stages.md) answer this up to bounded error for fixed
instruction length and linear waiting time, with an exact
[101-schedule comparison](stages.html).

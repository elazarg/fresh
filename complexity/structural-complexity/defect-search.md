# A noisy guess helps compute one predetermined bit

**DT39–40.** A word has $m\ge3$ positions and exactly one minority
bit. Its answer is the majority. B has the same answer once and a
blank once. Every coordinate is an independent device and every
answer vector is allowed. Use private coins and zero error. Charge
worst-case expected queries.

Consider the OR of disjoint nonempty ANDs of literals. Negations
are free by relabeling signs. For this class there is a sharp
threshold.

* **Through eight positions** B is strictly cheaper on every
  nonconstant such formula.
* **From nine positions on** the noisy device wins on some
  formulas. Already $5$ groups of $48$ bits work.

The example computes a total monotone Boolean function. There are
no addresses, auxiliary records, promises on the answer bits or
choices of acceptable output. The search reversal in [DT33](experiment-ratio.md)
begins at seven positions. The result here leaves other Boolean
functions open at seven and eight.

## Where the threshold comes from

In an AND group call a false literal a defect. Consider the problem
of certifying a defect, conditional on exactly one being present.
The task still requires a genuine certificate on the full domain.
Suppose the defect is uniform and all minority positions are
independently uniform. Define

$$
 c_m=2+\frac2m,\qquad
 w_m=\frac12+\frac2m+\frac1{m^2}.
$$

In a group of size $s$ the exact minimum expected work up to
certifying a defect on this distribution is

$$
                 c_m+(s-1)w_m. \tag{1}
$$

Here $c_m$ is the cost of certifying the defect itself. The quantity
$w_m$ is the expected amount spent on **each good literal** while
looking for it. A decision about where to look and a decision about
what has been proved are charged separately.

### A two-location lower bound

For any pair of positions condition on the defect being one of them.
The two possibilities are fair and the other devices give only
independent side information. Count only probes to the **good**
member of the pair. Allow stopping once either sign is identified,
as that determines the other under this conditioning. This relaxation
can only reduce the charge.

Order the unresolved local histories as follows. Here 1 means
a probe suggesting a defect.

1. One 1.
2. Two conflicting probes, in either order.
3. Untouched.
4. One 0.

A row with a repeated bit is resolved. The following table gives
minimum expected **future** good probes multiplied by the number
of remaining placements across the two hypotheses. Both axes
use the order above.

| | 1 | conflict | fresh | 0 |
|---|---:|---:|---:|---:|
| 1 | $m+1$ | $2$ | $2m$ | $2$ |
| conflict | $2$ | $1$ | $m$ | $1$ |
| fresh | $2m$ | $m$ | $m^2+4m+2$ | $2m+2$ |
| 0 | $2$ | $1$ | $2m+2$ | $m$ |

To check it, let $D(u),G(u)$ count the minority placements compatible
with history $u$ on a defective and a good member respectively.
Their lists are $(m-1,1,m,1)$ and $(1,1,m,m-1)$.
With $V$ the displayed table and resolved states worth zero,
the unnormalized cost of trying the left member is

$$
 G(u)D(v)+V(u0,v)+V(u1,v).
$$

Trying the right member gives the transpose expression. Take
the smaller. In every entry trying the higher-priority history is
optimal. The [checker](check_boolean_barriers.py) verifies the
polynomial identities and inequalities on the entire ray $m\ge3$.
In the fresh pair divide by $2m^2$ to obtain $w_m$.

Sum this pair bound over all unordered pairs. Each pair is relevant
with probability $2/s$ and every actual good probe belongs to
exactly one relevant pair, the one containing the defect. This
gives $(s-1)w_m$. The defect itself has to be certified, since
changing it could make the AND true. Two reads are mandatory and
disagree with probability $2/m$, giving $c_m$.

### A matching strategy

Independently shuffle positions in every device. Choose a random
order of literals. On the first pass, read one position of each.
If it suggests a defect, resolve that literal immediately, using a
third probe if needed. If it suggests a good literal, postpone it.
On a second pass resolve postponed literals in the original order.
Stop as soon as a defect is certified.

On any pair this respects the priorities in the table up to the
first resolution. If the good member resolves first it is never
probed again. This proves equality in (1). Random orders give the
same expected cost on **each** fixed one-defect input.

### No promise is needed

If several defects are present, designate any one of them for
analysis. Each good literal costs at most $w_m$ in expectation
by comparison with its two-place race against the designated
defect. Other defects can only stop this race earlier. In the
first pass, the expected number of defects whose first probe
misses before a detection or exhaustion is at most
$\sum_{j\ge1}m^{-j}=1/(m-1)$. If detection begins in the first
pass, the detecting defect costs $2+1/(m-1)$ in expectation,
since its first reply was correct. If every defect was postponed,
the second pass needs only two more probes of the first postponed
defect. Thus the total expected work on defects is at most
$2+2/(m-1)$. For two or more defects there are at most $s-2$
good literals, and the extra $2/(m(m-1))$ above $c_m$ is less
than $w_m$. With (1) we obtain the tight upper bound on **every**
false group,

$$
                    U_m(s)=(s-1)w_m+c_m. \tag{2}
$$

On a true group every literal is resolved at mean cost $c_m$.
The first probe may cause a delay before revisiting it. It never
changes the total number of probes needed to resolve that literal.

## Comparing the Boolean costs

Let group sizes be $s_i$, let $M=\max s_i$, and put
$S=\sum_i(s_i+1)/2$. On the distribution with one independent
uniform defect per group, a zero-error algorithm returning false
must certify a defect in **every** group. Otherwise one group
could be completed to all true. Independence allows fixing all
other groups when applying (1), even to interleaved algorithms.
Also, on an input with only a largest group true, all its signs
must be certified. Thus

$$
 R_A\ge\max\left(c_m M,\ \sum_i(c_m+(s_i-1)w_m)\right).
$$

B costs exactly $3/2$ times the direct-bit optimum by the
[stopping calculation](erasures.md#the-stopping-calculation).
The lower direction simulates B with independent uniform blank
positions and buys only the hits. The upper direction buys every
requested bit in random order. One uniform defect per group
gives a direct lower bound $S$, since its expected first position
in any adaptive order is $(s_i+1)/2$.

For an upper bound on B, randomly permute the groups and each
group's literals. Stop a group at the first defect and the whole
computation at the first true group. An all-false input costs at
most $S$ direct reads in expectation. If some groups are true,
choose a largest true group $i$. Charge every false group
preceding $i$ plus $s_i$ probes. An earlier true group can only
reduce this bill since it has size at most $s_i$. The expectation
is at most

$$
 s_i+\tfrac12(S-(s_i+1)/2)
 \le S/2+(3M-1)/4.
$$

For $m\le8$, $c_m\ge9/4$ and $w_m\ge49/64>3/4$. The all-false
lower bound for A exceeds $3S/2$. The largest-group bound is at
least $9M/4$. Since $S/2+(3M-1)/4$ is strictly below the larger
of $S$ and $3M/2$, these bounds prove $R_A>R_B$.

For $m\ge9$, $w_m\le119/162<3/4$. With $n$ groups of size $s$,
use (2) in random group order and stop upon the first true group.
If some group is true, at most $(n-1)/2$ false groups precede
it in expectation. Therefore

$$
 R_A\le\max\left(nU_m(s), c_m s+\tfrac{n-1}2 U_m(s)\right),
 \qquad R_B\ge \tfrac34 n(s+1).
$$

At $m=9$, $s=48$, the allowance per false group is
$U_9(48)=147/4-1/324$. For $n=5$ the all-false term dominates
on both devices, so the lower bounds prove **exact costs**

$$
 R_A=735/4-5/324,\qquad R_B=735/4.
$$

Both source upper bounds decrease with $m$. For a larger
separation, let $s$ and $n$ grow together. The ratio tends to
$3/(4w_m)$ by the matching leading terms, and the additive
advantage grows linearly in the number of signs. $\square$

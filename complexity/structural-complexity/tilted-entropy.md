# How accurately must Shannon scores agree before calls can be replaced?

**DT166–169.** A menu with $m$-bit probe addresses that passes
every one-probe Shannon comparison to within $o(m^{-2})$ can
simulate each requested probe with vanishing worst-input error.
At order $m^{-2}$ even testing **every budget** can miss a
constant error. The key is to make the desired answer slightly
more likely than half. This improves the resolution of
[DT84](entropy-menus.md) by a factor of order $N$ for equal-size sides.

[Checks](check_tilted_entropy.py) · [DT83–87](entropy-menus.md)

Use the same finite deterministic binary menus as DT84. Inputs are
their own labels. Let $H_{\mathcal B}(t,p)$ maximize the Shannon
entropy in bits of the reached leaf over trees of depth at most $t$
under prior $p$. Close menus under complementation and add both
constants for free. At depth one we maximize $h_2(p(g=1))$ over
available probes $g$.

## DT166 · The best prior for exposing a missing split, up to constants

Let $f$ split the inputs into $a\le b$ names per side, $a\ge1$.
Compare the full menu with the full menu missing $f$ and its
complement. The maximum depth-one score difference over all priors is

$$
                         \Theta(1/(a^2 b)).
$$

More generally if every available probe differs from $f$ on at least
$k$ names, $1\le k\le a$, there is a prior at which $f$ beats all of
them by $\Omega(k/(a^2 b))$ bits.

**Lower bound.** Give the smaller side total mass
$q=1/2+1/(16a)$ distributed equally. On the other side give $b-1$
names mass $1/(8ab)$ each and one anchor the rest. Orient each
competing split to exclude the anchor. If it drops even one name on
the smaller side its mass is at most

$$
                 q-1/(2a)+1/(8a)=1/2-5/(16a).
$$

Otherwise it has mass at least $q+k/(8ab)$. By symmetry of binary
entropy and $-h_2''\ge4/\ln 2$, the loss in either case has the
claimed order or larger. For a target exactly at half the corresponding
optimal resolution at $k=1$ is only $\Theta(1/(a^2 b^2))$ by DT84.

**Upper bound for one missing split.** We may assume a positive gap
and $ab>1$. Orient the target to have mass $q=(1+D)/2\ge1/2$
and let this side contain $d$ names. If $d=1$ then moving the
lightest opposite name into this side increases $q$ by at most
$(1-q)/b$, costing at most $h_2(q)/b$ by concavity. For $d\ge2$,
deleting its lightest name must strictly worsen the entropy, hence

$$
                    D<q/d,\qquad D<1/(2d-1)\le1/3.
$$

Normalize each side separately to mass one. By the cyclic prefix
argument in DT84, there are pieces of normalized masses $u,v$
on the two sides with $|u-v|\le1/(ab)$ whose exchange gives
another unordered split. Briefly, on the unit circle take all $ab$
differences of proper prefix sums, including the zero prefixes.
Two are within $1/(ab)$. Subtract these differences to obtain
the difference of two cyclic segment masses modulo one. At least
one segment is nonempty and proper. If the difference is close to
$\pm1$, take the smaller segment or the complement of the larger
alone, choosing one nonempty and proper.

The resulting signed bias is $(1-u-v)D+v-u$, of magnitude at
most $D+1/(ab)\le5/6$. On this range the derivative of
$h_2((1+z)/2)$ is $O(|z|)$. Thus the loss is at most
$O((D+1/(ab))/(ab))=O(1/(a^2 b))$.

## DT167 · From approximate scores to replacing an actual call

Write $K=|\mathcal B|$ counting oriented probes and constants.
Suppose for every prior $p$,

$$
             H_{\mathcal A}(1,p)\le H_{\mathcal B}(1,p)+\epsilon .
$$

For every $f\in\mathcal A$ there is a distribution on $\mathcal B$
independent of the input such that

$$
 \max_x\Pr[g(x)\ne f(x)]
          \ \le\ C\,(\epsilon\log^2 K)^{1/3}.
$$

**Proof.** Write $\delta$ for the best worst-input error for this
$f$, and assume $\delta>0$. By finite minimax there is a distribution
on inputs under which every $g\in\mathcal B$ errs with probability
at least $\delta$. Take $M=\lceil 16\ln(2K)/\delta\rceil$ independent
draws. The probability that some probe errs on fewer than
$\delta M/2$ occurrences is at most $K e^{-\delta M/8}<1$ by
the binomial lower tail bound. Fix a successful multiset.

Apply DT166 to its $M$ occurrences with $k=\lceil\delta M/2\rceil$.
Both sides have enough occurrences because constants were tested.
Sum the resulting prior over copies of each input. This preserves
every probe's answer probabilities and exposes a discrepancy of

$$
        \Omega(k/M^3)=\Omega(\delta/M^2)
                     =\Omega(\delta^3/\log^2 K).
$$

This also bounds the support needed to witness a given error.

The quantifiers have changed. A different entropy maximizer may
work for each prior. After the conversion, a single randomized
implementation works on every input. Fresh coins on each replacement
give probability at most $t\delta$ of any wrong reply in $t$
adaptive calls when $\delta$ bounds each individual error. Couple
until the first error and condition on the preceding history.
This concerns the observable replies, with private simulator coins.
It charges no local work and gives no efficient compiler.

In particular, with a fixed polynomial bound on address length,
a constant obstruction to one-call simulation forces an inverse
polynomial score discrepancy. [DT87](entropy-menus.md) chooses the
address polynomial separately for each desired precision.

## DT168 · The fixed-error threshold is sharp even with all budgets

Take $N\ge4096$ a power of two, a balanced predicate $f$, and
$1\le k\le N/64$ integral. Keep all probes differing from both
$f$ and its complement on at least $k$ inputs. Write $\mathcal B$
for this menu and $\mathcal A$ for the full one. Then

$$
 \log_2|\mathcal B|=\Theta(N),\qquad
 \min_{g\text{ randomized over }\mathcal B}\max_x
        \Pr[g(x)\ne f(x)]=k/N,
$$
$$
 \sup_{p,t}\big[H_{\mathcal A}(t,p)-H_{\mathcal B}(t,p)\big]
                    =\Theta(k/N^3).
$$

Fix $k$ matches and $k$ disagreements to see the menu size.
For error, average over uniform inputs for the lower bound and
flip a uniform $k$-subset of $f$ for the upper bound. DT166 gives
the entropy lower bound. Taking $k=N/64$ proves sharpness in
address length at fixed positive error. DT169 treats the power of vanishing
error separately.

### Realize all but possibly one split exactly

Fix a prior and an optimal full-menu partition into $2^t$ leaf
slots, padding with empty slots. At each internal node we can
choose which half of its slots goes left. Call its set of names
$C$. Whenever at least $2k$ names lie outside $C$, **every** split
on $C$ extends to an allowed probe. Prescribe $k$ matches and $k$
disagreements outside.

Suppose $|C|>N-2k$ and there are at least four slots. Some union
of half the slots must have at least $k$ matches and $k$
disagreements on $C$. Otherwise every choice is within distance
$<k$ of one of the two orientations of $f$ on $C$. Complementary
choices have opposite orientations. Half-slot choices are connected
by swaps, so two adjacent ones have opposite orientations. Their two
swapped slots then contain more than $|C|-2k$ names between them.
Put both slots on one side of a new choice. The other side contains
fewer than $2k$ names. Since each value of $f$ occurs on at least
$N/2-2k$ names of $C$, this choice is far from both orientations,
a contradiction.

Recurse to the last level. At most one final pair of slots has
$|C|>N-2k$. If its desired split cannot be extended, the split is
within $<k$ of one orientation on $C$, hence each side has at
least $N/2-3k$ names. Condition the prior on $C$ (zero mass is
immaterial). It suffices to change membership of between $2k$ and
$N/4$ names at cost $O(k/N^3)$ in binary entropy. The resulting
split is far enough from both orientations by the triangle inequality.
The chain rule multiplies this loss by the mass of $C$.

### Exchange lemma for the final pair

Call the heavier side's mass $q=(1+D)/2$, $D\ge0$. Moving net mass
$z$ from this side to the other changes its mass to $q-z$. From each
side take $N/8$ names of weight at most $8/N$. There are enough since
at most $N/8$ names can exceed this weight.

If $D\ge8/N$, select $2k$ entries in the list of smaller total
weight. Balance their sum with a prefix of the other list. If
the selected entries are on the heavier side, stop just before
exceeding their sum. If on the lighter side, stop on first reaching
or exceeding it. Thus $0\le z\le8/N\le D$, giving no entropy loss.
At most $N/4$ entries changed sides.

For $D<8/N$, set $s=8192 k/N^2$ and $r=N/16$. From each list
retain $r$ entries all of weight $\le s$ or all of weight $\ge s$.
Call these lists small and large respectively. We show how to
obtain $|z|\le s$.

* **Two small lists.** Use the same prefix compensation as above.
* **One small list.** Let its total be $T$. If $T\le16/N$, move
  its $2k$ least entries alone. Their sum is at most
  $2kT/r\le512k/N^2$. Otherwise their sum $w$ is at most $T/2$.
  Take a prefix of the large list first reaching $w$, possible
  since its total is at least $rs\ge T$. The overshoot is at most
  $8/N$. The unused small entries weigh at least $T/2>8/N$,
  so add just enough of them to cover the overshoot, to within $s$.
* **Two large lists.** Write their prefix sums as $X_i,Y_j$,
  $0\le i,j\le r$. Group the $(r+1)^2$ differences $X_i-Y_j$
  in $[-1,1]$ into at most $3/s$ intervals of width at most $s$.
  Some interval gets at least $r^2 s/3>4k$ pairs. Each row $i$
  contributes at most two since successive $Y_j$ increase by at
  least $s$. Choose two pairs with $i$ indices differing by at
  least $2k$. If the $j$ indices move in the same direction, swap
  the corresponding segments. Otherwise the $X$ segment alone
  has weight at most $s$ and suffices.

In each case between $2k$ and $2r$ entries move. The new absolute
bias is at most $8/N+2s\le264/N$. The entropy derivative bound
used in DT166 gives loss $O(s/N)=O(k/N^3)$, as required.

## DT169 · The exponent in the error bound is also necessary

There are menus with $O(\log N)$ address bits, worst one-call
error $1/N$ on a specified probe, and maximum score discrepancy
$\Theta(N^{-3})$ over all priors and budgets. Hence no exponent
larger than $1/3$ on $\epsilon$ works in DT167 even allowing any
fixed polynomial in the address length.

Take $N$ even, $N\ge4$, and again let $f$ be balanced. Order each
of its sides cyclically. Permit a probe to select a cyclic interval
on each side independently, including empty and full intervals,
and exclude $f$ and its complement. Call this menu $\mathcal B$.
Let $\mathcal A$ add the two missing probes. Complements of cyclic
intervals are cyclic intervals. There are $\Theta(N^4)$ probes.
Every single-name flip of $f$ is available, giving minimax error
exactly $1/N$ by the uniform argument in DT168.

At depth one the lower bound comes from DT166. Its upper bound
also transfers. The competitors used there either remove one
name from a side or exchange two cyclic segments, all available
in this menu. Fix the cyclic orders before seeing the prior.
The proof still applies because it needs only a positive gap
against these particular competitors.

At every depth $t\ge2$ the two menus have **the same optimal
entropy** for every prior. Pad an $\mathcal A$ tree to full depth.
After a nonconstant first probe, any later call to $f$ can be
implemented by flipping a name outside the reached set. An
initial constant probe can be removed. If the first probe is
$f$, combine the two second probes into one probe $G$ by taking
their respective restrictions to the two sides of $f$. If either
restriction is nonconstant, $G$ belongs to $\mathcal B$. Ask it
first and then recover $f$ on each reached set by a single-name
flip outside. This recovers the original two answers, so resume
the original tree. If both restrictions are constant, the pair
of answers is determined by $f$. Recover $f$ using any nonconstant
available probe followed by the same flip trick. In this last case
the extra first answer can refine the original leaf partition.
Consequently each original transcript is a function of the
replacement transcript, sufficient for the entropy claim.


### What is still missing?

In DT168 two calls suffice to compute $f$ exactly. First use any
available balanced split, then extend $f$ on the reached half.
Can $m$-bit addresses hide a **growing** bounded-error probe cost
behind an all-budget discrepancy of $O(m^{-2})$? This asks for the
sharp precision here and the computational gap of DT87 together.

[DT171–173](universal-entropy.md) obtain the growing cost
through **any fixed finite range** of budgets. The constant
in the discrepancy estimate depends on the range. The
all-budget version for a single added probe is resolved in
[DT185–187](protected-samples.md). [DT188 and DT191](balanced-cells.md)
show that fixing the precision constant $C$ first permits a
test horizon of order $\log(2+C)$.

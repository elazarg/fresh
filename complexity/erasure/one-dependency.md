# When can two bits exploit a single dependency?

[Erasure](README.md) · [Equal interval entropies](correlated-streams.md#er178--identical-interval-entropies-and-different-erasure-costs) · [Successive cuts](compatible-cuts.md) · [Checks](check_one_dependency.py)

Every proper contiguous block of the stream is uniform. The
whole stream has exactly one bit of dependence. A machine
has to display each incoming bit, with one further bit of
memory available. Can it exploit the entire dependence to
avoid an extra bit of predecessor loss?

## ER183 · An exact and stable test for one spare bit

Use the loss $E_h$ of [ER176](correlated-streams.md).
Take $n=m+2\ge3$. All sources in the question have the form

$$
             A,U_1,\ldots,U_m,\quad Y=A\oplus f(U)
$$

for independent fair $A,U_1,\ldots,U_m$ and an arbitrary
Boolean function $f$. Indeed the first $n-1$ bits are uniform
and the entropy of the whole string is $n-1$, so the final bit
is deterministic given that prefix. For fixed $U$, uniformity
of the last $n-1$ bits makes the function of $A$ a permutation.
Conversely the independent mask $A$ gives the interval property.

Let $0\le h<m$ and $j=m-h$. Form a class $\mathcal C_h$
of Boolean functions by XORing arbitrary functions of the
following groups of variables.

* Each consecutive pair among $U_1,\ldots,U_j$.
* The final block $U_j,\ldots,U_m$.

Allow constants and functions that ignore some arguments.
For $h=0$ this is exactly the class whose multilinear
polynomial over the binary field has only constant, singleton
and adjacent quadratic terms. For example, $U_1U_3$ is
excluded, even though both $U_1U_2$ and $U_2U_3$ are allowed.

**Theorem.** With at most four states at every time, including
the current display, the minimum excess $\epsilon$ of $E_h$
over $n-1$ vanishes exactly for $f\in\mathcal C_h$.
If $\delta$ is the uniform fraction of inputs on which $f$
differs from its nearest member of $\mathcal C_h$, then

$$
               \min\{1/4,2\delta\}\le\epsilon\le h_2(\delta),
$$

where $h_2$ is binary entropy. For $h\ge m$ the entire
dependence is always usable, since the last audit can use
the display of $A$ and all remaining $U$ bits or has the
entire prefix in its buffer.

### What the four states can carry

By the excess identity of [ER180](compatible-cuts.md),
all terms except the last vanish by freshness. Write $S$
for the state just after $U_j$ and $B=U_{j+1:m}$. Excess
is precisely $H(Y\mid S,B)$. For any $g\in\mathcal C_h$ keep
a running bit initialized to $A$, folding in each adjacent
term as soon as its second argument arrives. The display
supplies the previous input. The remaining term is known
given the display of $U_j$ and $B$. Thus $A\oplus g(U)$
is a guess from $S,B$ and its error bit gives the upper
bound. The auditor's future bits are never fed to the machine.

Suppose now the excess is less than $1/4$. If the states for
the two values of $A$ ever coincide given a fixed prefix of
$U_1,\ldots,U_j$, they stay equal on every continuation.
Given even the entire $U$ and $S$, the answer remains fair
on such inputs. Hence the probability over $U$ of such a
collision cannot reach $1/4$.

After $U_1$, each display must have two live states. A
collision for one value of $U_1$ would already have probability
$1/2$. Now inductively suppose each previous display has
two states and for every fixed prefix the two masks occupy
both. For each choice of previous and incoming displays,
the transition must separate the two old states. Otherwise
it loses the mask on **all** inputs with those two successive
bits, of probability $1/4$. Therefore each new display also
has exactly two states and each of the four transitions
between display classes is bijective. The argument allows
uneven allocations of the four state names in advance.

Number these two states by a bit for each time and display.
Every transition then adds a function of the adjacent
pair to this bit, starting with a function of $U_1$ added to
$A$. Thus $S$ consists of $U_j$ and $A\oplus g_0(U_{1:j})$
for a sum of the preceding terms. The latter bit is uniform
independently of $U$. Given $U_j,B$, the best guess for
$Y$ adds the more probable correction to that bit. This
is exactly a predictor $A\oplus g(U)$ from our class, so its
error is at least $\delta$. Binary entropy dominates twice
the smaller probability, giving $\epsilon\ge 2\delta$
in this regime. Together these cases prove the claim.

### Arbitrary memory at zero excess

The exact minimum number of states after $U_i$, for
$1\le i\le j$, is

$$
 2\sum_{b=0}^1
 \#\{f(u_1,\ldots,u_{i-1},b,\cdot)\text{ up to complementation}\}.
$$

All remaining $U$ strings are possible. The residual truth
table including the mask must therefore be known, since
two disagreeing entries give a common continuation to
conflicting answers. This also follows from ER180. Each
unmasked table up to complement supplies two tables with
the mask, and different displays stay separate. These counts
are simultaneously attainable by restricting the table
at each arrival. After $U_j$ the answer dependence lies
inside the auditor's available block and only the display
is needed. This gives the exact width profile. The
four-state theorem also controls near equality, where
counting distinct residual tables alone can be misleading.

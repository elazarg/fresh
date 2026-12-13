# Using the deadline to reduce the memory reserve

In the [general register construction](noisy.md) the state count
fluctuates because different answers carry different amounts of
information. Always taking independent samples wastes space near
the deadline. After a run of expensive answers, can the machine
slightly favor cheap ones, without making any particular question
less reliable?

**ER10.** Use the notation of ER4 with reversible updates and
$0<\epsilon<1$. Suppose an optimal channel $P$ and its reference
law $R$ from ER4 satisfy, for every letter $x$,

$$
V_x=\operatorname{Var}_{a\sim P_x}\left(\log_2(P_x(a)/R(a))\right)>0.
$$

Then $nC+O(\log n)$ bits suffice, including the private seed. No
symmetry of the question table or equality of these variances is
required. The six-letter example in ER4 qualifies. The likelihood
ratios in each row are $9/4$ and $3/8$. The [general construction in ER8](flat.md)
also handles rows with constant information density.

## A feedback rule with almost unchanged marginals

We first build a machine for $m$ ticks with error at most
$\epsilon+O(m^{-2})$. All constants may depend on the fixed channel.
Restrict each row to its support and put

$$
D_x=D(P_x\Vert R)\le C,\qquad
u_x(a)=\log_2(P_x(a)/R(a))-D_x.
$$

The increments $u$ are bounded, with row mean zero and row second
moment $V_x$. At time $t$ after $t$ ticks, write
$r=m-t+h$ with $h=\lceil H\ln m\rceil$ for a sufficiently large
constant $H$. Start at $z=0$. At the next tick on input $x$ use

$$
P_x^z(a)=P_x(a)\left(1-\frac{z\,u_x(a)}{rV_x}\right),\qquad
z'=z+[u_x(a)].
$$

Here $[s]$ rounds upward to the next multiple of $m^{-4}$, including
$s$ itself on the grid. Until $|z|>\delta r$, with sufficiently
small fixed $\delta>0$, all multipliers are between $1/2$ and $3/2$.
The law is normalized and its conditional mean increment before
rounding is $-z/r$. This is the reason for the variance assumption.
Define a second coordinate, initially zero,

$$
w'=w+[\log_2(P_x^z(a)/P_x(a))].
$$

We use a separate coordinate because the cost of selecting an
answer now depends on how much the machine has already retained.

## Controlling the rare paths

Fix any word in advance. Consider draws according to the rule above,
stopped the first time $|z|>\delta r$ or $w>B\ln m$. We show the
chance of either event is $O(m^{-6})$ for suitable $H,B$.
Use the following two potentials, one with $\beta=0$ and one with
small positive $\beta$,

$$
\Phi=\eta z^2/r+\beta(\ln 2)w.
$$

Write $u=u_x(a)$ for the next draw and $V=V_x$. At any running
step, using $\ln(1-y)\le-y$,

$$
\Phi'-\Phi\le
\frac{\eta z^2}{r(r-1)}
+\left(\frac{2\eta z}{r-1}-\frac{\beta z}{rV}\right)u
+O(1/r).
$$

The remainder uses bounded increments, $|z|\le\delta r$ and the
grid precision. Let $b$ denote the coefficient of $u$ and let
$v=\min_x V_x>0$. The bounded centered moment estimate from ER4
gives $\ln\mathbb E[e^{bu}\mid z,w]\le -bz/r+K b^2$ with fixed
$K$. Thus the log conditional expectation of the exponential of
the change is at most

$$
-\frac{\eta z^2}{r(r-1)}
+\frac{\beta z^2}{r^2 V}
+K(4\eta+\beta/v)^2\frac{z^2}{r^2}+O(1/r).
$$

Choose $\beta=0$ or $\beta=\eta v/4$ and then $\eta>0$ sufficiently
small. The quadratic terms sum to a nonpositive number.
Freeze the potentials upon stopping. Iterating the bound shows
$\mathbb E e^\Phi\le\exp(O(\sum 1/r))\le m^{O(1)}$, with exponent
independent of $H,B$ for $h\le m$. On a first exit in $z$ the
first potential exceeds $\eta\delta^2 h$. On an exit in $w$ the
second exceeds $\beta(\ln 2) B\ln m$. Markov's inequality with
large enough $H,B$ gives the claim.

Freeze $z$ on exit as well. Its absolute value is at most $O(m)$.
The expectation at the next time is $(1-1/r)\mathbb E z$ plus
a rounding error of at most $m^{-4}$ and an exit correction of
order at most $m\cdot m^{-6}$. Hence $|\mathbb E z|=O(m^{-3})$
uniformly. For a fixed next letter, every sheet probability
depends linearly on $z$ until exit. It follows that every question
has error at most $\epsilon+O(m^{-3})$, even allowing arbitrary
answers after exit. This argument concerns the law for a fixed
input word and does not require a source model.

## Reversible realization

At cut $t$ give the pair $(z,w)$ real target size

$$
U=m^{12}2^{tC+t/m+z+w}.
$$

Only use coordinates inside the exit bounds and $w\ge -m$.
There are polynomially many grid pairs. Discard layers with
$U<m^4$. This last exclusion also has small probability. Before
exit each specific sheet path has probability relative to
independent draws from $R$ at most

$$
2^{\sum D_{x_s}+z+w}\le U/m^{12},
$$

by multiplying the likelihood ratios and rounding upward.
Summing over paths and then times costs at most $m^{-7}$ for
reaching discarded small layers. The lower cutoff on $w$ cannot
be crossed because each multiplier is at least $1/2$.

Allocate $\lceil U\rceil$ slots in each kept layer, including
$\lfloor R(a)\lceil U\rceil\rfloor$ slots labelled $a$ for each
sheet. Use the random rotations of ER4 with arc lengths $P_x^z(a)$.
For a fixed input and destination label one can first recover
$z$ from $z'$ and then $w$ from $w'$. Further,

$$
R(a) U'\ge 2^{1/m}P_x^z(a) U
$$

by $D_x\le C$ and the two upward roundings. For large $m$ the
extra factor covers the integer rounding since positive row
entries are bounded below by a constant and $U\ge m^4$. Thus
each route fits injectively. For exits allocate new failure slots
and carry old ones forward injectively as in [ER5](last-bit.md).
The rotation argument gives the stated conditional draws over
random tables up to failure.

The important width estimate uses the deadline. The potential
bound alone would allow fluctuations earlier in the stream.
Choose $\delta<C$ as well, possible since positive row variance
implies positive capacity. Then in all kept layers

$$
tC+z+w\le tC+\delta(m-t+h)+B\ln m\le mC+O(\log m).
$$

The polynomial numbers of layers and cohorts of failures add only
$O(\log m)$ bits. Sampling $O(m^5)$ complete tables as in ER4
gives a fixed list with at most $m^{-2}$ additional error uniformly
over all requests. Store the random index.

## Removing the error slack

For $n$ ticks choose one time uniformly in advance and keep its
index. Store that letter exactly in a separate initially blank
slot. For a fixed input the write is injective on the reachable
states since the slot is still blank. Run the construction for
$m=n-1$ on the remaining ticks, skipping the chosen one. Each
fixed request now has error at most
$(1-1/n)(\epsilon+O((n-1)^{-2}))\le\epsilon$ for large $n$.
Keeping the index and letter costs $O(\log n)$ bits. Finitely
many smaller horizons can store all the letters. $\square$

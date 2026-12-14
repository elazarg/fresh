# How many cosine probes must one run access?

For the original [TM20 cosine measurements](seed-probes.md), the
optimal worst-case advantage above $1/2$ with menus of size at most
$q$ is
$$
                     \Theta(q/N),\qquad 1\le q\le 4N,
$$
when $r\ge Nq$. The upper bound on advantage holds for **every**
number of blocks. In particular constant advantage requires a linear
number of different probes. This resolves TM25 in the sign-only model.
It strengthens [TM21](seed-probes.md) without perturbing the bank.

Recall the rules. $N=2^m$. A seed selects a menu before the stream.
Its distribution is unrestricted. On each block the machine sees
address $x$ and may choose one probe from this menu, using its entire
past. It learns only a fresh random sign of mean $P(\theta)/(2N)$,
where
$$
 P(\theta)=\sum_{j=0}^{N-1} y_j\cos((j-x)\theta),\qquad
 \theta=(a+1/2)\pi/(4N),\quad 0\le a<4N .
$$
All addressed signs $y_x=b$ agree. Outer computation and memory are
free. The general checkpoint question [TM16](seed-repetition.md)
allows other observations.

## TM26 · Localize a signal and interpolate only its small part

Assume $N\ge16$ and put $n=N/8$, $D=4(n-1)$ and $L=2D+1$.
In $\mathbb C^n$ let
$$
 v(t)=n^{-1/2}(1,e^{it},\ldots,e^{i(n-1)t}),\qquad
 A(t)=\langle v(0),v(t)\rangle .
$$
Use the inner product linear in the second argument. Write
$\overline f$ for the circle average of a function $f$. Define
$$
       a_0=\overline{|A|^8},\qquad F(t)=|A(t)|^8/a_0
           =1+2\sum_{d=1}^D c_d\cos(dt).
$$
By [TM21](seed-probes.md), $a_0\ge1/(D+1)$ and $0\le c_d\le1$.
We also need room to perturb these coefficients. Let $a$ be the
coefficient vector of $A^4$, extended by zeros outside $[0,D]$,
and $\tau_d$ translation by $d$. Then
$$
    1-c_d=\frac{\|a-\tau_d a\|_2^2}{2\|a\|_2^2}
          \ge \frac{d^2}{4(D+1)^2}\quad(1\le d\le D).
$$
Indeed after $\lceil(D+1)/d\rceil$ such shifts the supports are
disjoint. Apply the triangle inequality along the shifts.

For a menu $J$ of angles and a center $u$, project $v(0)$ orthogonally
onto the span of $v(\pm\theta-u)$ for $\theta\in J$. Call the projection
$p$ and write $e=\|p\|_2^2$. For a uniform center on the circle,
$$
                          \mathbb E_u e\le 2q/n .
$$
Multiplication by the diagonal unitary with entries $e^{iju}$ takes
the span to the fixed span of $v(\pm\theta)$ and $v(0)$ to $v(u)$.
The average of $v(u)v(u)^*$ is $I/n$, proving the claim by the
rank bound. Thus for any distribution of menus we can fix one center
$u$ with $\mathbb E_J e\le 2q/n$.

For each menu form the real polynomial
$$
       Q(t)=|A(t)|^6|\langle p,v(t)\rangle|^2/a_0 .
$$
Its degree is at most $D$. On all points $\pm\theta-u$ of the menu
it equals $F$ by orthogonal projection. It need not be even.
At the grid $t_l=2\pi l/L$, $-D\le l\le D$,
$$
    Q(t_l)/L\le C e(1+|l|)^{-6},\qquad
    F(t_l)/L\le C(1+|l|)^{-8}
$$
with absolute $C$. This uses $|\langle p,v(t)\rangle|^2\le e$ and
$|A(t_l)|\le \min(1,L/(2n|l|))$ for nonzero $l$ by the geometric sum.
Grid averaging integrates these polynomials exactly, so
$0\le\overline Q\le C' e$.
For $e$ below a fixed positive constant this is at most $1/2$. Put
$$
       R=(Q-\overline Q F)/(1-\overline Q).
$$
Then $R$ has zero mean, agrees with $F$ on the menu points, and
$$
             |R(t_l)|/L\le C'' e(1+|l|)^{-6}.               \tag{1}
$$
The **squared** projection norm controls the cost because two
amplitude factors in $F$ were replaced. The six untouched factors
keep the correction concentrated near the center.

## TM27 · Hide the correction in legal table averages

Use address $x=N/2$ throughout. Draw independent real numbers $z_l$
uniformly in $[-w_l,w_l]$ for $0<|l|\le D$, where
$$
       w_l=10^{-4}(1+|l|)^{-4}.
$$
Draw them once per stream. Set $z_0=-\sum_{l\ne0}z_l$.
The real trigonometric polynomial $H_z$ of degree at most $D$ with
grid values $Lz_l$ has zero mean and positive-frequency coefficients
$$
     h_d=\sum_{l\ne0}z_l(e^{-idt_l}-1),\qquad
     H_z(t)=2\operatorname{Re}\sum_{d=1}^D h_d e^{idt}.
$$
This is just Fourier inversion on the $L$ points.

For label $b=\pm1$, put $y_x=b$ and at both $x\pm d$ use signs of
mean
$$
                 \operatorname{Re}\big((b c_d+h_d)e^{-idu}\big).
$$
Make all other table signs fair and all draws independent across
coordinates and blocks conditional on $z,b$. These are legal means.
Indeed with $s=d/(D+1)\le1$, the bounds
$|1-\cos v|\le v^2/2$, $|\sin v|\le|v|$, $L\ge D+1$ and
$\sum_{l\ge1}l^{-2}\le2$ give
$$
    |\operatorname{Re} h_d|\le s^2/100,\qquad
    |\operatorname{Im} h_d|\le s/100.
$$
Thus $|bc_d+h_d|^2\le(1-0.24s^2)^2+0.0001s^2\le1$.
Allowing complex coefficients here accommodates a correction that
is asymmetric about the center.

The conditional mean of $P(\theta)$ is the average of $bF+H_z$
at $\theta-u$ and $-\theta-u$. For each menu with small $e$,
translate the independent coordinates by
$$
                      \Delta_l=2R(t_l)/L,\qquad l\ne0 .
$$
Since $R$ has zero mean, $H_{z+\Delta}-H_z=2R$, including the
dependent grid coordinate. Therefore label $+1$ at $z$ and label
$-1$ at $z+\Delta$ give identical conditional probe laws everywhere
in that menu whenever both vectors are legal.

Couple uniform boxes by translation on the overlap. The failure
probability is at most
$$
        \sum_{l\ne0}|\Delta_l|/(2w_l)
              \le C_0 e\sum_{l\ne0}(1+|l|)^{-2}=O(e)
$$
by (1). For larger $e$ the same order holds trivially by enlarging
the constant. Each marginal is the prescribed box law independently
of the menu, although the coupling depends on the menu.
On success all adaptive transcripts can be coupled identically because
each next sign law agrees conditional on the hidden vectors. Thus
for any $r$ the total variation distance is at most
$O(\mathbb E_J e)=O(q/N)$. Equal priors bound worst-case advantage
by half this distance.

## TM28 · Attaining the order by clipping the average

Choose a menu by drawing $q$ independent uniform indices with
replacement, retaining multiplicities as sampling weights. On each
block independently choose a uniform slot and receive sign $X_i$.
For any fixed legal stream put
$$
                    W=(2N/r)\sum_i X_i .
$$
By [TM20](seed-probes.md), $\mathbb E W=b$. Conditional variance
given the menu is at most $4N^2/r$. The conditional mean is the
average of $q$ independent evaluations of the stream-average
polynomial. Each evaluation has second moment at most $2N$.
Indeed each block polynomial has constant coefficient $b$, other
cosine coefficients of magnitude at most two, and degree at most
$N-1$. Grid orthogonality gives second moment at most $1+2(N-1)$,
and averaging blocks cannot increase the bound.

Hence $\mathbb E W^2\le B=1+2N/q+4N^2/r$. Output a random sign
of mean $W/(2B)$ clipped to $[-1,1]$. The signed expectation before
clipping is $1/(2B)$ after multiplying by $b$. Clipping costs at
most $\mathbb E[(W/(2B))^2]\le1/(4B)$ since the magnitude lost at
any real $t$ is at most $t^2$. This gives advantage at least
$1/(8B)=\Omega(q/N)$ for $r\ge Nq$, as claimed.

This construction prices menu size only. It leaves the seed
distribution and outer memory unrestricted as in TM21.
[TM29–33](menu-entropy.md) sharpen the time bound to $q^2$ blocks
and price the menu entropy and memory. [TM34–35](menu-memory.md)
treat fixed memory at every horizon.

[Checks](check_cosine_menus.py) · [Original question](seed-probes.md)

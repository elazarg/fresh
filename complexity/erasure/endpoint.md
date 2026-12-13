# Equality at the threshold still costs unbounded memory

**ER40.** Use the [score comparison of ER39](coefficient.md).
Put $\ell(t)=\ln\ln(e^e+t)$, $F(t)=\sqrt{t\ell(t)}$,
$h(t)=\sqrt{t/\ell(t)}$, and $z=\sqrt{2v}$.
If eventually, with uniform constants,

$$
a_+ K(t)\le z F(t)+O(h(t)),
$$

then the excess satisfies

$$
D=\Omega\left(\frac{\sqrt{\ln\ln n}}{\ln\ln\ln n}\right).
$$

In particular for regular supply at $A_*=z/a_+$ the excess
diverges. Together with [ER38](sharp.md) this means the set
of regular coefficients giving bounded excess is the **open**
interval $(A_*,\infty)$. The lower bound also holds with a
charged seed. At the critical coefficient [ER41](integral.md) sharpens this to order
$(\ln\ln n)^{3/2}$ with free access to a random program.

Two changes from ER39 matter here. We leave a slowly growing
ratio between consecutive observation times. And we charge
for avoiding a bad block as a function of the score the machine
has already accumulated. Averaging this charge retains the
coefficient in the exponent.

## Observations and the common event

Use the notation of [the two laws](coefficient.md#compare-two-laws).
$P$ is the true joint law with uniform independent inputs, $Q$
the tilted backwards walk. $S$ is total score, $G_t=B_t+T_t$
is score through bit $t$ split by alphabet, and $J_0$ counts
nonoptimal trit sheets. Recall

$$
{\rm KL}(P\Vert Q)\le D,\quad
\mathbb E_P|S|+\mathbb E_P J_0=O(1+D),\quad
\mathbb E_P G_t\ge0,\quad
\mathbb E_P B_t^2=O(t(1+D)).
\tag{1}
$$

Take $J=\lfloor\sqrt{\log_4 n}\rfloor$, $L=\ln J$ and
$m=\lceil 6\log_4 L\rceil$. Use indices $j$ divisible by $m$
in $[J,J^2]$. At each one take $t=4^j$, $s=4^{j-m}$.
The stretches from just after bit $t$ back to just after bit
$s$ are disjoint. Uniformly, $\ell(t)=\ln j+O(1)$ is between
$L/2$ and $3L$ for large $J$.

Suppose on a sequence $D=o(\sqrt L/\ln L)$. In particular
$D\le\sqrt L$. Set $h=h(t)$, $\ell=\ell(t)$ when discussing
a selected time. Require simultaneously at all these times

$$
|S|\le h,\quad T_t\le a_+K(t)+h,\quad
B_s\le h,\quad |B_t|\le\sqrt t\, L^3 .
\tag{2}
$$

Call this event $E$. We have $P(E^c)=O(L^{-4})$.

Indeed the requirements on $S$ and on the contribution of
nonoptimal trit drifts follow by (1) and Markov at the
smallest time, since $h(4^J)$ grows exponentially in $J$.
Specifically the conditional mean of a trit score under $Q$
is at most $a_+$ plus a bounded multiple of the nonoptimal
indicator. For the centered trit sum the probability under $Q$
of exceeding $h/2$ is at most $\exp(-c h^2/F(t))$ by the
bounded-increment estimate in ER39, using $K(t)=O(F(t))$.
For $B_s$ use $h^2/s=4^m/\ell\ge L^5/3$ and for $B_t$
use the independent bounded bit tail at $L^3$ standard
scales. The exceptional union under $Q$ for these centered
sums has probability at most $e^{-c' L^5}$, absorbing at
most $J^2$ choices of time. By binary relative entropy its
$P$-probability is at most $(D+\ln2)/(c'L^5)$.

Let $P'=P(\cdot\mid E)$. As in ER39,

$$
{\rm KL}(P'\Vert Q)\le (D+\ln2)/P(E).
\tag{3}
$$

## A charge depending on the starting position

At the start of a backwards stretch, the quantity
$x=(S-G_t)/h$ is already known. On $E$ we have $|x|\le C L^4$
by (2) and the deterministic bound $|T_t|\le C K(t)$. Also

$$
\mathbb E_{P'} x\le o(1)
\tag{4}
$$

uniformly in the selected times. Indeed $\mathbb E_P G_t\ge0$
and $\mathbb E_P (G_t/h)^2=O(L^2)$ by (1) and the deterministic
bound. Conditioning loses at most $O(L)\sqrt{P(E^c)}/P(E)=o(1)$
in the lower bound on its scaled mean. The term
$\mathbb E_P |S|/(h P(E))$ is negligible.

Fix $C_0>3$ large enough to include the constant in the
supply hypothesis plus four. From this history $P'$ must avoid

$$
B_t-B_s<-\left(z\ell+x+C_0\right)h.
\tag{5}
$$

Otherwise adding $xh$, $B_s$ and $T_t$ gives $S<-h$.
Let $q(x)$ be the conditional probability of (5) under $Q$.
We claim, uniformly for $|x|\le CL^4$,

$$
q(x)\ge \frac{c(1-x)_+}{j\sqrt L}.
\tag{6}
$$

Here is the tail estimate. The block has $b=t-s$ independent
tilted errors with probability $p$, and bit score
$\lambda(p-{\bf1}_{\rm error})$ where
$\lambda=\ln((1-p)/p)$. For $-z\ell\le x\le 1$ take the
first $\lfloor h\rfloor$ integer counts strictly above
$bp+(z\ell+x+C_0)h/\lambda$. Each is within
$O(\sqrt{tL})$ of $bp$. Stirling's bound and Taylor expansion
of the binary relative entropy give each mass at least

$$
\frac{c}{\sqrt b}
\exp\left(-\frac{(z\ell+x+C_1)^2}{2v\ell}-O(1)\right)
$$

for fixed $C_1>C_0+\lambda$. The cubic remainder is
$O(L^{3/2}/\sqrt t)$, and replacing $t/b$ by one in the
exponent costs $O(L\,4^{-m})$. Because $z^2=2v$ and
$-z\ell\le x\le1$, the displayed positive quadratic in the
exponent is at most $\ell-c_1(-x)_++C_2$ for some $c_1>0$.
Indeed for $u=-x\in[0,z\ell]$ the saving
$2z\ell u-u^2$ is at least $z\ell u$ before division.
Summing over the counts gives at least
$c e^{c_1(-x)_+}/(j\sqrt L)$, implying (6) on this range.
For smaller $x$, monotonicity gives the probability at
$-z\ell$. This is at least $c/\sqrt L$ by the same count
estimate with constant numerator in the quadratic.
Since $L^4=o(J)$ this suffices. For $x>1$ the claim is automatic.

## The entropy bill

The conditional entropy cost of avoiding (5) is at least
$-\ln(1-q(x))\ge q(x)$. By (4),
$\mathbb E_{P'}(1-x)_+\ge 1-o(1)$.
Sum by the chain rule over the disjoint stretches. We obtain

$$
{\rm KL}(P'\Vert Q)\ge
\frac{c}{\sqrt L}\sum_{\substack{J\le j\le J^2\\m\mid j}}\frac1j
\ge c'\frac{\sqrt L}{\ln L}.
$$

This contradicts (3). Since $L$ is asymptotic to half
$\ln\ln n$, the result follows. $\square$

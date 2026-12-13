# RU5 · When forgetting forces a prediction

The [unconditional bounds](README.md) use long streams. A different
mechanism gives a short-stream result with a precise dependency on
an ordinary Boolean circuit lower bound.

Suppose $h(x)$ is a total bit on $n$-bit strings, $n\ge1$. There are two
Boolean verification circuits $V_0(x,z),V_1(x,z)$, using witnesses
of length $w\ge1$. Every $x$ has at least one witness for $h(x)$,
and **no** witness for the other answer. Let $v$ be the combined
gate count. No distribution or promise on the stream is needed.

There is a total binary task of length $2s+1$ and minimum memory
$s=n+w+2$ bits. In the [gate model](README.md), write $U_b$ for
the minimum peak update size at memory $b$ and $L(h)$ for ordinary
Boolean circuit size. Then
$$
 \begin{aligned}
 U_{s+1}&\le O(v+1),\\
 L(h)&\le 2(s+1) U_s + O(s),\\
 U_s&\le O(L(h)+v+1).
 \end{aligned}
$$
Thus with polynomial-size verifiers and polynomial witness length,
efficient updates at minimal memory are equivalent to efficient
nonuniform computation of $h$. The reduction itself is unconditional.

## The task

Read the following fields in order.

| Field | Length | Role |
|---|---:|---|
| $x$ | $n$ | instance |
| $d$ | $w+1$ | data that might be queried |
| $p$ | 1 | bit |
| $t$ | 1 | command |
| $b$ | 1 | choice of test |
| $y$ | $n+w+1$ | mask or certificate |

Set $q=p\oplus t h(x)$. If $b=0$, answer the binary inner product
of $(d,x)$ and $y$. If $b=1$, use the first $w$ bits of $y$ as $z$
and answer
$$
                   (V_0(x,z)\lor V_1(x,z))\land q .
$$
Invalid certificates always give zero on that branch. A valid
certificate supplies the true bit as $V_1(x,z)$. The data $d$
keep $w+1$ memory positions occupied until the test is selected.
The two test modes reuse the same suffix positions.

## What the smaller machine must do

Immediately after $t$ the residual is exactly $(x,d,q)$. Different
$(x,d)$ are separated by a coordinate test. For fixed $(x,d)$
choose any valid witness to separate the two values of $q$.
Every triple is reachable by setting $t=0$. The cut has exactly
$2^s$ residuals.

An $s$-bit machine therefore reaches the **same** physical state
on two prefixes precisely when they have the same triple.
On a given $x$ compare its states after the two prefixes
$$
                    (x,0^{w+1},0,0),\qquad (x,0^{w+1},0,1).
$$
They differ exactly when $h(x)=1$. Unroll the machine twice through
the first $s+1$ updates and OR the coordinate differences. This gives
the asserted circuit for $h$. No decoder, witness, or knowledge of
the state names is used.

Conversely an $s$-bit machine can compute $q$ at the command using a
circuit for $h$. With $b=0$ drop $q$ and evaluate the inner product.
With $b=1$ drop $d$ and keep $x,q$ plus room for the witness.
One detail matters here. The two modes share a state space and the
choice must itself be remembered after $b$.

## Paying for the mode

A simple bound would allow $O(s)$ gates to select between two whole
layouts. Even this cost can be avoided. Use the following fixed layout
for $n\ge1$.

* Store $x$ first, then $d$, then $p$ (and $t$ in the larger machine).
  On the smaller machine replace $p$ by $q$ on arrival of $t$.
* On reading $b$, put the mode in the former $p$ slot. If $b=1$
  move $q$ (or $p,t$) to the end of the old $d$ area and, when
  available, the extra slot. Concretely the last slot of $d$ holds
  $q$ or $p$ when $b=1$ and keeps its old data when $b=0$. The
  extra slot in the larger machine already contains $t$. Only one
  data slot needs a conditional update.
* Use the mask in the order $d_1,\ldots,d_{w+1},x_1,\ldots,x_n$,
  i.e. the $d$ coordinates of the inner product first. At each
  arriving bit, overwrite the just-consumed data slot with the new
  partial parity if $b=0$. The prior parity is in the preceding
  slot, or zero initially. When $b=1$ write the witness to the
  first $w$ slots of $d$ and then leave the other data unchanged.
  The public position specifies both slots. Each update costs only
  a constant number of gates.

At the final bit select the inner product or the verified answer.
The $s+1$-bit machine uses the certificate to substitute $V_1(x,z)$
for $h(x)$, with the same validity check. The $s$-bit machine has
already computed $q$. This proves all three inequalities and the
exact minimum memory.

## A permutation instantiation

Take a permutation $f_n$ of $n$-bit words with polynomial-size
forward circuits. Let $h(x)$ be a chosen bit of $f_n^{-1}(x)$.
Verification checks $f_n(z)=x$ and the claimed bit of $z$. Here
$w=n$, $s=2n+2$, and the stream length is $4n+5$.

If inversion requires circuit size $L_n$, at least one inverse
coordinate requires size at least $L_n/n$, since circuits for the
coordinates can be placed side by side. Choose such a coordinate
for each length. A superpolynomial nonuniform inversion lower bound
would give a superpolynomial separation. An exponential inversion
lower bound $2^{\Omega(n)}$ would give an exponential one in $s$.

These hardness hypotheses are **assumptions**. The task can be
evaluated efficiently with unrestricted memory using only the forward
circuit. The conditional obstruction is specific to forcing a
minimal state **before** the later evidence arrives. It does not
require predicting the answer for the actual suffix.

[Finite example](check.py) · [Unconditional results](README.md)

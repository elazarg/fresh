# Every maximizer has the same first-question distribution

**DT27.** Consider the [four-group devices](accessibility.md).
Take **any** finite client attaining $d=1/8$, any optimal
source algorithm and any hard distribution for the replacement.
A hard distribution on B inputs and external inputs forces
expected cost at least $R_B$ for every correct B algorithm.
One exists by finite minimax.

Draw the external input from its marginal and the coins from
the source algorithm. These suffice to decide the first device
question without choosing any device row. Such a question is
asked with probability one. After merging color variants, its
probability for each individual column $a_i$ or $b_i$ of each
group is

$$
\boxed{\displaystyle\frac{F_{n+1-i}}{8S}},\qquad
 S=\sum_{i=1}^n F_i .
$$

The statement concerns this average. It does not require the
same distribution for every external input or prescribe how
the algorithm chooses color variants.

## Forcing the law

Use the balanced simulation $\lambda^0_y$ of DT26 under the
hard distribution. Write $R=R_A$. Its virtual cost is at
most $R$ in expectation. A policy asking no question has
zero excess. A policy that continues to a second distinct
question has a strict saving of at least $1/16$ conditional
on continuing, in the calculation of DT26. The B algorithm
has to cost at least $R+d$. Thus there is always a first
question, and no second question on the simulated runs,
almost surely. In particular **neither ordinary reply can
lead to a second question** on a positive-probability choice
of external input and caller coins. Both ordinary replies
have positive probability for each answer.

Write $p$ for the distribution of the first column. Fix any
one allowed error set $E$ in any group. Modify the balanced
row law by replacing a fraction $\eta=1/256$ with rows
having this error set and uniform color, for both true
signs. The new error rates are

$$
e_q=(1-\eta)c+\eta[q\in E].
$$

They are in the [range used in DT26](accessibility.md#simulating-all-continuations)
and all colors are still uniform. Thus the same simulation
works. A second question, if any, cannot increase its
expected excess. Its mean excess is bounded above by

$$
\tfrac12-3\sum_q p_q e_q
=d-3\eta(p(E)-c).
$$

The hard distribution forces $p(E)\le c$. This holds for
every error set. Since each set and its within-group
complement have total mass the mass of that group, every
group has mass at most $2c=1/4$. The four masses sum to one,
so every set has mass exactly $c$.

Within a group, equality for $D$ and $U_i$ gives
$p(a_i)=p(b_i)=w_i$. Equality for $D$ and $V_i$ gives
$w_i=w_{i+1}+w_{i+2}$, with $w_{n+1}=0$. The group mass
fixes the normalization, proving the formula. $\square$

## A budget determined up to an additive constant

The first probe falls in the four variant columns with
probability $1/(2S)$. The following B algorithm exploits
that fact. Run the source algorithm using a fabricated A row.
Choose a fair fabricated sign, a uniform group, the error set
$D$ of that group, and a uniform color, all independently.

* If the first reply is ordinary, keep simulating. On a request
  for a second distinct question, restart by buying $y$ on B
  and running a fresh source algorithm on a compatible row.
* If the first reply is certified, buy $y$ immediately. When
  the fabricated sign agrees with $y$, finish the simulation
  on the fabricated row. Otherwise restart on a compatible
  row using the answer already purchased.

This is correct on all inputs. Even outside the hard
distribution a run ending after one ordinary reply has an
explanation for either answer. No ordinary branch restarts
under the hard distribution by the first part of the proof.

The ordinary external work in the initial attempt is at most
$R-1$ in expectation by comparison with a complete simulation
on the fabricated row. The device probes on this row are
free to simulate, and at least one would have been charged.
A variant column is correct on the fabricated row exactly
when the group differs, which has probability $3/4$. A color
match has probability $1/4$. Thus we buy $y$ with probability

$$
\rho=\frac{1}{2S}\cdot\frac34\cdot\frac14=\frac{3}{32S}.
$$

Conditional on that event the fabricated sign is still
independent and fair, even if the actual answer is correlated
with the external input. A restart is needed only half the
time. A fresh algorithm on a compatible row costs at most
$R$ in expectation for each fixed external input. Hence

$$
R+d\le R-1+\rho(3/2+R/2),
\qquad R\ge 24S-3 .
$$

The [four-address construction](accessibility.md#a-matching-client-with-four-addresses)
gives the other side, so the optimal source budget satisfies

$$
\boxed{24S-3\ \le\ B_n(0)\ \le\ 24S+11/8.}
$$

The uncertainty is less than five probes for every $n$.

## What kind of randomness is forced?

The entropy of the first column is bounded by a constant
independent of $n$. Indeed $F_{j+2}\ge2F_j$, so the
probability of index $i$ is at most $2^{-\lfloor(i-1)/2\rfloor}$.
Its mean index is bounded. A unary code for the index followed
by three bits for the group and letter therefore has bounded
mean length. Yet the smallest probability is $1/(8S)$.
The result concerns the **distribution of the question**.
The randomness may come partly from the external input.
No private random-bit lower bound follows from this entropy
calculation.

[Checks](check_accessibility.py) solve the adversarial sampling
constraints independently and verify the narrow budget interval.

# Changing the odds after the machine is built

The [precision argument](prefix.md) uses equally likely initial
states. What survives if the designer can choose arbitrary odds?

Use the fixed-word equality model with no random tape. Initial
state $i$ has probability $w_i>0$, $1\le i\le s$. All updates
are deterministic and injective given the letter. The initial
choice is independent of the word. Let $M$ be the peak number
of states, $c$ the [optimal rate in nats](equality.md#the-test),
and $D=\ln M-nc$. Use the score $g$, tilt $\lambda$ and penalty
$\mu$ from ER17, and write $B=\lambda+(m-2)\mu$. Fix $0<p<1/2$.

**ER24.** For a test law $v$ on those same states put

$$
h_w(v)=\max\{v(E): E\subseteq\{1,\ldots,s\},\ w(E)\le p\}.
$$

Then

$$
\boxed{D\ge\max_v\{H(v)+nB(p-h_w(v))\}.}
$$

The test law need not satisfy the original accuracy guarantee.
The optimization lets us exploit gaps in the set of attainable
errors, even when some subset has mass exactly $p$.

For example, suppose $p=1/4$ and the initial weights are
$(1/2,1/4,1/4)$. No admissible error set includes the first
state. Concentrating the test there gives $h_w(v)=0$. In fact
that state alone must answer every request exactly, so the
stronger direct bound $M\ge m^n$ holds in this example.

## A bound that uses the actual paths

Let $G_i(x)$ be the sum of the $n$ scores along word $x$ starting
at $i$, and take expectations on independent uniform letters.
Then

$$
\sum_i\exp(\mathbb E G_i)
\ \le\ \sum_i\mathbb E\exp(G_i)\ \le\ e^D.
\tag{1}
$$

The first inequality is Jensen's. For the second, fix a terminal
state and draw letters backwards as in [ER11](volume.md).
At a node with sheet $A$ the law of the next backwards letter is
proportional to $e^{g(x,A)}$. Its normalizing factor relative to
uniform letters is at most $e^{-c}$. Thus a valid backwards path
has probability at least $m^{-n}\exp(nc+G_i(x))$. For each
terminal state and reversed word there is at most one initial
state, by injectivity. Sum over valid paths and terminal states.
This argument needs common transitions and readouts. It cannot
treat a different free program per seed as the same machine.

By the elementary log-sum formula,
$\ln\sum_i\exp(\mathbb E G_i)=\max_v(H(v)+\sum_i v_i\mathbb E G_i)$.
Indeed the gap at $v$ is its relative entropy to the normalized
exponential weights. At each fixed request the set of initial
states making an error has $w$-mass at most $p$, so its $v$-mass
is at most $h_w(v)$. The true positive rate is at least
$1-h_w(v)$ and the mean false-positive count at most
$(m-1)h_w(v)$. Substitution into the score gives the boxed
bound. $\square$

Taking $v=w$ shows $H(w)\le D$. For uniform $w$, maximizing
at uniform $v$ gives exactly the previous precision test since
the heaviest $\lfloor ps\rfloor$ atoms of $v$ have total mass
at least $\lfloor ps\rfloor/s$.

## How many initial states are necessary?

For $p=\sqrt5-2$, **every choice of probabilities** giving
$D=O(\ln n)$ must use
$\Omega(\ln n/\ln\ln n)$ distinct initial states.

To see this minimize $h_w(v)$ over the simplex. This is a finite
linear program in the $s$ probabilities and an upper bound $z$
on the mass of each admissible set. Include $0\le z\le1$. A
minimizing vertex is determined by $s+1$ independent tight rows
with entries in $\{-1,0,1\}$ and integer right sides. By Cramer's
rule and bounding the determinant by the product of row lengths,
the optimum is a rational $a/b$ with

$$
b\le (s+1)^{(s+1)/2}.
$$

Taking $v=w$ shows $a/b\le p$. Hence the positive integer
$b^2-4ab-a^2$ gives $p-a/b\ge1/(5b^2)$. Dropping the
nonnegative entropy term now yields

$$
D\ge\frac{n B}{5(s+1)^{s+1}} .
$$

Taking logs proves the claim. A fixed finite seed alphabet at
this tolerance therefore loses a positive *linear* amount, even
if its probabilities can change with the horizon.

The determinant argument bounds support size. It does not force
the entropy to diverge. [ER25](balance.md) gives a family where
the obstruction is very concrete. Only $O(\log n)$ initial
states are used, their entropy stays bounded, and even the
larger exponential sum in (1) is bounded. The machines in that
example still use excessive space. Their missing ingredient is
how the paths fit together.

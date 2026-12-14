# When does a shorter message force exponentially more experiments?

[Model and exact-rate proof](rate-probes.md) · [Checks](check_rare_changes.py)

## DT158 · The exponential scale

As in DT155, an encoder probes algorithms for parity on $n$ bits.
Each algorithm reads at most $n-1$ bits. The decoder must name
an input making each algorithm fail, with a vanishing expected
fraction of misses. Coins are shared and the encoder can interleave
probes. Write $K_n(\epsilon)$ for the infimum worst-case limiting
mean probes per row at rate at most $1+\epsilon+o(1)$ bits per row.
Use upper limits over the block length $m$ for fixed $n,\epsilon$.

For every fixed $0<\alpha<1/2$ and $0<\epsilon\le1$,
$$
 \Omega_\alpha\!\left(\min(2^{\alpha n},\epsilon^{-1/3})\right)
 \ \le\ K_n(\epsilon)\ \le\
 O\!\left(\min(2^n,\epsilon^{-1})\right).
$$
The upper bound is DT157. Consequently for a sequence of positive
excess rates, exponential work $2^{\Omega(n)}$ occurs **exactly
when** the excess is $2^{-\Omega(n)}$. More generally
$\log(1+K_n)=\Theta(1+\min(n,\log(1/\epsilon)))$.
The powers in the displayed bounds still differ. DT157 is sharper
for large excess, and DT155 is sharper at zero excess.

The step beyond DT155 is to give every direction of the cube a
chance to matter **without** diluting a changed edge's probability
by the size of the cube. Use a random set of isolated pairs in
one direction. A short sequence of constant answers then remains
plausible. If the encoder concentrates on a small group of points,
the corresponding changes in the law of its observations have a
detectable cost.

### Hard rows

Choose a probe budget $k\ge1$ with $512k\le 2^{\alpha n}$.
Set $L=512k$, $p=1/(2L)$. Use independent rows with the following
law $\mu$.

* Pick a fair constant answer $b$. With probability $1/2$ keep
  the row constant.
* Otherwise choose a uniform direction $j$ and independently
  flip the answer on both endpoints of each $j$-edge with
  probability $p$.

The algorithm can ignore bit $j$. Include the latent choices in
the row description. Every fixed input causes failure with
probability $1/2$. Write $a_0$ for the latent unchanged zero row,
which has mass $1/4$. We prove that for some $c_\alpha>0$,
$$
      \epsilon\le c_\alpha/k^3
      \quad\Longrightarrow\quad
      K_n(\epsilon)\ge k/8 .
$$
Taking $k$ up to a constant times the smaller scale gives DT158,
using the elementary constant lower bound from DT157 when this
choice rounds below one.

## DT159 · A divergence budget at a chosen observation

Use a uniform row index $i$. Its next-probe node $h$ consists of
the ordered previous local probes and answers and the next chosen
input, **before** its reply. For any rule selecting a prefix-free
set of such nodes, stop on the first selected node if one occurs.
The rule uses only this local information. Take a subsequential
limit of the finite local laws, caching repeated probes. Let
$\mu_h$ be $\mu$ conditioned on the previous answers, $X$ the
eventual decoded input, $\pi_h$ its conditional law at the node
and $F_x$ the set of rows failing on $x$. Then
$$
 R_h(a)=\sum_x w_x 1_{F_x}(a),\qquad
 w_x=\frac{\pi_h(x)}{\mu_h(F_x)},\qquad
 \delta_h=D(\mu_h\Vert R_h\mu_h)
$$
satisfy
$$
               \sum_{h\ \mathrm{selected}}\Pr[h]\delta_h\le\epsilon .
$$
Use zero weight at a zero denominator. Since misses vanish, such
an input has limiting selection probability zero. The measure
$R_h\mu_h$ is a probability law.

**Proof.** Repeat the stopping argument of
[DT156](rate-probes.md#dt156--what-optimal-compression-forces-at-every-probe)
under the tilt $u<1$. The relative entropy per row is at most
$\epsilon-\log_2 u+o(1)$. In the actual law the row given $h$
has law $\mu_h$, since replacing it by any compatible row leaves
the run through this choice unchanged. Under the comparison law
its posterior at the full stopping history including the message
is the tilted row law conditioned on $h$, using the selected $X$.
Average the divergences over histories reaching $h$, using the
**actual** weights in both arguments. Joint convexity bounds
the divergence to this mixture. Let $m$ tend to infinity then
$u$ tend to one. The mixture becomes $R_h\mu_h$ and lower
semicontinuity gives the result. For each fixed $n$ all local
rules here are finite. A rule chosen from the limiting laws can
be held fixed along the subsequence.

At termination the selected input must fail on all compatible
rows, by replacement and the vanishing missed fraction. This last
fact does not require a rate bound.

### How the budget controls many edges

Consider a node reached on $a_0$ with at most $k$ previous probes.
All previous replies are zero. Put $z_x=\min(1,w_x)$. For **any**
set $S$ of at most $L$ vertices, the following estimate holds for
edges with both endpoints unprobed:
$$
 \sum_{xy:\ \{x,y\}\cap S\ne\varnothing}(z_x-z_y)^2
                  \ \le\ C n L\,\delta_h .                       \tag{1}
$$
Here and below $C$ denotes an absolute constant that can change.

Fix a direction $j$. Under $\mu_h$ the branch starting with zero
and using random changes in direction $j$ has mass at least
$(1-p)^k/(4n)\ge 1/(8n)$. Within it all unprobed pairs remain
independent. Take the at most $L$ unprobed $j$-edges meeting $S$.
Fix the other pair coins. The event that none of these edges
changes has conditional probability at least $1/2$, and each
individual change alone has probability at least $p/2$.
Denote the corresponding densities $R_h$ by $r_0,r_e$. On
changing edge $e=xy$ its two failure bits swap, so that
$|r_e-r_0|=|w_x-w_y|$. For $r,s\ge0$,
$$
 \min(1,|r-s|)^2\le
 32\left((\sqrt r-1)^2+(\sqrt s-1)^2\right).
$$
If either square-root deviation exceeds $1/2$ this is immediate.
Otherwise factor the difference of squares. Since $pL\le1/2$,
multiplying by $p$ and summing pays for the unchanged event
only a bounded number of times. Average the other coins and sum
over $j$. The bound
$\mathbb E_{\mu_h}(\sqrt{R_h}-1)^2\le(\ln 2)\delta_h$
follows from $-\ln r\ge2(1-\sqrt r)$ and normalization. This
proves (1).

## DT160 · A large remaining graph controls the next choice

Maintain a set of deleted vertices. At each probe delete its point,
then repeatedly delete any vertex with at least $n/2$ deleted
neighbors, using a fixed tie order. After at most $k$ probes there
are at most $3k$ deletions and the remaining graph has
minimum degree at least $n/2$. For this assertion and below take
$n$ sufficiently large in terms of $\alpha$.

Indeed any $s$ cube vertices induce at most $s\log_2(s)/2$ edges.
Split in halves of sizes $a\le b$ and use induction, adding at
most $a$ crossing edges. This suffices since binary entropy at
$a/(a+b)$ is at least $2a/(a+b)$ by concavity. At the first
$s=3k$ deletions, at least $(s-k)n/2$ internal edges would have
been exposed. This contradicts $\log_2(3k)\le\alpha n$.
For a set $B$ of at most $L$ surviving vertices the edge boundary
**within the remaining graph** is therefore at least
$\gamma n |B|$ with $\gamma=1/2-\alpha$, by subtracting twice
its internal edge count from its sum of degrees.

**Concentration bound.** At any next-probe node on $a_0$ up to
probe $k$, on the graph remaining **before** this probe,
$$
             \max_x z_x\le 12/L+C_\alpha'\sqrt{L\delta_h}.        \tag{2}
$$
To prove it, choose $S$ to be the $L$ remaining vertices with
largest $z_x$ and let $t=\min_{x\in S} z_x$. Let $E$ be the
sum of squared differences on remaining edges touching $S$.
By (1), $E\le CnL\delta_h$. On odd vertices the sum of $z_x$
is at most $R_h(a_0)$, since precisely those inputs fail on
the zero row. Also $R_h(a_0)\le4$
by normalization and $\mu_h(a_0)\ge1/4$.

For each even vertex of $S$, bound its value by the average of
its remaining neighbors plus the average absolute difference.
Each odd neighbor appears at most $n$ times and the degrees are
at least $n/2$. Thus
$$
        Lt\le 3R_h(a_0)+2\sqrt{LE/n}.
$$
Hence $t\le12/L+2\sqrt{E/(Ln)}$.

For $g=(z-t)_+$ on the remaining graph, every positive level set
has size at most $L$. Integrating the boundary inequality over
levels of $g^2$ and applying Cauchy–Schwarz gives
$$
 \gamma n\sum_x g_x^2
 \le \sum_{xy}|g_x^2-g_y^2|
 \le \sqrt E\sqrt{2n\sum_x g_x^2}.
$$
Here each undirected edge is counted once and truncation can only
decrease differences. This bounds the maximum excess above $t$
and proves (2).

### Counting lost choices

Mark the **first** node on each all-zero
path through probe $k$ with $\delta_h>\tau/k^3$. By DT159 its
probability conditional on $a_0$ is at most $4k^3\epsilon/\tau$.

On every unmarked node before this stopping time, choose
$\tau>0$ small enough in terms of $\alpha$ that (2) is at most
$1/(32k)$. For a surviving vertex $x$, the actual probability
of $X=x$ given $h,a_0$ is at most
$\pi_h(x)/\mu_h(a_0)\le4w_x\le1/(8k)$, since the clipping is
inactive there. The set about to be deleted is known at $h$.
Sum its conditional selection probability until stopping or
probe $k$. Along each path at most $3k$ points disappear, costing
at most $3/8$ in total probability.

If the encoder finishes within $k$ probes on $a_0$, its chosen
input cannot still survive. It would have an unprobed neighbor,
and a compatible single-edge change could reverse its answer.
Consequently for $\epsilon\le\tau/(32k^3)$ at least half the
constant-zero rows need more than $k$ probes in the limit.
Their original mass is $1/4$, proving the asserted $k/8$ bound.
This proof concerns all adaptive encoders and imposes no restriction
on work between probes.

## DT161 · Can small excess pay for adaptivity?

For $\epsilon=n^{-2}$ the current lower bound is order $n$ by
DT157, while the upper bound is order $n^2$. The sparse changes
above are tuned so the all-zero path remains likely over $k$
probes. Can one instead use changes at constant density and keep
many pair directions uncertain after the first $n$ adaptive tests?

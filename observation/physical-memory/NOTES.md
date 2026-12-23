# Can a memory test tell when a force first arrived?

[Guide to all the notes](README.md) · [What finite tests determine](CLOSURE.md)

Three stationary labs can distinguish two models of a force with five
operations and no clocks. With one common displacement threshold and a
step input, **every finite test agrees** between the two models. A second
threshold makes the difference visible. Four labs can also handle unknown
source profiles by correcting for attenuation. How much geometry is
encoded in the possible outcomes of read/write programs?

These are deductions in ideal models. No experimental or priority claim.

For reusable registers see [what shared-memory histories determine](INVERSE.md).
[The ladder](LADDER.md) compares physical assumptions and named models.
[When motion changes the memory model](FORWARD.md) proves the forward
claims and gives counterexamples for fixed distances.
[Limits of the observations](LIMITS.md) covers no-signalling and the relay experiment.
[Dimension experiments](DIMENSION.md) and [two-way visibility](GEOMETRY.md)
show what read results can reveal about the shape of space.

## What the labs record

Each write flips a fresh switch from 0 to 1 and leaves it on. A read
samples one named switch through one local detector, returning one bit.
The source sees its own switch immediately. A remote detector first reads
1 at its threshold crossing and keeps reading 1. Each lab records a strict
local order of operations. The gaps can be arbitrarily small or large.
There are no timestamps, prescribed cross-lab start times or deadlines.
An outcome is **possible** if some assignment of real event times produces
it. A run can witness possibility. Failing to see an outcome in a finite
sample does not prove impossibility.

For example, let A switch on $x$ then look at $y$, and B switch on $y$
then look at $x$. If each looks before the other's signal is detectable,
both read 0. This is the [store buffering test](https://www.cl.cam.ac.uk/teaching/1920/Multicore/slides-psewell-1-x86.pdf).
It contradicts [sequential consistency](https://lamport.azurewebsites.net/pubs/multi.pdf)
for the switches. Any single order explaining the reads would require

$$
W_x < R_y < W_y < R_x < W_x.
$$

The lab records themselves have a perfectly ordinary chronology. The two
steps from a zero read to a remote write are inferences about an ideal
shared register. Physically, the read precedes **local detection**.
If the registers are instead the separate detector latches, ordinary time
orders their flips and reads consistently.

## An instantaneous interaction that looks like a wave

Use a controlled Newtonian toy model. Each switch drives a separate pointer
at each receiving lab. The distance $r$ is between fixed labs. The pointer
coordinate $q$ is internal and starts at rest at zero. After a write at $s$
the pointer experiences a step in acceleration of magnitude $K/r^2$, with
$K>0$. Let the step start after a delay $\alpha r$. The choice $\alpha=0$
gives instantaneous action at a distance. The choice $\alpha=1/c$ gives
a front moving at speed $c$ in this frame.

$$
q(t)=\frac{K}{2r^2}\max(0,t-s-\alpha r)^2.
$$

We prescribe the inputs and omit back reaction, interference, noise and
processing time. This is an inverse-square coupling between fixed devices.
Neither a free gravitational two-body orbit nor a relativistic field
equation is assumed.

**One threshold.** At displacement threshold $h>0$ the visibility delay is

$$
D_h(r)=r\left(\alpha+\sqrt{2h/K}\right).
$$

Changing $\alpha$ multiplies all delays by one positive constant. Multiply
all event times by that constant to reproduce every read and local order.
The same argument works in reverse. Even an unlimited supply of untimed
tests at that threshold cannot identify the front.

**Two thresholds.** Put A, B and C at the corners of an equilateral triangle
of side $r$. Use thresholds $h$ and $4h$. Write $f=\alpha r$ for travel
time and $b=r\sqrt{2h/K}$ for the time the moving pointer needs to reach
the low threshold. The two delays are $L=f+b$ and $H=f+2b$.

| Lab | First operation | Next operation |
|---|---|---|
| A | Switch on $x$ | |
| B | Switch on $y$ | Read $x$ at $h$, getting **0** |
| C | Read $x$ at $4h$, getting **1** | Read $y$ at $h$, getting **0** |

The columns give local order only. Set A's write time to zero. B must
write at some $s_B<L$. C must fit both reads between $H$ and $s_B+L$.
This is possible exactly when

$$
H<2L \quad\Longleftrightarrow\quad f>0.
$$

For sufficiency, choose $H-L<s_B<L$, read at B strictly between $s_B$
and $L$, and fit the two C reads in the indicated gap. For example,
with $f=b=1$, B writes at $1.5$ and reads at $1.75$. C reads at $3.1$
and $3.2$. The largest possible slack, as a supremum, is $2L-H=f$.

**Five operations are necessary** on this equilateral apparatus. For a
fixed outcome make a graph on operations. Each edge $u\to v$ bounds
$t_v-t_u$ from below. Local order supplies a strict bound 0. A 1 read
supplies a write-to-read bound $D$, and a 0 read supplies a strict
read-to-write bound $-D$. Here $D$ is 0, $L$ or $H$.

A simple cycle obstructs feasibility if its sum is positive, or zero with
a strict edge. These are all the obstructions. In their absence increase
each strict bound by the same sufficiently small amount, possible because
there are only finitely many simple cycles. Longest path weights from an
added common source then give feasible times.

With four or fewer operations, a simple cycle contains at most two
nonzero bounds. Three would need three distinct reads, since each read
tests one switch, and at least two writes, since a cycle uses at most
two edges at a vertex. The signs and ties of sums of at most two bounds
depend only on $0<L<H$, which both models satisfy. This proves minimality
for single-bit operations under the specified rules.

**What does the test measure?** Replace $4h$ by $z^2h$ for $z>0$. The outcome is
possible precisely for $z<2+f/b$. The boundary measures a ratio without
ever reading a clock. A common detector startup lag would enter exactly
like $f$. Varying $r$ separates a constant startup lag from a term
proportional to $r$. A startup lag itself proportional to distance remains
indistinguishable. The test alone cannot establish Lorentz invariance.

## Can the effect arrive before its cause is visible?

Let A set $x$. B sees $x=1$ and then sets $y$. C sees $y=1$ and then
$x=0$. This is the [write-to-read causality test](https://www.cl.cam.ac.uk/teaching/1920/Multicore/slides-psewell-1-x86.pdf#page=50).
With fixed one-way visibility delays it is possible exactly when

$$
D_{AB}+D_{BC}<D_{AC}.
$$

The two hops and local operations must fit before direct detection. Any
positive gap suffices. This connection to the triangle inequality is
classical in [causally ordered communication](https://vs.inf.ethz.ch/publ/papers/mattern-dc-1996.pdf#page=6).
Ideal first light in free space obeys the triangle inequality. Relativity
alone places no deadline on a detector reporting the signal.

Keep the same apparatus and read at a **velocity** threshold $v$ instead.
Then $D_v(r)=\alpha r+vr^2/K$. Put B halfway between A and C with each
short hop of length $r$. The direct delay exceeds the two-hop delay by
$2vr^2/K$ for **every** $\alpha$. The relay can succeed even with a strict
speed limit. The displacement threshold forbids this outcome. Changing
which observable counts as a bit changed the memory guarantee.

## Two readers can cancel an unknown source response

Drop the step assumption. Suppose the remote reading for a write $w$ is

$$
q_{w,r}(t)=r^{-2}F_w(t-s_w-\alpha r).
$$

Both receivers use the **same corrected threshold** $r^2 q_{w,r}\ge h$.
Each unknown profile $F_w$ first reaches $h$ after some finite $b_w>0$
and stays above or at it. The two sources can have different profiles.
The calibration needs the relative separations and the attenuation law.
The effective time at which a write is seen is
$T_w+\alpha r$, with $T_w=s_w+b_w$.

Place the labs on a line in order A, C, D, B with equal spacing $d>0$.
A writes $x$ and B writes $y$. Ask for the standard
[independent reads of independent writes](https://www.cl.cam.ac.uk/teaching/1920/Multicore/slides-psewell-1-x86.pdf#page=48)
outcome.

| Reader | First read | Next read |
|---|---|---|
| C | $x=1$ | $y=0$ |
| D | $y=1$ | $x=0$ |

At C there is room to do this if $T_x+\alpha d<T_y+2\alpha d$.
At D the condition is $T_y+\alpha d<T_x+2\alpha d$. Together these say

$$
|T_x-T_y|<\alpha d.
$$

At $\alpha=0$ both readers see the same two switch times, so this is
impossible. For any $\alpha>0$ and any fixed pair of rise times, there
are write times that make it possible. The labs need no clocks to record
the witness. Coordinating the writes to produce it on demand is a
different problem. Without gain correction even an instantaneous
interaction can favor the nearer source at each reader.

**Six operations are necessary with this calibration** for any arrangement
of distinct stationary labs in Euclidean space, with immediate local
reads and one corrected threshold. Fix the source lags. In the cycle
argument above, five operations allow at most three nonzero bounds.
One remote edge cannot close a walk on labs. With two, the lengths are
equal, so in a mixed sum the travel terms cancel. With three, the edges
must involve three reads and two writes. One write is incident to two
of those edges, one positive and one negative, so its lag cancels.
The remaining lag has the majority sign, and the triangle inequality
makes the sum of travel terms zero or of that same sign. Thus no cycle
can change feasibility as $\alpha$ varies. This also explains the role
of the extra threshold in the five-operation experiment.

## What all untimed tests determine

Consider a finite set of at least two labelled stationary labs. Each
ordered pair $i\ne j$ has an interval of possible visibility delays
$[\ell_{ij},u_{ij}]$ with $0\le\ell_{ij}\le u_{ij}$. An infinite upper
endpoint means any finite delay above the lower bound is allowed. Make
one independent choice per write and destination, shared by all reads
there of that bit. Local visibility is immediate. Use one detector type.
The data are the set of **all possible finite histories**, including
arbitrarily many fresh bits.

**Speed limits alone disappear.** If all upper bounds are infinite, all
finite lower bounds give the same data. Take the local orders and add
edges from writes to their remote 1 reads. In a possible history this
graph is acyclic. Any cycle would have to use a strict local edge since
the other edges end at reads. Space out a topological ordering by more
than every new lower bound. Deliver each bit at its first remote 1 read
at each destination, or sufficiently late if there is none. Monotonicity
of the read sequence preserves all 0 reads. This also handles zero lower
bounds. Conversely, with all lower bounds zero and all upper bounds
positive, the same histories fit by compressing each finite schedule.

**Finite bounds reveal ratios.** Suppose all upper bounds are finite and
some lower bound is positive. Two such tables give exactly the same
data if and only if, for one $a>0$ and one real $p_i$ per lab,

$$
\ell'_{ij}=a\ell_{ij}+p_j-p_i,\qquad
u'_{ij}=a u_{ij}+p_j-p_i.
$$

Sufficiency follows by taking $t'=at+p_i$ for every event at lab $i$,
including arrivals. The inverse change gives the converse inclusion.
The offsets express the familiar [freedom to synchronize clocks](https://arxiv.org/abs/gr-qc/0103049).
Here is why no other freedom survives.

1. **Encode a signed walk.** For each channel $i\to j$ put two arcs in a
   graph. A forward arc of weight $\ell_{ij}$ uses a fresh write at $i$
   followed across the arc by a read of 1 at $j$. A reverse arc of weight
   $-u_{ij}$ starts at a read of 0 at $j$ and ends at its fresh write at
   $i$. The time difference along the reverse arc must exceed $-u_{ij}$.
   The walk describes inequalities, with no physical signal sent backwards.

2. **Test a closed walk.** At every join require the end operation of
   one arc to precede the start operation of the next at that lab,
   including the closing join. If a lab occurs repeatedly take the union
   over all local orders respecting the joins. This finite disjunction is
   determined by the data. It is possible exactly when the walk weight
   is negative. Necessity follows by summing around the cycle. For
   sufficiency distribute the surplus strictly positively among all arcs
   and joins so their increments sum to zero. Use the lower endpoint for
   each forward delivery and upper endpoint for each reverse delivery.
   All inequalities now have slack, so small perturbations remove any
   local ties. Fresh bits allow these choices independently.

3. **Recover sums up to scale.** Fix a root and a closed forward tour $P$
   covering every channel, and let $N$ follow it backwards using the
   reverse arcs. Their weights are positive and negative respectively.
   For positive integers $m,n$, concatenating $m$ copies of $P$ and $n$
   copies of $N$ tests $m\,w(P)<n\,|w(N)|$. These rational comparisons
   determine their ratio. For any other closed walk at the root, its
   negative sign is directly testable. For a nonnegative weight compare
   against $N$, and for a negative weight compare against $P$. This
   determines every sum up to one common factor, including zero.

4. **Recover endpoints.** Subtract $a$ times the first arc weights from
   the second, choosing the factor from step 3. Every closed walk at the
   root now sums to zero. The residual sum along any path from the root
   to $i$ is independent of that path, by appending a common return path.
   Call it $p_i$. Every residual arc weight is the destination potential
   minus the source potential. The reverse arc has weight $-u_{ij}$, so
   the two endpoint formulas have the same offset sign.

For symmetric fixed delays the offsets must be constant. If each delay
equals Euclidean separation divided by a common speed, the data therefore
determine all distance ratios. Taking one lab as origin, the Gram matrix
has entries $(r_{0i}^2+r_{0j}^2-r_{ij}^2)/2$, so even the dimension of
the affine span is determined. This inference uses the propagation model.
The instantaneous pointer at one threshold gives the same geometry.

## Context and checks

[Lamport's physical argument, §2.1](https://lamport.azurewebsites.net/pubs/mutual1.pdf#page=5)
starts from light cones to reason about concurrent operations. His
[retrospective on registers](https://lamport.azurewebsites.net/pubs/pubs.html#interprocess)
makes that motivation particularly explicit.
[Aeini and Golab](https://arxiv.org/abs/2606.30419) study which algorithms
implement linearizable objects under relativistic specifications.
[Dan, Manohar and Moses](https://arxiv.org/abs/1705.08627) use signed
timing bounds to reason about coordination without clocks. Here the
inverse problem asks which unknown bounds the read outcomes determine.

Run `python3 -B observation/physical-memory/check.py` from the repository
root. The [checker](check.py) compares 51,888 labelled cases of size
2–4 for $b=1$ and $f\in\{0,1\}$, checks all eight outcomes of the
five-operation test, tests 125 choices of travel and rise times in the
four-lab experiment, and checks 1,848 signed walks against explicit arrival
variables on one three-lab interval table. The general claims use the
arguments above.

**Open direction.** Suppose the apparatus reports only the sum of the
two sources' fields. Which interventions allow separate bits to be
defined at all? Can a finite experiment falsify the assumption that
the two signals can be treated as independently readable registers?

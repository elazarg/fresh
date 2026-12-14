# How much time can extra loss buy?

[Foundations](README.md) · [The model and the minimum-loss theorem](local-erasure.md) · [Checks](check_erasure_rate.py)

In each tick, a pair of names is identified. Each object replaces
the names in its fixed row by their current identities, dropping
repetitions. Exactly two objects must now have equal rows. They
are the next identified pair. Every dropped entry counts as one
lost observation. Rows start distinct and have at most $q+1$
entries. We erase $N$ possible initial pairs to one common final
pair in $T$ ticks, using a single fixed apparatus.

At minimum loss, [FC43](local-erasure.md#fc43--a-sharp-time-bound-at-minimum-loss)
erases $q^h$ inputs in exactly $2h-2$ ticks for $h\ge2$. What if
the apparatus can lose as many observations as it likes?

There is a second, independent choice. What should happen
**after** the deadline? With three contacts per row, requiring
the final pair to stay fixed reduces the capacity from exponential
to quadratic in time. [FC56](#fc56--exactly-which-readers-force-slow-erasure)
classifies every reader by whether it enforces this slowdown.

## FC50 · Only three contacts give a speedup in the leading term

Let $N_q(T)$ be the largest number of inputs with **no loss cap**.
For fixed $q\ge2$,

$$
 N_q(T)=
 \begin{cases}
  \Theta(3^{T/3}) & q=2,\\
  \Theta(q^{T/2}) & q\ge3 .
 \end{cases}
$$

Thus with three contacts per row, erasing $2^h$ inputs takes
$3h/\log_2 3+O(1)$ ticks, about $1.893h$. With four or more
contacts the improvement is at most an additive constant depending
on the contact bound. [FC52](#fc52--the-entire-frontier-for-three-contacts)
below prices the extra loss in the exceptional case.

### One block that beats a binary tree

Read the construction **backwards** from a requested output
$[u:v]$. Give its objects rows

$$
              R_u=\{p,l\},\qquad R_v=\{p,l,m\}.
$$

The previous pairs can be $[m:p]$ or $[m:l]$. For a fresh two-set
$Y=\{a,b\}$ put

$$
        R_m=Y\cup\{z\},\quad R_p=Y,\quad R_l=Y\cup\{w\}.
$$

Now the first alternative has predecessors $[z:a],[z:b]$,
and the second has $[z:w]$. These three pairs share $z$.
To obtain three **disjoint** pairs one tick earlier, put
$R_z=\{c_a,c_b,c_w\}$ and for $i=a,b,w$ give $i$ this same
row with $c_i$ replaced by $d_i$. The inputs are $[c_i:d_i]$.

| Input index | Next pair | Following pair | Output | Loss |
|---|---|---|---|---:|
| $a$ | $[z:a]$ | $[m:p]$ | $[u:v]$ | 2 |
| $b$ | $[z:b]$ | $[m:p]$ | $[u:v]$ | 2 |
| $w$ | $[z:w]$ | $[m:l]$ | $[u:v]$ | 1 |

Each line follows by identifying the displayed pair in the rows.
Use fresh names at each stage. Distinct groups of rows have
disjoint nonempty supports. All three input pairs at its boundary can receive separate copies
of the construction. Complete unused rows with the
[private markers](local-erasure.md#building-one-apparatus-from-the-code)
of FC42. This gives $3^m$ inputs in $3m$ ticks. For any $q$ the
two-tick construction of FC42 gives $q^m$ inputs in $2m$ ticks.
A spare tick passes from a fresh pair to the requested pair by
two different singleton rows at zero cost.

### A bound on how many labels can appear together

At any reverse level draw the occupied pairs as edges on their
names. Analyze a connected piece with $v=r+1$ vertices. Call
$r$ its rank. For a disjoint union add the ranks, ignoring isolated
vertices. This is the binary dimension spanned by the pair
indicators. A spanning tree supplies an independent basis.

For each occupied edge compare its two endpoint rows. By the
[predecessor rule](local-erasure.md#reading-a-computation-backwards)
there are only two cases, even with unlimited loss.

* **Exchange.** The rows differ by exchanging two names. The
  only previous pair, called its child, is that exchanged pair.
* **Inclusion.** The rows are $S,S\cup\{z\}$. The children are a
  nonempty subset of the pairs $[z:x]$ for $x\in S$. Every such
  step costs at least one. This includes a single chosen child.

The children of an edge are connected. Write $r_1,\ldots,r_c$
for the ranks of the connected components of all the children
of this piece, and $R=\sum_i r_i$. The following bounds do not
depend on how many edges the parent has.

1. $c\le r$. Choose one parent edge contributing to each child
   component. Their row differences are nonempty and have disjoint
   supports, so they are independent. Taking row differences is a
   linear map on the span of the parent edge indicators.
2. Exchange children alone have rank at most $r$. With any
   inclusion present their rank is at most $r-1$. Indeed the
   exchanged pairs are the row differences themselves, all of
   even parity, while an inclusion supplies an odd vector.
3. With any inclusion, $R+c\le r+q$. Start at a row of size
   at most $q$ and follow a spanning tree through the $r$ other
   objects. Each new row adds at most one name to the union.
   Every child uses only names of that union.

In further steps keep the descendants of different pieces in
separate accounts even when they touch. They still obey these
bounds. A pair has a unique successor, so no input is lost in
this accounting. Estimates linear in edge weights can also
superpose several accounts on the same edges.

### Four or more contacts

Take $q\ge3$ and $\lambda=\sqrt q$. Assign a connected piece
the value

$$
             f(r)=r+\lambda+(r-q)_+/\lambda ,
             \qquad t_+=\max(0,t).
$$

We claim $\sum_i f(r_i)\le\lambda f(r)$. For exchanges alone,
$\sum_i(r_i-q)_+\le R-c$. Hence the sum is at most
$(1+\lambda)R\le(1+\lambda)r\le\lambda f(r)$.
With an inclusion, $\sum_i(r_i-q)_+\le (R-q)_+\le r-c$.
The sum is at most

$$
 r+q+(\lambda-1)c+(r-c)/\lambda
 \ \le\ \lambda r+q .
$$

Here $\lambda-1\ge1/\lambda$ holds from $q=3$ on. The slack is
at least $(r-q)_+$. This is where the three-contact case
$q=2$ needs a different argument.

**Counting edges.** Rank by itself does not dominate a dense
graph's edge count. Multiply $f(r)$ by $\max(1,r/M)$ with
$M=10q^2$. The same growth inequality holds. With no increase of
the largest rank, monotonicity of the multiplier suffices. If a
child rank exceeds both $M$ and $r$, we have an inclusion,
$r>M-q$ and every rank is at most $r+q$. Relative to the parent
multiplier the increase is at most $q/r$. The extra cost is at
most $(q/r)\lambda f(r)\le 3q\lambda\le r-q$, within the slack.
The modified value dominates a fixed multiple of $\binom{r+1}2$.
Starting from one output edge proves $N_q(T)=O_q(\lambda^T)$.

## FC52 · The entire frontier for three contacts

Set $q=2$. Charge at most $\ell T$ lost observations on each
history, or impose this bound on the **mean** under uniform
inputs. For both conventions, the maximum $\log_2 N$ divided
by $T$ converges to the same function,

$$
 B(\ell)=
 \begin{cases}
 \ell & 0\le\ell\le 1/2,\\
 \big(H_2(3\ell-1)+3\ell-1\big)/3 & 1/2\le\ell\le 5/9,\\
 (\log_2 3)/3 & \ell\ge 5/9 .
 \end{cases}
$$

Here $H_2$ is binary entropy. The fastest rate requires at least
$5/9$ lost observations per tick. It erases about $0.52832$ bits
per tick. Spending less than one lost observation per two ticks
makes the original coding bound attainable in rate.

**Lower bound.** Up to $\ell=1/2$ use the two-tick binary gadget
$\lfloor\ell T\rfloor$ times and fill the remaining ticks for free.
Above that, take $m=\lfloor T/3\rfloor$ three-tick blocks and
keep all inputs using a cost-two alternative in exactly
$j=\lfloor m\min(3\ell-1,2/3)\rfloor$ blocks. Every retained
path costs $m+j\le\ell T$. There are $\binom mj 2^j$ inputs.
Taking logarithms and applying Stirling's formula gives the curve.

### Discounting every lost observation

For $1/2\le z\le1$, put

$$
              \lambda=(z+2z^2)^{1/3}.
$$

We prove $\sum_x z^{L_x}\le O(T+1)\lambda^T$ for any erasure.
At $z=1$ we sharpen the prefactor to a constant, finishing FC50.
The cube root comes from the exact sum of discounts in one
three-tick block. The upper bound allows arbitrary overlap
between histories, with no block structure assumed.

Read time backwards, starting with weight one. Charge a factor
$z$ to every inclusion step and one to every exchange. Extra
losses only reduce the actual weights. Give a connected piece
of common unit weight the value

$$
             f(1)=1,\qquad f(2)=\lambda/z,\qquad
             f(r)=r/\lambda\quad(r\ge3).
$$

For arbitrary components sum their values, denoted $F$. We use

$$
 f(r)\le r,\quad 2/\lambda\le f(2)\le 2,\quad
 f(2)\le3/\lambda,\quad
 4/\lambda\le 2+1/z,\quad 2 f(2)\le2+1/z .
$$

For example $\lambda^2\ge2z$ is equivalent to
$(1+2z)^2\ge8z$, which also gives $4/\lambda\le 2+1/z$ and
$\lambda\le z+1/2$. Also $\lambda^2\le3z$ follows from
$(1+2z)^2\le27z$ on this interval.

One extra kind of piece will be useful. Allow a graph on at
most four names with **one edge of weight one** and all others
of weight $z$. Give it value $b=(1+2z)/\lambda$.
Values and weights can be scaled together. We show that in
one reverse tick the total value increases by at most $\lambda$.

**Ordinary pieces.** If there are only exchanges, the output
value is at most $r$ by the rank bound, and $r\le\lambda f(r)$.
With an inclusion and $r=1$, a star of at most two edges costs
at most $zf(2)=\lambda$. For $r=2$ the children occupy at most
four names. The exchanges, of rank at most one, supply at most
one edge. If present use the extra piece, costing
$b=\lambda f(2)$. Otherwise all children have weight $z$ and
their value is at most $3z/\lambda\le b$. Indeed a connected
graph there has rank at most three and a disconnected one has
rank at most two.

For $r\ge3$ with an inclusion, the unweighted child value is
at most $r-1+1/z$. If disconnected, $R\le r$ suffices. If
connected, rank can grow by at most one, so only
$(r+1)/\lambda\le r-1+1/z$ needs checking. This follows from
the case $r=3$ above by $\lambda\ge1$. Charge weight $z$ on
all children and $1-z$ on the exchange children, of rank at
most $r-1$. The total is at most

$$
            z(r-1+1/z)+(1-z)(r-1)=r=\lambda f(r).
$$

**The extra piece.** If every step is an exchange, use weight
$z$ on the whole image, of rank at most three, and $1-z$ on
the one distinguished image. This costs at most $1+2z=\lambda b$.

With any inclusion the exchange images have rank at most two.
The unweighted value of **all** children is at most $2+1/z$.
Indeed a connected parent supplies at most five child names,
so a disconnected image has rank at most three and a connected
image costs at most $\max(3,4/\lambda)$. A disconnected parent
has at most two disjoint edges, each supplying at most $f(2)$.

If the distinguished step is an inclusion, every image has
weight at most $z$. Charging $z$ for the whole image therefore
costs at most $z(2+1/z)=1+2z$. If the distinguished step is an
exchange, charge $z^2$ on the whole image, $z-z^2$ on the exchange
images and $1-z$ on the distinguished image. The total is at most

$$
      z^2(2+1/z)+2(z-z^2)+(1-z)=1+2z.
$$

This finishes the induction. Ordinary rank grows by at most
one per tick, and children of the extra piece have rank at
most four per component. After $T$ steps all ranks are $O(T+1)$.
The total edge weight of a piece is therefore at most $O(T+1)$
times its value. This gives the asserted discounted bound.

**Constant prefactor at $z=1$.** Multiply ordinary values by
$\max(1,r/10)$. Only rank growth to $r+1>10$ requires checking,
and that forces a connected image. Then the ratio is at most
$(1+1/r)^2\le1.21<3^{1/3}$. Small and extra pieces are unchanged.
The modified value now bounds a fixed multiple of the edge count,
giving the remaining assertion of FC50.

**Reading off the frontier.** If the mean loss is at most
$\ell T$, convexity gives $N z^{\ell T}\le\sum_x z^{L_x}$.
The rate is bounded by
$\log_2\lambda-\ell\log_2 z$ for every $z$ in the interval.
Use $z=1/2$ below the first threshold, $z=1$ above the second,
and between them set $p=3\ell-1$ and $z=p/(2(1-p))$.
Substitution gives exactly the claimed $B(\ell)$.

## FC54 · The joint law of time and object count

Write $M$ for the number of objects available and $\gamma$ for
the growth base in FC50. With at most $M$ objects and no loss
cap, the maximum number of inputs erasable in exactly $T$ ticks
satisfies, uniformly in $T$ for large enough $M$,

$$
 N_q(M,T)=\Theta_q\!\left(
  \min\{\gamma^T,\ M^2,\ M(1+(T-\log_\gamma M)_+)\}
 \right).
$$

At a deadline within a constant of $\log_\gamma N$, erasing $N$
inputs needs order $N$ objects. Given order $M$ time, order $M^2$
pairs can actually be used. The final state need only coincide
at the common deadline, as in the original experiment.

**The first loss.** For every $0\le k\le T$,

$$
             N\le kM\binom{q+1}2 + C_q\gamma^{T-k}
$$

for a constant from FC50. At most $M\binom{q+1}2$ pair states
can lose even one observation, by counting pairs inside rows.
For each of the first $k$ ticks the histories losing their first
observation at that tick are still distinct as they enter it.
Indeed a tick with no loss has a unique possible predecessor for
its output. The histories still lossless after $k$ ticks are
therefore also distinct, and have only $T-k$ ticks left. Apply
FC50 to them. Taking $k=\lceil(T-\log_\gamma M)_+\rceil$,
and using FC50 and the number of pairs separately, proves the
upper bound.

**Packing many starting times.** First construct a fast eraser
of depth $D$ with $K=\gamma^D$ disjoint input pairs $[f_j:g_j]$
and output $[s:t]$. Use the three-tick block for $q=2$ or the
two-tick block for $q\ge3$. Choose $D$ a multiple of the block
length. The input objects still have their rows unassigned.
The tree has $O_q(K)$ objects. Depth zero is allowed.

To feed this eraser, use a line $u_0,\ldots,u_L$, a ring of $K$
names $v_j$, and two auxiliary names $w_j,h_j$ per ring position.
Indices on the ring are taken modulo $K$. Use rows

$$
\begin{aligned}
 R_{u_i}&=\{u_{i+1}\}\quad(0\le i<L),&
 R_{v_{j+1}}&=\{v_j\},\\
 R_{w_j}&=\{u_0,v_j\},&
 R_{f_j}&=\{v_{j+1},h_j\},\qquad
 R_{g_j}=\{w_j,h_j\}.
\end{aligned}
$$

The first $i$ ticks from $[u_i:v_j]$ decrement the line index
and increment the ring index, using the two singleton rows.
There is no singleton $\{u_0\}$. At the end of the line the
next two steps are

$$
            [u_0:v_j]\longrightarrow[v_{j+1}:w_j]
                           \longrightarrow[f_j:g_j].
$$

Here $j$ denotes the ring index at arrival. The first merger
uses the two rows with common member $v_j$. The second uses the
two rows with private member $h_j$. Those private members keep
different gates separate. No two gate rows from distinct indices
coincide on a visited pair. In particular identifying $v_{j+1}$
with $w_j$ cannot merge two rows of the form $\{u_0,v_i\}$.
The input pairs then follow the eraser for $D$ ticks.

**Aligning the finishes.** Five new objects suffice. Take

$$
 R_a=\{x,y\},\quad R_b=\{x,y,z\},\quad
 R_z=\{s,a\},\quad R_x=\{s,b\},\quad R_y=\{t,a\}.
$$

Then $[s:t]$ goes to $[z:y]$, then $[a:b]$, and from then on

$$
                   [a:b]\longleftrightarrow[z:x].
$$

Direct replacement in these five rows gives exactly the indicated
mergers. Their supports are disjoint from earlier row supports
because the output names $s,t$ had never been used as entries.
Complete unused rows with private markers as in FC42. The whole
system uses at most $C(K+L+1)$ objects for a constant $C$ depending
only on $q$.

By time $D+L+4$ every starting pair on the line and ring has
entered the final cycle. At that or any later deadline even
line indices all give the same state. This supplies at least
$K(L+1)/2$ inputs. The use of a cycle matters. It pays for
the right to arrive at different times.

**Choosing the sizes.** When $T\ge\log_\gamma M$, take the
largest allowed block depth $D$ with $\gamma^D\le M/C'$ for
a sufficiently large fixed $C'$. Choose $C'$ also large enough
that $D+4\le\log_\gamma M$. Take
$L=\min(\lfloor M/C'\rfloor,T-D-4)$. Then $K=\Theta_q(M)$
and $L+1$ has the required order. At smaller $T$, take the largest
block depth with $D\le T$ and $\gamma^D\le M/C'$ and use the fast
eraser alone with $T-D=O_q(1)$ free ticks. This also covers
the region within a constant of the change of regime.

## FC55 · Does the final state have to keep moving?

Requiring the answer to persist can change the leading order.
Suppose the output pair must be a fixed point. With $q=2$ the
joint capacity becomes

$$
       N^{\rm fixed}_2(M,T)=
            \Theta\!\left(\min\{M,T+2\}^2\right).
$$

For $q\ge3$ the full law in FC54 still holds. Thus at three
contacts the difference between a fixed point and a two-state
cycle is the difference between quadratic and exponential growth
in time when enough objects are available.

**Upper bound at three contacts.** Let the fixed pair be $[a:b]$.
If it has any other predecessor, its two rows must be $S$ and
$S\cup\{z\}$ with $|S|=2$. One member of $[a:b]$ is $z$, the
other is in $S$. Thus the rows of the first two objects together
expose only one further name.

After $t$ reverse steps all possible ancestors are supported
on a set of at most $t+2$ names. To see this, start with the
three names just found at $t=1$. Maintain the property that
all their rows except possibly one are supported on the current
set. A reverse edge between two names with supported rows cannot
bring in a new name. If the exceptional row contains two or more
outside names, it cannot pair with any supported row at all
in a reverse step. Neither an exchange nor a one-name inclusion
permits that difference on one side. In this case the current
set suffices forever. Otherwise add the one outside name, if
any. Only its own row can now violate the support property.
This proves the claim and bounds the count by
$\binom{\min(M,T+2)}2$.

**Matching order.** Use names $a,b,u_0,\ldots,u_L$ and put
$S=\{b,u_0\}$. Take

$$
  R_a=S,\quad R_b=S\cup\{a\},\qquad
  R_{u_i}=S\cup\{u_{i+1}\}\quad(0\le i<L).
$$

Complete the remaining row with private markers. Identifying
a member of $S$ with an extra entry merges the unique row
containing that extra entry with $R_a$. Identifying two different
extra entries merges their two rows. Hence $[a:b]$ is fixed.
From $[u_i:u_j]$, $0\le i<j\le L$, both indices decrease until
we reach $[u_0:u_{j-i}]$. Choose $j-i$ odd. From $[c:u_h]$ for
$c\in S$ and odd $h\ge3$ the next two pairs are
$[a:u_{h-1}]$ and $[b:u_{h-2}]$. At $h=1$ they are $[a:u_0]$
and the fixed pair. Arrival takes $j+1$ ticks. There are
$\lfloor(L+1)^2/4\rfloor$ opposite-parity choices. Taking
$L=\min(M-6,T-1)$ suffices when these parameters are large
enough. The fixed input alone handles bounded sizes.

**Fourth contact.** For $q\ge3$ replace the final cycle of FC54
by three new rows

$$
        R_a=\{b,x,s\},\quad R_b=\{a,b,x,s\},\quad
        R_x=\{b,x,t\}.
$$

Then $[s:t]$ goes to $[a:x]$, then $[a:b]$, which is fixed.
This works also at short deadlines by reserving two ticks at
the end of a fast tree, filling any spare time at the fixed
point. Bounded deadlines only require a constant number of
inputs for the order estimate.

**A third convention.** If the output never returns to itself,
there can be at most $1+M\binom{q+1}2$ inputs at *any* deadline.
A pair causing first loss cannot occur at two different times
since determinism would then force a return to the final state.
At most one input stays lossless throughout.

## FC56 · Exactly which readers force slow erasure?

Keep the three-contact bound. Fix a reader $g$ assigning a
displayed answer to every pair of the $M$ named objects. Require
one **common pair** at the deadline as before. From then on
the apparatus must continue legally forever, with the **display**
unchanged. The machine can choose the common pair and its rows.
Call the maximum number of erasable inputs $N_g(M,T)$.

**Theorem.** There is a dichotomy, uniform over readers.

* If two disjoint pairs give the same reading, $N_g(M,T)$ has
  the full order in FC54.
* Otherwise $N_g(M,T)=\Theta(\min\{M,T+2\}^2)$.

The first assertion follows by naming the final two-cycle of FC54
with the two indistinguishable pairs. Reserve five fresh names and
two additional ticks for this purpose even for a short fast tree.
Bounded deadlines can use a fixed point. Unused objects can have
their own singleton rows. The fixed-point construction in FC55
also gives the lower bound for every reader.

The upper bound has to handle outputs with a long period or
a transient before reaching a cycle. Suppose $N>1$. Consider
the orbit of the common pair **starting at the deadline**, and
call the names appearing on it the orbit names. Some cycle state
has two distinct predecessors. If the output has a transient,
take the first entry to the cycle. Otherwise at least one input
came from outside the cycle, since the action on it is bijective.
Use that input's first entry. At this merger the two rows
together use precisely three names, including the two names of
the preceding cycle state, by the inclusion rule. In the
transient case all three names are orbit names, since the two
distinct predecessors are both on the orbit.

All pairs on the orbit intersect one another. Either they have
a common name or they form the three edges of a triangle. Indeed
if $ab,ac$ occur, a pair missing $a$ must be $bc$, after which
no fourth pair is possible.

**Triangle.** At each transition the two target rows have
identical restrictions outside the triangle. Each triangle edge is a target
unless it occurs just once at the very start. In that case the
other two target edges still connect all three names. Thus all
three rows agree outside the triangle. The merger above allows
at most one such outside name. The support argument for FC55,
starting with at most four names, gives the bound.

**Common name $a$.** Write the orbit as $[a:b_0],[a:b_1],\ldots$.
Start a set $V$ with $a,b_0$ and all names in $R_a$. This has
size at most five. For every $i\ge1$,

$$
                 R_{b_i}\subseteq R_a\cup\{a,b_{i-1}\}.
$$

Call these $b_i$ controlled names, and include $a$ as controlled.
Every controlled row can expose at most one further name, itself
controlled or already in $V$. Initially there is at most one
uncontrolled name in $V$. Indeed $R_a$ belongs to the merger
above. If there is a transient, all its entries are orbit names
and only $b_0$ might be uncontrolled. Otherwise even $b_0$ is
controlled and at most one entry is outside the orbit.

In each reverse tick first add the missing entries of all
controlled rows belonging to the starting set for that tick.
If there were $p$ unsupported controlled rows this adds at most
$p$ controlled names. Now consider the one possible uncontrolled
row from the starting set. If it still has two or more outside
entries it cannot participate in a reverse edge with any other
row from that starting set. Otherwise add its missing entry if
needed. This supports the old row and introduces at most one
new row of unknown type.

Consequently there is still at most one **unsupported**
uncontrolled row. Previously supported rows stay supported.
The total number of unsupported rows never increases, since
each row that becomes supported introduces at most one new
name. All children lie in the enlarged set. Thus at most five
names are added per tick, which bounds the number of possible
inputs by $O((T+1)^2)$ and proves the assertion.

This concerns the right to keep **reading** after a common internal
state was reached. Compare [one possible future intervention](future.md).
A different task would require only the same displayed answer at
the deadline, allowing distinct internal states to persist. A
constant reader could then erase everything at time zero in that
weaker sense.

## When must different answers coexist?

**[FC58–59 give an exact two-answer threshold and an obstruction
of unbounded size](shared-outputs.md).** Even when every proper
subset of the answers has full speed, supporting the last answer
can be impossible. The classification for any number of answers,
each with only two possible representations, remains open.

FC56 lets the apparatus choose one answer. Suppose instead that
a prescribed function has many outputs, each of which must
remain readable forever. Which collections of individually fast
fibers can be realized together? Disjoint witnesses for the
different outputs suffice given enough space. Is sharing
witness names compatible with fast erasure in every fiber?

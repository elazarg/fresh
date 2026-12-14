# Can separately fast computations use the same objects?

[Foundations](README.md) · [One persistent output](erasure-rate.md#fc56--exactly-which-readers-force-slow-erasure) · [Checks](check_shared_outputs.py)

One user can keep an answer readable by letting the machine
alternate between two states. Can another user of the same
machine have the same speed? Here there is an exact answer
for two users and an obstruction to testing larger groups.

* With two possible pairs per answer, sharing **one name** is
  harmless for two answers. Sharing two or more forces at least
  one of them down from exponential to at most quadratic capacity.
* With several answers, every two can pass this test and still
  fail together.
* Allow more possible pairs for one answer. For every $k\ge2$
  there is a reader for which **every proper subset** of its
  $k+1$ requested answers can run at full speed. Once the first
  $k$ run fast, the last cannot remain readable for even one tick.

The issue is simultaneous specification. One apparatus must
handle any input, with a single choice of rows before the input
arrives. A run has just one output.

## Experiment

Use [the three-contact rule](local-erasure.md#a-tick). Object
$x$ sees a fixed row $R_x$ of at most three names. All rows
are distinct. At state $[u:v]$ identify just $u,v$ in every
row and drop repetitions. Exactly two resulting rows must
agree. Their owners give the next pair.

A fixed reader assigns displayed answers to pairs of names.
We prescribe the possible pairs for each requested answer.
Other pairs may display a blank. Arbitrarily many extra objects
are available, with no further occurrences of requested answers.
The apparatus may depend on the deadline $T$.

Each answer $i$ has $N_i$ distinct starting pairs, the inputs
of its fiber. They must all reach **one common pair for that
answer** at time $T$. From that time forward every tick must
be legal and display $i$ forever. Inputs and final pairs may
be chosen as part of the implementation. Costs here are time
and the number of inputs. There is no loss budget.

By [FC50](erasure-rate.md#fc50--only-three-contacts-give-a-speedup-in-the-leading-term),
full speed means $N_i=\Omega(3^{T/3})$ for all sufficiently
large deadlines. Constants may depend on the finite request.
The upper bounds below apply separately at each deadline.

## FC58 · Two answers with two pairs apiece

Suppose each of two answers occurs on exactly two disjoint pairs.
Call the four names of an answer its support. Write $j$ for the
size of the intersection of the supports.

**Theorem.** Both fibers can have full speed if and only if
$j\le1$. For $j\ge2$,

$$
                 \min(N_1,N_2)\le \binom{10+3T}{2}.
$$

All bounds permit any number of additional objects.

### What has to be present in a fast apparatus?

A fiber with $N_i>\binom{T+2}2$ must use both pairs in a
two-cycle. A fixed final pair has the [FC55 bound](erasure-rate.md#fc55--does-the-final-state-have-to-keep-moving).
There cannot be a transient step from one allowed pair to a
fixed other pair. Two different predecessors of one pair must
intersect, whereas these two are disjoint.

At least one of the two cycle states must accept an incoming
pair from outside the cycle if $N_i>1$. Call that state an
**entrance**. Its two rows have the form

$$
                    \{d,p\},\qquad \{d,p,c\},
$$

where $[c:d]$ is the preceding cycle state and $[c:p]$ is
the only other possible predecessor. This follows from the
[predecessor rule](local-erasure.md#reading-a-computation-backwards).
In particular, both rows contain an element of the preceding
pair, as they do in every legal transition. They agree outside
that pair. Whenever a pair $[u:v]$ is a predecessor of
$[x:y]$, the row $R_x$ contains at most one name outside
$R_y$ and conversely. Both $u,v$ lie in the union of the rows.

### A bound for two unfinished rows

Suppose a set $V$ of names contains the common deadline pairs
of the fibers under consideration. Say a row in $V$ is supported
when it is contained in $V$. Suppose at most two rows in $V$
are unsupported.

**Lemma.** All but at most one fiber have at most
$\binom{|V|+2T}2$ inputs. With only one unsupported row the
bound holds for every fiber.

For each reverse tick add to $V$ the missing name of any row
missing just one, processing the original rows of that tick
until no more such additions are possible. Each addition
supports a previously unsupported row and introduces at most
one new unsupported row. At most two names are added per tick.

An original row still missing at least two names cannot be
paired with a supported row in a reverse step. If at most one
original row remains unsupported, all possible previous pairs
are inside the enlarged set. Continue to the next tick.

The only exceptional situation is when **both** original
unsupported rows are blocked. There were then no additions,
and no other unsupported rows in $V$. The only way out of $V$
is through the pair of these two objects. That single state
can lead to at most one of the requested persistent answers,
even if reached at different times. Determinism and persistence
would otherwise give different readings on one infinite
continuation. Every other fiber stays inside this same set
under arbitrarily many further reverse steps. This proves
the lemma.

### Construction with one shared name

Disjoint supports can use separate copies of the fast eraser.
For one shared name $a$, write the two sets of pairs as

$$
        [a:b], [u:v] \qquad\text{and}\qquad [a:c], [x:y].
$$

Use the following rows. All letters outside these supports name
fresh objects.

| Object | Row | Object | Row |
|---|---|---|---|
| $a$ | $\{u,x,p\}$ | $b$ | $\{v,x,p\}$ |
| $c$ | $\{u,y,p\}$ | $s$ | $\{v,x,h\}$ |
| $u$ | $\{a,s\}$ | $v$ | $\{a,s,b\}$ |
| $x$ | $\{a,t\}$ | $y$ | $\{a,t,c\}$ |
| $t$ | $\{u,y,k\}$ | $p$ | $\{l,r\}$ |
| $h$ | $\{l',r\}$ | $k$ | $\{l,r'\}$ |

Direct substitution gives

$$
\begin{aligned}
 [l:l']&\to[p:h]\to[b:s]\to[u:v]\leftrightarrow[a:b],\\
 [r:r']&\to[p:k]\to[c:t]\to[x:y]\leftrightarrow[a:c].
\end{aligned}
$$

Each step merges only the indicated rows. The two input pairs
are disjoint and their rows still unassigned. Attach independent
[fast trees](erasure-rate.md#one-block-that-beats-a-binary-tree)
with fresh interior names, completing unused rows with private
markers. The boundary pairs are shared between a tree and the
table only as names. Earlier tree steps identify fresh interior
names absent from the table. This gives full speed for both.

### Why two shared names suffice to obstruct

Assume both fibers exceed the claimed bound. Draw the four
display pairs as edges on names. For each edge the rows at
its ends agree outside its partner edge, which is the previous
state on its cycle. Hence on each connected component all rows
have a **common set of entries outside the union of supports**.
Each component has at most two such entries, since each row
must hit a partner edge. A component with an entrance has at
most one by the entrance formula.

With three or four shared names the graph is connected, a path
or a cycle. Include its names and the common outside entries
in $V$. There is at most one unsupported row. Apply the lemma.

With two shared names there are two configurations.

**A path of three edges and a separate edge.** Write the path
$a,b,c,d$ and the other edge $ef$. The end edges of the path
are partners. The middle edge is paired with $ef$. The rows of
$b,c$ agree outside $\{e,f\}$. One must hit $\{c,d\}$, the other
$\{a,b\}$, so both hit both sets. They must also hit $\{e,f\}$.
There is no room for an outside entry. The separate edge adds
at most two outside entries. The lemma applies again.

**Two paths of two edges.** Write the display pairs as

$$
   [X:i]\leftrightarrow[Y:I],\qquad
   [X:j]\leftrightarrow[Y:J].
$$

If the two components together have at most two distinct outside
entries, apply the lemma. Otherwise one component has an entrance
and one outside entry $p$, the other has two outside entries
$s,t$ and no entrance. Relabel so the first component contains
$X$. Both entrances must be there. This forces the rows

$$
\begin{array}{lll}
 R_X=\{Y,p\},&R_i=\{Y,p,I\},& R_j=\{Y,p,J\},\\
 R_Y=\{X,s,t\},&R_I=\{i,s,t\},&R_J=\{j,s,t\}.
\end{array}
$$

Indeed $R_X$ cannot be the larger row of either entrance.
It would then need to be the larger row of both, containing
$Y,I,J,p$. As the smaller row it has to contain $Y$ as well as
$p$. In the other component each row has room for just one
partner name, and $R_Y$ must hit both partners.

The only outside arrivals into the cycles are therefore via
$[p:I]$ and $[p:J]$. Here a third unsupported row appears to
give a way around the lemma. It can only postpone its use.

### Two parallel chains cannot both escape

Start with $V$ containing the six cycle names and $p,s,t$.
At the first step we need predecessors of $[p:I]$ and $[p:J]$.
More generally the two pairs under investigation have a common
name $w$ and distinct other names whose rows are

$$
                      D\cup\{i'\},\quad D\cup\{j'\},
                      \qquad |D|=2 .
$$

These are either the rows of $I,J$ or the rows of $i,j$ in
the table, alternating. The common name $w$ is the only new
name besides the still unsupported $s,t$. Initially $w=p$.

* If $R_w$ is already supported, the lemma now applies to the
  enlarged set, with only $s,t$ possibly unsupported.
* If it contains at least two names outside $V$, neither pair
  has a predecessor.
* If it contains exactly one outside name $w'$, a predecessor
  for each pair requires $R_w=D\cup\{w'\}$. Indeed the two
  three-entry rows cannot be enlarged and a row containing a
  fresh name cannot be a subset of either. It must exchange
  one entry with each, keeping their two common entries.

In the last case the unique predecessors are $[w':i']$ and
$[w':j']$. Add $w'$ to $V$ and repeat. If either chain stops
or has only unique predecessors through depth $T$, its fiber
has at most $T+1$ inputs. For each possible time of first
entry there is at most one input, plus at most one on the cycle.
Otherwise the lemma applies with $|V|\le9+T$. This proves FC58.

## FC59 · Pairwise tests and arbitrarily large obstructions

**Three answers, two pairs each.** Give the answers the three
edges of a triangle, one each, with a private disjoint partner
edge for each. Each two answers can run at full speed by FC58.
All three cannot. In fact their required cycles cannot coexist.
XOR the three row differences around the triangle. They must
sum to zero, but each is nonzero and supported on a different
private partner. This uses just the cycle equations.

**No bounded number of answers suffices in general.** For any
$k\ge2$ make $k$ disjoint groups of four names. In each group
$a,b,c,d$ give $[a:b],[c:d]$ its own dedicated answer. Give
$[a:c],[b:d]$ in **all** groups one further, common answer.
All other readings are blank.

Any proper subset of the $k+1$ answers can run at full speed.
If the common answer is requested, assign it a group whose
dedicated answer was omitted. The requested cycles then have
disjoint supports.

**Stronger failure for the full set.** If every dedicated fiber
has more than $\binom{T+5}2$ inputs, no allowed state of the
common answer can go to another state of that answer, even
itself. Thus even a singleton input for the last answer cannot
meet the persistence condition.

Fix one group. The two dedicated pairs are a cycle with an
entrance. Their four rows together must mention at least two
names outside the group. Otherwise the lemma with at most
one unsupported row bounds that fiber by $\binom{T+5}2$.

Consider a transition **into** one of the common pairs of this
group. It joins an object from each dedicated pair.

* If the source is inside the same group, the two target rows
  agree outside the group. Along with the two dedicated edges
  this connects all four rows. The entrance then allows at most
  one common outside name, a contradiction.
* If the source is in a different group, the target rows agree
  **inside** the target group. They must each contain an entry
  from both dedicated pairs since each row hits its own partner
  edge. All rows of each dedicated pair agree on entries from
  that pair itself. At the entrance, the larger row therefore
  has both partner names and a name from its own pair. It has
  no room for any outside name. The other dedicated pair has
  at most one outside name since its target row already has two
  inside names. Again this is a contradiction.

These exhaust the possible sources of a persistent transition.
The ability of the common answer to change groups has been
accounted for.

## FC61 · Learning the support by trying partners

Suppose an answer has two disjoint representations using four
unknown names among $n$. We can ask a design question. Given one
other answer with two disjoint representations, can both fibers
run at full speed? This is a Boolean oracle about the existence
of a joint apparatus. The costs below count calls to that oracle,
not ticks or attempts to synthesize machines.

For each probe the two readers must be consistent. Restrict the
menu to partners legal for **every** possible hidden answer, so
we can use the same menu for fixed and adaptive lists. Each
partner pair then has at most one name from the candidate set.
Otherwise that very pair could already display the hidden answer.

**What survives every such test?** Exactly the set of four names.
For candidates $x,y$ pair each with its own fresh name. By FC58
the two answers are incompatible exactly when $x$ and $y$ both
belong to the hidden set. Thus we can read any edge of the
hidden four-clique. Every other permitted test is either constant
or equivalent to one of these. The pairing on the four names
remains invisible.

**Query cost.** In the deterministic worst case, the number
of partners required to recover the support is

$$
 \begin{aligned}
    &n^2/6+O(n) &&\text{with feedback},\\
    &\binom n2-\Theta(n^{3/2}) &&\text{with all tests fixed}.
 \end{aligned}
$$

The first cost can be achieved in two batches. Partition the
names as evenly as possible into three parts. Read all within-part
edges. At least two hidden names lie together, so this finds a
positive edge. Reading from one known endpoint to every remaining
name finishes. Conversely answer negatively while the untested
graph contains at least two possible four-cliques. When it has
at most one, deleting one more edge suffices to make it
$K_4$-free. By Turán's theorem it then has at most $n^2/3$ edges.
The adversary can therefore force at least
$\binom n2-n^2/3-1$ tests. If the final negative would leave no
possibility, the adversary gives a positive on that test.

**Exact condition for a fixed list.** Its graph of omitted pairs
must contain no $K_{2,3}$ and at most one copy of $K_4$. Either
violation gives indistinguishable hidden sets. For $K_{2,3}$ use
the three common neighbors and one of their two alternatives.
For two omitted cliques all tested edges are negative on both.
Conversely if two hidden sets agree on the tests and share three
names, both alternatives must be joined by omitted edges to
every shared name. Sharing two names forces an omitted $K_{2,4}$
between the shared and unshared names. Sharing at most one
name means both four-cliques were omitted in full.

With no $K_{2,3}$ each pair has at most two common neighbors.
Therefore $\sum_v\binom{\deg v}2\le 2\binom n2$ in the omitted
graph, giving $O(n^{3/2})$ edges by convexity. For the reverse
bound take $q$ the largest power of two with $2q^2\le n$.
Over the field of size $q$ use the incidence graph of $q^2$
points and $q^2$ lines of the form $y=ax+b$. This bipartite
graph has $q^3$ edges and no four-cycle since two points share
at most one line. Pad with isolated vertices. Omitting all these
edges proves the bound. These are classical extremal graph
arguments applied to the compatibility test.

## How local is the test with only two pairs per answer?

**[FC62](bounded-obstructions.md) gives a finite bound.** A
path of thirteen answers with only successive intersections
prevents full speed. The smallest sufficient test is open.

FC59 uses a growing number of representations for the common
answer. If **every** answer has exactly two disjoint possible
pairs, is there a universal $k$ such that simultaneous full
speed follows from testing every $k$ answers? FC58 forces
pairwise intersections of supports to have size at most one.
FC59 shows that even then the arrangement of the intersections
matters. Compare [testing a replacement with several controls](coalitions.md)
where the shared object is a prepared state and the issue is
which controls can reveal a change.

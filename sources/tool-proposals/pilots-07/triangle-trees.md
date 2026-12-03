# Three lengths can encode induced-tree growth

Under the [unique-witness edit rule](unique-witness-edits.md), a pair copies the common distance of a third point only when that point is the sole agreeing witness and its distance differs from the pair's current distance. Three lengths suffice to simulate rooted induced-tree growth on any finite graph. Deciding whether a single trajectory edits all requested pairs is NP-complete, even when each requested pair can be edited on its own trajectory.

## A graph around a hub

Let $G$ be any simple graph on $U$ with root $r$. Add a hub $v$, and choose three distinct lengths $a,b,f$ in $[1,2]$. All tables with these off-diagonal lengths are metrics. Give pairs within $U$ length $b$ on graph edges and $f$ on nonedges. The hub pair $vr$ has length $b$, and all other hub pairs have length $a$.

Add three groups of six auxiliary points. Within each group write its points as two triples. The last column gives the length within either triple of that group. Pairs between the two triples and pairs between distinct groups all have length $a$.

| Auxiliary group | Distance from each of its points to $v$ | Distance from each of its points to $u\in U$ | Length inside either triple |
| --- | --- | --- | --- |
| First | $a$ | $b$ | $b$ |
| Second | $a$ | $f$ | $f$ |
| Third | $b$ | $b$ at $r$, $a$ elsewhere | $b$ |

An equilateral triple persists because its first proposed edit would have a witness reporting the pair's existing length. Every pair inside $U$ is protected by the first or second group, and $vr$ by the third. A pair joining a hub or graph point to an auxiliary point is protected by another auxiliary point of the same group. For an incidence of length $a$, choose one from the opposite triple. For the other length, choose one from the same triple. Pairs inside a triple are protected by that triple. Pairs between triples of one group are protected by any auxiliary point in another group. Pairs between distinct groups are protected by any point of the third group. Each protection uses an initially equilateral triple.

Every auxiliary point has different distances to $v$ and to each $u\ne r$, so it never witnesses an edit of $vu$. Define $S$ to consist of the graph vertices whose hub pairs have length $b$. Initially $S=\{r\}$. For $u\notin S$, a point $w\in U\setminus\{u\}$ witnesses $vu$ exactly when $w\in S$ and $uw\in E(G)$. Indeed its hub distance belongs to $\{a,b\}$ and its distance to $u$ belongs to $\{b,f\}$, making $b$ their only possible agreement. Thus the legal moves are exactly the additions of vertices with one neighbor in $S$. The new pair takes length $b$ and joins an equilateral triple, so each edited pair stays at length $b$.

Each addition attaches one leaf to $G[S]$, which remains an induced tree. Conversely, for any induced tree containing $r$, order its vertices by distance from $r$ inside that tree. Each new vertex then sees exactly its parent among the previously added vertices. This gives the corresponding edit trajectory, and a state is terminal exactly when its tree admits no larger induced tree containing it. For the reverse implication, any larger such tree would have an edge from the present tree to a new vertex, and that vertex cannot have two neighbors on the present tree without forming a cycle.

The metric uses $|U|+19$ points. When $G$ is the path $r=u_0,u_1,\ldots,u_L$, the only legal trajectory edits $vu_1,\ldots,vu_L$ in that order, and the last pair requires all $L$ moves. This uses $L+20$ points. These edits all share the hub.

## Prescribing the terminal outputs

Let $F$ be any nonempty explicitly listed family of subsets of $k$ named outputs. In the graph around the hub, use a root $r$, one selector $s_A$ per $A\in F$, and independent output vertices $t_1,\ldots,t_k$. Join all selectors into a clique, join the root to every selector, and join $s_A$ to $t_i$ exactly when $i\in A$.

The first move chooses one selector $s_A$. Every other selector now sees both the root and $s_A$, so it can never enter. An output in $A$ sees exactly $s_A$ and stays eligible until it enters. Every other output sees no occupied neighbor. Thus the trajectory is terminal exactly when all of $A$ has entered, and the terminal projections onto output spokes are precisely $F$. This uses $k+|F|+20$ points and three lengths. If $\varnothing\in F$, its selector yields no output edits at all.

## First and last edits on disjoint pairs

For the path construction, let $q=u_L$ and take $L\ge 2$. Add a point $z$ with $vz$ of length $b$ and $zu$ of length $a$ for every $u\in U$. Give it lengths $a,a,b$ to the three existing auxiliary groups, respectively. This protects $vz$ through the third group. It also protects each of the new incidences from $z$ to those groups by the same two-triple argument. All three groups have unequal legs to $q$ and $z$.

Add a fourth auxiliary group of nine points indexed by $\mathbb F_3^2$. Color its internal pairs by the direction of their difference, assigning the four directions onto the three lengths. Every pair lies on a three-point affine line of its own length, and every auxiliary point has a partner of each length. Give each of these points leg lengths $a$ to $z$ and to $U\setminus\{q\}$, $b$ to $v$, and $f$ to $q$. This protects its own incidences and all pairs $zu$ with $u\ne q$. Its distances to earlier auxiliary groups are all $a$, and these intergroup pairs are protected through a third group as before.

The fourth group disagrees on every unfinished spoke and on $zq$. The new point $z$ also disagrees on every unfinished spoke, since its leg to $v$ is $b$ and its leg to any unfinished vertex is $a$. For $zq$, a graph point sees unequal legs ($a$ versus $b$ or $f$). Thus $zq$ can edit exactly when $v$ witnesses it, which happens as soon as $vq$ becomes $b$. That is the final edit. The unique trajectory has $L+1$ edits on $L+30$ points, with $vu_1$ first and $zq$ last. These pairs are disjoint. The [separate cascade construction](triangle-interactions.md) also gives endpoint-disjoint edits and permits an initial choice that terminates the relay.

## Joint editability

For any $A\subseteq U\setminus\{r\}$, joint editability of the pairs $vu$ with $u\in A$ is equivalent to finding an induced tree through $A\cup\{r\}$ in $G$. The classical three-terminal case is polynomial by Chudnovsky and Seymour, while Derhy and Picouleau treat NP-completeness for an input-sized terminal set. [The three-in-a-tree problem](https://web.math.princeton.edu/~mchudnov/threeinatree.pdf), [Finding induced trees](https://doi.org/10.1016/j.dam.2009.02.009).

Here is a direct reduction that also ensures individual editability. From a 3-SAT formula, construct a graph with the following points and edges.

- For each variable make two candidates, one for each truth value. For each clause make one candidate per literal occurrence, representing a choice to witness that clause.
- Join the root $r$ to every candidate. Give each variable group and each clause group a terminal adjacent exactly to the candidates in that group.
- For every clause candidate add an edge to the variable candidate assigning its literal false. These are all the candidate-to-candidate edges.

An induced tree containing the root and all terminals must include at least one candidate of each group to connect its terminal. Two in the same group would give a cycle through that terminal and the root. Two inconsistent choices form a triangle with the root. Consequently such a tree selects an assignment and a true witness for every clause. Conversely those selections induce a tree, with the root joined to the selected candidates and each terminal hanging from its chosen candidate. Separately, every terminal lies on an induced two-edge path from the root through any one of its candidates. The corresponding requested hub pairs are therefore all individually editable, for both satisfiable and unsatisfiable formulas.

A trajectory contains at most one edit per pair because every edit creates a permanent equilateral triple containing the edited pair. It is a polynomial-size certificate, and a scan of the full table verifies each step. Thus the decision problem is NP-complete even on the displayed three-length instances with all requested pairs at one hub and individually editable.

The [checker](triangle_trees.py) enumerates moves by scanning complete symmetric length tables. It compares entire reachable state sets to independently enumerated induced trees on small graphs, and checks both forced path constructions, prescribed terminal projections, and satisfiable and unsatisfiable joint-editability examples.

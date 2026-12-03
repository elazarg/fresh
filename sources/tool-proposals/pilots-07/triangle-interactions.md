# A forced cascade of unique-witness edits

Under the [unique-witness rule](unique-witness-edits.md), the order of the first edit can determine whether a distant pair ever edits. For every $L\ge 3$, there is an instance with $L+O(\log L)$ points and only three lengths. One first move starts a forced sequence of $L-1$ further edits. Either other first move stops the sequence before it starts. The first and last edited pairs of the long sequence are disjoint.

## The choice and the path

Start with the five-point binary instance with length-1 pairs $01,03,04,12$. Identify $x_0=0$ and $x_1=2$, and add $x_2,\ldots,x_L$. The five-point instance has three possible first moves. Editing $02$ to 1 makes the five-point instance terminal in one move. Editing $03$ or $04$ to 2 instead forces one more edit of $01$ to 2 and leaves $02$ at length 2.

Write $e_i=x_ix_{i+1}$ for $0\le i<L$. Every pair $x_ix_{i+2}$ has length 1 throughout. Each $e_i$ for $i\ge 1$ starts at length 2. The construction below ensures the following properties.

- For $e_i$ with $i\ge 1$, its only possible witnesses are $x_{i-1}$ when $e_{i-1}$ has length 1, and $x_{i+2}$ when $i+2\le L$ and $e_{i+1}$ has length 1.
- The four original pairs incident to vertex 0 have exactly their standalone witnesses, except that $x_2$ witnesses $e_0$ after $e_1$ attains length 1. At that time $e_0$ already has length 1, so the extra witness cannot make it editable.
- Every other pair is frozen.

Before the first move no path edge outside the original instance can edit. After the first move $e_0\gets 1$, the length-1 consecutive edges always form an initial segment $e_0,\ldots,e_{j-1}$. The only legal move is $e_j\gets 1$. Later edges have no witnesses and earlier edges have either multiple witnesses or a witness reporting their existing length. This induction gives the exact first time of the last edit. Reaching $e_{L-1}\gets 1$ requires all $L$ edits, and there is only one schedule that reaches it. If the first choice is one of the other two gadget moves, $e_0$ never edits and the full trajectory terminates after its two local moves.

## Realizing the witness restrictions

Call the five gadget points and the added path points the original points. Let $H$ be the tree on those points consisting of the star centered at vertex 0 in the gadget and the attached path starting at vertex 2. Only edges of $H$ are allowed to edit. Call an original pair near if it belongs to the original five-point gadget or has index difference at most two along the path. These are exactly the pairs at tree distance at most two. Near pairs have the specified lengths 1 and 2. For every remaining original pair, use length 1 if its endpoints are on the same side of the bipartition of $H$ and a third length $3/2$ otherwise.

For an edge of $H$, an original observer with two far legs sees two different lengths because the endpoints of the edge lie on opposite sides. If exactly one leg is near, the tree distances must be 2 and 3. The far leg then has length $3/2$, which differs from the near leg's length. For a gadget edge of $H$, an outside observer can have two equal near legs only at $x_2$ for $e_0$, after $e_1$ attains length 1. For $e_i$ with $i\ge 1$, the only original observers with two near legs are $x_{i-1}$ and $x_{i+2}$ when those exist. Each has one skip leg of length 1 and one consecutive leg that agrees exactly when it has length 1. The original gadget's standalone edit table already has no edit on a pair outside its star. Keeping those pairs frozen therefore preserves the entire local edit table.

To freeze all pairs outside $H$, take several proper three-colorings of the tree using the three lengths. Require that for every pair outside $H$, at least one coloring assigns both endpoints the same color. Such a family of $O(\log L)$ colorings exists. To generate one random coloring, choose the root color uniformly, then each child color uniformly from the two different from its parent's. This is uniform on the proper three-colorings, so it has the same law rooted at any vertex. At distance $d$ in the tree the probability $p_d$ that the colors coincide satisfies $p_1=0$ and $p_{d+1}=(1-p_d)/2$. In particular $p_d\ge 1/4$ for every $d\ge 2$. For $q$ independent colorings and $N=L+4$ original points, the probability any required pair is missed is at most $\binom{N}{2}(3/4)^q$. Choose $q\ge 3$ large enough that this is less than 1.

Each coloring gives a bank of nine new guard points. All nine give an original point the distance prescribed by its color. Thus any original pair outside $H$ has at least nine agreeing guard witnesses, while each edge of $H$ has none. To freeze distances inside a bank, identify the nine points with $\mathbb F_3^2$ and assign lengths $1,2,3/2,3/2$ to the four directions of lines. The distance on a pair is the length of its line's direction. Each bank edge is in an equilateral triple along its line. An edge from a guard to an original point is also in an equilateral triple, using a second guard in the same bank in the direction corresponding to the prescribed distance. Give all edges between distinct banks the same length. Each such edge is frozen by any point of a third bank.

An edge in an equilateral triple cannot edit, as shown below, so these guards remain fixed. All off-diagonal lengths are in $[1,2]$, which gives the triangle inequality in every state. There are $L+4+9q=L+O(\log L)$ points.

## Which pairs can ever edit?

An edge of an equilateral triple can never be the first edge edited in that triple. It already has a witness reporting its current length, which either leaves it unchanged or rules out uniqueness. Every equilateral triple therefore persists. In particular an edited pair never edits again.

For a binary metric, asking that *every pair* be editable on *some* schedule puts a bound on the starting size. On six or more vertices there is an equilateral triple. At any vertex, among any five incident pairs three have the same length, and either that length occurs among their endpoints or those three endpoints form an equilateral triple in the other length. For four and five points, exact enumeration gives the following cases, up to vertex relabeling and simultaneous exchange of lengths. For two or three points there is no such start.

| Points | Length-1 graph at start | Terminal classes | Lengths of maximal trajectories |
|---|---|---|---|
| 4 | Four-vertex path | Single edge | 2 |
| 5 | Five-cycle | Triangle, or two-edge path plus a disjoint edge | 2 or 4 |

With a larger palette this all-pairs condition holds on arbitrarily large sets. For odd $n\ge 5$ not divisible by 3, put the points in $\mathbb Z/n\mathbb Z$ and assign different lengths in $[1,2]$ to different unoriented cyclic separations. The pair $i,j$ has the unique witness $k=(i+j)/2$. If its base had the same length as its two legs, writing the offsets from $k$ as $a$ and $-a$ gives $2a=\pm a$ in the cyclic group, contrary to $a\ne0$ and $3\nmid n$. Every pair is consequently editable on the initial move.

The [checker](triangle_interactions.py) evaluates the full distance tables of several cascade lengths, following every legal schedule, and enumerates the binary all-pairs condition on up to five points.

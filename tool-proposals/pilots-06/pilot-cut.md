# N04. Six terminals suffice

The answer is no. Take a unit four-cycle with vertices `A, B, C, D` in cyclic order. Attach two unit pendant edges at each of `A` and `C`, and one at each of `B` and `D`. The six marked vertices are their leaf endpoints `a1, a2, b, c1, c2, d`. Each letter denotes the cluster of terminals attached to that core vertex.

Every single demand costs one, and every two-demand matching costs two. For the upper bound, isolate one endpoint of each demand. For the lower bound, the only cuts of capacity one isolate a single leaf. The unit star on the same six terminals quotes these same prices.

## The three-demand prices

For a matching of three pairs, isolating one endpoint per pair costs three. If a cut of capacity at most two leaves the core together, it can put at most two leaves on the other side, so it cannot serve three pairs. If it splits the core, it crosses at least two cycle edges and thus crosses no pendant edge. All clusters then stay intact. A cut serving three pairs must split the six terminals three against three. With the cluster sizes `2, 1, 2, 1`, the only intact splits with these sizes are

- `AB | CD`, meaning `{a1, a2, b} | {c1, c2, d}`
- `AD | BC`, meaning `{a1, a2, d} | {b, c1, c2}`

Each has capacity two. Thus a three-demand matching costs two exactly when at least one of these two splits separates all its pairs, and costs three otherwise. In particular, any such matching containing a within-cluster pair costs three.

| Three-demand matching | Price | Intact split that serves it |
| --- | ---: | --- |
| `(b,c2), (a1,c1), (a2,d)` | 2 | `AB | CD` only |
| `(b,a2), (a1,c1), (c2,d)` | 2 | `AD | BC` only |

Exhaustive enumeration of the graph cuts gives the following counts.

| Matching size | Price 0 | Price 1 | Price 2 | Price 3 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 15 | 0 | 0 |
| 2 | 0 | 0 | 45 | 0 |
| 3 | 0 | 0 | 10 | 5 |

## Why no weighted tree can quote these prices

Suppose a tree with nonnegative edge weights matches all the prices above. Call an edge terminal-separating if deleting it leaves terminals in both components. Each such edge has weight at least one by the single-demand prices. If both components contain two or more terminals, the edge has weight at least two, since two disjoint cross-pairs form a matching.

A tree cut of capacity two serving a three-demand matching must contain a single terminal-separating edge, of weight two. Indeed, each served pair's path contains a cut edge, and that edge is terminal-separating. The budget permits at most two such edges. If there are two, each has weight one and has just one terminal on one side. Each then lies on the path of at most one demanded pair, which cannot account for all three pairs. With a single terminal-separating cut edge, all three pairs cross its split, so it has at least two terminals on each side and therefore weighs two.

The split of that weight-two edge must be three against three, and it must keep the clusters intact. If it separates two members of one cluster, use them as one pair and match the two remaining terminals on each side across the edge. The tree quotes at most two for this new matching, while the graph quotes three because of the within-cluster pair.

Apply this to the two displayed matchings. They force edges with splits `AB | CD` and `AD | BC`, respectively. Those splits cross: the four intersections of their sides are the four nonempty clusters. Two tree edges cannot give crossing splits. After deleting the first edge, the second edge lies in just one component, so the terminals in the other component lie entirely on one side of the second edge's split.

With at most five terminals every matching already has size at most two. The example is therefore minimal in terminal count, and the obstruction uses only one more demand than the proposed test.

# A 38-prism lock for the 60-mark trefoil host

The [60-mark host](knot_minimum.md) needs only **38 prisms** to force its designated cycle to be a trefoil up to mirror image. The disconnected signed instance has **516 marks**, down from 7,548. The existing [planar connection](connected-ports.md) with its [19-cube routing bound](routed-size.md) gives a connected instance with at most **4,772 marks**.

## Twelve-prism seed

Use the [six-cell prism](order-gadget-prisms.md) between triples indexed by `0,1,2` on distinct axes. The prism of permutation `p` requires `m(B) ≠ p(m(A))`, where `m` is the index of the middle coordinate label. Every ordered pair of triples below specifies one entire prism.

Take six pairwise disjoint private triples on their respective axes, numbered `0,1` on x, `2,3` on y, and `4,5` on z. On every cross-axis pair, from smaller number to larger, put the identity permutation except in the following cases. The permutation is listed as its images of `0,1,2`.

| Pair | Permutation |
|---|---|
| 1,4 | 021 |
| 1,5 | 120 |
| 2,5 | 210 |
| 3,4 | 102 |
| 3,5 | 021 |

Checking the 729 assignments gives exactly `(0,0,2,2,1,2)`. There is also a limited exact lower bound. On these same six slots, using at most one prism per pair, no graph with fewer than 12 edges has a unique full assignment. Complete any putative example to the full graph with permutations preserving its unique solution. By independently reindexing each triple, the edge permutations become identity on the tree `02,03,04,05,12`. The checker enumerates all remaining `6^7` choices and checks that deleting any single edge from any unique-solution completion destroys uniqueness. This lower bound applies to unique assignments on these slots. Smaller gadgets with other slots or that need only pin some labels are open here.

Add a third disjoint private triple on each axis by using the first two private triples on the next axis cyclically. Choose permutations that forbid respectively middle indices 1 and 2 on the new triple, making 0 its middle. This costs six prisms, so the full palette costs 18.

## Lock only the levels appearing in crossing data

On x and y the cycle's projection uses labels `1,2,3,4,5` in the intended order. Its only grid crossings are:

| Projected crossing | Horizontal height | Vertical height |
|---|---:|---:|
| (2,4) | 4 | 22 |
| (3,2) | 8 | 24 |
| (4,3) | 6 | 26 |

For the three z comparisons it suffices to order `4,6,8,22,24,26` up to reversal. Neither the order of the other z levels nor that of the auxiliary x and y levels enters the crossing diagram.

For each of these three lists, use a pin on each consecutive triple, with the first triple indexed by 0. The pin for triple number `i` uses private anchor number `i mod 3` of each of the other two axes. With public triple as source and private triple as target, the first permutation sends public index 0 to the known private middle, and the other sends index 2 to the known private middle. Thus public index 1 is the middle. Consecutive differences have the same sign by these middle tests, so the whole list is ordered up to reversal. This uses `2(3+3+4)=20` prisms.

The three axis reversals correspond to ambient reflections. After reflecting as needed, the projected grid and all three over/under comparisons are preserved. Vertical segments at the projected grid corners can be contracted in the knot diagram. Thus every legal placement contains the original knot type or its mirror regardless of any changes in auxiliary labels.

## Interface and collision checks

Private triples can be placed with their prescribed middles without changing any public coordinate. Start with any legal host realization with the three required public orders (either direction for each). Enclose all host coordinates and all private triples in one box, taking the private labels fresh on each axis. Place the two normal levels of each prism outside that box, above it along the normal axis. On a given normal axis use a disjoint interval for each prism. All its other coordinates lie inside the box. Slabs with different normal axes then do not meet, and the host and same-axis prisms have disjoint slabs as well.

The line counting requires a separate check. A prism line in a face direction has a fresh normal level among its two fixed levels. That level is used by no other prism or the host on that axis. Any two normal lines of prisms having the same normal axis can agree only if they have a common pair of in-plane coordinates. For two private-only edges, at least one axis uses disjoint triples. A private-only edge and a public-private edge use disjoint labels on the public axis. Two public-private edges using opposite roles also differ on each in-plane axis. Edges using the same roles and private anchor recur only at public indices differing by a nonzero multiple of 3, and their public triples are disjoint. A host line cannot agree with a prism's normal line because every prism uses at least one private in-plane level. These facts preserve the two marks per occupied line. Each prism is balanced and legal by the middle test, so the full separated witness is legal. The same labels and abstract matchings establish the constraints in every allowed placement, where the slabs need not stay separated.

For connectedness, arrange the host followed by the 38 prisms in a path of vertex sums, using the host's auxiliary port and nonadjacent lower-face ports in each internal prism as in the earlier construction. The entire upper face of each prism and the entire designated cycle survive. The upper face alone still tests the forbidden pair because its six preserved in-plane edges give the same row/column crossing. The joins preserve abstract planarity and have a legal witness by the routing construction. At at most 112 net additional marks per join, the total is `60+38×12+38×112=4,772`.

Run `python3 -B sources/tool-proposals/pilots-01/small-lock-check.py` from the repository root. It checks the full seed enumeration, locates the crossings directly from the host grid, then checks all occupied lines, signs and nonincident edge intersections of an exact 516-mark realization. The connected count uses the routing bound rather than generating its full coordinates.

# Euler tours, rolling cubes, and local moves

## Two-Ink Patchboard

**Object.** Build a panel of four-socket junctions linked by cables. There are red and blue routing masks over the same panel. Each mask pairs the four sockets at every junction, and when followed through the cables it must make one continuous loop through all cables. The two masks must use different pairings at every junction. A visitor can turn one junction on one mask at a time. The question is whether two already valid masks can jointly jam.

**Definition.** On a finite connected simple 4-regular graph, a transition setting chooses a perfect matching of the four incident half-edges at each vertex. The resulting alternating connections of edges and matched half-edges partition the edges into circuits. A state is an ordered pair of one-circuit settings differing at each vertex. A move changes one setting at one vertex and must lead to another state. A state is frozen if it has degree zero in the graph of legal moves.

**Specimen.** The five-station board is K₅. Its red tour is the cyclic word `0410213243` and its blue tour is `0421431032`. Every unordered pair of distinct stations occurs exactly once as a consecutive pair in each word. At every station the unique change avoiding the other mask splits the changed mask into two circuits. Direct enumeration gives 132 one-circuit settings and 12 ordered frozen states.

**Known neighbor.** Red and blue form a pair of compatible Euler tours. This is the established term for two tours that never use the same transition. Bouchet studied compatible tours via isotropic systems. The question here is when one local move can preserve compatibility and both tours. [Bouchet, *Compatible Euler Tours and Supplementary Eulerian Vectors*](https://doi.org/10.1006/eujc.1993.1054)

The one-mask theory uses Euler systems and interlacement. The extended Cohn–Lempel equality gives the number of circuits. Here the local inequality coupling two settings leads to a condition on a matrix and its inverse. [Traldi, Binary nullity, Euler circuits and interlace polynomials](https://arxiv.org/abs/0903.4405)

**Follow-up.** Allow at most one junction at a time at which both masks coincide, while preserving the one-circuit requirement and moves changing a single mask. Does that connect every pair of collision-free states on every connected 4-regular graph? On the sharp example, a first collision always allows the two colors to exchange pairings at that station. The issue is what that freedom buys after closing the collision.

### Exact frozen-state test

Fix one red Euler setting R. Choose a cyclic tour from R, and let A be its adjacency matrix over F₂ for the interlacement graph. Two vertices are interlaced if their two occurrences alternate around the tour. Then R has a frozen partner exactly when I+A is nonsingular and every vertex has even interlacement degree. The blue partner is unique whenever it exists.

At a station, order the four half-edges as incoming and outgoing at the first visit, then incoming and outgoing at the second visit. Call the three pairings R, T, and S in the order
`01|23`, `02|13`, `03|12`. A lone S connects the endpoints of each of the two arcs cut off by the two visits, giving two circuits. A lone T joins up those arcs in one circuit with one arc traversed backward. Thus a frozen partner must put T everywhere. Indeed, wherever it puts S, red can legally change to T.

Here is a direct nullity calculation. Give each resulting circuit one bit, equivalently color all edges so that pairs at each station have equal bits. At any station v the two differences between incoming and outgoing bits along the original tour are equal, since both differences sum to zero in F₂. Write that common bit as h_v. It is zero at the stations retaining R. Starting from one edge bit, the h_v determine every edge bit by walking along the red tour and adding h_v at each visit to v. The walk closes consistently because each station is visited twice. The difference between the two incoming bits at v is h_v plus the sum of h_w over stations w interlaced with v. A T pairing requires zero incoming difference, and an S pairing requires incoming difference h_v. Consequently the circuit-coloring space has dimension one plus the nullity of the principal submatrix of A on the changed stations with one added to the diagonal at every T station. Its dimension is also the number of circuits.

In particular, all T is a blue Euler setting exactly when M=I+A is nonsingular. A blue move at v would replace T with S, since red uses R there. Its modified matrix is M+e_v e_vᵀ, whose nullity is positive exactly when (M⁻¹)_{vv}=1. For a symmetric binary matrix N, one has xᵀNx=diag(N)ᵀx. Apply this first to M with argument M⁻¹x, then to M⁻¹. The result is diag(M⁻¹)=M⁻¹1. Thus every candidate blue move splits a circuit exactly when M⁻¹1=1, equivalent to A1=0. The red candidate moves all use S and split outright. This proves both directions.

### Simple 4-connected family

For n≥5 put the pairs (i,i−1) in order for i=0,…,n−1 and read the resulting word cyclically, with indices modulo n. Its successive letters trace the square of the n-cycle, with alternate steps along cyclic differences −1 and +2. Each edge of cyclic distance one or two occurs once. Deleting ≤3 vertices leaves at most one gap of two or more consecutive deleted vertices. The surviving vertices are connected in cyclic order across every gap of at most one. Hence the board is 4-connected.

Station i has occurrences at positions 2i and 2i+3 modulo 2n. Each of the two internal positions of its short arc holds one endpoint of a chord of a cyclic neighbor, giving interlacement graph Cₙ. All its degrees are two. The homogeneous equations for I+A are x_{i−1}+x_i+x_{i+1}=0, so every solution repeats with period dividing three. If 3∤n the circular solution is constant and the equations force zero. If 3 divides n there are nonzero solutions, for instance the repeated block 110. Thus every n≥5 with 3∤n gives a simple 4-connected frozen specimen. Connectivity of the supporting cables and local access to two one-loop choices on each individual mask can coexist with complete immobility of the coupled board.

## Cube Errand

**Object and definition.** Roll a cube with six individually marked faces along a floor plan of unit cells, without sliding or in-place rotations. Formally the floor plan is a finite connected subset F of the square lattice, with side-neighbor edges and a marked base cell. Each oriented edge acts on cube orientation by the corresponding rigid quarter-turn, and the reverse edge acts by its inverse. The loop group is the subgroup of cube rotations realized by walks starting and ending at the base.

**Specimen.** On the four cells of a unit square, go east, north, west, south. Write x,y,z for east, north, up. Use E(z)=x, E(x)=−z and N(z)=y, N(y)=−z. The return is N⁻¹E⁻¹NE, which sends (x,y,z) to (−z,x,−y). This rotation has order three. The square's cycle generates the graph's fundamental group, so its loop group is C₃.

**Structure.** The cube rotations act faithfully as S₄ on the four body diagonals. Each quarter-turn acts by a 4-cycle, while a closed grid walk has even length, so loop groups lie in A₄. A singleton realizes the trivial group. Two adjacent squares realize A₄ because the second unit loop, reached by an east step and then transported back, gives a 3-cycle on a different axis. The boundary lattice points of [0,2]×[0,3] induce a 10-cycle, and a lap brings the cube home with rotation N², giving C₂. Join the boundary point sets of [0,2]×[0,3] and [2,5]×[0,2]. The cycles share two edges and based at (2,0) return with N² and E², independent commuting half-turns. They generate the loop group V₄. The plan uses 17 cells. These examples realize all the subgroups of A₄ up to conjugacy.

**Known neighbor.** A voltage assignment on a graph gives precisely this way of lifting a path to a fiber, with the special feature here that the edge labels come from directions in the square lattice. [Gross and Tucker, Generating all graph coverings by permutation voltage assignments](https://doi.org/10.1016/0012-365X(77)90131-5)

**Follow-up.** Is 17 the smallest footprint with loop group V₄? Such a footprint must avoid a filled 2×2 square of cells because that square contributes an order-three element to the loop group at any base.

## Splice Tile

**Object and definition.** Fill a rectangular tray with straight bars cut to length two or three. The saw is allowed a single operation. Pick an axis-aligned rectangle made entirely of horizontal bars each spanning its width, then cut the same rectangle into vertical bars each spanning its height, or reverse the operation. Both side lengths are in {2,3}. The graph has one vertex per tiling of the tray and edges for these splices.

**Specimen.** On a tray two cells wide and three tall, three horizontal dominoes trade for two vertical trominoes. The following 6×6 specimen admits zero splices while using each of the four length-and-direction types.

```
aabbcc
dddeef
gghhif
jjjkil
mnnkol
mpppol
```

Each letter denotes one bar. Adjacent rows have disjoint sets of horizontal bar spans, including the last and first rows. Adjacent columns have disjoint sets of vertical bar spans, including the last and first columns. Every splice requires at least one pair of equal spans in adjacent rows or columns. Copying the square in both directions therefore yields a frozen tiling in every 6m×6n tray with m,n≥1. These trays also have all-domino tilings.

**Known neighbor.** Tiling flip graphs and the Conway–Lagarias approach to local tiling invariants. In the specimen the obstruction is a geometric constraint on equal spans. [Conway and Lagarias, Tiling with polyominoes and combinatorial group theory](https://doi.org/10.1016/0097-3165(90)90057-4)

**Follow-up.** Does some absolute r make the tiling graph of every 6m×6n tray connected when any replacement covering the same rectangle of side lengths ≤r is allowed? An obstruction would require a family whose local impasse survives much more than the four preferred uniform splices.

## Movable instruments

## Sliding Collocation Rack

A strip has movable weighted probe heads. Treat weights and sampling sites as jointly movable while exact polynomial response is fixed. For a specified d, a rack consists of n distinct points x_i in (0,1) and positive weights w_i with sum_i w_i x_i^j=1/(j+1) for 0≤j≤d. One move picks k whole probes and changes sites and weights while retaining all responses and leaving the other probes fixed. Racks are measures, so reindexing leaves the rack the same.

For d=2, the rack (sites 1/4 and 5/6 with weights 4/7 and 3/7) has the same responses 1,1/2,1/3 as its reflected rack. Both probes can trade in one move. No one-probe move changes the rack. More generally, the first possible k is floor((d+1)/2)+1. Below that threshold the difference of two chosen-probe measures is supported on at most 2k points and vanishes by Vandermonde invertibility. At the threshold every rack with n≥k admits local variation. A dependency of the derivative rows gives a polynomial of degree ≤d vanishing doubly at the k distinct nodes, impossible unless zero, and the implicit function theorem gives positive local dimension 2k−d−1.

**Wager.** For d≥1 and n≥floor((d+1)/2)+1, do moves at that first possible k connect the entire fixed-response space? The nearest neighbors are the truncated moment problem and Gaussian quadrature. The move lets one trade among exact formulas in a single moment fiber. [Blekherman et al., Optimization approaches to quadrature](https://arxiv.org/abs/1607.08404)

## The Traveling Actuator

A light panel has one removable actuator, and its placement is part of the state. On a finite simple graph take a state (p,x) with position p and Boolean register x. An action chooses a neighbor q, flips x_p, and moves the actuator to q, provided the two endpoint bits agree immediately after the flip. Equivalently, the chosen edge must have unequal bits before the move. On a triangle with pattern 010 and actuator at the first 0, a lap around the triangle flips all three bits and returns the actuator. A second lap restores the state. A line of three lights with alternating bits allows only the two forward steps.

In fact the panel admits a periodic orbit exactly when its graph has an odd cycle, and the shortest period is twice the odd girth. The bit under the actuator changes every step. Between consecutive visits to a vertex its register bit has changed once, on departure, so every return gap is an odd closed walk and contains an odd cycle. In a period every visited vertex has an even positive number of departures, hence has at least two return gaps. For sharpness use a shortest odd cycle, initialize the bits alternately along it starting at one endpoint of its closing edge, and run two laps. On bipartite graphs the same argument rules out any repeat of a vertex, so all action sequences have length at most |V|−1.

A bridge occurs in some periodic orbit exactly when each side of the bridge contains an odd cycle. To see necessity, observe that a crossing brings equal bits to the bridge's ends, requiring a return to the arrival vertex on its own side before the bridge can be crossed back. The first such return is an odd closed walk. For sufficiency choose one odd cycle on each side and a shortest path between the chosen cycles, hence meeting them only at its endpoints. Initialize alternating bits along the path. Traverse the path, lap the far cycle, traverse back, and lap the near cycle. Each lap flips its attachment bit and makes the next path traversal possible. After this shuttle all path bits are restored, and the other bits of the two cycles are flipped. On either odd cycle, complementing just the bits off its attachment reverses which direction of lap is possible. Repeat the shuttle with both laps reversed to return to the entire initial state.

**Wager.** For a specified bridge that can recur, is a shuttle of this form always a shortest period using that bridge, for some choice of odd cycles and their connecting path? The nearest neighbor is sequential Boolean dynamics, with a scheduler whose choice is both local and mobile. [Barrett et al., On sequential dynamical systems](https://digital.library.unt.edu/ark:/67531/metadc681182/m2/1/high_res_d/353451.pdf)

[Routing, period and moment checks](routing_check.py) · [Cube, tiling and bridge checks](specimen_check.py)

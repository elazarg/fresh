# Call 01 · What mathematics would you regret leaving unexplored?

These are the ten current proposals. Each author could revise or replace an earlier draft after the brief was opened to intrinsic mathematical interest. Submissions are reproduced as written apart from heading level and identifier. Results from review and follow-up appear in the [panel report](01-review.md).

| Slot | Proposal | Starting move |
|---|---|---|
| R01 | [Arithmetic with a single alibi](#r01) | Keep only outcomes of a necklace operation with exactly one rotational witness. |
| R02 | [The Circles a Word Can Become](#r02) | Cut repeated letters out of circular words and retain the sizes of all resulting circles. |
| R03 | [Can a mean forget its brackets?](#r03) | Duplicate every leaf of a tree that permits only integer averages, then try to rebracket. |
| R04 | [Pairing by a Moving Mirror](#r04) | Match stones about a mirror that moves as pairs are removed. |
| R05 | [The Gaps Between Gaps](#r05) | Read gaps as letters, recursively, and keep only the shape of the resulting tree. |
| R06 | [What Survives Incomparability?](#r06) | Use incomparable pairs of a poset as the elements of its successor. |
| R07 | [The Rank-Twin Eraser](#r07) | Delete a card together with its partner under the current position and rank orders. |
| R08 | [Forgetting in a Circle](#r08) | Erase distinctions by averaging blocks, then look at what a closed sequence of erasures does. |
| R09 | [Knots With No Shadows](#r09) | Make three signed projections vanish and ask what knots the connections can carry. |
| R10 | [When the waits become the alphabet](#r10) | Replace every cyclic letter by the wait until its next occurrence, then do it again. |

<a id="r01"></a>

## R01 · Arithmetic with a single alibi

Put two binary necklaces of the same length on top of each other. Hold one still, try every rotation of the other, and mark the places where their bits disagree. Read each result as a necklace in its own right, with no marked starting point. Keep a result only if exactly one rotation produced it. Count all rotation offsets, even when the moving necklace has a symmetry.

Try two five-bead necklaces with one black bead each. The aligned beads give the empty necklace once. The other four rotations give two kinds of pair, adjacent and separated, twice each. So two single beads multiply to the empty necklace alone. Now replace one of the inputs with an adjacent pair. The sole survivor has three black beads and two separated white beads.

The ordinary calculation behind this is convolution on binary strings, followed by grouping into rotation classes. The danger is that counting to one merely makes a familiar orbit algebra harder to read. But it also gives a peculiar question about three necklaces. Combine two, discard all ambiguous intermediate results, and then combine each survivor with the third. Can the possible final necklaces depend on which pair you start with? I do not know how much of the answer is already forced by symmetry.

<a id="r02"></a>

## R02 · The Circles a Word Can Become

Write a word on a circle, with each letter appearing twice. To erase a letter, cut just after both copies, exchange the two outgoing ends, and erase the copies. Keep even the circles that wind up empty. The same move can split one circle or join two.

Try `ABAB`. Erasing A leaves two circles, each with one B. Erasing B then joins them into a single empty circle. In `AABB`, erasing A gives an empty circle and a circle with both Bs. Erasing B splits the second circle, so you finish with three.

Imagine being handed a word you can see only through these surgeries. At each step you name a letter and learn the multiset of circle lengths, with no way to tell which circle is which. I want to find two genuinely different words that stay indistinguishable through every possible interrogation, even when you can start over and choose a new order. If such twins exist, can a small pair be sewn into larger words without exposing the substitution?

The cuts themselves are standard circuit-partition moves on a graph formed by identifying equal letters. The strongest objection is that the extra length readings may already be encoded in a familiar weighted circuit invariant. I don't know whether they erase enough information for twins to exist.

<a id="r03"></a>

## R03 · Can a mean forget its brackets?

Put integers on the leaves of a binary tree with unordered branches. Keep the tree only if the leaves below every node have an integer average. Try to change the bracketing by moving one pair of parentheses, from ((A B) C) to (A (B C)), where A, B, and C may themselves be trees. Every intermediate bracketing must pass the same test.

Try 1, 5, 7, and 11. Every pairing into two pairs works, since the entries are odd and the overall mean is 6. Each of the three resulting trees is stranded. A move would create a branch with three leaves, and every triple has a sum indivisible by 3.

Now replace each leaf with a pair of copies. The old averages survive, but a move can pull the copies apart. Does repeating this doubling eventually let any two bracketings of the original list meet? I do not know whether even the four-number seed eventually connects.

The moves are familiar tree rotations, and the integer-average condition simply forbids some subsets from appearing as branches. The question may therefore already belong to the theory of rotation graphs with forbidden branches. What I want to know is whether the arithmetic of copying leaves can erase an obstruction that every single rotation respects.

<a id="r04"></a>

## R04 · Pairing by a Moving Mirror

Put an even number of stones at distinct positions on a line. Set a mirror halfway between the two middle stones. Remove any pair that the mirror interchanges, then reset the mirror using the surviving stones. Record which stones were paired. The two middle stones always offer a legal move, so every play produces a perfect matching.

Try positions 0, 2, 3, 4, 6, 8, 11, 15. The mirror starts at 5. Remove 2 and 8 before removing 4 and 6, and the next pair is forced to be 3 and 11. Take 4 and 6 first, and the mirror moves to 5½. Now legal play can pair 3 with 8 and 2 with 11 instead. A pair can lose its chance because two entirely different stones vanished.

I want to know whether all the matchings of a given row can be reached from one another by changing the partners of just four stones at a time, with every intermediate matching still obtainable by legal play. The strongest reason to suspect familiar mathematics is that only removal of the middle pair can move the mirror. Perhaps all other moves can be reordered around those removals, giving a known family of matchings with its usual exchange moves. I do not know whether even four-stone exchanges suffice.

<a id="r05"></a>

## R05 · The Gaps Between Gaps

Write `abaacab` on a circle. Point to every `a`, then replace the circle by the numbers of unpointed places between successive fingers. You get `1, 0, 1, 1`. Now point to the `1`s, treating equal gap lengths as a new letter. You get `1, 0, 0`. Had you pointed to the `b`s first, you would have got `4, 1`, and either choice on that circle would lead to a single `1`.

Grow a tree by taking every choice, keeping separate branches even when they coincide. Stop each branch when every entry on its circle is equal. Erase the entries of every circle, leaving its size and its children. A branch can now tell you that the gaps were themselves spaced in a pattern, although the gap lengths have disappeared. I want to know how much order can survive these successive acts of forgetting. Can two arbitrarily long, aperiodic circles, each using three letters equally often, have identical trees even after we identify rotations, reflections, and renamings?

A cyclic gap list is a standard way to encode a set of marked positions. The whole tree may turn out to organize familiar statistics of these sets. I don't know whether the recursion can see anything beyond a short initial run of choices.

<a id="r06"></a>

## R06 · What Survives Incomparability?

Take a finite partially ordered set and replace its elements with its unordered pairs of incomparable elements. Put one pair below another if you can match their members so that each goes up or stays put. Now do it again. At every round, the relationships that failed to exist supply the next round’s objects.

Start with two separate chains, a < A and b < B. The four new objects are ab, Ab, aB, and AB, where ab means the pair {a, b}. They form a diamond. Its middle elements Ab and aB are the only incomparable pair, so the next round has one element and the round after that is empty. Three mutually incomparable points, by contrast, give three mutually incomparable pairs and repeat forever.

One round is a slice of a familiar construction. Order all two-element multisets by matching their entries upward, then keep only the incomparable pairs. Perhaps iteration is just a way of revealing symmetries inherited from that larger order. I don’t know whether a finite order can return to itself after several rounds while changing shape at every intermediate round. I would start by looking for such a cycle among orders assembled from short chains.

<a id="r07"></a>

## R07 · The Rank-Twin Eraser

Lay numbered cards in a row. To erase a card, count its position from the left and also erase the card with that rank among the remaining numbers, counted from smallest to largest. If the two cards coincide, erase just one. Close the gaps in both orders before the next move.

Try the row 2, 4, 1, 5, 3 and nominate cards 1 and 5 for erasure. Start with 1, in third position, and it takes 3 with it. Now 5 is third in both orders, so it goes alone, leaving 2 and 4. Start with 5 instead and it takes 4. Now 1 is second from the left and takes 2, leaving just 3. Both orders manage to erase both nominees. They disagree even on how many cards survive.

I want to find out which decks let you specify the nominees without specifying their order. Compare only runs in which every nominee survives long enough to be called. Must a deck with any disagreement already admit a disagreement between two nominees? The closest familiar object is a permutation being reduced to smaller patterns by deletion. The question is whether pairing cards by their changing ranks creates a new obstruction or just singles out a known class of permutations.

<a id="r08"></a>

## R08 · Forgetting in a Circle

Put three numbers on a triangle. To forget an edge is to replace its two numbers by their average. Start at (2, −1, −1), where the last two corners are already indistinguishable. Average the first and third corners, then the first and second, then the last two. The successive states are (½, −1, ½), (−¼, −¼, ½), and (−¼, ⅛, ⅛). We return to the original pattern of ties, but the outstanding corner has changed from a peak to a trough. The final state is exactly −⅛ times the initial state.

Now divide a larger set of corners into blocks and forget all distinctions within each block at once. Walk through a sequence of such partitions and finish where you started. The proposed object is the transformation left on the contrasts that the starting partition can see. With three or more starting blocks, can such a walk bring two independent contrasts back as a genuine rotation, up to a common loss of amplitude? Try it with six corners and three pairs.

Each averaging step is an orthogonal projection, so this may be familiar geometry of products of projections. The uncertainty is whether restricting the planes to those defined by equalities among coordinates leaves a distinctive geometry of its own.

<a id="r09"></a>

## R09 · Knots With No Shadows

Mark finitely many points of the integer lattice with plus and minus signs. Require each line parallel to a coordinate axis to contain either nothing or one point of each sign. Every coordinate projection then vanishes if you add the signs where points overlap. Now draw a straight segment between the two points on each occupied line. When segments only meet at marked endpoints, the invisible point cloud has produced a spatial graph.

Start with the eight corners of the unit cube, marking a corner plus when its coordinates sum to an even number. Make a second cube by reflecting the first through the origin and reversing every sign. Erase the two marks at the origin. Three pairs of short edges become three long edges through the origin. In this seed those edges cross. Move their endpoints along the coordinate axes and try to resolve the crossing while keeping every line balanced, adding marks if needed.

I want to know whether such a repair can force a knotted cycle, even when the point cloud has no smaller balanced subset. The strongest reason for skepticism is that signed arrays with zero line sums are sums of alternating boxes, by telescoping in each coordinate. That identity allows intermediate cancellations. I don't know whether the restriction on occupied lines gives those cancellations any topological force.

<a id="r10"></a>

## R10 · When the waits become the alphabet

Put a word on a circle. From each letter, count how many steps clockwise it takes to see that same letter again. A letter that appears once makes you walk all the way around. Replace each letter by its count, simultaneously. Now treat those counts as letters and do it again. Two positions can become the same letter because their waits are equal, even if they were waiting for different things.

Start with 0001. The first round gives 1124, the second gives 1344, and the third gives 4413. The last two words are half-turns of each other. Since the rule commutes with rotation, another round returns to 1344. On an unmarked circle this is a stationary pattern. Mark one position and the pattern moves past it.

I'd start with the question of whether there are arbitrarily long cycles after rotations are identified. I don't know whether the four-letter example hints at a general collapse to rotating patterns or merely shows what happens on very small circles. The strongest precedent is the first-return map for a rotation of a finite set. Each round uses precisely its return times. The question is whether feeding those times back as the next partition adds anything the theory of return maps already explains.

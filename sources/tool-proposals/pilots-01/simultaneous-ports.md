# The same cube chain works in every legal realization

Let a fixed signed axis-colored pattern have disjoint pairs of
selected ports. Assume no two selected vertices are adjacent and
the two signs in every pair are opposite. Replace each pair by
a chain of **28 cubes**, splicing consecutive cubes at opposite
corners and matching the three axes at every splice. This is one
fixed signed pattern. It has a legal realization extending the
unselected parts of **every** legal placement of the input
pattern, including placements whose port ray directions differ.

A cube in the chain has an entry corner and its opposite exit
corner. Taking the coordinate bit at the entry to be zero on each
axis gives a canonical identification with the axis-colored
Boolean cube, regardless of the coordinate orders in space.
The signs inside that cube are determined by its entry sign.
The entry must be opposite the old port sign, and the exit is
opposite the entry. Thus the same sign convention propagates
through the whole chain and is compatible with the opposite
sign at the final port. All levels at internal join corners
are fresh on their respective axes and shared only as prescribed
by that join. Two end boxes have no shared old line, since the
old selected ports are nonadjacent. Hence the geometry can vary
without changing the pattern of axis lines and signs.

## The adjustable parity

Apply the endpoint normalization in [connected-ports.md](connected-ports.md)
when necessary. Its inserted cube is attached at one corner
and presents the opposite corner as the new port. Hence it
counts as the first cube of the same axis-colored chain. With
the normalized ray products, use the nine-leg route of
[routed-size.md](routed-size.md) and assign one or two links
per leg. This uses at most nineteen cubes including normalization.
Its parity may depend on the realization.

To reverse its parity, replace one straight interior leg in the
principal direction $a$ by a narrow seven-leg detour. Call the
other axes $b,c$. Reflect the coordinate conventions for this
description so that the first link of the leg has displacement
signs $(+,+,+)$ on $a,b,c$. Move monotonically forward in $a$
and make one small excursion in each transverse coordinate,
using directions
$$
a^+,\,b^+,\,a^+,\,c^+,\,b^-,\,c^-,\,a^+.
$$
The middle forward $a$ segment runs at the displaced $b$
coordinate. The $c^+,b^-,c^-$ segments occupy the next $a$
plane. Then the last $a$ segment runs at the original
transverse coordinates. This is simple. The only segments
in each nontrivial constant-$a$ slice are the intended
consecutive excursion edges. Positive clearance to all
other nonincident segments of the old route and the placement
comes from making the excursion tend to zero and keeping
its bends away from the ends of the original leg. For several
routes, perform these choices in disjoint neighborhoods.

For a given principal axis, the subdivision join keeps its
displacement sign and flips the other two. The bend does the
same with respect to the incoming principal axis. In the
seven-leg detour the following explicit table realizes the
old entry and exit signs.

| Leg | Direction | Entry signs in order $a,b,c$ | Number of links |
|---:|:---:|:---:|---:|
| 1 | $a^+$ | $+++$ | 2 |
| 2 | $b^+$ | $+++$ | 2 |
| 3 | $a^+$ | $+++$ | 2 |
| 4 | $c^+$ | $+++$ | 1 |
| 5 | $b^-$ | $--+$ | 1 |
| 6 | $c^-$ | $+--$ | 2 |
| 7 | $a^+$ | $+--$ | 2 or 1 |

The last entry count is two when the desired exit signs are
$+++$, and one when they are $+--$. These are the only
possible old exits because the principal sign stays fixed
and the product of the three signs is conserved. Thus the
detour uses twelve links in place of one, or eleven links in
place of two. In both cases it changes total cube parity and
leaves all other sign assignments valid.

Use the detour exactly when the total, including normalization,
would be odd. At most eight other legs use two links each,
and the detour uses at most twelve. Including the optional
normalization yields a bound of twenty-nine before requiring
evenness, hence at most twenty-eight for the even total.
Add links in pairs to any straight leg to reach exactly
twenty-eight without changing its sign assignments. The
existing transverse perturbation works with these subdivisions:
the transverse bands can be chosen strictly increasing with
link index inside an arbitrarily small interval. The positive
principal lengths stay larger than all those small increments.
The links still use all axes, so the freshness argument on
constant-coordinate runs applies also to the detour.

The argument does not require a common clearance margin or
common coordinate values for different placements. It picks
them separately. Twenty-eight is a uniform sufficient count,
with no minimality claim.

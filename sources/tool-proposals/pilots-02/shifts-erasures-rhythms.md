# Blind spot-check of D07, D04 and D06

## D07

Keep for a bounded proof attempt. The conjecture survives exact enumeration of all fixed polyominoes through area ten, with translations eliminated but rotations and reflections retained. Counts by area are 1, 2, 6, 19, 63, 216, 760, 2725, 9910, 36446. Only the singleton is hole-free with both differences edge-connected. Background flood fill uses a one-cell padded bounding box. The result carries no larger-size implication.

A proof must use the coupling of the two shifts. A five-cell U with bottom row x=0,1,2 and top row x=0,2 is hole-free, yet its horizontal difference is connected. The two horizontal rows of that difference have x-sets {0,3} and {0,1,2,3}. Across any pair of successive nonempty original rows, a connected horizontal difference requires a common run endpoint: e.g., an x coordinate at which the occupation bits between x−1 and x flip in both rows. The column analogue holds for the vertical difference. These are necessary tests rather than a hole criterion.

## D04

The exact two-outcome family already follows by pumping the given seed. For any m≥2 take A^m BBCA(CB)^(m−1)C. The only legal first moves are the BCA and ACB around the isolated A. Deleting BCA leaves A^m(BC)^m, with the only legal move at the A-to-BC boundary repeatedly deleting an A and the first BC until empty. Deleting ACB leaves a word consisting of the prefix A^m BB and then only B/C letters. No triple has all three letters, so the length is 3m. The seed is m=2. Exact recursion checked m=2 through 15. The proposed large-gap target is resolved; scope would need a different question about the attainable-length sets to justify more time.

## D06

The measurement is a restricted 3-deck. The complete 3-deck reconstruction problem is classical, including sharp dependence on cyclic order and explicit failures. A counterexample to the unrestricted menu already follows from Keleti and Kolountzakis's Theorem 2.23 with p=2, q=3, r=2, d=3. In Z/36 the sets {0,1,3,4,12,15,19,22,24,27} and {0,3,4,7,12,15,22,24,25,27} match all third-order entries and are distinct even under the dihedral group, both checked directly. This is a decisive obstruction for unrestricted n and beat count. A menu-size problem could be posed on orders where the full 3-deck is injective, but the current universal version is false. [Keleti and Kolountzakis](https://combinatorialpress.com/article/ojac/vol1/keleti-kolountzakis_2006.pdf) · [Jaming and Kolountzakis](https://nyjm.albany.edu/j/2003/9-12.pdf).

Reproduce with `python3 -B sources/tool-proposals/pilots-02/shifts_erasures_rhythms.py`.

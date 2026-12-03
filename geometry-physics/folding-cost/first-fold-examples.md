# Six marks that must move before any can merge

Both examples need exactly four unrestricted folds and exactly five merge-only folds. Every four-fold solution starts with a fold that preserves all six distinct locations. Six is the smallest cardinality for which the two optima can differ.

The proposed centers for `{0,8,10,29,34,67}` are correct. The successive images are
`{3/2,7/2,45/2,49/2,65/2,69/2}`, `{9/2,13/2,29/2,33/2}`, `{4,6}`, and `{1}`.

A smaller example is `{0,1,2,4,8,17}`. Centers `13/2, 6, 5/2, 3/2` give
`{3/2,5/2,9/2,11/2,13/2,21/2}`, `{1/2,3/2,7/2,9/2}`, `{1,2}`, and `{1/2}`.

## Lower bound for arbitrary real centers

Two distinct locations collide precisely when their sum is twice the center. Every fiber of a fold has at most two locations, so two folds can collapse at most four locations. A four-point set `a<b<c<d` can become two locations in a single fold exactly when `a+d=b+c`. Indeed, both pairs must be reflected in the same center, so the outer pair and inner pair must have the same sum.

In both examples, the 15 original pair sums are distinct. Any merging first fold leaves five locations. If the second fold preserves all five, the last two folds cannot finish. If it merges, the certificate below shows that it leaves four locations that are not reflection-symmetric, so again two folds cannot finish. This excludes every strategy of at most four folds with a merging first fold, even with arbitrary real centers later. A nonmerging first fold followed by just two folds cannot finish either, since all six locations survive the first fold. A merge-only strategy of length at most five always exists by repeatedly folding at a pair midpoint.

For any set with at most five locations, the same midpoint strategy uses at most four folds. More precisely, for two or three points the capacity bound gives at least one or two folds, respectively, matching the corresponding midpoint upper bound. For four points, only a two-fold solution could improve on the three-fold midpoint upper bound, and a nonmerging step would leave capacity at most two. For five points, only a solution of three or fewer folds could improve on the four-fold midpoint upper bound, and a nonmerging step would leave capacity at most four. A singleton needs zero folds under either rule.

## Hand-checkable certificate

The first column groups twice the possible first centers. Each resulting five-point image is translated to start at zero. For each row, form the ten pair sums of the translated image. They are distinct, so each merging second fold leaves four points. To verify the last column using integers, for each of those sums `t` sort the distinct values of `|2x-t|` as `u<v<w<z`. The last column is half the least value of `|u+z-v-w|` over the ten sums. A positive entry excludes symmetry after every merging second fold.

### Diameter 17

| First pair sums | Translated image | Least imbalance |
|---|---|---:|
| 1, 2 | 0, 1, 3, 7, 16 | 3 |
| 3, 4 | 0, 1, 2, 6, 15 | 3 |
| 5 | 0, 1, 2, 5, 14 | 2 |
| 6 | 0, 1, 2, 4, 13 | 1 |
| 8 | 0, 2, 3, 4, 13 | 1 |
| 9 | 0, 2, 3, 4, 12 | 1 |
| 10 | 0, 2, 3, 4, 11 | 1 |
| 12 | 0, 2, 3, 4, 9 | 1 |
| 17, 18, 19, 21, 25 | 0, 4, 6, 7, 8 | 1 |

### Diameter 67

| First pair sums | Translated image | Least imbalance |
|---|---|---:|
| 8, 10 | 0, 2, 21, 26, 59 | 3 |
| 18 | 0, 8, 19, 24, 57 | 3 |
| 29 | 0, 2, 10, 15, 48 | 3 |
| 34 | 0, 2, 5, 10, 43 | 3 |
| 37 | 0, 2, 7, 10, 40 | 1 |
| 39 | 0, 2, 5, 10, 38 | 3 |
| 42 | 0, 3, 5, 13, 38 | 5 |
| 44 | 0, 5, 7, 15, 38 | 3 |
| 63 | 0, 19, 21, 29, 33 | 1 |
| 67 | 0, 4, 23, 25, 33 | 2 |
| 75, 77, 96, 101 | 0, 5, 24, 26, 34 | 1 |

Run the exact table check with `python3 -B geometry-physics/folding-cost/firstfold_check.py`.

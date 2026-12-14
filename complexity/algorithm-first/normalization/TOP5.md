# Algorithm first / normalization

1. Dividing each row by its third-smallest entry and each column by its minimum simulates any synchronous Boolean network of fan-in two, one pass per step. A d-bit network needs side length at most 9d and only five distinct entry values. [interior-periods.md](interior-periods.md)

2. Equal row and column ranks terminate on every positive square matrix. Unequal ranks can implement fixed-point-free permutations, so cycling can be forced by the rank choice. [Results and proofs](NOTES.md)

3. Even with bounded integer logarithms as input, deciding whether one designated entry ever exceeds another in its row is PSPACE-complete at fixed ranks (3,1) or (4,2). [Decision problem and proof](interior-periods.md)

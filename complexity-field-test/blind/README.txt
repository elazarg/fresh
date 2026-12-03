Held-out stream experiment

Each of the three families has 12 cases. One 256-bit seed from the operating
system supplied three independent pseudorandom streams, derived by SHA-256
with the family name. All cases were retained, including constant decisions
and repeated increments. Random budgets range from one through four.

The balance family has five labeled letters with independent integer pairs in
[-2,2]^2 and accepts a final pair of zero. The threshold family has four
labeled increments in [-3,3] and accepts a final sum at least q, where q is
drawn from [-6,6]. The bracket family uses ()[], plus an idle dot, and accepts
exactly the well-nested words of two types. All generators start in their
natural zero or empty state.

For each prefix word the oracle evaluates the terminal predicate from scratch
on its concatenation with every suffix word of exactly the required length.
It deduplicates these Boolean vectors, records how many are nonempty, whether
one vector is all zeros, and the total width. It uses no candidate prediction
formulas.

After disclosure, run "python3 replay.py" in this directory. It regenerates
the fixtures and the oracle outcomes, checks byte equality for both, and
verifies their digests together with the seed commitment and oracle script
digest. The seed digest applies to the 32 raw bytes represented in seed.hex.

The held-out cases are fresh draws within three chosen families. They test
exact predictions in these families. The family selection does not estimate
the proportion of all algorithms to which the theory applies.

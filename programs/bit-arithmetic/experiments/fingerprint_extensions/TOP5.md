# Fingerprint extensions

1. Sixteen input states suffice to check the 320-bit Ascon round core after verifying its degree and same-column products. The reference and optimized rounds agree, and the checked schedules extend that result to the unrolled permutations. [Proof and controls](README.md#ascon-round-equivalence)
2. For the full class of rotation-equivariant Boolean functions of bounded degree, one probe per rotation orbit of low-weight supports is sufficient and worst-case optimal. One 64-bit input word at degree two takes 34 probes. [Proof](README.md#rotation-equivariant-boolean-functions)
3. Exact width diagnosis with a one-bit suffix split recovered the first failing width and a checked witness for 528 of 2,195 width-sensitive synthesis candidates. The unsplit polynomial procedure covered eight. [Width results](corpora.json)
4. Per-bit guards proved 11 previously skipped Alive rewrites at every width. Every one fails at width one if its guards are removed. [Guard results](README.md#guarded-rewrites)
5. A two-row linear-basis certificate proves that two debiaser sources give equal probabilities to every keep/discard history. Recording the retained bit gives a shortest distinction after two observations. [Models, witness and probabilities](IMPLEMENTATION.md#running-the-tools)


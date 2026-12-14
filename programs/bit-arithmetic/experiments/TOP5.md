# Bit arithmetic / experiments

1. Sampling the certified light set fixes the polynomial lattice used for the degree tables. Testing dependence on low bits on a bounded grid still gives only upper bounds on how many functions have that dependence globally. [levels_certified.py](levels_certified.py)

2. A separate Boolean-polynomial fingerprint is optimal for rotation-equivariant functions. Sixteen probes certify the same-column quadratic core in two published Ascon round implementations. [Rotation results](fingerprint_extensions/README.md#rotation-equivariant-boolean-functions)

3. A one-bit suffix split diagnosed 520 additional width-sensitive candidates. Per-bit guards recovered 11 previously skipped Alive rules. [Fingerprint experiments](fingerprint_extensions/README.md)

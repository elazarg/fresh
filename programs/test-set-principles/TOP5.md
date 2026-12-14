# Test set principles

1. Unsigned saturating arithmetic is term-equivalent to a finite Łukasiewicz chain. A term-size-dependent width suffices to test validity at all widths, although every individual input can be essential when testing unrestricted terms at one fixed width. [Results and proofs](NOTES.md)

2. For the signed min/max/negation/absolute-value fragment, validity at two bits suffices at every width. Its proof mechanism differs from the interpolation used for polynomial bit arithmetic. [Results and proofs](NOTES.md)

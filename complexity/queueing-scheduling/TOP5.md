# Queueing scheduling

1. One size-oblivious causal policy preserves every finite positive service-time moment in the response time of a subcritical Poisson queue with a fixed pause penalty. It works even for integrable service laws with infinite variance. [depth-quantum.tex](scheduling/depth-quantum.tex)

2. With sizes known, an exact penalty threshold decides when nonpreemptive shortest-job-first minimizes mean response. This gives a criterion for when any interruption can help. [optimal-interruption-boundary.tex](scheduling/optimal-interruption-boundary.tex)

3. A finite packing program and a causal scheduler achieve the batch-model stability boundary. Persistent cache and hidden output lengths require different constraints, down to the timing of final-token release. [adaptive-capacity.tex](packing/adaptive-capacity.tex) · [Results and proofs](packing/cache/NOTES.md)

4. On the modeled Azure conversation trace, a feasible policy is within 3.46% of the oracle throughput upper bound. This bounds the headroom of any scheduling improvement under that timing model. [Results and proofs](packing/headroom/NOTES.md)

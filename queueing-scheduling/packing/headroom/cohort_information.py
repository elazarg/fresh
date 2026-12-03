"""Mutual information needed for a target expected miss count in a synchronized cohort."""
from itertools import combinations
from math import comb, exp, log, log2


def required_bits(n, m, k, misses):
    if not (0 <= m <= n and 0 <= k <= n and n > 0 and misses >= 0):
        raise ValueError("invalid cohort")
    target = m-misses
    if target <= m*k/n:
        return 0.0
    if target > min(m,k):
        return float("inf")
    jvals = range(max(0,k+m-n),min(m,k)+1)
    log_pi = [log(comb(k,j)*comb(n-k,m-j))-log(comb(n,m)) for j in jvals]
    if target == min(m,k):
        return -log_pi[-1]/log(2)

    def tilt(t):
        logs = [p+t*j for p,j in zip(log_pi,jvals)]
        offset = max(logs)
        weights = [exp(v-offset) for v in logs]
        return sum(j*w for j,w in zip(jvals,weights))/sum(weights), offset+log(sum(weights))

    lo,hi = 0.,1.
    while tilt(hi)[0]<target:
        hi *= 2
    for _ in range(80):
        mid = (lo+hi)/2
        if tilt(mid)[0]<target:
            lo=mid
        else:
            hi=mid
    return (hi*target-tilt(hi)[1])/log(2)


if __name__=="__main__":
    # Perfect identification at matched capacity recovers the source entropy.
    assert abs(required_bits(100,10,10,0)-log2(comb(100,10))) < 1e-10
    assert required_bits(100,10,90,1)==0
    assert required_bits(100,10,8,1)==float("inf")
    # Check the scalar formula against the full joint law, including its
    # two marginals, for a nontrivial tilted channel on every pair of sets.
    n,m,k = 7,3,2
    longs = list(map(set,combinations(range(n),m)))
    choices = list(map(set,combinations(range(n),k)))
    joint = [[exp(1.3*len(l&a)) for a in choices] for l in longs]
    joint = [[v/sum(row)/len(longs) for v in row] for row in joint]
    pj = list(map(sum,zip(*joint)))
    info = sum(v*log2(v*len(longs)/pj[j]) for row in joint for j,v in enumerate(row))
    misses = sum(v*len(l-choices[j]) for l,row in zip(longs,joint) for j,v in enumerate(row))
    assert abs(info-required_bits(n,m,k,misses)) < 1e-10
    for k in [10,20,40,60,90]:
        print(f"n=100 m=10 slots={k} expected_misses=1 bits={required_bits(100,10,k,1):.6f}")

"""Replay the input-distribution experiment. The original seed is stored alongside the results."""
from math import comb
from pathlib import Path
import json
import random
import sys

HERE = Path(__file__).resolve().parent
BELL = [1]
for n in range(12):
    BELL.append(sum(comb(n,i)*BELL[i] for i in range(n+1)))


def leaves(values):
    best = BELL[len(values)]
    for j in range(1,max(values).bit_length()):
        b = 1<<j
        low = [x % b for x in values]
        high = [x // b for x in values]
        if sum(low)>=b or sum(bool(a and c) for a,c in zip(low,high))>1:
            continue
        nl,nh = sum(map(bool,low)),sum(map(bool,high))
        if nl and nh:
            best = min(best,BELL[nl]+BELL[nh])
    return best


def run(seed):
    rng=random.Random(int(seed,16))
    counts={}
    for family in ('iid','banded'):
        distribution={}
        for _ in range(128):
            if family=='iid':
                values=[rng.randint(1,1023) for _ in range(12)]
            else:
                values=[rng.randint(1,10) for _ in range(6)]+[64*rng.randint(1,15) for _ in range(6)]
                rng.shuffle(values)
            n=leaves(values)
            distribution[str(n)]=distribution.get(str(n),0)+1
        counts[family]=distribution
    return {'seed_hex':seed,'best_partition_leaf_histograms':counts}


if __name__=='__main__':
    path=HERE/'split_coverage.json'
    if len(sys.argv)>1:
        with path.open('x') as f:
            json.dump(run(sys.argv[1]),f,indent=2)
            f.write('\n')
    saved=json.loads(path.read_text())
    assert saved==run(saved['seed_hex'])
    print(json.dumps(saved,indent=2))

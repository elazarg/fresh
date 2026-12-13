"""IS6-7. Finite lower bounds and explicit weight partitions for staged feedback."""
import json
from pathlib import Path
from itertools import accumulate
from math import isqrt


def tri(n):
    return n*(n+1)//2


def max_parts(slots):
    return (1+isqrt(1+8*slots))//2


def lower(d, B, waits, whole=False):
    """Minimize the necessary cost over all choices of m by binary search."""
    w = 1 << len(waits)
    loss = sum((w-(1<<j))*x for j,x in enumerate(waits))

    def possible(c):
        first = max(0,d+1-max_parts(c))
        last = min(d+1,c-sum(waits),(w*c-loss-tri(d))//(w-1))
        for m in range(first,last+1):
            z = d+1-m
            if tri(z-1) > c-m:
                continue
            saving = min(m,(w-1)*B) if whole else m
            saving = min(saving,(w-1)*B+min(sum(waits),c-m-tri(z-1)))
            for j,early in enumerate(accumulate(waits,initial=0)):
                branches = w >> j
                dup = sum((branches-(1<<max(0,i-j)))*x for i,x in enumerate(waits))
                h = max_parts(m+branches*(c-m)-dup)
                saving = min(saving,h-z+(w-branches)*B+early)
            if w*c-loss >= tri(d)+w*m-saving:
                return True
        return False

    lo, hi = -1,tri(d)
    while hi-lo>1:
        mid = (lo+hi)//2
        if possible(mid):
            hi = mid
        else:
            lo = mid
    return hi


def take(pool, n, target):
    # Choose tails plus a single interior weight. Target is an integer.
    pref = list(accumulate(pool,initial=0))
    n = max(1,min(n,len(pool)-1))
    while pref[n]>target and n>1:
        n -= 1
    while pref[-1]-pref[-1-n]<target and n<len(pool)-1:
        n += 1
    gap = len(pool)-n
    lo = 0
    while lo<n-1 and pref[lo+1]+pref[-1]-pref[gap+lo+1]>target:
        lo += 1
    hi = gap+lo+1
    fixed = pool[:lo]+pool[hi:]
    missing = target-sum(fixed)
    extra = min(pool[lo:hi],key=lambda x:abs(x-missing))
    return fixed+[extra], [x for x in pool[lo:hi] if x!=extra]


def plan(d,B,waits,whole=False,verbose=False):
    w = 1 << len(waits)
    default = isqrt(d*d//w)
    R = d-default
    # Integer cumulative targets. Use balanced counts when B is very large.
    prefix = [min(isqrt((i+1)*d*d//w)-default,
                  R-(w-1-i)*B if B*(w-1)<R else R*i//(w-1))
              for i in range(w)]
    n = [default]+[b-a for a,b in zip(prefix,prefix[1:])]
    assert sum(n)==d and min(n)>0
    zero = [0]+[min(B,k) for k in n[1:]]
    split = [0]*w
    owners = [0]*w
    # At depth j the first w/2^j leaves form the default subtree.
    for j in reversed(range(len(waits))):
        count = w >> j
        free = waits[j]
        if not whole:
            for i in range(1,count):
                a = min(free,n[i]-zero[i]-split[i])
                assert a>=0
                split[i] += a
                owners[i] += a
                free -= a
        owners[0] += free
        for i in range(count,w,count):
            owners[i] += waits[j]
    assert sum(owners)==sum(x<<j for j,x in enumerate(waits))
    leftover = tri(d)-sum(owners)-sum(zero)-sum(split)
    pool = list(range(1,d+1))
    groups = []
    for i in range(w-1):
        target = leftover//w+(i<leftover%w)+owners[i]+zero[i]+split[i]
        group,pool = take(pool,n[i],target)
        groups.append(group)
    groups.append(pool)
    assert sorted(x for group in groups for x in group)==list(range(1,d+1))
    # Spend splits only on weights >= 2. Any cancelled split leaves an
    # ordinary slot owned by that same leaf, usable in its own code.
    late = []
    for i,g in enumerate(groups):
        a = min(split[i],sum(x>1 for x in g))
        z = min(zero[i],len(g)-a)
        assert z<=B and owners[i]>=a
        late.append(sum(g)-a-z-owners[i])
    assert min(late)>=0
    if verbose:
        print('weights',groups,'zeros',zero,'splits',split,'early',owners)
    return d-len(groups[0])+sum(waits)+max(late), [len(g) for g in groups],late


def sweep():
    # All integral solutions of 3a+2b=600, where the arrivals are a, a+b.
    costs = []
    for a in range(0,201,2):
        b = (600-3*a)//2
        waits = (a,b)
        assert 3*a+2*b==600
        assert lower(600,1,waits,True)==plan(600,1,waits,True)[0]==45525
        lb = lower(600,1,waits)
        ub,n,t = plan(600,1,waits)
        assert lb==ub,(waits,lb,ub)
        costs.append(lb)
    assert costs[0]==45495 and costs[-1]==45476
    assert [(2*i,v) for i,v in enumerate(costs) if v==min(costs)]==[(118,45465)]
    return costs


if __name__ == '__main__':
    costs = sweep()
    page = Path(__file__).with_name("stages.html").read_text()
    assert json.loads(page.split("const costs=",1)[1].split(";",1)[0]) == costs
    print('IS7 exact schedules and chart points',len(costs),flush=True)
    for waits in [(200,0),(0,300)]:
        for whole in (False,True):
            lb = lower(600,1,waits,whole)
            ub,n,t = plan(600,1,waits,whole)
            print(waits,'whole only',whole,'bounds',lb,ub,'groups',n,'late',t)
    cases = worst = 0
    for d in (600,1000,2048):
        for k in range(1,6):
            for B in (1,4,17,d//10,d):
                for j in range(k+2):
                    waits = [d//k if j==k else d if i==j else 0 for i in range(k)]
                    lb = lower(d,B,waits)
                    ub,_,_ = plan(d,B,waits)
                    assert lb<=ub,(d,B,waits,lb,ub)
                    worst = max(worst,ub-lb)
                    cases += 1
    print('IS6 bound comparisons',cases,'max observed gap',worst)

"""Exact capacities for a late feedback bit, independent of the structural formula."""
from functools import cache


def tri(n):
    return n*(n+1)//2


def formula(d, labels, delay, split=True):
    best = tri(d)
    for m in range(d//2+1):
        for a in range(1+min(delay, max(0, m-labels)) if split else 1):
            t = max(delay, tri(d-m)+a, (tri(d)+delay-min(m, labels+a)+1)//2)
            best = min(best, m+t)
    return best


@cache
def options(size, labels, delay):
    # Each first pattern names a pair (instruction, archive). Repeated pairs
    # can be merged within a part. The all-zero first pattern has a fixed pair.
    vec = set()
    b = size.bit_length()
    for q in range(min(b, (2*labels-1).bit_length())+1):
        for a in range(min(labels-1, 2**q-1)+1):
            c = min(labels, 2**q-1-a)
            for z in range(min(delay, b)+1):
                for x in range(b-z+1):
                    for y in range(b-z+1 if c else 1):
                        ordinary = (a+1)*(2**(z+x)-1)+c*(2**(z+y)-1)
                        need = max(0, size-ordinary)
                        if need > a+c+1:
                            continue
                        for u in range(min(1, need)+1):
                            for v in range(max(0, need-u-c), min(a, need-u)+1):
                                vec.add((q,z,x,y,u,v,need-u-v))
    minimal = []
    for v in sorted(vec, key=sum):
        if not any(all(i<=j for i,j in zip(u,v)) for u in minimal):
            minimal.append(v)
    return minimal


def optimum(d, labels, delay):
    costs = {(0,0,0,0,0,0): 0}
    best = tri(d)
    for size in [2**i for i in reversed(range(d))]+[1]:
        nxt = {}
        for q,z,x,y,u,v,w in options(size,labels,delay):
            for (Z,X,Y,U,V,W), old in costs.items():
                if z+Z>delay or u+U>1 or v+V>=labels or w+W>labels:
                    continue
                if old+q+delay+max(x+X,y+Y)>=best:
                    continue
                key = z+Z,x+X,y+Y,u+U,v+V,w+W
                if old+q < nxt.get(key,best+1):
                    nxt[key]=old+q
        costs=nxt
    return min([best]+[q+delay+max(x,y) for (_,x,y,*_),q in costs.items()])


def witness():
    seen = set()
    for part, size in enumerate((16,8,4,2,1,1)):
        for vertex in range(size):
            hit = part == 0 or (part == 1 and vertex != 0)
            common = part == 1 and (vertex == 0 or vertex >= 4)
            if hit:
                rest = vertex if part == 0 else (vertex % 4) << 4
            else:
                rest = (0, 0, vertex+1, (vertex+1) << 3, 32, 0)[part]
            assert rest < 64 and (hit,common,rest) not in seen
            seen.add((hit,common,rest))
    assert len(seen) == 32
    assert formula(5,1,1) == 9 and formula(5,1,1,False) == 10


def comparisons():
    cases = 0
    for d in range(1, 36):
        for delay in range(2*d+1):
            for b in {1, 2, 4, 8, d}:
                actual = formula(d,b,delay)
                estimate = formula(d,b+delay,delay,False)
                assert estimate <= actual <= estimate+1
                cases += 1
    print('IS4 one-test comparison cases', cases)
    for b in (1,100):
        print('IS5 d=100, labels', b, 'immediate and delayed',
              formula(100,b,0), formula(100,b,25))


if __name__ == '__main__':
    witness()
    comparisons()
    count = 0
    for d in range(1,7):
        for labels in (1,2,4):
            for delay in range(tri(d)+1):
                val = optimum(d,labels,delay)
                assert val == formula(d,labels,delay), (d,labels,delay,val,formula(d,labels,delay))
                count += 1
        print('checked',d,count,flush=True)

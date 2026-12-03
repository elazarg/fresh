import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, itertools
from math import comb
import saturate as S
from gentest import gbinom, v2
N=5; d=5
pts = S.points(2,N)
tri = [(-1 - p[0] - p[1], p[0], p[1]) for p in pts]
# algebra span up to degree 5 from normalised minterm-binomial products
allones=(1<<len(pts))-1
basis={}
def add(mask, basis=basis):
    m0=mask
    while mask:
        low=mask&-mask
        if low in basis: mask^=basis[low]
        else: basis[low]=mask; return m0
    return None
def red(mask, basis=basis):
    while mask:
        low=mask&-mask
        if low in basis: mask^=basis[low]
        else: return mask
    return 0
gens={}
for tot in range(1,d+1):
    gens[tot]=[]
    for i in range(tot+1):
        for j in range(tot+1-i):
            k=tot-i-j
            vals=[gbinom(t[0],i)*gbinom(t[1],j)*gbinom(t[2],k) for t in tri]
            nu=min(v2(x) for x in vals)
            gens[tot].append(sum(1<<t for t,x in enumerate(vals) if (x>>nu)&1))
span={0:[allones]}; add(allones)
for tot in range(1,d+1):
    new=[]
    for e in range(1,tot+1):
        for g in gens[e]:
            for f in span[tot-e]:
                r=add(g&f)
                if r is not None: new.append(r)
    span[tot]=new
print("alg rank", len(basis))
# true Fil_5 via saturation value vectors
idx=S.multi_indices(2,d)
cols=[]; piv={}
for k,i in enumerate(idx):
    v=[comb(p[0],i[0])*comb(p[1],i[1]) for p in pts]
    while True:
        mask=sum(1<<t for t,x in enumerate(v) if x&1)
        used=[]; mm=mask
        while mm:
            low=mm&-mm
            if low in piv:
                pm,pj=piv[low]; mm^=pm; used.append(pj)
            else: break
        for j in used: v=[x+y for x,y in zip(v,cols[j])]
        if mm: piv[mm&-mm]=(mm,k); break
        v=[x//2 for x in v]
    cols.append(v)
for k,v in enumerate(cols):
    mask=sum(1<<t for t,x in enumerate(v) if x&1)
    r=red(mask)
    if r:
        print("missing from algebra: basis elt", idx[k])
        # describe r as a function of the colourings: list the colour strings (position 0 first) where r=1, first 4 positions
        ones=[t for t in range(len(pts)) if (r>>t)&1]
        strs=set()
        cols_iter=list(itertools.product(range(3),repeat=N))
        from collections import Counter
        cnt=Counter(''.join(map(str,cols_iter[t][:4])) for t in ones)
        print(len(ones), sorted(cnt.items()))
        add(mask)

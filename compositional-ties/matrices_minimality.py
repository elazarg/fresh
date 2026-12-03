"""k=3, all cost matrices with off-diagonal entries in 1..4: is the syntactic congruence exactly
equality of (tie set, relaxed slack)?  Counter keys: (symmetric, triangle inequality, classes==states)."""
import sys, itertools

from parsimony import analyse
from collections import Counter
cnt=Counter(); ex=[]
k=3
for ch in itertools.product(range(1,5), repeat=6):
    pos=[(i,j) for i in range(k) for j in range(k) if i!=j]
    c=[[0]*k for _ in range(k)]
    for (i,j),x in zip(pos,ch): c[i][j]=x
    r=analyse(c)
    eq = r['n_classes']==r['n_states']
    sym = all(c[i][j]==c[j][i] for i in range(k) for j in range(k))
    tri = all(c[i][j] <= c[i][l] + c[l][j] for i in range(k) for j in range(k) for l in range(k))
    cnt[(sym,tri,eq)]+=1
    if not eq and len(ex)<6: ex.append((c,r['n_states'],r['n_classes'],sym,tri))
print(cnt); print(ex)

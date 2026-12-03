from collections import deque
from functools import cache

def node(a,b):
    return tuple(sorted((a,b), key=repr))

@cache
def count_sum(t):
    if isinstance(t,int):
        return 1,t
    n,a=count_sum(t[0]); m,b=count_sum(t[1])
    return n+m,a+b

def valid(t):
    n,s=count_sum(t)
    return s%n==0

def neighbors(t):
    if isinstance(t,int):
        return
    for a,b in (t,t[::-1]):
        if isinstance(a,tuple):
            x,y=a
            for u,v in ((x,y),(y,x)):
                branch=node(v,b)
                if valid(branch):
                    yield node(u,branch)
        for r in neighbors(a):
            yield node(r,b)

def copy(t):
    if isinstance(t,int):
        return node(t,t)
    return node(*map(copy,t))

def walk(start,targets,limit=None):
    pred={start:None}
    queue=deque([start])
    while queue:
        a=queue.popleft()
        if all(t in pred for t in targets):
            answers=[]
            for t in targets:
                route=[t]
                while pred[route[-1]] is not None:
                    route.append(pred[route[-1]])
                answers.append(route[::-1])
            return len(pred),answers
        if limit and len(pred)>=limit:
            return len(pred),None
        for b in neighbors(a):
            if b not in pred:
                pred[b]=a
                queue.append(b)
    return len(pred),None

if __name__=='__main__':
    ts=[node(node(1,a),node(b,c)) for a,b,c in [(5,7,11),(7,5,11),(11,5,7)]]
    for k in range(3):
        n,paths=walk(ts[0],ts[1:],limit=100000)
        print(k,n, None if paths is None else [len(r)-1 for r in paths],flush=True)
        if paths is not None:
            for path in paths:
                print(path)
            break
        ts=list(map(copy,ts))

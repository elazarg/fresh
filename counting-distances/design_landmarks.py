"""Verify witness dynamics on three finite projective-plane incidence graphs."""

from collections import deque
from itertools import product

for q in (2, 3, 5):
    triples = [x for x in product(range(q), repeat=3)
               if next((a for a in x if a), 0) == 1]
    v = len(triples)
    assert v == q*q+q+1
    vertices = range(2*v)
    graph = [[] for _ in vertices]
    for i, x in enumerate(triples):
        for j, h in enumerate(triples, v):
            if sum(a*b for a, b in zip(x,h)) % q == 0:
                graph[i].append(j)
                graph[j].append(i)

    def shortest(start):
        distance = {start: 0}
        queue = deque([start])
        while queue:
            x = queue.popleft()
            for y in graph[x]:
                if y not in distance:
                    distance[y] = distance[x]+1
                    queue.append(y)
        return [distance[y] for y in vertices]

    def witness(d):
        return [[sum(a != b for a,b in zip(u,w)) for w in d] for u in d]

    def expected(level):
        return [[0 if i == j else level if i//v == j//v else 2*v
                 for j in vertices] for i in vertices]

    first = witness([shortest(i) for i in vertices])
    assert first == expected(2*(q+1))
    second = witness(first)
    assert second == expected(2)
    assert witness(second) == second
    print(f'PG(2,{q}): {2*v} vertices, fractional budget {v}/{q+1} -> {v}')

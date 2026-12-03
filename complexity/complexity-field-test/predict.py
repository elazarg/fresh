"""Structural forecasts. Run before exposing the independently generated blind targets."""
import json
from bisect import bisect_left
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sums(steps, n):
    current = {(0,) * len(steps[0])}
    for _ in range(n):
        current = {tuple(x+y for x, y in zip(a,b)) for a in current for b in steps}
    return current


def cross(a,b,p):
    return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])


def convex_lattice(points):
    if len(points) == 1:
        return points
    if len(next(iter(points))) == 1:
        return {(i,) for i in range(min(points)[0], max(points)[0]+1)}
    vertices = sorted(points)
    def half(sequence):
        hull = []
        for p in sequence:
            while len(hull)>=2 and cross(hull[-2],hull[-1],p)<=0:
                hull.pop()
            hull.append(p)
        return hull
    polygon = half(vertices)[:-1]+half(reversed(vertices))[:-1]
    ranges = [range(min(col),max(col)+1) for col in zip(*vertices)]
    return {p for p in product(*ranges) if all(cross(a,b,p)>=0 for a,b in zip(polygon,polygon[1:]+polygon[:1]))}


def prediction(case, convex=False):
    t,h = case['t'],case['h']
    if case['family']=='brackets':
        return 2**(min(t,h)+1)-1, True
    steps=case['increments']
    if case['family']=='threshold':
        steps=[(s,) for s in steps]
    a,b = sums(steps,t),sums(steps,h)
    if convex:
        a,b=convex_lattice(a),convex_lattice(b)
    if case['family']=='balance':
        inverse={tuple(-x for x in point) for point in b}
        return len(a & inverse),bool(a-inverse)
    ordered=sorted(p[0] for p in b)
    indices={bisect_left(ordered,case['q']-p[0]) for p in a}
    return len(indices-{len(ordered)}),len(ordered) in indices


def main():
    cases=json.loads((HERE/'blind/fixtures.json').read_text())
    predictions=[]
    for case in cases:
        live,dead=prediction(case)
        row={'id':case['id'],'nonempty':live,'empty':int(dead),'width':live+int(dead)}
        if case['family']!='brackets':
            other_live,other_dead=prediction(case,convex=True)
            row['convex_width']=other_live+int(other_dead)
        else:
            row['histogram_suffices']=case['t']==1
        predictions.append(row)
    print(json.dumps(predictions,indent=2))


if __name__=='__main__':
    main()

"""Check two fixed predictions against edge deletion and whole-bag transfer oracles."""
from collections import defaultdict, deque
from functools import reduce
from itertools import combinations, combinations_with_replacement, product
from math import comb
from operator import xor
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def minimum_deletions(edges):
    for deleted in range(len(edges)+1):
        for kept in combinations(edges, len(edges)-deleted):
            if all(u != v for u,v in kept) and len(set(kept)) == len(kept):
                return deleted


def raw_graph_widths(n, length):
    arcs = tuple(combinations_with_replacement(range(n),2))
    terminal = {c: minimum_deletions(c) for c in combinations_with_replacement(arcs, length)}
    widths = [len(set(terminal.values()))]
    for t in reversed(range(length)):
        classes = {}
        layer = {}
        for c in combinations_with_replacement(arcs,t):
            key = tuple(terminal[tuple(sorted(c+(a,)))] for a in arcs)
            layer[c] = classes.setdefault(key,len(classes))
        widths.append(len(classes))
        terminal = layer
    return widths[::-1]


def transfer_outputs(values):
    """Search the labeled bag configurations; transfers into empty bags are included."""
    start = tuple(values)
    todo = deque([start])
    seen = {start}
    answers = set()
    while todo:
        state = todo.popleft()
        answers.add(reduce(xor,state,0))
        for i,x in enumerate(state):
            if not x:
                continue
            for j in range(len(state)):
                if i==j:
                    continue
                next_state = list(state)
                next_state[i] = 0
                next_state[j] += x
                key=tuple(next_state)
                if key not in seen:
                    seen.add(key)
                    todo.append(key)
    return answers


def partitions(labels):
    if not labels:
        yield ()
        return
    head,*rest = labels
    for blocks in partitions(rest):
        yield ((head,),)+blocks
        for i,block in enumerate(blocks):
            yield blocks[:i]+((head,)+block,)+blocks[i+1:]


def projections(parts, shared):
    labeled = [i for i,w in enumerate(parts) if w]
    ans = defaultdict(set)
    for blocks in partitions(labeled):
        restriction = frozenset(frozenset(shared.intersection(b)) for b in blocks if shared.intersection(b))
        sums = [sum(parts[i] for i in b) for b in blocks]
        ans[restriction].add(reduce(xor,sums,0))
    return ans


def conditional_factor(values, boundary):
    low = [a % boundary for a in values]
    high = [a // boundary for a in values]
    assert sum(low)<boundary
    shared = {i for i in range(len(values)) if low[i] and high[i]}
    left = projections(low,shared)
    right = projections(high,shared)
    assert left.keys()==right.keys()
    exact = {u+boundary*v for p in left for u in left[p] for v in right[p]}
    naive = {u+boundary*v for u in set.union(*left.values()) for v in set.union(*right.values())}
    return exact,naive,len(shared)


def main():
    samples = json.loads((HERE/'samples.json').read_text())
    for task in samples:
        if task['id'] not in {'abc390_d','abc393_c'}:
            continue
        for s in task['samples']:
            data = list(map(int,s['input'].split()))
            if task['id']=='abc390_d':
                result = len(transfer_outputs(data[1:]))
            else:
                edges=[tuple(sorted(e)) for e in zip(data[2::2],data[3::2])]
                result=minimum_deletions(edges)
            assert result==int(s['output'])
    cuts = 0
    for n in range(1,5):
        u = comb(n,2)
        for length in range(7):
            for t,w in enumerate(raw_graph_widths(n,length)):
                expected = sum(comb(u,i) for i in range(min(t,u)+1)) if t<length else min(t,u)+1
                assert w==expected,(n,length,t,w,expected)
                cuts += 1
    inputs = tested_cuts = shared_cases = naive_errors = 0
    for n in range(2,5):
        for values in combinations_with_replacement(range(1,9),n):
            outputs = transfer_outputs(values)
            singleton = all(not (x & y) for x,y in combinations(values,2))
            assert (len(outputs)==1)==singleton
            inputs += 1
            for b in (2,4,8):
                if sum(a%b for a in values)>=b or not any(a%b for a in values) or not any(a//b for a in values):
                    continue
                exact,naive,shared = conditional_factor(values,b)
                assert exact==outputs
                assert shared>1 or naive==exact
                tested_cuts+=1
                shared_cases+=shared>=2
                naive_errors+=naive!=exact
    exact,naive,_=conditional_factor([5,5],4)
    assert exact=={0,10} and naive=={0,2,8,10}
    print(f"Make it Simple: {cuts} cut widths by raw backward minimization and literal edge deletion")
    print(f"Stone XOR: {inputs} input multisets by labeled transfer search, {tested_cuts} usable bit cuts")
    print(f"{shared_cases} cuts with multiple shared items; naive multiplication overcounted at {naive_errors} cuts")
    print("All six official sample cases for these two tasks passed.")


if __name__=='__main__':
    main()

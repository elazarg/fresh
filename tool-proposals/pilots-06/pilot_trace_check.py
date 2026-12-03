from itertools import combinations


def matrix(d, entries):
    return tuple(tuple(entries.get((r,c),0) for c in range(d)) for r in range(d))


def multiply(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b))
                 for row in a)


def trace_product(mats, d):
    state = matrix(d,{(i,i):1 for i in range(d)})
    for a in mats:
        state = multiply(state,a)
    return sum(state[i][i] for i in range(d))


def verify(first, second):
    d, n = len(first[0]), len(first)
    for k in range(n+1):
        for subword in combinations(range(n),k):
            a = trace_product((first[i] for i in subword),d)
            b = trace_product((second[i] for i in subword),d)
            assert (a!=b) == (k==n)
    return a,b


for d in range(2,7):
    x = matrix(d,{(i,i+1):1 for i in range(d-1)})
    delta = matrix(d,{(d-2,0):1,(d-1,1):-1})
    y = matrix(d,{(d-1,0):1})
    tail = [x]*(d-2) + [y] + [x]*(d-1)
    assert verify([delta]+tail,[matrix(d,{})]+tail) == (-1,0)
a = matrix(3,{(i,i):i+1 for i in range(3)})
b = matrix(3,{(i,(i+1)%3):1 for i in range(3)})
word = [a,a,b,a,b,b]
print('Verified all prescribed subwords; dimension-three full traces:',
      verify(word,[tuple(zip(*factor)) for factor in word]))

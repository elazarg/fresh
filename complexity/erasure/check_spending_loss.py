"""ER184. Exhaust all partitions of eight inputs and check the dyadic schedules."""
from collections import defaultdict
from math import log2


def entropy(x):
    return 0 if x == 0 or x == 1 else -x*log2(x)-(1-x)*log2(1-x)


def partitions(n, a=(0,)):
    if len(a) == n:
        yield a
        return
    for i in range(2+max(a)):
        yield from partitions(n,a+(i,))


def saving(n, state, include_z):
    mass = defaultdict(dict)
    for u, cell in enumerate(state):
        if include_z:
            mass[cell,0][u] = 3*n-2*u
            mass[cell,1][u] = n+2*u
        else:
            mass[cell][u] = 4*n
    total = 0
    for law in mass.values():
        weight = sum(law.values())
        for j in range(1,n):
            odd = sum(v for u,v in law.items() if (u & j).bit_count() % 2)
            total += weight*(1-entropy(odd/weight))
    gain = total/(4*n*n*(n-1))
    assert gain <= 2*(len(mass)-1)/(n-1)+1e-12
    return gain


def approximation(n, state):
    cells = defaultdict(list)
    for u,x in enumerate(state):
        cells[x].append(0.25+u/(2*n))
    loss = sum(len(c)*entropy(sum(c)/len(c))-sum(map(entropy,c))
               for c in cells.values())/n
    assert loss+1e-12 >= (1/len(cells)**2-1/n**2)/24
    return loss


def budgets():
    eps = 1e-4
    for b in range(4,50):
        n = 1 << (3*b)
        for i in range(b+6,3*b+1):
            m = 1 << i
            l = 1
            while l < 1+2*n/(eps*m*m):
                l *= 2
            assert l <= m and 2/m**2 <= eps*(l-1)/n+1e-20
    for n in (8,16,32,64):
        for i in range(n.bit_length()):
            m = 1 << i
            high = [u*m//n for u in range(n)]
            assert approximation(n,high) <= 2/m**2
            assert abs(saving(n,high,False)-(m-1)/(n-1)) < 1e-10
            assert saving(n,high,True)+1e-12 >= (m-1)/(n-1)


if __name__ == "__main__":
    count = 0
    for state in partitions(8):
        approximation(8,state)
        for include_z in (False,True):
            saving(8,state,include_z)
        count += 1
    assert count == 4140
    budgets()
    print("Probability loss and parity gains on all 4140 partitions, dyadic schedules through L=2^49 passed")

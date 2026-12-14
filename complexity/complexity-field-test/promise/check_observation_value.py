"""TM39–43. Exact small-state tests and a many-frequency construction."""
from itertools import product
from fractions import Fraction as F


def reachable(schedule):
    # Truth tables (in lexicographic input order) of reachable deterministic
    # programs, retaining all possible state numberings.
    rows = {(0,)}
    old = 1
    for w in schedule:
        rows = {tuple(rule[2*x+b] for x in row for b in (0,1))
                for row in rows for rule in product(range(w), repeat=2*old)}
        old = w
    return rows


def monotone(row):
    return all(row[i] <= row[i|j] for i in range(len(row))
               for j in (1,2,4,8) if j < len(row))


def coins():
    for schedule in ((2,2,2,2),(1,3,2),(2,3,2),(3,2,2),(3,3,2)):
        tables = reachable(schedule)
        ordered = [row for row in tables if monotone(row)]
        n = len(schedule)
        scores = {}
        for num in (1,2,3,4,6,8):
            # Head probabilities (8 +/- num)/16.
            mass = [(8+num)**i.bit_count()*(8-num)**(n-i.bit_count())
                    for i in range(2**n)]
            diff = [x-y for x,y in zip(mass,reversed(mass))]
            def score(row):
                return sum(a*b for a,b in zip(diff,row))
            best = max(map(score,tables))
            assert best == max(map(score,ordered))
            scores[num] = best
        for x, y in product(scores, repeat=2):
            if x <= y:
                assert scores[y] <= ((2*y+x-1)//x)*scores[x]
    print("TM40: monotone optima for 30 coin and width schedules")


def exact_two():
    # All deterministic, clocked, two-state policies on length 3, with
    # two actions (action-dependent transition at every state).
    samples = [(F(i,4),F(j,4)) for i in range(5) for j in range(i)]
    for first, second in product(samples, repeat=2):
        menu = (first,second)
        d = max((p-q)/(min(p+q,2-p-q)+F(1,3)) for p,q in menu)
        options = {(0,0),(1,1),*menu,*((1-p,1-q) for p,q in menu)}
        states = {(F(0),F(0))}
        for i in range(1,4):
            states = {((1-x)*a+x*c,(1-y)*b+y*e)
                      for x,y in states for (a,b),(c,e) in product(options,repeat=2)}
            assert max(abs(x-y) for x,y in states) <= d*(2+F(i,3))
        # Use the winning event with the smaller denominator. Set the
        # threshold midway between the two adjusted payoffs.
        p,q = max(menu,key=lambda pair:(pair[0]-pair[1])/
                  (min(sum(pair),2-sum(pair))+F(1,3)))
        if p+q > 1:
            p,q = 1-q,1-p  # complement and swap the labels
        c = ((1-d)*p+(1+d)*q)/2
        for x,b in ((p,1),(q,-1)):
            mean = F(0)
            for i in range(1,4):
                mean = (1-(x+c)/2)*mean+b*(x-c)/2
                assert mean >= i*d/24
    print("TM39: 100 menus, all deterministic two-state policies and overwrite rules")


def mixture():
    # Two plus items supply opposite useful actions. Their balanced
    # mixture is least favorable. The minus item never triggers.
    for r in (1,2,4,8,16):
        for eps in (F(1,8), F(1,2), F(1)):
            p = eps/2
            d = p/(p+F(1,r))
            c = (1-d)*p/2
            for x,b in ((p,1),(0,-1)):
                mean = F(0)
                for _ in range(r):
                    mean = (1-(x+c)/2)*mean+b*(x-c)/2
                assert mean >= d/8
            for i in range(21):
                probs = (eps*i/20,eps*(20-i)/20)
                assert max(u/(u+F(1,r)) for u in probs) >= d
    print("TM39: mixed hard items and mixed actions")


def partitions():
    # Each event of the original table is available in the partition menu.
    for L in range(1,7):
        rho = F(1,4**(L+1))
        rows = []
        for i in range(1,L+1):
            p,t = F(1,4**i), F(1,2**(L+1-i))
            assert p*t*t == rho
            rows.extend([(p/2,p*t/2),(p/2,-p*t/2)])
        rows.append((1-sum(x for x,_ in rows),F(0)))
        for atom in product((0,1), repeat=len(rows)):
            m = sum(x for bit,(x,_) in zip(atom,rows) if bit)
            v = sum(y for bit,(_,y) in zip(atom,rows) if bit)
            assert v*v <= 8*m*rho
        if L < 3:
            for k in (2,3):
                maps = set(product(range(k),repeat=len(rows)))
                assert {tuple(j for j in f) for f in maps} == {
                    tuple(g[j] for j in f) for f in maps for g in product(range(k),repeat=k)}
    print("TM42–43: partition closure and all cells through 13 replies")


if __name__ == "__main__":
    exact_two()
    mixture()
    coins()
    partitions()

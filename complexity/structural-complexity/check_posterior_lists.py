"""DT132–134. Exact rational checks for correlated inputs and overlapping lists."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod


def laws(prior, y, valid, reveal):
    # Base experiment on two signs, splitting signs with the same value
    # across distinct inputs. Weights include overlapping valid addresses.
    alphabet = (0, 1, 2) if reveal else (0, 1)
    def prob(a, b):
        if reveal:
            return F(7, 16) if b == 2 else F(9*(a == b), 16)
        return F(1 if a != b else 7, 8)
    for obs in product(alphabet, repeat=2):
        mass = [p*prod(prob(a,b) for a,b in zip(word, obs)) for p,word in zip(prior,y)]
        total = sum(mass)
        if not total:
            continue
        weights = [sum(p/len(v) for p,v in zip(mass, valid) if i in v)/total
                   for i in range(3)]
        yield total, weights, mass


def lists():
    rng = Random(1291)
    y = list(product((0,1),repeat=2))*2
    costs = [1,2,5]
    for _ in range(120):
        prior = [rng.randrange(1,11) for _ in y]
        prior = [F(x,sum(prior)) for x in prior]
        valid = [{i for i in range(3) if rng.randrange(2)} for _ in y]
        valid[0] = {0,1}
        x, u = [list(laws(prior, y, valid, bit)) for bit in (False,True)]
        t = b = 0
        for tot, a, _ in x:
            chosen = {i for i in range(3) if rng.randrange(2)} or {0}
            t += tot*sum(costs[i] for i in chosen)
            b += tot*sum(a[i] for i in chosen)
        thresholds = [b*h/(2*t) for h in costs]
        v = success = 0
        for i, tau in enumerate(thresholds):
            def score(law):
                return sum(tot*w[i]**2/(w[i]+tau) for tot,w,_ in law)
            assert score(u) >= score(x)
        for tot, w, mass in u:
            include = [a/(a+tau) for a,tau in zip(w,thresholds)]
            v += tot*sum(p*h for p,h in zip(include,costs))
            success += sum(p*(1-prod(1-include[i] for i in s)) for p,s in zip(mass,valid))
        assert success >= b/2 and v <= 2*t/b
    print("DT132: 120 nonuniform priors, weighted overlapping checks")


def masks():
    # For any stopping rule on the preview the error is bounded by
    # the mean absolute fluctuation. Check every preview-success event.
    for k in range(1,5):
        J = list(product((0,1),repeat=k))
        p = F(9,16)
        def law(v, r):
            return r**sum(v)*(1-r)**(k-sum(v))
        for final in J:
            weight = sum(law(a,p)*F(3,7)**(sum(final)-sum(a))*F(4,7)**(k-sum(final))
                         for a in J if all(x <= y for x,y in zip(a,final)))
            assert weight == law(final,F(3,4))
        # Work with integer numerators throughout the event enumeration.
        probs = [9**sum(v)*7**(k-sum(v)) for v in J]
        terms = [v*(16*sum(a)-9*k) for a,v in zip(J,probs)]
        for mask in range(1 << len(J)):
            deviation = sum(t for i,t in enumerate(terms) if mask >> i & 1)
            assert deviation**2 <= 16**(2*k)*63*k
    print("DT133: mask extension and all early-success events through k=4")


if __name__ == "__main__":
    lists()
    masks()

"""TM10: check fixed-tree routing from convex mixtures with exact arithmetic."""
from fractions import Fraction as F
from check_repetition import code, apply, normalize


def check():
    count = 0
    for w in range(2, 9):
        eta = F(1, 16)
        mu = normalize([20*w]+list(range(1, w)))
        for j in range(1, w):
            def make(x):
                row = [8*w-x]+[10]*(w-1)
                row[j] += x
                return [normalize(row)]+[normalize([1]*w)]*(w-1)

            left, right = make(-2), make(2)
            home, tree = code(mu, left, eta)
            homes, edges = code(mu, right, eta)
            # Use the common tree. Some examples cross dyadic boundaries
            # and are handled by the lower of the two scales.
            assert home == homes
            assert {e[:3] for e in tree} == {e[:3] for e in edges}
            for weight in (F(1, 3), F(1, 2), F(2, 3)):
                mixture = [[(1-weight)*a+weight*b for a, b in zip(u, v)]
                           for u, v in zip(left, right)]
                z = [row[:] for row in mixture]
                start = apply(mu, mixture)
                goal = apply(mu, make(4*weight-2+F(1, 100*w)))
                assert start != goal
                dist = lambda a, b, cut: sum(b[k]-a[k] for k in cut)
                for x in (left, right):
                    assert abs(goal[j]-apply(mu, x)[j]) > eta*mu[0]*x[0][j]
                norm = 0
                for i, dest, cut, s, _ in tree:
                    scale = min(s, next(e[3] for e in edges if e[:3] == (i, dest, cut)))
                    assert scale <= mu[i]*mixture[i][dest]
                    net = dist(start, goal, cut)
                    norm += (net/scale)**2
                    amount = (net if dest in cut else -net)/mu[i]
                    z[i][dest] += amount
                    z[i][home[i]] -= amount
                assert norm <= (eta/w)**2
                assert apply(mu, z) == goal
                for orig, row in zip(mixture, z):
                    assert sum(row) == 1
                    assert all(abs(a-b) <= eta*a for a, b in zip(orig, row))
                count += 1
    print("TM10:", count, "exact mixture replacements outside individual tolerances")


if __name__ == "__main__":
    check()

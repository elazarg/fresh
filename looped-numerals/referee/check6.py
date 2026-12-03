from ref import S, ord2
# x = 33 + 2^x ; y = 2*2^x ; z = 2*2^y
s = S([33, 0, 0], [{0: 1}, {0: 2}, {1: 2}])
print("blocks", s.blocks(), "st", s.st)
for n in (2520, 5040, 27720, 55440, 720720, 1441440):
    Y = s.Y(n, mersenne=True)
    print("n =", n, " Y_x == Y_z mod 2^n-1:", Y[0] == Y[2], "  Y_x mod n =", s.Y(n)[0])
for m in range(2, 200):
    Y = s.Y(m)
    if Y[0] != Y[2]:
        print("first separating modulus", m, Y[0], Y[2], "ord_47(2) =", ord2(47)); break
n = 2520 * 23
Y = s.Y(n, mersenne=True)
print("n = 2520*23: separated:", Y[0] != Y[2])
# smaller variant: search tiny systems (3 nodes, small constants) for the same phenomenon
import itertools
cnt = 0
ex = []
for c0 in range(0, 40):
    for k1 in (1, 2):
        for k2 in (1, 2):
            for c1 in (0, 1):
                t = S([c0, c1, 0], [{0: 1}, {0: k1}, {1: k2}])
                blk = t.blocks()
                for a, b in itertools.combinations(range(3), 2):
                    if blk[a] != blk[b] and all(t.Y(n, mersenne=True)[a] == t.Y(n, mersenne=True)[b] for n in (2520, 5040, 27720, 55440)):
                        cnt += 1; ex.append((c0, c1, k1, k2, a, b))
print(cnt, ex[:10])
# T looks like 16 modulo 65520 and like 65536 modulo 2^16 (2^60-1)
T = S([0], [{0: 1}])
print("T mod 65520 =", T.res(65520)[0], "; T mod 2^16*(2^60-1) == 65536:", T.res(2**16 * (2**60 - 1))[0] == 65536)

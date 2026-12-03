"""Small extra checks: 6.3 at p=3 for c=k=3 to high power; Y = 2^(33+Y) phenomenon; decorations non-unique example."""
from ref import S
s = S([3], [{0: 3}])
for p in (3, 19, 163):
    print("c=k=3: N mod p^20 == 0 for p =", p, ":", s.res(p ** 20)[0] == 0)
print("c=k=3: N mod 5, 7, 11 =", [s.res(p)[0] for p in (5, 7, 11)])
# quotient a=b=T of a={a,b}, b={a}: T's elements {T}
q = S([0], [{0: 1}])
ab = S([0, 0], [{0: 1, 1: 1}, {0: 1}])
print("a,b blocks:", ab.blocks(), " (injective decoration exists; the quotient x={x} gives the second decoration a=b=T)")

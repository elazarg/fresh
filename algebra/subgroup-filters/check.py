from fractions import Fraction as F
from math import prod

q = F(1, 4)
r = b = F(1, 2)
normalizer = prod((1-r*q**k)/(1-r*b*q**k) for k in range(32))
coeffs = [normalizer * prod((1-b*q**i)/(1-q**(i+1)) for i in range(32))]
for k in range(1, 32):
    coeffs.append(coeffs[-1]*b*(1-q**k/b)/(1-q**k))
weights = [normalizer]
for j in range(1, 8):
    weights.append(weights[-1]*r*(1-b*q**(j-1))/(1-q**j))
for j, weight in enumerate(weights):
    expansion = sum(c*(r*q**k)**j for k,c in enumerate(coeffs))
    assert abs(weight - expansion) < F(1,10**8)
assert abs(1 - sum(c/(1-r*q**k) for k,c in enumerate(coeffs))) < F(1,10**8)

tails = [F(7,4)*F(1,4)**j-F(3,4)*F(1,8)**j for j in range(8)]
assert tails[1] == F(11,32)
out = F(1)
for j in range(7):
    ratio = tails[j+1]/tails[j]
    inverse = 1/ratio
    lower_index = inverse.numerator//inverse.denominator
    right, left = F(1,lower_index), F(1,lower_index+1)
    weight = (ratio-left)/(right-left)
    out *= weight*right+(1-weight)*left
    assert out == tails[j+1]
print("Jackson parallel weights and randomized index checks passed.")

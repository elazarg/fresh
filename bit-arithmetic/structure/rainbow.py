"""Exact check of the identities used in NOTES.md section 5 (pure integer arithmetic, no basis):
   u = e_2/2, w = e_3/8, s = e_3 (e_2 + 2)/64 in the minterms m_0 = -1-a-b, m_1 = a, m_2 = b.
     u mod 2  = [c_0 != c_1]
     w mod 2  = rho(c_0,c_1,c_2)            (rainbow: three different colours)
     s mod 2  = rho(c_0,c_1,c_2) + rho(c_1,c_2,c_3)
   so rho o shift = s - w mod 2 has degree <= 5 < 2*3.
Checked on all points with 9 digits."""
from core import all_points, to_string
bad = 0
for (a, b) in all_points(2, 9):
    m = (-1 - a - b, a, b)
    e2 = m[0] * m[1] + m[0] * m[2] + m[1] * m[2]
    e3 = m[0] * m[1] * m[2]
    assert e2 % 2 == 0 and e3 % 8 == 0 and (e3 * (e2 + 2)) % 64 == 0
    c = to_string((a, b), 9)
    rho = lambda i: len({c[i], c[i + 1], c[i + 2]}) == 3
    bad += ((e2 // 2) & 1) != (c[0] != c[1])
    bad += ((e3 // 8) & 1) != rho(0)
    bad += ((e3 * (e2 + 2) // 64) & 1) != (rho(0) ^ rho(1))
print("violations:", bad)

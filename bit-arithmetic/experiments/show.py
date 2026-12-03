import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys
import saturate as S
import sympy as sp
from fractions import Fraction
a,b=sp.symbols('a b')
m,d,N = 2,int(sys.argv[1]),int(sys.argv[2])
idx,exps,coefs = S.saturate(m,d,N)
m0 = -1-a-b
for k,(i,e,co) in enumerate(zip(idx,exps,coefs)):
    if e==0: continue
    P = sum(sp.Rational(c.numerator,c.denominator)*sp.binomial(a,idx[kk][0]).expand(func=True)*sp.binomial(b,idx[kk][1]).expand(func=True) for kk,c in co.items())
    P = sp.factor(sp.expand(P))
    print(i,e,P)

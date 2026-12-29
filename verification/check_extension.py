from fractions import Fraction
from math import comb,factorial
for L in (2,8,64,101):
    atom=[Fraction(comb(L,j)*factorial(j)*factorial(L-j),factorial(L+1)) for j in range(L+1)]
    assert set(atom)=={Fraction(1,L+1)}
    fresh=Fraction(comb(L,L//2),2**L)
    assert fresh>max(atom)
    print('steps, common and fresh peak',L,float(max(atom)),float(fresh))
for n in range(1,10):
    for r in range(1,5):
        for e in (4,16,64):
            side=2*r*n*e
            assert Fraction(side-2*n,side)**r>=1-Fraction(1,e)

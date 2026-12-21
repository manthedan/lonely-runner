from fractions import Fraction as F
from math import comb, factorial


def check(ok):
    if not ok:
        raise ValueError("certificate mismatch")


def curve(t, d):
    return 1 + sum((-2)**j * max(F(0), t-(j-1)*d)**j / factorial(j)
                   for j in range(1, 2+t//d))


for d, end, bound in [(F(21,100), F(1), F(1,2000)),
                      (F(3,10), F(11,20), F(1,50))]:
    vals = [curve(d*i,d) for i in range(1,1+end//d)] + [curve(end,d)]
    check(min(vals) > bound)
    print("mesh", *vals)
check(curve(F(11,20),F(3,10)) == F(1,40))

for k in range(4, 31):
    q = F(2,k)
    for h in range(1,k+2):
        p = [F(1)]
        survival = [F(1)]
        residual = []
        for i in range(1,k+1):
            p.append(p[-1]-q*p[max(0,i-h)])
            check(p[i] == 1+sum((-q)**j*comb(i-(h-1)*(j-1),j)
                                 for j in range(1,2+(i-1)//h)))
            residual.append(F(i%5-2,100))
            survival.append(survival[-1]-q*survival[max(0,i-h)]+residual[-1])
            check(survival[i] == p[i]+sum(r*p[max(0,i-j-h)]
                                          for j,r in enumerate(residual)))
print("delay and impulse identities OK")

for s in range(4,21):
    m = 2**(s*s)
    k = 5*s*m
    check(F(1,2*m-2) >= F(2*s,k))
    check(2*3**(3*s) < k)
    check(2*3**(2*s) < k//2)
    lower = F(5*s*comb(m,3),comb(k,3))*(F((k+1)**3,6*m*k+1)-1)
    check(lower > F(1,30))
    check((F(2,k)*(k//20)**2/(2*3**(3*s)) > 1) == (s >= 6))
print("packing certificates OK")

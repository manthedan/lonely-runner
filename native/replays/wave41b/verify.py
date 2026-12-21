from fractions import Fraction as F
from math import comb, factorial, perm
from itertools import combinations, product


def check(test):
    if not test:
        raise ValueError("certificate failed")


def cubic(j):
    return (j-1)*(j-4)*(3*j-13)


def minor(j):
    return -F((j-1)*(j-3)*(j-4), 12)


for j in range(16):
    check(cubic(j) == 3*perm(j,3)-19*perm(j,2)+52*j-52)
    check(cubic(j) >= 8*(j not in (1,4))-60*(j == 0))
    check(minor(j) <= (j == 0))
    check(sum(F(w*perm(x,j),3) for x,w in [(1,2),(4,1)]) == 2**j if j <= 3 else True)
check(minor(3) == 0 and F((3-1)*(3-2),2) > 0)
for a,b,c in product(range(10),repeat=3):
    d = abs(a-b)
    check(2*((a+c not in (1,4))+(b+c not in (1,4))) >= d*(3-d)
          >= 2*(a+b)-perm(a,2)-perm(b,2)-4*a*b)

# Polynomial identities in s of degree at most three: four points suffice.
for k in range(4,101):
    s = F(1,k)
    masses = [(s-4*s*s)/3,(2-4*s+8*s*s)/3,(8*s-8*s*s)/3,(1-5*s+4*s*s)/3]
    check(min(masses) >= 0)
    for j in range(4):
        check(sum(w*perm(x,j) for x,w in zip((0,1,3,4),masses)) == perm(k,j)*(2*s)**j)
    for n in (k,k+1):
        q = F(2,n)
        u = F(1,n)
        check(k*q*(1-q) > F(1,3))
        t = 3*perm(k,3)*q**3-19*perm(k,2)*q**2+52*k*q-52
        check(t == (4*s+48*s*s if n == k else u*(-20+112*u-144*u*u)))
check(-20+F(112,5)-F(144,25)<0 and 112>F(288,5))
e = F(2*181,180*400)
margin = F(4,3)-31*e-24*(F(801,800)**3*F(31,30)-1)
check(margin-F(4,64)-F(48,64**2)>F(60,300))
check(margin-F(4,8)-F(48,8**2)<0)
check(F(7,8)**16>F(1,10) and 20/F(2,25)**2==3125)
check(F(3125,16)+F(1,2)<200 and F(16**2,2)==128)
check((sum(F(1,factorial(i)) for i in range(6))+F(7,6*720))**3<21)
check(F(3,20)*F(21,32)**2<F(1,4) and F(4,3)*F(21,32)<1)
for n in range(2,10):
    rho = F(1,100*32**n)
    m = 12*n+1
    check((m+1)*rho<=F(1,4) and (1+rho)**(m+1)<=F(4,3))
    check(F(n**(m+1),factorial(m+1))<=F(1,4**(12*n)))
    for j in range(1,m+1):
        check((1+rho)**j*(1+(1+2*j)*rho)-1<=5*(j+1)*rho)
    for j in range(m+3):
        check(sum((-1)**i*comb(j,i) for i in range(m+1)) <= (j==0))


def miss(v,t,x):
    return all(x < a*t % 1 < 1-x for a in v)


for k in (4,5,8,64):
    n = k if k==64 else k+1
    base = 400*n+1
    check(miss([base**i for i in range(k)],F(1,2),F(1,n)))
    check(miss(range(k,2*k),F(1,3*k),F(1,k)))
    check(not miss(range(1,k+1),F(1,k+1),F(1,k+1)))
# Exact time integration checks Jensen and variance for iid samples.
for start in (1,6):
    pop = range(start,start+6)
    x = F(1,5)
    cuts = sorted({F(0),F(1)} | {(i+y)/v for v in pop for i in range(v) for y in (x,1-x)})
    cells = [(b-a,{v for v in pop if miss([v],(a+b)/2,x)}) for a,b in zip(cuts,cuts[1:])]
    mean = sum(w*F(len(g),6)**3 for w,g in cells)
    second = sum(w*z*F(len(g&h),6)**3 for w,g in cells for z,h in cells)
    vals = [sum(w for w,g in cells if set(v)<=g) for v in product(pop,repeat=3)]
    check(mean==sum(vals)/216 and second==sum(v*v for v in vals)/216)
    check(mean >= (1-2*x)**3 and second>=mean**2)
    check(sum(sum(w for w,g in cells if set(v)<=g) for v in combinations(pop,3))/20 >= (1-3*x)**3)
print("Wave 41B exact certificates passed")

from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
native = here.parents[1]
if not (native / "oracle.py").is_file():
    native = here.parent / "repo_ref" / "native"
sys.path.insert(0, str(native))
from oracle import exact_p_N


def check(ok):
    if not ok:
        raise ValueError("certificate failed")


def powers(p, n):
    # Find a quotient in which X cycles through every nonzero vector.
    for c in product(range(p), repeat=n):
        if not c[0] or len({pow((-1)**n*c[0],i,p) for i in range(p-1)})!=p-1:
            continue
        x = (1,) + (0,) * (n - 1)
        seen = {}
        while x not in seen and any(x):
            seen[x] = len(seen)
            x = tuple((b - x[-1]*a) % p for a, b in zip(c, (0,) + x[:-1]))
        if len(seen) == p**n - 1 and x in seen:
            return seen
    raise ValueError("primitive polynomial")


def family(p, f, degree):
    q = p**f
    logs = powers(p, f*degree)
    def add(x, y):
        return tuple((a+b) % p for a,b in zip(x,y))
    one, theta = list(logs)[:2]
    field = [(0,)*len(one)] + list(logs)[::(len(logs)//(q-1))]
    if degree == 2:
        return sorted(1+logs[add(theta,x)] for x in field)
    m = q*q+q+1
    # projectivize the span of 1 and theta
    return sorted([1]+[1+logs[add(theta,x)] % m for x in field])


from collections import Counter
from math import gcd

def test(name,a,m=None):
    k=len(a)
    ds=[x-y for x in a for y in a if x!=y]
    check(len(set(ds))==len(ds)==k*(k-1))
    if m:
        D=m//k
        B=sorted((v-1)%m+1 for v in a)
        gaps=[y-x for x,y in zip(B,B[1:]+[B[0]+m])]
        good=sum(max(0,g-D) for g in gaps)
        check(2*good>=k*k//4 and k*(D+1)>m)
        check(good==sum(all((v+j-1)%m+1>D for v in B) for j in range(m)))
        check(len({d%m for d in ds}-{0})==len(ds))
    best,t=F(0),F(0)
    for d in sorted({x+y for x in a for y in a}):
        for j in range(1,d//2+1):
            z=d
            for v in a:
                r=v*j%d
                z=min(z,r,d-r)
                if z*best.denominator<=best.numerator*d:
                    break
            else:
                best,t=F(z,d),F(j,d)
    p=exact_p_N(a,k+1)
    check(best==min(abs(v*t-round(v*t)) for v in a)>F(1,k+1) and p>0)
    print(name,k,best,t,p)
    if name=='Singer':
        def hist(A):
            return dict(sorted(Counter(sum(min(r*x%m,-r*x%m)*(k+1)<=m for x in A)
                for r in range(m) if gcd(r,m)==1).items()))
        print(hist(a),hist([(v-2)%m+1 for v in a]))
        return best,p,hist(a)
    return best,p,None

for p,f in [(2,1),(3,1),(2,2),(5,1),(7,1),(2,3),(3,2),(11,1),(13,1),(2,4),(17,1),(19,1),(23,1),(5,2),(3,3),(29,1),(31,1),(2,5)]:
    q=p**f
    test('Singer',family(p,f,3),q*q+q+1)
    test('Bose',family(p,f,2),q*q-1)
    if f==1 and p>=3:
        g=next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
        test('Ruzsa',[x for x in range(1,p*(p-1)+1) if x%p==pow(g,x,p)],p*(p-1))
a=[1]
for k in range(2,26):
    d={x-y for x in a for y in a}
    a.append(next(x for x in range(a[-1]+1,10000) if all(x-y not in d for y in a)))
    if k in (6,10,15,20,25):
        test('greedy',a)

bad=[6,8,9,14,26,30]
check(sorted((v-7)%31 for v in bad)==family(5,1,3))
check(test('Singer',bad,31)==(F(3,10),F(425,3822),{1:12,2:18}))
check(sum(all(min(v*r%31,-v*r%31)*7>31 for v in family(5,1,3))
          for r in range(1,31))==6)
from math import factorial
eps=F(1,10**90)
err=F(1,10**10)
a=F(1,10**5)
tail=F(1,2*10**10*a)
upper=F(10001,10000)
check(2*32*100**5*(11*10**10)**5*3*10**7*eps < err)
check(100//50+6==8 and 5*9+2<100//2 and 800*1000+1<10**6)
for r in range(1,6):
    check(1+3*r<20)
    check((1+a)**r*(1+err)<upper*(1-r*tail))
    check((1-a)**r*(1-err)-r*tail*upper>F(9999,10000))
check(sum(F((-2)**j,factorial(j)) for j in range(6))-F(8,10000)>F(1,25))
print("Wave 43D exact checks passed")

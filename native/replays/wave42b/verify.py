from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
native = here.parents[1]
if not (native / "oracle.py").is_file():
    native = here.parent / "repo_ref" / "native"
sys.path.insert(0, str(native))
from oracle import exact_L


def check(ok):
    if not ok:
        raise ValueError("certificate failed")


def powers(p, n):
    # Find a quotient in which X cycles through every nonzero vector.
    for c in product(range(p), repeat=n):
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


def test(name, a, m=None):
    k = len(a)
    diffs = [x-y for x in a for y in a if x != y]
    check(len(set(a)) == k and len(set(diffs)) == k*(k-1))
    if m:
        check(len({d % m for d in diffs} - {0}) == len(diffs))
    value,t = exact_L(a)
    check(min(abs(v*t-round(v*t)) for v in a) == value >= F(1,k+1))
    print(name,k,a,value,t)
    return value


for p,f in [(2,1),(3,1),(2,2),(5,1),(7,1),(2,3),(3,2),(11,1),(13,1)]:
    q = p**f
    s = family(p,f,3)
    check(len(s)==q+1)
    test("Singer",s,q*q+q+1)
    m = q*q+q+1
    shifted = [(v-2)%m+1 for v in s]
    check(all(any(r*v%m==0 for v in shifted) for r in range(m)))
    check(all(sum((x-y)%m==j for x in s for y in s)==1 for j in range(1,m)))
    b = family(p,f,2)
    check(len(b)==q)
    test("Bose",b,q*q-1)
    if f==1 and p>=3:
        g = next(i for i in range(2,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
        test("Ruzsa",[x for x in range(1,p*(p-1)+1) if x%p==pow(g,x,p)],p*(p-1))

a = [1]
for k in range(2,12):
    d = {x-y for x in a for y in a}
    a.append(next(x for x in range(a[-1]+1,1000) if all(x-y not in d for y in a)))
    value = test("greedy",a)
    if k==6:
        check(value==F(7,29))

check(test("dyadic",[1,2,4,8,16,32,64])==F(1,3))
for k in range(2,9):
    # B_k by base k+1, with one deliberately unbalanced relation
    a = [1,2]+[2*(k+1)**j for j in range(1,k-1)]
    sums = list(map(sum,combinations_with_replacement(a,k)))
    check(len(set(sums))==len(sums))
    for subset in [a]+[a[:i]+a[i+1:] for i in range(k)]:
        mass = F(0)
        totals = set()
        for r in product((-1,0,1),repeat=len(subset)):
            if sum(x*y for x,y in zip(r,subset))==0:
                check(sum(r) not in totals)
                totals.add(sum(r))
                mass += F(-1,2)**sum(map(abs,r))
        check(F(2,3)<=mass<=F(7,6))
check(2*F(1,8)/(1-F(1,4))==F(1,3))
check(2*F(1,16)/(1-F(1,4))==F(1,6))
check(2*34**2>70*33)
for h in range(2,6):
    n = 16
    k = 2**n
    m = k**(2*h+1)
    g = F(32*h*n,k)
    check(g<=F(1,2) and m*g>=2)
    check(k**(2*h)*F(1,m)+m*m*F(1,2)**(k*g//4)<1)
print("Wave 42B certificates passed")

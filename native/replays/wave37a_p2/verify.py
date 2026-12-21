from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import factorial, gcd, prod
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in (root.parent.parent, root.parent/'repo_ref/native')
                            if (p/'oracle.py').is_file())))
from oracle import verify_lp_dual_exact


def check(test):
    if not test:
        raise ValueError("failed certificate")


def cubic(j):
    return (j-1)*(j-4)*(3*j-13)


def penalty(j):
    return (j-1)*(j-4)+2 if j >= 5 else 0


def constants():
    for j in range(7):
        check(cubic(j) == 3*j*(j-1)*(j-2)-19*j*(j-1)+52*j-52)
        check(cubic(j) >= 8*int(j not in (1, 4))-60*int(j == 0))
    for a,b,e in product(range(7), repeat=3):
        h = sum(int(j not in (1,4)) for j in (a+e,b+e))
        d = abs(a-b)
        check(2*h >= d*(3-d) >= 2*(a+b)-a*(a-1)-b*(b-1)-4*a*b)
    err = F(181,180000)
    check(2*(1+F(1,180))/2000 == err)
    check(F(1,16*4**3) == F(1,1024))
    r = F(251,250)*F(1024,1023)
    check(8*r**3*F(31,30) < F(8391,1000))
    for s in (0,F(1,5),F(1,7),F(1,10)):
        bound = 25173*(1-s)*(1-2*s)*(1-3*s)-76000*(1-s)*(1-2*s)+104000*(1-s)-52000
        check(bound == 1173-27038*s+124903*s*s-151038*s**3)
    check(124903 < 5*27038)
    # Nonnegative variables are void probability and expected P plus 52.
    rhs = [F(4,3)-12*err+52, -52-F(1173,1000)-19*err]
    lb = verify_lp_dual_exact([[60,1],[0,-1]],rhs,[1,0],[F(1,60)]*2)
    check(lb > F(1,500))
    print("void bound",lb)


def windows():
    rows = """00001 19 00013 1 00101 3 00104 3 00113 2 00121 3 00131 1 00201 1
    00301 1 01010 7 01013 4 01101 1 01110 1 02201 1 10010 3 10013 3""".split()
    law = Counter()
    for x,w in zip(rows[::2],rows[1::2]):
        a,b,c,d,e = map(int,x)
        law[a,b,c,d,e] += int(w)
        law[d,c,b,a,e] += int(w)
    check(sum(law.values()) == 108)
    mu = [F(x,3) for x in (1,1,1,1,4)]
    for i,m in enumerate(mu):
        check(sum(w*x[i] for x,w in law.items()) == 108*m)
        for j,n in enumerate(mu):
            check(sum(w*x[i]*(x[j]-int(i==j)) for x,w in law.items()) == 108*m*n)
    left,right = Counter(),Counter()
    costs = [0]*3
    for (a,b,c,d,e),w in law.items():
        left[c,a,d+e] += w
        right[d,b,a+e] += w
        for i,z in enumerate((c+d+e,a+d+e,a+b+e)):
            check(z > 0)
            costs[i] += w*penalty(z)
    check(left == right and costs == [36]*3)
    print("three-window primal attained",F(costs[0],108))


def example():
    k = 5
    n = k+1
    v = [1]
    for _ in range(k-1):
        v.append(n**10*prod(v)+1)
        check(v[-1] > 2000*n*sum(v[:-1]))
    check(all(gcd(x,y)==1 for x,y in combinations(v,2)))
    check(sum(F(2**j,factorial(j)) for j in range(6)) > F(34,5))
    check(6+4+F(2*2**4,factorial(4)) == F(34,3))
    check(2-F(34,3)/F(34,5) == F(1,3))


check(208*2000**2*60 < 10**11)
constants()
windows()
example()

"""First and second conditional moments of separated grids, with exact endpoints."""
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import euler_phi, exact_p_N


def require(b):
    if not b:
        raise ArithmeticError('conditional moment mismatch')


def check(n):
    m=n//2
    b=m-1
    p=1-sum(Fraction(2*euler_phi(d),d*n) for d in range(1,m+1))
    h=1-sum(Fraction(2*euler_phi(d),d*n) for d in range(1,b+1))
    expected=sum(Fraction(4*euler_phi(d)*(b//d), n*d) for d in range(2,b+1))
    require(p*h>0)
    if n<=120:
        direct=sum(Fraction(4*gcd(i,j),n*j) for j in range(2,b+1) for i in range(1,j))
        require(expected==direct)
    if n<=20:
        L=n*lcm(*range(1,m+1))
        require(exact_p_N(list(range(1,m+1)),n)==p)
        require(exact_p_N(list(range(1,b+1)),n)==h)
        # Every endpoint of the first grid is on the L-grid. Each surviving
        # cell covers a whole period in Lt. Integrate that period exactly.
        allowed=sum(all(min(i*a%(2*L), -i*a%(2*L))*n>2*L for i in range(1,m+1))
                    for a in range(1,2*L,2))
        require(Fraction(allowed,L)==p)
        counts=[0]*b
        factorial=clear=0
        for a in range(1,2*L,2):
            mask=[min(i*a%(2*L),-i*a%(2*L))*n<2*L for i in range(1,b+1)]
            for i,v in enumerate(mask):
                counts[i]+=int(v)
            x=sum(mask)
            factorial+=x*(x-1)
            clear+=int(x==0)
        require(all(n*c==2*L for c in counts))
        require(Fraction(factorial,L)==expected)
        require(Fraction(clear*allowed,L*L)==p*h)
        if n<=8:
            require(exact_p_N(list(range(1,m+1))+[L*i for i in range(1,b+1)], n)==p*h)
    if n in (6,8,12,20,120,240,480,960,1920):
        print('N',n,'single_normalization',1,'floor(1000 * pair moment)',(1000*expected)//1,
              'floor(1000 * predicted main term)',4000*b*b//(n*n),
              'floor(1000 * safe length)',(1000*p*h)//1)


for count in list(range(6,21,2))+[120,240,480,960,1920]:
    check(count)

"""Independent integer controls on either side of the original descent threshold."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def check(ok,*vals):
    if not ok:
        raise ArithmeticError(vals)

def trial(n,H,q,h):
    inv=pow(h,-1,q)
    row=set()
    for v in range(1,H+1):
        r=inv*v%q
        z=n*min(r,q-r)
        check(z!=q)
        if z<q:
            row.add(v)
    return row

def verify():
    cnt=Counter()
    for j in range(7,151):
        a=F(2,3)-F(1,j)
        b=(1-a)*F(1,8)
        check(1+a*F(1,2)<2-a and 1-a*F(1,2)>a and 4-2*b-a>2+a)
        check(a<F(2,3) and 2-a>F(4,3) and F(8,3)>2+a)
        t=a
        while t>b:
            check(t-b<t-b*F(1,2)<t)
            t-=b*F(1,2)
        check(0<t<=b)
        cnt['margins']+=1
    for n in (60,73,98,129,152,201,243,324,421):
        k=2*n-1
        for a in (F(8,15),F(3,5),F(13,20),F(33,50)):
            H=int((2+a)*n)
            for x in range(2,int(a*n)+1):
                for s in range(2,min(x, int((1-a)*n*F(1,4))),2):
                    y=x-s
                    q=k-s
                    check(n<q<2*n and q%2 and 2*q-x>H)
                    check(gcd(x,k+y)==gcd(x,q))
                    if gcd(x,q)==1:
                        check(trial(n,H,q,x)=={x,q,k-(2*x-y),k+y},n,H,q,x)
                        cnt['inverse rows']+=1
            for y in range(2*n//3+1,3*n//4):
                if y%4!=2 or 2*y>=(2-a)*n:
                    continue
                h=3*y-k
                r=k-3*y//2
                if 3*r<=H or 6*r<=5*n:
                    continue
                check(0<2*h<k and r%2==0 and 2*r==k-h and 3*y==k+h)
                check(trial(n,H,r,1)=={r,2*r} and trial(n,H,y,1)=={y,2*y,3*y})
                if gcd(h,k)==1:
                    check({2*r,3*y}<=trial(n,H,k,h))
                    cnt['reflections']+=1
            for q in range(int((2-a)*n)+1,2*n):
                if q%2:
                    continue
                for h in range(q//2-3,q//2+4):
                    if min(h,q-h)<=a*n or gcd(h,q)>1:
                        continue
                    hits=trial(n,H,q,h)
                    check(all(v%2 and v>a*n for v in hits-{q}))
                    check(dist_to_int(F(pow(h,-1,q)*q,q))==0)
                    cnt['terminal rows']+=1
    check(len(cnt)==4)
    print(sorted(cnt.items()))
    print('PASS descent')
verify()
print('Establishes: the margin inequalities of blueprint Steps 2-10 for a=2/3-1/j, 7<=j<=150, and on nine n and four a')
print('the exact hit lists of the inverse rows (Step 7), the reversed-cutoff reflection (Step 5) and the terminal even rows (Step 10).')
print('Does not establish: any limiting, density or o(n) counting step. Those are analytic.')

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import exact_L,dist_to_int

def check(test,*args):
    if not test: raise ValueError(args)

def intervals(n):
    h=9*n//4
    delta=F(1,32)
    total=[0,0,0]
    for q in range(1,2*n+1):
        for j in ((0,1,3) if q<=n else (0,)):
            k=(0,1,3).index(j)
            for a in range(q):
                if gcd(a,q)>1:continue
                t=F(a,q)+(F(1,j*q*n) if j else 0)
                for v in range(1,h+1):
                    b=-(-v*t//1)
                    d=b-v*t
                    if 1<=n*d<=1+3*delta:
                        if n<=9:check(dist_to_int(v*t)==d,'nearest',n,j,q,a,v)
                        if j:
                            i=b*q-a*v
                            check(1<=i<=3 and gcd(q,v)<=i and j*(n*i-(1+3*delta)*q)<=v<=j*(n*i-q),'shift',n,j,q,a,v,i)
                        else:
                            i=b*q-a*v
                            check(i in (1,2) and 0<=n*i-q<=6*n*delta,'P',n,q,a,v)
                        total[k]+=1
    return total

def chain():
    def val(a):
        if a<F(1,4):return 2*a*F(1,3)
        if a<F(1,3):return a-F(1,12)
        return F(1,4)
    for a in [F(0),F(1,4),F(1,3),F(1)]:
        check(val(a)<=3*a*F(1,4),'envelope',a)
    check(F(3,4)*F(13,10)==F(39,40),'mean')
    count=0
    for j in range(1,201):
        for m in range(1,100,2):
            seq=[m*2**i for i in range(1,10) if m*2**i<=3*j]
            for r in range(j,3*j//2+1):
                ok=[u for u in seq if u<=2*r or u>4*j-r]
                x=y=0
                for u in seq:x,y=max(x,y),x+(u in ok)
                def fee(q):return (1+sum(u<=q for u in seq))//2
                check(max(x,y)==fee(2*r)+fee(3*j)-fee(4*j-r) if 3*r<=4*j else max(x,y)==fee(3*j),'chain',j,m,r)
                count+=1
    print('chain checks',count)

if __name__=='__main__':
    check(exact_L([3,6])[0]==F(1,3),'control')
    check(exact_L([1,2,3])[0]==F(1,4),'ordinary')
    check(exact_L([2,4,6])[0]==F(1,4),'double')
    checks=[intervals(n) for n in range(3,23)]
    print('left contacts P, S1, S3',*[sum(c) for c in zip(*checks)])
    chain()

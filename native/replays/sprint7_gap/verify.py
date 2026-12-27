"""Finite controls for the one-band argument. No asymptotic conclusion is inferred by sampling."""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product

def check(ok,*data):
    if not ok:raise ArithmeticError(data)

def bounds():
    ph=list(range(2*128*128+1))
    for p in range(2,len(ph)):
        if ph[p]==p:
            for k in range(p,len(ph),p):ph[k]-=ph[k]//p
    for m,v in enumerate(ph[1:],1):
        check(2*v*v>=m and (m<=2 or v%2==0),m)
    count=0
    for h in range(2,65):
        bound=1-F(1,2*((h+1)//2))
        for q in set(ph[1:500]):
            check(F(min(q-1,h),q)<=bound,h,q)
            count+=1
        for a in range(1,17):
            c=F(h)+F(a,17)
            for x in (F(1,17),F(16,17),F(33,17)):
                s=[j for j in range(-h-5,h+6) if abs(x+2*j)<=c]
                check(s[-1]-s[0]<=h)
    print('totient square, gap cells',len(ph)-1,count)
    for h,b in ((2,F(1,2)),(3,F(1,2)),(5,F(2,3)),(12,F(1,8))):
        vals=[m for m in range(1,len(ph)) if ph[m]*b<=h]
        check(max(vals)<=2*(h//b)**2)
        print('H, floor on beta, modes, common modulus',h,b,len(vals),lcm(*vals))

def words():
    cnt=0
    examples=0
    for L in (4,6,8,10,12):
        units=[j for j in range(L) if gcd(j,L)==1]
        for a in product(range(3),repeat=L//2):
            if not a[0]:continue
            r=a+tuple(2-x for x in a[::-1])
            def interval(i):return -r[i%L],2-r[(i-1)%L]
            def tile(u):
                cells=[]
                for i in range(L):
                    x,y=interval(i*u)
                    cells.extend(t%(2*L) for t in range(2*i-y,2*i-x))
                return sorted(cells)==list(range(2*L))
            check(tile(1))
            t={u for u in units if tile(u)}
            check(len(t)==len(units) or 2*len(t)<=len(units))
            for u in t:
                x,y=interval(u)
                check(x==y or y<2)
            if len(t)==len(units):
                for i in range(L):
                    x,y=interval(i)
                    check(x==y or x==-y)
            if 2*len(t)==len(units):examples+=1
            cnt+=1
    print('ordered reflected words, tilings on exactly half the units',cnt,examples)

def controls():
    trials=0
    for n in range(4,67):
        a={v for v in range(1,2*n+1) if 2*v<=n*(1+2*(v%2))}
        for q in range(n+1,2*n):
            for h in range(1,q):
                if gcd(h,q)>1:continue
                check(h in a or q-h in a or q in a,n,h,q)
                trials+=1
            check(n<q<=2*n)
    print('alternating-radius controls, all inverse witnesses',trials)
if __name__=='__main__':
    bounds()
    words()
    controls()

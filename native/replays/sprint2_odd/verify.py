from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, exact_L

def check(t,*k):
    if not t: raise ValueError(k)

def row(n,q,x):
    if n<=19:
        a=pow(x,-1,q)
        return {v for v in range(1,9*n//4+1) if n*dist_to_int(F(v*a,q))<1}
    return {v for v in range(1,9*n//4+1) if v%q in (0,x%q,q-x%q)}

def test():
    counts=[0]*6
    for n in range(3,89):
        H=9*n//4
        O=set(range(n+1+n%2,2*n+1,2))
        for d in range(n+1,2*n+1):
            for s in range(1,n+1):
                if gcd(d,s)!=1: continue
                if d%2:
                    if s%2==0 and d>n+s and 2*d-s>H and (d+s<2*n or d+s>H):
                        check(row(n,d,s)-O=={s},'low',n,d,s);counts[0]+=1
                    if 8*n<16*s<=9*n and 4*d>7*n:
                        check({k for k in row(n,d,2*s) if k%2==0}=={2*s},'second grid',n,d,s);counts[1]+=1
                    continue
                y=d-n; P={d,2*d}
                if s<y:
                    extras={v for v in (2*d-s,2*d+s,d+s) if 2*n<v<=H}
                    check(row(n,d,s)-P-O==extras|{s},'ordered',n,d,s)
                    counts[2]+=1
                    if (4*s<n and n<4*y and 4*y<3*n) or (n<4*s and 8*s<3*n and n<2*y and 8*y<5*n):
                        check(not extras,'buffer',n,d,s)
                        counts[3]+=1
                if 0<4*y<n and 5*n<8*s<6*n:
                    check(row(n,d,s)-P-O=={s,d-s},'reflection',n,d,s)
                    counts[4]+=1
    print('even, doubled, ordered, buffer, reflected',*counts[:5])

def F0(x):
    return (1-x)/F(1+3*x)
def G(x):
    return 1-x-F0(x)
def scalar():
    for i in range(1,61):
        a=F(i,60);k=3*a/F(1+3*a)
        if a<=F(1,4):check(G(a)>5*a*F(1,4),'case1')
        if F(1,4)<=a<=F(1,3): check(k*(1-F0(a)+3*a*F(1,4))>5*a*F(1,4),'case2',a)
        if a>F(1,3) and a<1: check(3*k*(1-a)>(5-4*k)*F0(a),'case3')
    for i in range(41):
        a=F(i,40);k=3*a/F(1+3*a)
        for j in range(41):
            b=F(j,40)
            if b>F0(a):continue
            for l in range(i+1):
                h=F(l,40)
                u=min(b,3*h*F(1,4))
                need=h*F(1,2)+u
                cost=max(min(G(a),G(b)),k*(1-a+h-b+u))
                check(h==0 or cost>need,'strict',a,b,h)
    a=F(9,10);b=F0(a);k=3*a/F(1+3*a)
    g0=-k*(1-a-b)
    g1=5*b*F(1,3)-k*(1-a+4*b*F(1,3))
    check(g1<g0<0 and g0==-F(729,13690) and g1==-F(2227,41070),'both endpoints')
    print('scalar controls passed')
if __name__=='__main__':
    check(exact_L([3,6])[0]==F(1,3),'control')
    test();scalar()

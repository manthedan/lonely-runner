"""Finite portion, endpoint checks and exact witness controls."""
from fractions import Fraction as F
from math import gcd,isqrt
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int, CANONICAL_SETS
from witness import TABLE,limits,phi,trials,parameters,find

def check(condition,*args):
    if not condition:
        raise ValueError(args)

def capacity(n):
    a=n//2
    s=0
    while a:
        s+=(a+1)//2
        a//=4
    return s

def count(n,x):
    h=9*n//4
    l,t=limits(n,x)
    check(l<=t and t-l<=x and 2000*(t-l+1)>=495*n,n,x)
    def rows(z,hi):
        if hi<l:
            return 0
        return (hi-z*x)//8-(l-z*x)//8
    c=sum(rows(z,t)*len(tab) for z,tab in enumerate(TABLE))
    c-=sum(rows(z,min(t,h//2)) for z in (3,4))
    for u in range((l//x+1)*x,t+1,x):
        z=u//x%8
        c-=len(TABLE[z])-int(z in (3,4) and 2*u<=h)
    return c

def small():
    k=0
    best=10**10
    primes=[x for x in range(101,10021,2) if all(x%p for p in range(3,isqrt(x)+1,2))]
    for x in primes:
        check(phi(x)==x-1,x)
        for n in range((2000*x+500)//501,min(40000,2000*x//499)+1):
            p=count(n,x)
            slack=20000*(p-capacity(n)+1)-21*n
            check(slack>=0,n,x,slack)
            best=min(slack,best)
            k+=1
    check(k==91852,k)
    print('Finite pairs, minimum slack in 1/20000 units',k,best)

def analytic():
    check(101**2>10020 and 101>2**6 and 3*5**6>40000 and 2**16>40000)
    slope=(F(3,2)*F(495,2000)-F(1,32))*F(99,100)
    check(slope==F(3366,10000))
    margin=slope-F(86,40000)-F(1,3)-F(21,20000)
    check(margin>0 and margin*40000>F(1,2),margin)
    for z,ii in enumerate(TABLE):
        seen=set()
        for i in ii:
            pos={0,1} if not i else {i-1,i,i+1}
            check(pos.isdisjoint(seen),z,i)
            seen.update(pos)
            check(all((z+j)%8 for j in pos if j<=3),z,i)
        if 0 in ii and z not in (3,4):
            check(3 not in TABLE[(2*z-4)%8],z)
    print('Asymptotic slope after charges',margin)

def direct(n,x,oracle=False):
    seen=set()
    h=9*n//4
    m=0
    for u,i,q,b,labels in trials(n,x):
        a=pow(b,-1,q)
        check(gcd(a,q)==1 and n<q<3*n and q!=2*n,n,x,q,b)
        check(all(n<v<=h and (v%8 or v>2*n) for v in labels),labels)
        check(seen.isdisjoint(labels),n,x,labels)
        seen.update(labels)
        times=[(a,q,False)]
        if i==0:
            j=u-x
            times.append((n*pow(-x,-1,j)+1,n*j,True))
        if oracle:
            for c,d,strict in times:
                t=F(c,d)
                radius=F(1,n)
                row={v for v in range(1,h+1) if (dist_to_int(t*v)<radius if strict else dist_to_int(t*v)<=radius)}
                check(row==set(labels)|{x},n,x,u,i,row,labels)
                if strict:
                    check(dist_to_int(t*(u-x))==radius)
        m+=1
    return m

def controls():
    for name,(v,n) in CANONICAL_SETS.items():
        if len(v)<=n-1 and max(v)*4<=9*n:
            parameters(n,set(v))
        check(dist_to_int(F(v[0],n))==F(min(v[0]%n,-v[0]%n),n),name)
    for v in [{2,3,4},{2,3,8}]:
        check(find(4,v)==(1,F(1,6),F(1,3)))
    for n in range(3,15):
        for mask in range(1<<n):
            s={x+1 for x in range(n) if mask>>x&1}
            if not s:
                continue
            v=set(range(1,n+1))-s
            # Include as many multiples of eight as can be paid for.
            v.update([2*y for y in sorted(s) if 2*y>n and y%4==0][:len(s)-1])
            extra=[j for j in range(n+1,9*n//4+1) if j%2]
            v.update(extra[:n-1-len(v)])
            d,_=parameters(n,v)
            z=sum(w>n and (w>2*n or w%8) != 0 for w in v)
            check(z<=capacity(n)+d-1,n,s,d)
    print('Oracle rows in and outside the narrow window',sum(direct(n,x,True) for n in range(4,68)
        for x in range(1,n//2+1,2) if abs(n-4*x)*4<=n))
    rows=0
    for n,x in [(404,101),(523,131),(547,137),(1996,499),(4000,1001),(39999,10007),(400000,100003)]:
        if x!=1001:
            check(count(n,x)==direct(n,x),n,x)
        rows+=direct(n,x)
    print('Larger trials',rows)
    n=404
    s={x for x in range(1,n+1) if (x&-x).bit_length()%2 and (x%2==0 or x<=n//2)}
    v=(set(range(1,n+1))-s)|{2*x for x in s if x>n//2}
    v.update([i for i in range(n+1,9*n//4+1) if i not in v][:n-1-len(v)])
    d,roots=parameters(n,v)
    check(d==0 and roots==[101] and len(v)==n-1 and all(y in v or 2*y in v for y in range(1,n+1)))
    x,t,m=find(n,v)
    check(m==min(dist_to_int(a*t) for a in v))
    print('Strict example n, omissions in each half, x, time, distance',n,sum(2*y<=n for y in s),sum(2*y>n for y in s),x,t,m)
    check(find(404,set(range(1,405))-{101})[2]>F(1,404))
def many():
    n=4200
    roots=parameters(n,set(range(1,n//8+1)))[1]
    check(len(roots)>=2,roots)
    pts=set()
    for x in roots:
        for _,_,q,b,_ in trials(n,x):
            pts.add(F(pow(b,-1,q),q))
    check(len(pts)==sum(count(n,x) for x in roots))
    s=sorted(pts)
    gaps=[(2*n if t.denominator<2*n else 3*n)-t.denominator for t in s]
    check(all(20*n**3*(s[i+1]-s[i])>gaps[i]+gaps[i+1] for i in range(len(s)-1)))
    check(sum(gaps)*4*len(roots)>=len(s)**2)
    check(F(100,200)==F(1,2))
    print('Multiple omissions and distinct centers',n,roots,len(pts))
controls()
many()
small()
analytic()

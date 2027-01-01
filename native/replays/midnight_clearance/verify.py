"""Test the full-race clearance distribution, including isolated safe points."""
import sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0,str(next(d for d in Path(__file__).resolve().parents if (d/'native/oracle.py').is_file())))
from native.oracle import exact_p_N, dist_to_int, exact_L

def need(ok,*ctx):
    if not ok:
        raise ArithmeticError(ctx)

def closed(n,V):
    # Start with the circle cut at zero. Intersect separate exact safe intervals.
    a=[(F(0),F(1))]
    for v in sorted(V):
        b=[(F(n*k+1,n*v),F(n*k+n-1,n*v)) for k in range(v)]
        x=y=0
        c=[]
        while x<len(a) and y<len(b):
            l,r=a[x]
            u,w=b[y]
            if max(l,u)<=min(r,w):
                c.append((max(l,u),min(r,w)))
            if r<=w:
                x+=1
            else:
                y+=1
        a=c
    return a

def maximum(z,v):
    peak=F(0)
    for x,y in z:
        a,b=v*x,v*y
        if (a-F(1,2)).__ceil__() <= (b-F(1,2)).__floor__():
            return F(1,2)
        peak=max(peak,dist_to_int(a),dist_to_int(b))
    return peak

def check(n,g,V):
    z=closed(n,V)
    need(z,n,g,V)
    need(sum(y-x for x,y in z)==exact_p_N(V,n),n,V)
    a=sorted(maximum(z,v) for v in V)
    # sup_{0<theta<=1/6} (# below theta - n theta), including right-hand limits.
    gap=max([F(0)]+[i+1-n*x for i,x in enumerate(a) if x<F(1,6)])
    failures=sum(x<F(1,6) for x in a)
    holes=sorted(set(range(1,n))-{v//g for v in V if v%g==0})
    standard=[b for b in range(1,n) if maximum(z,g*b)<F(1,6)]
    return len(z),sum(x==y for x,y in z),failures,gap,holes,standard

def main():
    print('tight cases n, failures, sup excess')
    for n in (7,12,20,31,60,78,123,180):
        V=tuple(range(2,n+1))
        need(min(dist_to_int(F(v,2*n)) for v in V)==F(1,n),n)
        need(dist_to_int(F(n,n+1))<F(1,n),n)
        q,p,f,h,holes,masked=check(n,1,V)
        need(f==(n//6)-1 and masked==list(range(1,n//6+1)),n,f,h,masked)
        print(n,f,h)
    print('finite stress')
    hist={}
    rejected=0
    retained=0
    for n in range(6,14):
        for g in (1,2,3):
            for m in range(1,n+1):
                for w in sorted({g*n,g*n+1,2*g*n-1,3*g*n+2}):
                    V=tuple([g*b for b in range(1,n) if b!=m]+([w] if m<n else []))
                    if m==n and w!=n*g:
                        continue
                    q,p,f,h,holes,masked=check(n,g,V)
                    if not holes:
                        need(exact_L(V)[0]==F(1,n),n,g,V)
                    key=len(holes)
                    hist.setdefault(key,[]).append((h,f,q,p,n,g,m,w))
                    if any(b%m for b in masked):
                        print('test including absent indices',n,g,m,w,masked)
                        if any(t%m and g*t in V for t in masked):
                            retained+=1
                        rejected+=1
    for n in range(7,14):
        for g in (1,3):
            for a,b in combinations([1,2,3,4,n-2,n-1],2):
                for u,w in ((n*g,(n+1)*g),(n*g+1,2*n*g+1)):
                    V=tuple([g*j for j in range(1,n) if j not in (a,b)]+[u,w])
                    q,p,f,h,holes,masked=check(n,g,V)
                    hist.setdefault(len(holes),[]).append((h,f,q,p,n,g,a,b,u,w))
                    if any(t%a or t%b for t in masked):
                        print('test including absent indices',n,g,a,b,u,w,masked)
                        if any((t%a or t%b) and g*t in V for t in masked):
                            retained+=1
                        rejected+=1
    for k,rows in sorted(hist.items()):
        print('omissions',k,'cases',len(rows),'max excess record',max(rows),'points',sum(t[3] for t in rows))
    print('finite divisibility exceptions, including absent indices / only retained indices',rejected,retained)
if __name__=='__main__':
    main()

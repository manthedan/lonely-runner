"""Independent A7/A8 integration by height instead of by depth, ternary subdivision."""
from fractions import Fraction as F
from math import gcd
from functools import lru_cache
from bounds import A, Y, eps, need, check_constants, screen, beta, masks, logbox
from rows import data, half, bands, overlap, gain, coarse, even, odd, corners

@lru_cache(None)
def area(a,y,l,h,s,w):
    # z in [l,h], r in [s,s+w], (z-a)r <= ay.
    if h<=l or w<=0:
        return F(0)
    if y==0:
        return w*max(0,min(a,h)-l)
    full=a+F(a*y,s+w)
    stop=a+F(a*y,s) if s else h
    area0=w*max(0,min(h,full)-l)
    b,c=max(l,full),min(h,stop)
    if c>b:
        area0+=a*y*logbox(F(c-a,b-a))[1]-s*(c-b)
    return area0

def price(m,t):
    fixed=F(0)
    upperfar=F(0)
    weights=[]
    coupons=[]
    for a,u,v,L,U in data(t):
        c=F(beta(m,v),u)
        width=max(0,U-max(L,half))
        fixed+=width*c*even(m,u,v)
        if not v%2:
            continue
        if width:
            moment1,moment2=odd(m,u,v)
            upperfar+=width*c*min(moment1-A,F(moment2*(1-a),4*Y))
            weights.append((a,max(L,half),U,c,moment1,moment2))
        for lo,hi,p in bands:
            if gcd(p,v)>1:
                continue
            d=F(beta(m,v*p),u)
            lower=overlap(L,U,lo,hi)
            higher=overlap(L,U,1-hi,1-lo)
            if lower and v%5==0:
                need(p==3,v,p)
            if lower or higher:
                coupons.append((a,d,max(L,lo),min(U,hi),lower,higher,v%5==0))
                upperfar+=d*higher*(2-Y)
    s,f,pay=gain(m,t)
    def margin(l,r):
        z=s*l+sum(val*max(0,1-rate*r) for rate,val in pay.items())-fixed
        for a,b,h,c,h1,h2 in weights:
            w=h1-min(A,F(l,1-a))
            if l:
                w=min(w,F(h2*(1-a),4*l))
            z-=c*area(a,r,b,h,F(a*r,1-a),w)
        for a,c,b,h,lower,higher,pair in coupons:
            reach=F(a*r,1-a)
            z-=higher*c*min(2-l,reach)
            if lower:
                z-=c*(lower*max(0,min(1-l,reach)) if pair else area(a,r,b,h,0,Y-l))
        return z
    return margin,f-upperfar-fixed

def certificate():
    check_constants()
    corners()
    tests=[t for t in screen() if t<18 or coarse(t)>=F(258,1000)]
    print('Support-only second screen',len(tests),tests)
    total=0
    depth=0
    near=(1,)
    far=(1,)
    for t in tests:
        for m in masks:
            gap,maxgap=price(m,t)
            need(maxgap>eps,'far',t,m,maxgap)
            far=min(far,(maxgap,t,m))
            stack=[(0,Y,0)]
            while stack:
                l,r,d=stack.pop()
                g=gap(l,r)
                if g>eps:
                    near=min(near,(g,t,m,l,r))
                    total+=1
                    depth=max(depth,d)
                else:
                    need(d<10,'near',t,m,l,r,g)
                    step=F(r-l,3)
                    stack.extend((l+j*step,l+(j+1)*step,d+1) for j in range(3))
    print('Ternary cover leaves',total,'maximum depth',depth)
    print('Near minimum certified millionths floor, t, mask, l, r',near[0]*10**6//1,*near[1:])
    print('Far minimum certified millionths floor, t, mask',far[0]*10**6//1,*far[1:])

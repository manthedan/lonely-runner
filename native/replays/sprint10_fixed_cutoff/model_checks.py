"""Exact tests at fixed cutoffs. Run at the pinned project root, Python 3.12 -OB."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, isqrt, comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS, exact_p_N, verify_g2_barrier_exact, verify_239_240_exact, verify_f_kill_mass

CUTS=(3,4,5,6,7,8,10,12,16,24,32,64)
SCREEN_TOTAL,SCREEN_DISTINCT=32,31  # import: screen cut from 106 rows to 32 to run within a minute

def check(ok,msg):
    if not ok:
        raise ArithmeticError(msg)

def energy(vs):
    # diagonal corrections by counting positive differences
    return len(vs)**2 + 2*sum(a*a for a in Counter(y-x for x,y in combinations(sorted(vs),2)).values())

def shorten(vs,n):
    check(2*len(vs)>n and len(vs)<=n and n>=3 and vs[0]>0 and len(vs)==len(set(vs)),(vs,n))
    b=2*len(vs)-n
    s=sum(vs)
    for v in reversed(vs):
        if v*b<=5*s:
            break
        s-=v
        b-=5
    x=F(b,5*s)
    r=1+F(3*(2*len(vs)-n),5*n)
    check(F(2,n)*sum(max(0,1-v*x) for v in vs)==r,'shortening')
    return x,r

def sweep(w,n):
    vs=sorted(w)
    x,r=shorten(vs,n)
    # time in units 1/(n*L). Use symmetry about 1/2. Endpoints have zero mass.
    L=lcm(2,x.denominator,*vs)
    mid=n*L//2
    h=(L//x.denominator)*x.numerator
    events=[]
    owned=set()
    for v in vs:
        a=L//v
        b=a-h
        step=n*a
        start=1 if owned else 0
        for j in range(start, v//2+1):
            if v//gcd(j,v) in owned:
                continue
            p=step*j
            events.append(4*max(0,p-a))
            events.append(4*min(mid,p+a)+1)
            if b>0:
                events.append(4*max(0,p-b)+2)
                events.append(4*min(mid,p+b)+3)
        # update only after all numerators at v
        for d in range(1,isqrt(v)+1):
            if v%d==0:
                owned.add(d)
                owned.add(v//d)
    events.sort()
    count=Counter()
    prev=d=z=0
    for e in events:
        t=e>>2
        if t>prev:
            check(0<=z<=d,'election')
            count[d,z]+=t-prev
            prev=t
        op=e&3
        if op==0:
            d+=1
        elif op==1:
            d-=1
        elif op==2:
            z+=1
        else:
            z-=1
    check(d==z==0,'event balance')
    count[0,0]+=mid-prev
    check(sum(count.values())==mid,'length')
    return {k:F(v,mid) for k,v in count.items() if v}

def reference(w,n):
    # Small cases only. Do not use reduced denominators to decide winners.
    x,r=shorten(sorted(w),n)
    ends={F(0),F(1)}
    for v in w:
        for j in range(v):
            for a in (F(1,n*v),max(0,F(1,n*v)-x*F(1,n))):
                for s in (-1,1):
                    ends.add((F(j,v)+s*a)%1)
    points=sorted(ends)
    ans=Counter()
    for a,b in zip(points,points[1:]):
        t=(a+b)*F(1,2)
        full=set()
        small=set()
        for v in w:
            k=(v*t+F(1,2))//1
            q=F(k,v)%1
            u=n*abs(v*t-k)
            if u<1:
                full.add(q)
            if u<1-x*v:
                small.add(q)
        ans[len(full),len(small)]+=b-a
    return dict(ans)

def moments(hist):
    pieces=Counter()
    for (d,z),q in hist.items():
        pieces[d]+=q*z*(z-1)*(z-2)
    return [sum(q for d,q in pieces.items() if d<=k) for k in CUTS]+[sum(pieces.values())]

def controls():
    verify_g2_barrier_exact()
    verify_239_240_exact()
    verify_f_kill_mass()
    cases=list(CANONICAL_SETS.values())+[([1,3,4,7],5),([1,2,4,8,16,120],7),([6,10,15,20,30],6)]
    for w,n in cases:
        hist=sweep(w,n)
        cube=shorten(sorted(w),n)[1]**3
        second=sum(z*(z-1)*v for (d,z),v in hist.items())
        check(moments(hist)[0]<=second<=cube,'K=3 and pair bound')
        check(hist==reference(w,n),(w,n,'reference mismatch'))
        check(hist.get((0,0),0)==exact_p_N(w,n),'oracle length')
        check(energy(w)==sum(v*v for v in Counter(a+b for a in w for b in w).values()),'energy')
        check(hist==sweep([5*v for v in w],n),'dilation')
    print('oracle, midpoint and dilation cases',len(cases))

def draw(n,m,f,seed):
    # uniform-looking deterministic permutation by integer hash
    def mix(x):
        mask=(1<<64)-1
        x=(x+seed*0x9E3779B97F4A7C15)&mask
        x=((x^(x>>30))*0xBF58476D1CE4E5B9)&mask
        x=((x^(x>>27))*0x94D049BB133111EB)&mask
        return x^(x>>31)
    return sorted(sorted(range(f*n),key=mix)[:m])
def families(n):
    m=n-1
    yield 'squares',[x*x for x in range(1,n)]
    yield 'quadratic',[n*x+x*x+1 for x in range(n-1)]
    yield 'sidon',[2*n*i+i*i%n+1 for i in range(n-1)]
    yield 'linear',[1+16*n+i for i in range(n-1)]
    yield 'ruler',[i*n+(i*i%n if i%2 else i%5) for i in range(1,n)]
    for f in [2,4,8,16]:
        base=draw(n,m,f,42)
        for shift in [1,17,65]:
            yield 'hash%d_%d'%(f,shift),[i+shift*n for i in base]
    b=isqrt(n)
    yield 'rect',[(i//b+1)*n+(i%b+1)*(i//b+1) for i in range(m)]
    yield 'rect2',[(i//b+1)*n+(i%b+1)*b+i//b for i in range(m)]
    yield 'subblocks',[(i//b+1)*n+(i%b+1)*(2*(i//b)+1) for i in range(m)]
    yield 'stairs',[(i//b+1)**2*n+1+i%b for i in range(m)]
    yield 'mult',[(i//b+1)*(n+(i%b)*b+1) for i in range(m)]
    for f in [2,4,8]:
        yield 'resid%d'%f,[1+i+32*n*(i*i%f) for i in range(m)]

def screens():
    for n in (31,):
        for name,w in families(n):
            if len(set(w))==n-1 and sum(w)<=1600000:
                yield n,name,w
    for n,f,seed in [(47,8,42),(61,16,42),(73,8,42),(67,32,42),(83,16,7),(101,8,7)]:
        base=draw(n,n-1,f,seed)
        for shift in (16*f,64*f):
            if shift*n*n<=5500000 and (n,shift) not in ((61,1024),(73,512),(67,512)):
                yield n,'offset%d_%d_s%d'%(f,shift,seed),[i+shift*n for i in base]

def screen():
    print('Fields E/N^3 through uncapped are floored after multiplying by 10000.')
    keys=(6,8,12,16,24,32,64,999)
    print('N family maxV E/N^3 E[D] E[Z] cube gap6 gap8 gap12 gap16 gap24 gap32 gap64 uncapped largestD')
    positives=Counter()
    total=0
    distinct={}
    for n,name,w in screens():
        h=sweep(w,n)
        c=shorten(sorted(w),n)[1]**3
        def d(q):
            return q*10000//1
        a={k:y-c for k,y in zip(CUTS+(999,),moments(h))}
        check(all(a[k]<=a[l] for k,l in zip(keys,keys[1:])),'monotonicity')
        if name=='offset8_512_s7':
            check(n==101 and energy(w)==96140 and a[16]<0 and a[24]>F(139,1000) and a[32]>F(317,1000),'crossing')
        print(n,name,max(w),d(F(energy(w),n**3)),d(sum(i*v for (i,j),v in h.items())),d(sum(j*v for (i,j),v in h.items())),d(c),*[d(a[k]) for k in keys],max(i for i,j in h),flush=True)
        total+=1
        distinct[n,tuple(sorted(w))]=a
        for k in keys:
            positives[k]+=int(a[k]>0)
    check(total==SCREEN_TOTAL and len(distinct)==SCREEN_DISTINCT,'screen count')
    print('total',total,'strictly positive gaps in column order',*(positives[k] for k in keys))

    print('distinct lists',len(distinct),'strictly positive gaps in column order',*(sum(v[k]>0 for v in distinct.values()) for k in keys))

def phi(q):
    return sum(gcd(a,q)==1 for a in range(q))


def trip(m):
    return m*(m-1)*(m-2)


def arrangement(n,h,w):
    # Lines y = b - i*t on the unit square. Include the boundary y = 0.
    lines=[(i,b) for i in range(h) for b in (F(1,n),-F(1,n),w*F(1,2),-w*F(1,2))]
    lines.append((0,F(0)))
    slopes={F(0),F(1)}
    for (i,b),(j,c) in combinations(lines,2):
        if j>i:
            for d in range(j-i):
                slopes.add(((c-b+d)*F(1,j-i))%1)
        if j<i:
            for d in range(i-j):
                slopes.add(((b-c+d)*F(1,i-j))%1)
    ts=sorted(slopes)
    L=lcm(n,2*w.denominator,*(2*t.denominator for t in ts))
    # At a midpoint, all cell heights equal their exact interval averages.
    col=other=0
    hist={}
    for t0,t1 in zip(ts,ts[1:]):
        t=(t0+t1)*L//2
        span=(t1-t0)*L//1
        ys=sorted({(b*L//1-i*t)%L for i,b in lines}|{L})
        for a,b in zip(ys,ys[1:]):
            weight=(b-a)*span
            hits=[]
            d=0
            for i in range(h):
                value=2*i*t+a+b
                k=(value+L)//(2*L)
                e=abs(value-2*L*k)
                d+=int(e*n<2*L)
                if e*w.denominator<w.numerator*L:
                    hits.append((i,k))
            z=len(hits)
            hist[d,z]=hist.get((d,z),0)+weight
            for (i,a0),(j,a1),(k,a2) in combinations(hits,3):
                if (a1-a0)*(k-i)==(a2-a0)*(j-i):
                    col+=6*weight
                else:
                    other+=6*weight
                    check((d-2)*n<=4*(h-1),'lattice area')
    check(sum(hist.values())==L**2,'torus partition')
    return F(col,L**2),F(other,L**2),{key:F(v,L**2) for key,v in hist.items()}


def formula(n,h,w):
    def pos(c):
        return sum(max(0,c*w.numerator-j*w.denominator)**2 for j in range(1,c+1))
    S=[pos(c) for c in range(h+1)]
    col=other=deficit=F(0)
    for i,j,k in combinations(range(h),3):
        g=gcd(j-i,k-i)
        a=(j-i)//g
        u=(k-i)//g
        twice=F(S[u]-S[a]-S[u-a],a*(u-a)*w.numerator**2)
        col+=6*w*w*F(1,u)
        other+=6*w*w*F(1,u)*twice
        x=w*u
        delta=x-twice
        check(0<=delta<=2 and (delta==x if x<=1 else 2*x*abs(delta-1)<=1),'trapezoid error')
        deficit+=6*w*w*F(1,u)*delta
    check(deficit==trip(h)*w**3-other,'noncollinear deficit')
    masses={}
    for l in range(2,h):
        for q in range(1,(h-1)//l+1):
            masses[l,q]=6*w*w*F((l-1)*phi(q)*(h-l*q),l*q)
    check(sum(masses.values())==col,'primitive slope grouping')
    return col,other,masses


def finite():
    count=0
    for n,f in [(5,1),(6,1),(7,1),(5,2),(6,2),(5,3),(13,1),(8,2)]:
        m=n-1
        h=f*n
        w=F(2,n)*(1-F(2*m-n,5*m))
        col,other,table=arrangement(n,h,w)
        c,o,masses=formula(n,h,w)
        check((col,other)==(c,o),'geometric and arithmetic triples')
        lam=F(trip(m),trip(h))
        for K in range(3,m):
            # Enumerate the selected full-hit count after requiring a given ordered triple.
            exact=F(0)
            for (d,z),weight in table.items():
                if z<3:
                    continue
                favorable=sum(comb(d-3,j)*comb(h-d,m-3-j) for j in range(K-2))
                exact+=weight*trip(z)*F(favorable,comb(h,m))
            r=K-2
            dist={j:F(comb(j-1,r-1)*comb(h-3-j,m-3-r),comb(h-3,m-3)) for j in range(r,h-m+r+1)}
            check(sum(dist.values())==1 and sum(j*v for j,v in dist.items())==F(r*(h-2),m-2),'waiting time')
            lo=hi=o
            for j,p in dist.items():
                lo+=p*sum(v for (l,q),v in masses.items() if q*j>h)
                hi+=p*sum(v for (l,q),v in masses.items() if l<=j+1)
                if j<=4*f+2:
                    lo-=p*(4*f+2)**3
            check(lam*lo<=exact<=lam*hi,(n,f,K,'caps'))
            count+=1
        print('n f',n,f,'uncut collinear',col,'other',other)
    print('independent arrangement checks 8, sampled caps',count)


def log_bounds(x):
    # log(x) = 2 atanh((x-1)/(x+1)), for 1 <= x <= 2
    u=F(x-1,x+1)
    check(0<=u<=F(1,3),'log argument')
    lo=2*sum(u**i*F(1,i) for i in range(1,32,2))
    return lo,lo+2*u**33*F(1,33)*F(1,1-u*u)


def constants():
    for j in range(1,101):
        harmonic=sum(F(1,i) for i in range(1,j+1))
        square=sum(F(1,i*i) for i in range(1,j+1))
        lower=sum(F((i-1)*(j-i)**2,i*i*j*j) for i in range(1,j+1))
        check(lower==harmonic-square-F(3,2)+(2*harmonic-F(1,2))*F(1,j),'harmonic identity')
        if j==20:
            check(square+F(1,20)<F(165,100),'zeta upper')
    a,b=log_bounds(F(2))
    check(harmonic-6*b-log_bounds(F(101,64))[1]>F(56,100),'Euler lower')
    check(6*a+log_bounds(F(625,512))[0]>F(4358,1000),'log lower')
    main=F(3*64,25*1650)*(F(4358,1000)+F(56,100)-F(165,100)-F(3,2)-F(5,8)-F(1,1600))
    tail=216*F(18,126)**126
    check(main-tail>F(53,10000),'strict margin')
    print('f 1000 K 128 limiting excess lower bound in millionths, floored', (main-tail)*1000000//1)
    print('energy limit',F(2,3000),'strictly below',F(1,1000))




def pair_control():
    # Exact abstract point-count law, no claim of realization by a race.
    pd={1:F(2,3),2:F(0),3:F(0),4:F(1,3),5:F(0)}
    law={}
    for d,k in enumerate((-2,3,3,-7,3),1):
        pd[d]+=F(k,10000)
        check(pd[d]>0,'support')
        p={z:F(comb(d,z)*4**z,5**d) for z in range(d+1)}
        if d==4:
            p={2:F(6,25),3:F(8,25),4:F(11,25)}
        check(sum(p.values())==1 and sum(z*v for z,v in p.items())==F(4*d,5),'single slot')
        check(sum(z*(z-1)*v for z,v in p.items())==F(16*d*(d-1),25),'two slots')
        law.update({(d,z):v*pd[d] for z,v in p.items()})
    check(sum(pd.values())==1 and sum(d*v for d,v in pd.items())==2,'mean')
    check(sum(d*(d-1)*v for d,v in pd.items())==4,'pairs')
    check(sum(z*(d-1)*v for (d,z),v in law.items())==F(16,5),'mixed')
    a,b=moments(law)[:2]
    check(a<=F(8,5)**2 and b-F(8,5)**3>F(1,20),'abstract barrier')
    print('abstract law, full support 1 to 5, T4',b,'gap',b-F(8,5)**3)

if True:
    controls()
    constants()
    finite()
    pair_control()
    if '--quick' not in sys.argv:
        screen()

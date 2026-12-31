"""Finite checks for the reflection draft, run from the project root."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod, lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle as O

def need(ok,*why):
    if not ok:
        raise ValueError(why)


def row(n,b,q,j=0):
    need(0<=b<q and gcd(b,q)==1,'index',n,b,q,j)
    a,d=(b,q) if not j else (b*j*n+1,q*j*n)
    return {v for v in range(1,9*n//4+1) if n*min(a*v%d,-a*v%d)<d+(j==0)}


def controls():
    need(O.verify_f_kill_mass() and O.verify_g2_barrier_exact())
    O.verify_239_240_exact()
    need(O.exact_L([1,3,4,7])[0]==F(1,5))
    need(O.unit_charges()==(97,25,7376,83))
    need(O.unit_geometry()==(2680,2493,5173,258,2461))
    print('Unit pressure and saturation controls, 2680 finite cases and 7376 words')
    print('Oracle controls F_KILL including two-sided saturation, 239/240, G2 and 1347 passed')
    sets=dict(O.CANONICAL_SETS)
    sets['n22']=([1,4,5,6,7,16,25,29,*range(34,48)],22)
    for m in (1,2,3,4,6):
        sets['3m_'+str(m)]=([*range(1,m),*range(4*m+1,6*m+1)],3*m)
    for D in [(70,),(72,),(70,72)]:
        sets['tight'+str(D)]=(sorted((set(range(1,74))-set(D))|{2*x for x in D}),74)
    sets['first23']=(list(range(1,24)),23)
    sets['second23']=(list(range(2,47,2)),23)
    print('name n size fits U free4 free2_high ordinary-misses clearance')
    for name,(V,n) in sets.items():
        U=sum(x not in V and 2*x not in V for x in range(1,n+1))
        free={x for x in range(2,2*n+1,2) if x not in V and (x<=n or 2*x not in V)}
        e=sum(x%4==0 for x in free)
        o=sum(x%4==2 and x>n for x in free)
        miss=O.exact_K(V,n,3*n-1)-sum(O.exact_K_at_M(V,n,q) for q in (n,2*n))
        p=O.exact_p_N(V,n)
        if name.startswith(('EX_CONSEC','EX_DOUBLES','tight','first','second')):
            need(p==0 and miss==0,name)
        if name.startswith(('EX_DOUBLES','second')):
            need(U==e==o==0)
        if name.startswith(('n22','3m_')):
            need(U>0)
        print(name,n,len(V),int(max(V)<=9*n//4),U,e,o,miss,p)
    V=list(range(1,13))
    need(O.exact_p_N(sorted({v if v%2 else v//2 for v in V}),12)==F(101,1485))
    print('Direct halving fails on the first grid at 12, p=101/1485')


def rows():
    counts=[0]*10
    for n in range(3,82):
        H=9*n//4
        for h in range(2,n+1,2):
            used=set()
            for q in range(n+1,2*n):
                if q<=max(2*n-h,n+h//2) or gcd(h,q)!=1:
                    continue
                b=pow(h,-1,q)
                hit=row(n,b,q)
                cand={v for v in (h,q-h,q,q+h,2*q-h) if v<=H}
                need(cand==hit,'pre',n,h,q,cand,hit)
                res=hit-{h}
                need(not (used&res),'pre reuse',n,h,q)
                used.update(res)
                need(all(2*v>n and (v%2 or (v>2*n and (v+h)%4==2)) for v in res))
                if 2*h<=n:
                    need(all(v%2 and v>n for v in res))
                if 2*q>H+h:
                    need(all(v%2 for v in res))
                counts[0]+=1
        for h in range(4,2*n,4):
            if h<=n:
                continue
            used=[set(),set()]
            for x in range(1,(h//2 if 3*h>4*n else 2*n-h+1)):
                if gcd(h,x)!=1 or 2*h+x==3*n and 3*h<=4*n:
                    continue
                if 3*h>4*n or x<=h-n:
                    b=pow(x,-1,h)
                    tests=[(b,h,0)]*2
                    L={x,h,2*h,h-x,h+x,2*h-x,2*h+x}
                    counts[1 if 3*h>4*n else 2]+=1
                    if 3*h>4*n:
                        other=(b+h//2)%h
                        need(gcd(other,h)==1 and pow(other,-1,h)==x+h//2)
                        hit=row(n,b,h)
                        pair=row(n,other,h)
                        need({v for v in hit if v%2==0}=={v for v in pair if v%2==0})
                        need(all(v%2==0 for v in hit & pair))
                        counts[7]+=1
                elif 2*h+x>3*n:
                    tests=[(pow(x,-1,h+x),h+x,0)]*2
                    L={x,h,h+x,h+2*x}
                    counts[3]+=1
                else:
                    tests=[(pow(h,-1,2*h+x),2*h+x,0),(pow(-x,-1,h-x),h-x,1)]
                    L={x,h,h+x,2*h,2*h+x,2*h+2*x}
                    counts[4]+=1
                for mode,(b,q,j) in enumerate(tests):
                    need((j==1 and q<=n) or (n<q<3*n and q!=2*n and (mode==0 or q<2*n)))
                    hit=row(n,b,q,j)
                    cand={v for v in L if v<=H and not (j and v==2*h+2*x)}
                    need(hit==cand,'top',n,h,x,mode,cand,hit)
                    res=hit-{h,2*h}
                    need(all(v%2 or (v>2*n and v%4==2) for v in res))
                    need(not (res&used[mode]),'top reuse',n,h,x,mode)
                    used[mode].update(res)
                    if n<19:
                        time=F(b,q)+(F(1,n*q) if j else 0)
                        need(hit=={v for v in range(1,H+1) if
                            (O.dist_to_int(v*time)<F(1,n) if j else O.dist_to_int(v*time)<=F(1,n))})
                        counts[5]+=1
        for h in range(n+1,H//2+1):
            if h%2:continue
            for q in range((H+h)//2+1,2*n):
                if gcd(h,q)==1:
                    need(row(n,pow(h,-1,q),q)=={v for v in (h,q-h,q,q+h) if v<=H})
                    counts[8]+=1
        for x in range(1,(3*n+7)//8):
            for b in range(x):
                if gcd(b,x)==1:
                    hit=row(n,b,x,3)
                    need(hit=={x,2*x}|{v for v in range(3*n-3*x+1,H+1) if (b*v+1)%x==0})
                    counts[9]+=1
            for q in range(H+2*x+1,3*n):
                if gcd(q,x)==1:
                    need(row(n,pow(x,-1,q),q)=={x,2*x})
                    counts[6]+=1
    print('rows n=3..81 pre, high plain, short, extension, middle, oracle, pure, paired lifts, nonfree, S3',*counts)


def prime_data():
    P=[p for p in range(3,8193,2) if all(p%j for j in range(3,p,2) if j*j<=p)]
    m1=prod(1+F(1,p*(p-1)) for p in P)
    m2=prod(1+F(2*p-1,p*(p-1)**2) for p in P)
    need(m1*F(8192,8191)<F(162,125))
    need(m2*F(8192,8189)-2*m1+1<F(1,5))
    print('moments checked through',P[-1])
    P=[p for p in P if p<=19]
    patterns=[]
    for flags in product((False,True),repeat=len(P)):
        r=prod(F(p,p-1) for p,f in zip(P,flags) if f)
        w=prod(F(1 if f else p-1,p) for p,f in zip(P,flags))
        patterns.append((r,w))
    need(sum(w for r,w in patterns)==1)
    k=F(162,125)/sum(w*r for r,w in patterns)
    need(k>1)
    print('CRT patterns',len(patterns),'tail multiplier',k)
    return patterns,k


def iteration(patterns,k):
    # Common scales retain all denominators for the full sum, then round upwards once.
    d=1024
    scale=d*10000
    A=lcm(*(r.denominator for r,w in patterns))
    B=lcm(*(w.denominator for r,w in patterns))
    pats=[(int(A*r),int(B*w)) for r,w in patterns]
    denom=A*scale*24
    tau=k.numerator-k.denominator
    b=k.denominator
    D=denom*b
    W,Z=5*scale//12+1,scale//3+1
    def up(x):
        return -((-x*scale)//(12*D*B))
    print('gross upper bounds, common denominator',scale)
    for i in range(1,41):
        bestw=bestz=0
        for j in range(32):
            N=max(0,W-j*(scale//d))
            sw=sz=fw=fz=0
            for r,w in pats:
                v=N*r*24
                u=Z*r*24
                H=max(0,6*v-2*denom)
                U=H+max(0,12*u-3*denom)
                T=denom//8+min(5*denom//24,max(0,2*v-2*denom//3))+min(2*denom//3,max(0,4*v-4*denom//3))
                J=U+min(denom//8,max(0,9*denom//8-4*u))
                y=6*v*tau
                x=y+12*u*tau
                L=min(D,4*u*k.numerator)
                H,U,T,J=min(D,H*b+y),min(D,U*b+x),min(D,T*b+y),min(D,J*b+x)
                sw+=w*(2*L+H+2*U)
                sz+=w*(L+2*H+U)
                fw+=w*(2*L+T+2*J)
                fz+=w*(L+2*T+J)
            extra=(j+1)*(12*D*B//d)
            bestw=max(bestw,min(sw+extra,fw))
            bestz=max(bestz,min(sz+extra,fz))
        W,Z=up(bestw),up(bestz)
        print(i,W,Z)
        if W*100<=9*scale and Z*16<=scale:
            break
    need(W*100<=9*scale and Z*16<=scale)
    # Two final net linear majorants, with W'<=9/100, Z'<=1/16.
    def price(c,mass,bound):
        return mass*F(1,5)*bound*c*c/F(1-c*bound)**2
    h=price(3,F(1,4),F(9,100))
    z=F(13,30)+price(4,F(1,8),F(1,16))
    w=F(13,15)+price(F(16,3),F(1,4),F(1,16))
    need(h<F(1,12) and z<F(1,2) and w<F(11,10))
    need(F(11,10)*F(1,6)+F(1,12)<1)
    print('final coefficients',h,z,w)


def chains():
    for j in range(2,14):
        for mask in range(1<<j):
            if mask&(mask<<1):
                continue
            # bit 0 at the top, bit j-1 at the bottom.
            for d in (j,j-1):
                low=max(0,(d-1)//2)
                bonus=1 if mask&1 else int(mask&2!=0 and d%2==0)
                need((mask&((1<<d)-1)).bit_count()<=low+bonus)
    for u in (F(1,4),F(1,3),F(3,8),F(1,2)):
        m=F(3,4)+min(F(1,3),max(0,2*u-F(2,3)))+min(F(1,6),max(0,4*u-F(4,3)))+min(F(1,4),max(0,2*u-F(3,4)))
        need(m<=3*u)
    need(F(3,4)*F(13,10)==F(39,40))
    print('chain maxima j=2..13 and 4 sublevel endpoints passed')


if __name__=='__main__':
    controls()
    rows()
    chains()
    iteration(*prime_data())

"""Exact controls for the two-for-one construction. Run from the repository root."""
import sys
from pathlib import Path
from math import gcd, isqrt
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from oracle import dist_to_int

def check(ok,*why):
    if not ok:
        raise ArithmeticError(why)

def test_rows():
    total=direct=packs=0
    cnt={i:0 for i in ['yL','yP','xL','xP','second']}
    examples={}
    for n in range(4,201):
        H=9*n//4
        # The same disjointness proof works with wider strips by increasing the trim.
        for y in range(2,n,4):
            if 20*abs(2*y-n)>n:
                continue
            w=max(1,2*abs(2*y-n))
            positions=[v for v in range(n+1,3*n//2+1) if v%2 and n+ w<v and 2*v<3*n-2*w and abs(4*v-5*n)>4*w]
            memo={}
            for x in range(1,n//2+1,2):
                if 4*x<=n:
                    continue
                for used in [False,True]:
                    blocks=set()
                    ids=set()
                    for v in positions:
                        trials=[]
                        if used and (v-x)%4==0 and 2*(v+x)>3*n+2*w and v<n+x-w:
                            if gcd(v,x)==1 and 2*v+x!=3*n:
                                trials.append(('xL',x,v) if 2*v+x<3*n else ('xP',x,v+x))
                            if gcd(v+y,x)==1:
                                trials.append(('second',x,v+y))
                        elif gcd(v,y)==1:
                            trials.append(('yL',y,v) if (v+x)%4==0 and 4*v<5*n else ('yP',y,v+y))
                        for kind,d,c in trials:
                            total+=1
                            cnt[kind]+=1
                            examples.setdefault(kind,(n,x,y,v))
                            if kind.endswith('L'):
                                check(n<c<n+d and c>2*d and H<2*c+d<3*n and c+d<2*n and 2*(c+d)>H,kind,n,y,x,v)
                                R={c,c+d,2*c}
                                q=c-d
                                a=pow(-d,-1,q)
                                T=F(a*n+1,n*q)
                                Q=2*c+d
                                r=pow(c,-1,Q)
                                check(n-q<d<=n and Q-2*pow(r,-1,Q)==d and 2*n<Q<3*n,kind,n,y,x,v)
                            else:
                                q=Q=c
                                check(n+d<q<2*n,kind,n,y,x,v)
                                R={q-d,q,q+d,2*q-d,2*q,2*q+d}
                                a=r=pow(d,-1,q)
                                T=F(a,q)
                                check(pow(r,-1,Q)==d)
                            R={k for k in R if k<=H}
                            check(R and not R&blocks and all(k>n and (k>2*n or k%4) for k in R),kind,n,x,y,v,R,R&blocks)
                            blocks.update(R)
                            check((r,Q) not in ids,kind,n,y,x,v)
                            ids.add((r,Q))
                            if n<=63 and (r,Q) not in memo:
                                eq={k for k in range(1,H+1) if dist_to_int(k*T)<F(1,n)}
                                weak={k for k in range(1,H+1) if dist_to_int(F(k*r,Q))<=F(1,n)}
                                check(eq==weak==R|{d},kind,n,x,y,v,R,eq,weak)
                                memo[r,Q]=1
                                direct+=1
                    packs+=1
    check(all(cnt.values()))
    print('Combined packings, rows, direct checks of both conventions',packs,total,direct)
    print('Rows by type',cnt)

def test_chains():
    trials=0
    for n in range(3,481):
        roots=[y for y in range(1,n//2+1,2)]
        ev=length=bonus=0
        for y in roots:
            m=(n//(2*y)).bit_length()-1
            ev+=(m+1)//2
            length+=m
            bonus+=int(m>0 and m%2==0)
            check((m+2)//2-(m+1)//2==int(m%2==0))
            check((m==0)==(4*y>n))
            trials+=1
        check(length==n//4)
        check(abs(6*ev-n)<=6*n.bit_length() and abs(24*bonus-n)<=24*n.bit_length())
        pairs=set()
        for y in roots:
            x=y
            while 2*x<=n:
                check(x not in pairs and 2*x not in pairs)
                pairs.update((x,2*x))
                x*=4
        check(pairs=={j for j in range(1,n+1) if 2*j<=n or (j&-j).bit_length()%2==0})
        check(abs(3*len(pairs)-2*n)<=6*n.bit_length())
    print('Dyadic root tests',trials)

def chord():
    L=F(1)
    for p in range(3,402,2):
        if all(p%k for k in range(3,isqrt(p)+1,2)):
            L*=1+F(1,p*(p-1))
    check(L*F(401,400)<F(13,10))
    masks=[(F(1),F(1))]
    for p in [3,5]:
        masks=[(w*F(p-1,p),t) for w,t in masks]+[(F(w,p),t*F(p-1,p)) for w,t in masks]
    check(sum(w for w,t in masks)==1 and min(t for w,t in masks)>F(1,2))
    eps=F(13,10)/sum(F(w,t) for w,t in masks)-1
    check(eps==F(3,49))
    def penalty(u):
        return sum(w*min(1,(u+eps*(F(1,2)+u))/(t-F(1,2))) for w,t in masks)-F(1,3)-2*u
    knots=[F(0)]+[F(t,1+eps)-F(1,2) for w,t in masks if 2*t>1+eps]
    top=max((penalty(u),u) for u in knots)
    check(top==(-F(8,1755),F(5,39)),top)
    check(F(5,24)+F(1,24)==F(1,4) and F(1,1755)>F(1,5000))
    check(F(13,10**6)+F(1,10000)<F(1,5000))
    print('Sharp chord excess and maximizing argument',*top)
    print('Half-order controls passed')

test_rows()
test_chains()
chord()

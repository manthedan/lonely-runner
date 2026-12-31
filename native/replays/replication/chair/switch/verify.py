"""Exact cell partition, atom bounds and independent full-race checks."""
from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import sys
# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N,exact_L

def check(ok,*why):
    if not ok: raise ArithmeticError(why)

def clauses(N,D,U):
    T=max(U)
    L=max(D)
    check(3*T*L<N-L and min(U)>=2 and len(U)==2,N,D,U)
    out=defaultdict(F)
    for d in D:
        q=N-d
        singles=((f,f,F(1,T),F(d,f),2) for f in range(d,T*d) if gcd(q,f)==1)
        pairs=((N-e,d-e,max(F(1,T),F(d,N-e)),F(1),1)
               for e in D if e!=d and gcd(q,N-e)==1)
        for cells in (singles,pairs):
            for f,delta,lo,hi,mult in cells:
                if lo>=hi:continue
                check(gcd(f,q)==1 and delta!=0)
                hits=[]
                pts={lo,hi}
                for t in U:
                    for e in D:
                        if (t*(d-e))%delta:continue
                        j=t*(d-e)//delta
                        if not 0<=j<=t:continue
                        l=max(lo,F(N*j-q,t*(N-e)))
                        r=min(hi,F(N*j+q,t*(N-e)))
                        if l>=r: continue
                        pts.update([l,r])
                        hits.append((t,e,l,r))
                pts=sorted(pts)
                for l,r in zip(pts,pts[1:]):
                    seq=tuple(tuple(e for u,e,a,b in hits if u==t and a<=l and r<=b) for t in U)
                    check(max(map(len,seq))<=2)
                    if gcd(*(N-e for e in D))>1: check(max(map(len,seq))<=1)
                    if set(seq[0])&set(seq[1]): continue
                    out[seq]+=F(mult,N*q)*(r-l)
    return dict(out)

def measure(terms,S):
    return sum((v for (a,b),v in terms.items() if set(a)<=S and not set(b)&S),F(0))

def edges(terms):
    arc=defaultdict(F)
    for (a,b),v in terms.items():
        check(len(a)<=1 and len(b)<=1)
        arc[a[0] if a else -1,b[0] if b else -2]+=v
    return dict(arc)

def solve(arc):
    s,t=-1,-2
    adj=defaultdict(set)
    state=defaultdict(F)
    for (i,j),z in arc.items():
        state[i,j]+=z
        adj[i].add(j)
        adj[j].add(i)
    total=F(0)
    while True:
        prev={s:s}
        queue=deque([s])
        while queue and t not in prev:
            i=queue.popleft()
            for j in sorted(adj[i]):
                if j not in prev and state[i,j]>0:
                    queue.append(j)
                    prev[j]=i
        if t not in prev:
            S=set(prev)
            check(sum(z for (i,j),z in arc.items() if i in S and j not in S)==total)
            return total,S-{s}
        path=[]
        i=t
        while i!=s:
            path.append((prev[i],i))
            i=prev[i]
        rate=min(state[e] for e in path)
        for i,j in path:
            state[i,j]-=rate
            state[j,i]+=rate
        total+=rate

def oracle(N,D,U,S):
    V=[i for i in range(1,N) if N-i not in D]+[U[int(e in S)]*(N-e) for e in D]
    check(len(set(V))==N-1, N,D,U,S)
    check(all(v%N for v in V))
    p=exact_p_N(V,N)
    if not p: check(exact_L(V)[0]==F(1,N))
    return p

def direct():
    count=zeros=cuts=0
    for N,D,U in ((23,(1,2),(2,3)),(25,(1,2),(2,3)),(32,(1,2,3),(2,3)),
                  (42,(1,2,3),(3,4)),(58,(1,2,3,4,5),(2,3)),(61,(1,3,5),(2,3)),
                  (67,(1,3,5),(3,4)),(72,(2,4),(3,5)),(82,(2,4,6,8),(2,3)),
                  (93,(1,3,5,7,9),(2,3)),(99,(1,3,5),(3,6)),
                  (32,(2,),(2,3)),(42,(2,),(2,3)),(92,(2,8),(2,3)),(182,(2,16),(2,3))):
        terms=clauses(N,D,U)
        ps=[]
        for bits in product((0,1),repeat=len(D)):
            S={d for d,b in zip(D,bits) if b}
            actual=oracle(N,D,U,S)
            check(actual==measure(terms,S),N,D,U,S,actual,measure(terms,S))
            ps.append(actual)
            count+=1
            zeros+=int(not actual)
        if gcd(*(N-e for e in D))>1:
            val,S=solve(edges(terms))
            check(val==min(ps) and measure(terms,S)==val,N,D,U)
            cuts+=1
        if N==23:
            check(ps[0]+ps[3]-ps[1]-ps[2]==F(1,1449))
            print('First signed obstruction',N,'mixed',ps[0]+ps[3]-ps[1]-ps[2])
        if N==182:
            check(ps[0]-ps[2]==F(11,634452))
            print('One switch improvement',N,ps[0]-ps[2])
        if N==58:
            check(any(len(a)+len(b)==4 for a,b in terms))
    print('Independent full races, zero-length races, cut optimizations',count,zeros,cuts)

def structural():
    checks=0
    for N in range(21,130):
        D=(1,2)
        w=clauses(N,D,(2,3))
        mixed=measure(w,set(D))+measure(w,set())-measure(w,{1})-measure(w,{2})
        check(mixed==F(int(N%2==1)-int((N-2)%3!=0),3*N*(N-2)),N)
        checks+=1
    print('Two-hole signs tested',checks)
    D=(1,2,3,5)
    for N in (60,66,72,78):
        terms=clauses(N,D,(2,3))
        coeff=sum((-1)**(len(D)-sum(bits))*measure(terms,{d for d,b in zip(D,bits) if b})
                  for bits in product((0,1),repeat=4))
        check(coeff>0,N)
        print('Degree four example',N,coeff)
    for m in (16,41,90,160):
        N=2*(40*m+1)
        D=tuple(2*j for j in range(1,m+1))
        terms=clauses(N,D,(2,3))
        arc=edges(terms)
        val,S=solve(arc)
        base=measure(terms,set())
        choice={d for d in D if d<=m//10}
        simple=measure(terms,choice)
        check(0<val<=simple<=base and val==measure(terms,S),m)
        if m>=41: check(simple<base)
        print('Optimum by min cut',N,m,'arcs',len(arc),'switches',len(S),
              'ppm saved',int(10**6*F(base-val,base)),'prefix ppm',int(10**6*F(base-simple,base)))


def log_bounds(z):
    check(z>=1)
    u=F(z-1,z+1)
    lo=2*sum(F(u**(2*i+1),2*i+1) for i in range(24))
    return lo,lo+F(2*u**49,49*(1-u*u))

def thresholds():
    a0,a1=log_bounds(F(3,2))
    b0,b1=log_bounds(F(2))
    b0-=F(1,2)
    b1-=F(1,2)
    check(F(1,36)<a0-F(1,6)<a1-F(1,6)<F(1,3))
    gain0=gain1=F(0)
    thresholds=[]
    for cls,r,c in ((0,F(1,2),1),(1,F(1,3),3)):
        l=F(1,9)
        h=F(1,3)
        for _ in range(24):
            y=F(l+h,2)
            z0,z1=log_bounds(F(1-y,2*y))
            g0=F(1-3*y,6)+F(2*y,3)*z0
            g1=F(1-3*y,6)+F(2*y,3)*z1
            if r*g0>y*(a1-F(1,6)-F(cls,36)): l=y
            elif r*g1<y*(a0-F(1,6)-F(cls,36)): h=y
            else: raise ArithmeticError('insufficient log precision')
        print('Root',cls,'ppm bracket',int(l*10**6),int(h*10**6)+1)
        for y in [l,h]:
            mi,ma=log_bounds(F(1,1-y))
            if y==l: gain0+=c*r*(F(mi,3)-F(y,4))
            else: gain1+=c*r*(F(ma,3)-F(y,4))
        thresholds.append((l,h))
    lo,hi=F(gain0,2*b1),F(gain1,2*b0)
    print('Relative saving ppm bracket',int(lo*10**6),int(hi*10**6)+1)
    check(F(114030,10**6)<lo<hi<F(114031,10**6))
    return thresholds

def aggregate(N,m,S):
    total=F(0)
    for l in range(1,m+1):
        q=N-2*l
        price=3 if 2*l in S else 2
        base=sum((F(2*l,f)-F(1,price) for f in range(2*l,2*l*price) if gcd(q,f)==1),F(0))
        for j in range(1,(l-1)//3+1):
            if 2*j not in S or gcd(3*(l-j),q)>1: continue
            base-=F(2*l,3*(l-j))-F(1,2)
            if price==3: base-=F(1,2)-F(N+2*l,3*(N-2*j))
        total+=F(2*base,N*q)
    return total

def asymptotic():
    limits=thresholds()
    check([(int(lo*10**6),int(hi*10**6)+1) for lo,hi in limits]==[(243576,243577),(220847,220848)])
    for m in (14,29,49,72,108,160):
        n=40*m*m+1
        N=2*n
        D=tuple(range(2,2*m+1,2))
        terms=clauses(N,D,(2,3))
        base=measure(terms,set())
        val,S=solve(edges(terms))
        predicted={2*i for i in range(1,m+1) if i<m*limits[int((n-i)%3!=0)][0]}
        for A in (set(),predicted,S,set(D)):
            check(aggregate(N,m,A)==measure(terms,A),m)
        loss=measure(terms,predicted)-val
        check(loss>=0)
        print('Even sequence m, optimal saved ppm, regret ppm, symmetric difference',
              m,int(10**6*F(base-val,base)),int(10**6*F(loss,base)),len(S^predicted))

if __name__=='__main__':
    direct()
    structural()
    asymptotic()

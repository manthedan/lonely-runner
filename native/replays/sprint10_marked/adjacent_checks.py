"""Check the adjacent-count implication by sweeping real lifts at two times."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS, exact_p_N, exact_k_eff, euler_phi


def need(ok,*info):
    if not ok:
        raise ValueError(info)


def cubic(k):
    f2=k*(k-1)
    f3=f2*(k-2)
    cap=f3 if k<=4 else 6*f2-16*(k-1)+1
    return cap,cap-6*f2+16*(k-1)


def test_moments():
    for k in range(257):
        f2=k*(k-1)
        f3=f2*(k-2)
        need(f3-6*f2+16*(k-1)==(k-1)*(k-4)**2)
        cap,gap=cubic(k)
        need(0<=cap<=f3 and (gap==-16 if k==0 else
             gap==0 if k in (1,4) else gap>=1),k)
        need(max(gap,cubic(k+1)[1])>=1 or k==0,k)
    print("Cubic and quadratic cap checked",257)
    law={1:F(2,3),4:F(1,3)}
    vals=[]
    for j in (1,2,3):
        m=F(0)
        for i,w in law.items():
            t=1
            for a in range(j):
                t*=i-a
            m+=w*t
        vals.append(m)
    need(vals==[2,4,8])
    print("Moment obstruction supported on 1 and 4",*vals)


def sweep(n,core,outs,u,filtering=None):
    # Include both real translates of a center near the seam as needed.
    events=defaultdict(list)
    events[F(0)]=[]
    events[F(1)]=[]
    weights=[F(0),F(0)]
    turnover=[F(0),F(0)]
    labels=sorted(outs)
    for group,items in enumerate((core,labels)):
        for v in items:
            for j in range((v*u)//1+v+3):
                if group:
                    d=gcd(j,v)
                    if filtering is None:
                        parent=active=not any(w*d%v==0 for w in labels if w<v)
                    else:
                        parent,active=filtering(v,d)
                    need(not active or parent)
                    if not parent:
                        continue
                    if j<v:
                        for ix,use in enumerate((parent,active)):
                            if use:
                                weights[ix]+=F(2,n*v)
                                turnover[ix]+=min(u,F(2,n*v))
                else:
                    active=False
                for side in (0,1):
                    left=max(F(0),F(n*j-1,n*v)-u*side)
                    right=min(F(1),F(n*j+1,n*v)-u*side)
                    if left<right:
                        event=(group,side,v,j,active)
                        events[left].append((1,event))
                        events[right].append((-1,event))
    keys=sorted(events)
    sets=[set(),set()]
    smaller=[set(),set()]
    raw=[0,0]
    mass=[F(0),F(0)]
    changes=[F(0),F(0)]
    blocked=F(0)
    both=F(0)
    departure=F(0)
    pair_cost=F(0)
    edges=Counter()
    law=Counter()
    for a,b in zip(keys,keys[1:]):
        for sign,(group,side,v,j,use) in events[a]:
            if not group:
                raw[side]+=sign
            else:
                for flag,places in ((True,sets),(use,smaller)):
                    if flag:
                        if sign==1:
                            places[side].add((v,j))
                        else:
                            places[side].remove((v,j))
        dt=b-a
        for ix,places in enumerate((sets,smaller)):
            mass[ix]+=dt*len(places[0])
            changes[ix]+=dt*len(places[0]-places[1])
        k=len(sets[0]^sets[1])
        pair_cost+=dt*k*(k-1)
        x,y=map(len,smaller)
        if raw[0]==0:
            law[x]+=dt
            if not sets[0]:
                blocked+=dt
            if raw[1]==0:
                both+=dt
                d=len(smaller[0]-smaller[1])
                departure+=dt*d
                if d==1 and k==1:
                    need(y+1==x)
                    edges[y]+=dt
    need(mass==weights and changes==turnover)
    need(sum(law.values())==(exact_p_N(core,n) if core else 1))
    need(departure<=sum(edges.values())+pair_cost)
    need(all(w<=min(law[y],law[y+1]) for y,w in edges.items()))
    if filtering is None:
        need(blocked==exact_p_N(list(core)+labels,n))
        need(mass[0]==F(2,n)*exact_k_eff(labels))
    return law,edges,weights,departure,pair_cost


def main():
    test_moments()
    count=0
    for speeds,n in CANONICAL_SETS.values():
        v=sorted(speeds)
        for cut in (0,len(v)//2):
            for u in (F(1,n*max(v)),F(17,5*n)):
                law,edges,m,d,p=sweep(n,v[:cut],v[cut:],u)
                count+=1
    print("Canonical project cases with two real lifts and oracle agreement",count)
    for n in (16,24,32,48):
        q=[v for v in range(n//4+1,n//2+1) if v%2==1]
        for step in (1,5):
            # In the resonant case the entire active count vanishes on U.
            def filtering(v,d):
                parent=gcd(d,v//(2*step))==1
                return parent,parent and d%2==0
            law,edges,m,d,p=sweep(n,q,[2*step*v for v in q],
                                F(1,n*n*step),filtering)
            need(m[0]==2*m[1] and m[1]>0)
            if step==1:
                need(not edges and not any(k>0 for k in law))
            if n==32:
                print("Core",q,"step",step,"parent and active means",*m,
                      "clear",sum(law.values()),"active and clear",sum(law.values())-law[0])
    # At a polynomially selected core, retain a nonmonotone subset.
    def custom(v,d):
        return (gcd(d,v//2)==1,d==2)
    for n in (13,19,23):
        core=[q for q in range(1,n//2+1) if (q*q+3*q)%11<=6]
        outs=[2*i for i in range(1,4*n,2)]
        law,edges,m,d,p=sweep(n,core,outs,F(1,4*n*n),custom)
        need(m[0]==2*m[1] and len(edges)>=2)
        print("Nonmonotone mask",n,"support",sorted(law),"downward edges to",sorted(edges))
    # At fixed n the lower bound can be negative even with genuine edges.
    # Compare the failed trial at 32 with the smaller shift at 128.
    n=13
    q=[v for v in range(1,n//2+1) if (v*v+3*v)%11<=6]
    outs=[2*i for i in range(1,4*n,2)]
    law,edges,m,d,p=sweep(n,q,outs,F(1,32*n*n),custom)
    need(0<d<p and edges,d,p)
    print('Negative bound at 1/(32 n^2)',n,d-p)
    law,edges,m,d,p=sweep(n,q,outs,F(1,128*n*n),custom)
    need(d>p>0,d,p)
    print("Signed sweep lower bound",n,"departures",d,"pair cost",p,"difference",d-p)


if True:
    main()

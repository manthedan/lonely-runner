"""Exact original-list pressure tests. No finite check certifies a limiting theorem."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import comb, gcd, lcm
from pathlib import Path
from itertools import combinations, product
import sys

for parent in Path(__file__).resolve().parents:
    candidate = next((p for p in (parent/"base"/"native", parent/"native")
                      if (p/"oracle.py").is_file()), None)
    if candidate is not None:
        sys.path.insert(0, str(candidate))
        break
from oracle import (CANONICAL_SETS, exact_p_N, exact_L, exact_k_eff, dist_to_int,
                    verify_g2_barrier_exact, verify_f_kill_mass, verify_239_240_exact)


def need(condition, msg):
    if not condition:
        raise ValueError(msg)


def energy(V):
    return sum(m*m for m in Counter(v+w for v in V for w in V).values())


def elect(V):
    owners = {}
    for v in sorted(V):
        for n in range(v):
            owners.setdefault(F(n,v), v)
    counts = Counter(owners.values())
    weight = {v: F(counts[v], v) for v in V}
    need(sum(weight.values()) == exact_k_eff(V), 'oracle election mismatch')
    return owners, weight


def turnover(M, weights, N, u):
    if not u:
        return F(0)
    # Each interval contributes its lost length up to the break 2/(Nv).
    slope = sum(v*weights[v] for v in M)
    prev = F(0)
    left = u
    for v in sorted(M, reverse=True):
        br = F(2,N*v)
        if (br-prev)*slope >= left:
            return prev + F(left,slope)
        left -= (br-prev)*slope
        slope -= v*weights[v]
        prev = br
    raise ValueError('no turnover solution')


def measure(V, N, d=2, J=4, K=8, median=None, loss=None):
    speeds = sorted(V)
    need(len(set(V)) == len(V) <= N and 2<N and J>0, 'domain')
    if median is None:
        median = speeds[len(V)//2]
    need(speeds[(len(V)-1)//2] <= median <= speeds[len(V)//2], 'median')
    owners, weights = elect(speeds)
    M = {v for v in V if d*v >= median and v <= d*median}
    L = {v for v in V if d*v < median}
    top = set(V)-M-L
    def mass(U):
        return F(2,N)*sum(weights[v] for v in U)
    t, s, fast = mass(M), mass(L), mass(top)
    w = t-1
    u, c = (F(0),5) if w <= 0 else ((w,F(4,w)-3) if w < F(1,3) else (F(1,3),5))
    if loss is not None:
        u = loss
    need(u <= t, 'loss')
    h = t-u
    delta = turnover(M,weights,N,u)
    Q = lcm(N*lcm(*V),delta.denominator*J)
    step = int(Q*delta)//J
    need(J*step == Q*delta, 'mesh denominator')
    events = defaultdict(list)
    def add(left,right,key):
        if right <= left:
            return
        need(right-left < Q, 'interval too long')
        a,b = left%Q,right%Q
        events[a].append((key,1))
        events[b].append((key,-1))
        if a>b:
            events[0].append((key,1))
            events[Q].append((key,-1))
    for center,v in owners.items():
        loc,rad = int(center*Q), Q//(v*N)
        a,b = loc-rad,loc+rad
        add(a,b,0)                    # full original count
        if v in L:
            add(a,b,1)
        if v in M:
            add(a,b,2)
            add(a,b-J*step,3)         # same real lift, never a wrapped return
            for i in range(J):
                add(max(a,b-(i+1)*step),b-i*step,4+2*i)
                add(a-(i+1)*step,min(a,b-(i+1)*step),5+2*i)
    now = [0]*(4+2*J)
    sums = Counter()
    prev = 0
    for z in sorted(set(events)|{0,Q}):
        D,y,m,x = now[:4]
        length = z-prev
        need(0<=x<=m and 0<=y and m+y<=D, 'arc count')
        xx = x*(x-1)
        xxx = xx*(x-2)
        for name,value in (('full',D),('slow',y),('middle',m),('short',x),
                           ('xx',xx),('xy',x*y),('xxx',xxx),('xxy',xx*y),
                           ('joint',int(y+x==0)),('burst',(D-2)*(D-3)*int(D>=5)),
                           ('local',int(y+m>=5 and m>=2)),
                           ('cutpure',xxx*int(D<=K)),('cutmix',xx*y*int(D<=K))):
            sums[name] += length*value
        sums['mesh'] += length*sum(now[4+2*i]*now[5+2*i] for i in range(J))
        for key,change in events[z]:
            now[key] += change
        prev = z
    need(not any(now), 'sweep closure')
    E = {k:F(v,Q) for k,v in sums.items()}
    need((E['full'],E['slow'],E['middle'],E['short']) == (t+s+fast,s,t,h), 'first moments')
    cost = delta*sum(v*weights[v] for v in L)+E['mesh']
    lower = F(6*E['xx']-16*(h-1)+16*(E['xy']-s)-E['xxx']-8*E['xxy'],16)
    p = exact_p_N(speeds,N)
    need(lower <= E['joint'] <= cost+(J+1)*(p+fast), 'finite certificate')
    score = E['cutpure']+c*E['cutmix']-h**3-c*h*h*s
    return dict(p=p, t=t, s=s, u=u, b=median, fast=fast, h=h, Q=E['burst'],
                local=E['local'], cert=F(lower-cost,J+1)-fast, excess=score,
                c=c, E=energy(V), EM=energy(M), EW=energy([v for v in M if 4*weights[v]>=1]))


def compare_scores(V,W,N,K):
    # The full-count cutoff is evaluated at the midpoint of the two sites.
    need(set(W)<=set(V) and N<2*len(W)<=2*len(V)<=2*N,'cutoff domain')
    z=F(2*len(W),N)-1
    r=1+F(3,5)*z
    delta=turnover(W,{v:F(1) for v in W},N,F(2,5)*z)
    x=N*delta*F(1,2)
    need(sum(min(v*x,1) for v in W)==F(N,5)*z,'exact raw cost')
    full,f=elect(V)
    sub,fsub=elect(W)
    Q=lcm(N*lcm(*V),2*delta.denominator)
    half=int(delta*Q*F(1,2))
    ev=defaultdict(list)
    for i,centers in enumerate([full,sub]):
        for center,v in centers.items():
            loc=int(center*Q)
            wide=Q//(v*N)
            for j,rad in [(i,wide),(i+2,wide-half)]:
                if rad<=0 or (j>=2 and v not in W):
                    continue
                a,b=(loc-rad)%Q,(loc+rad)%Q
                ev[a].append((j,1))
                ev[b].append((j,-1))
                if a>b:
                    ev[0].append((j,1))
                    ev[Q].append((j,-1))
    now=[0]*4
    prev=0
    sums=[0]*4
    B=T=0
    for t in sorted(set(ev)|{0,Q}):
        length=t-prev
        D,d,Z,X=now
        need(0<=Z<=X<=d<=D,'midpoint inclusion')
        B+=length*Z*(Z-1)*(Z-2)*int(D<=K)
        T+=length*X*(X-1)*(X-2)*int(d<=K)
        for j in range(4):
            sums[j]+=length*now[j]
        for j,change in ev[t]:
            now[j]+=change
        prev=t
    need(not any(now) and B<=T and (set(V)!=set(W) or B==T),'cutoff comparison')
    for i,weights in enumerate([f,fsub]):
        h=F(2,N)*sum(weights[v]*max(1-v*x,0) for v in W)
        need(F(sums[i+2],Q)==h<=r and F(sums[i],Q)==F(2,N)*sum(weights.values()),'cutoff means')
    return F(B,Q),F(T,Q),r


def cutoff_examples():
    V=[1,2,3,4,17,19,23,25,26,29,30,31]
    W=V[4:]
    B,T,r=compare_scores(V,W,13,8)
    print('Midpoint cut on N=13, W=high block. B',B,'T',T,'r',r)
    V=list(range(192,203))
    B,T,r=compare_scores(V,V,12,11)
    b,t,_=compare_scores(V,V,12,10)
    y=measure(V,12,d=2,K=11)
    need(T-r**3>F(1,2) and t-r**3<0 and y['excess']>F(2,3) and y['p']>F(1,8),'positive scores with a gap')
    print('N=12, original [192,202], K=11, p>1/8, B-r^3>1/2, S>2/3. K=10 makes B-r^3 negative.')
    n=strict=0
    for V in combinations(range(1,9),5):
        for W in [V,*combinations(V,4)]:
            for K in [3,4,8]:
                B,T,r=compare_scores(V,W,6,K)
                n+=1
                strict+=B<T
                if K==3:
                    need(T<=r*r,'K=3')
    need(strict>0,'no strict midpoint comparisons')
    print('B_K(V,W) <= T_K(W) on',n,'original-list tests, strict in',strict)


def cutoff_algebra():
    for n in range(51):
        poly=(n-1)*(n-4)*(n-5)
        need(poly>=-20*int(n==0) and poly==n*(n-1)*(n-2)-7*n*(n-1)+20*n-20,'polynomial')
    def gap(z):
        return F(40,7)*z-F(8,5)*z*z-(1+F(3,5)*z)**3
    need(min(gap(F(2,5)),gap(F(1)))==F(16,875)>F(3,200)>F(1,100),'large z')
    for j in range(1,401):
        z=F(j,1000)
        r=1+F(3,5)*z
        A=r-1+F(2,25)*z
        need(4*A-r==-1+F(53,25)*z<0,'derivative')
        excess=z*(F(r**4,A)-2*r*r)-r**3
        need(excess==r*r*(F(8,17)-F(71,85)*z+F(9,17)*z*z)>=F(58,425),'small z')
    print('Cutoff margins',F(16,875),F(58,425),'both exceed',F(3,200))
    patterns=0
    J=7
    def lost(i):
        return 3*min(i,2)+2*min(i,5)+min(i,9)
    d=[lost(i)-lost(i-1) for i in range(1,J+1)]
    for n in range(1,8):
        for bits in product((0,1),repeat=n):
            starts=[j for j,b in enumerate(bits) if not b]
            if not starts:
                continue
            patterns+=1
            cost=0
            for i in range(1,J+1):
                returns=[next(l for l in range(i,i+n) if not bits[(j+l)%n]) for j in starts]
                need(sum(l-i for l in returns)<=i*sum(bits),'run estimate')
                cost+=d[i-1]*sum(map(lost,returns))
            need(2*cost<=n*(lost(J)**2+sum(a*a for a in d)),'mesh comparison')
    print('Stationary recurrence estimate on',patterns,'binary periodic words with a miss, mesh',J)


if __name__=='__main__':
    cutoff_examples()
    cutoff_algebra()

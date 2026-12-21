"""Exact arithmetic diagnostics for the report. Python standard library only."""
from fractions import Fraction as F
from math import gcd, lcm, prod, comb, isqrt
from itertools import combinations, combinations_with_replacement, product
from random import Random
from collections import defaultdict

def dist(x):
    return min(x%1,(-x)%1)

def ML(v,shift=None):
    # Opposite active slopes. Include i=j for individual apices.
    shift=shift or [F(0)]*len(v)
    ts={F(0)}
    for i,j in combinations_with_replacement(range(len(v)),2):
        s=v[i]+v[j]
        ts.update((n-shift[i]-shift[j])/F(s)%1 for n in range(s))
    return max((min(dist(t*a+b) for a,b in zip(v,shift)),t) for t in ts)

def farkas(v,shift=None):
    # Independent finite lift minimax including endpoints
    shift=shift or [F(0)]*len(v)
    best=F(1)
    def dfs(i,left,right,cost):
        nonlocal best
        if cost>=best: return
        if i==len(v):
            best=cost
            return
        a=v[i]
        for n in range(-1,a+2):
            b=F(2*n+1,2)-shift[i]
            lo=max(left,(b-F(1,2))/a)
            hi=min(right,(b+F(1,2))/a)
            if lo>hi: continue
            c=max(cost,-b,b-a)
            for j,d in enumerate(lifts):
                c=max(c,abs(v[j]*b-a*d)/(a+v[j]))
            lifts.append(b)
            dfs(i+1,lo,hi,c)
            lifts.pop()
    lifts=[]
    dfs(0,F(0),F(1),F(0))
    return F(1,2)-best

def tri(v,h,center):
    # Unnormalized tents. Exact integral of product of linear splines.
    cuts={F(0),F(1)}
    for a in v:
        for s in (center-h,center,center+h):
            cuts.update((n+s)/a%1 for n in range(a))
    def vals(t):
        return [max(0,1-dist(t*a-center)/h) for a in v]
    cuts=sorted(cuts)
    ans=F(0)
    prev=vals(0)
    for l,r in zip(cuts,cuts[1:]):
        curr=vals(r)
        if all(x or y for x,y in zip(prev,curr)):
            p=[F(1)]
            for x,y in zip(prev,curr):
                p=[u*x+w*(y-x) for u,w in zip(p+[0],[0]+p)]
            ans+=(r-l)*sum(c/(i+1) for i,c in enumerate(p))
        prev=curr
    return ans/h**len(v)

def cyclic(v,N,L):
    # Exact DFT in Z[z]/(z^(N/2)+1), N a power of two.
    n=N//2
    def mul(f,g):
        h=[0]*n
        for i,a in enumerate(f):
            for j,b in enumerate(g):
                h[(i+j)%n]+=a*b*(1 if i+j<n else -1)
        return h
    weights=[]
    for m in range(N):
        p=[0]*n
        for d in range(1-L,L):
            i=(d*m)%N
            p[i%n]+=(L-abs(d))*(1 if i<n else -1)
        weights.append(p)
    dp={(0,0):[1]+[0]*(n-1)}
    for a in v:
        new=defaultdict(lambda:[0]*n)
        for (u,b),p in dp.items():
            for m,w in enumerate(weights):
                z=new[(u+a*m)%N,(b+m)%2]
                for i,c in enumerate(mul(p,w)): z[i]+=c
        dp=new
    for b in range(2):
        assert not any(dp[0,b][1:])
        # cyclic relation weight denominator is L^(2k)
    for c in (0,n):
        spectral=dp[0,0][0]+(1 if c==0 else -1)*dp[0,1][0]
        true=sum(prod(N*max(0,L-min((t*a-c)%N,(c-t*a)%N)) for a in v)
                 for t in range(N))
        assert N*spectral==true

def rank(rows):
    piv={}
    for row in rows:
        a=list(map(F,row))
        for i in range(len(a)):
            if a[i]:
                if i not in piv:
                    piv[i]=[x/a[i] for x in a]
                    break
                a=[x-a[i]*y for x,y in zip(a,piv[i])]
    return len(piv)

def odds(v,R,metric):
    # exact integer ball, counting both signs
    rows=[]
    def visit(i,u,rem,m):
        a=v[i]
        if i==len(v)-1:
            if u%a: return
            x=-u//a
            if abs(x)**metric<=rem and (sum(m)+x)%2:
                rows.append(m+(x,))
            return
        d=isqrt(rem) if metric==2 else rem
        for x in range(-d,d+1):
            visit(i+1,u+a*x,rem-abs(x)**metric,m+(x,))
    visit(0,0,R,())
    return rows

def odd_min(v):
    if all((x//gcd(*v))%2 for x in v): return 'inf'
    # exact Cayley graph BFS on the double cover
    prev={0}
    for n in range(1,2001):
        prev={x+d for x in prev for a in v for d in (a,-a)}
        if n%2 and 0 in prev: return n
    raise AssertionError('unexpected diameter')

def signed(v):
    # Polynomial L2 and signed weight identities
    def energy(w):
        counts={0:1}
        for a in w:
            new=defaultdict(int,counts)
            for x,c in counts.items(): new[x+a]-=c
            counts=new
        return F(sum(c*c for c in counts.values()),2**len(w))
    D=energy(v)
    rows=[m for m in product((-1,0,1),repeat=len(v)) if sum(x*a for x,a in zip(m,v))==0]
    k=len(v)
    assert D==sum(F(-1,2)**sum(map(abs,m)) for m in rows)>0
    J=2*sum(energy(v[:i]+v[i+1:]) for i in range(k))-k*D
    assert J==sum((k-2*sum(map(abs,m)))*F(-1,2)**sum(map(abs,m)) for m in rows)
    return D,J,[m for m in rows if sum(m)%2]

def ord2(x):
    return (x&-x).bit_length()-1

def digits(v,delta):
    # Greedy blocks, can also skip unoccupied upper levels.
    e=[ord2(x) for x in v]
    hi=max(e)+1
    t=F(0)
    while hi:
        best=None
        for lo in range(hi):
            b=hi-lo
            ids=[i for i,u in enumerate(e) if lo<=u<hi]
            bound=sum((1<<(e[i]-lo))*(-(-(2*delta*(1<<(hi-e[i])))//1)) for i in ids)
            if bound<2**b:
                best=lo,b,ids,bound
                break
        if best is None: return False
        lo,b,ids,bound=best
        tt=[t+F(a,2**hi) for a in range(2**b)]
        good=[z for z in tt if all(dist(z*v[i])>=delta for i in ids)]
        assert len(good)>=len(tt)-bound
        t=good[0]
        hi=lo
    assert min(dist(t*a) for a in v)>=delta
    return True

def bh(v,h):
    xs=[sum(a) for a in combinations_with_replacement(v,h)]
    return len(xs)==len(set(xs))

def family(name,v):
    k=len(v)
    d=F(1,k+1)
    h=F(1,2)-d
    L,t=ML(v)
    assert L==farkas(v)
    h0,h1=tri(v,h,F(0)),tri(v,h,F(1,2))
    E,O=(h0+h1)/2,(h0-h1)/2
    assert E>=1 and O>=0 and (E>O)==(L>d)
    D,J,R=signed(v)
    # pi^2 < 10 and tan x <= x/(1-x^2/2) for this range
    w=10*d*d/(1-5*d*d)**2
    if D>w*J: assert L>d
    ell=odd_min(v)
    rad=F(k,4*h*h)
    rows=odds(v,(rad.numerator-1)//rad.denominator,2)
    if L<=d: assert rows
    if ell=='inf':
        assert O==0 and L==F(1,2)
    else:
        assert O>0 and L<=F(1,2)-F(1,2*ell)
        assert F(1,2)-F(k,2*ell)<=L
    for m in rows+R:
        ee=min(ord2(a) for x,a in zip(m,v) if x)
        assert sum(x for x,a in zip(m,v) if ord2(a)==ee)%2==0
        assert any(x%2 and ord2(a)>ee for x,a in zip(m,v))
    dy=digits(v,d)
    if dy: assert L>=d
    print(name,v,'ML',L,'t',t,'odd_girth',ell,'signed_odd',len(R),
          'short_odd_rank',rank(rows),'O<1',O<1,'E>O',E>O,'cot',D>w*J,'digits',dy)
    return E,O

def main():
    rng=Random(907)
    data=[
        ('initial',tuple(range(1,7))),('dilated',tuple(range(2,13,2))),
        ('odd',(1,3,5,7,9,11)),('powers2',(1,2,4,8,16,32)),
        ('powers3',(1,3,9,27,81)),('prime_powers',(4,8,9,25,27,49)),
        ('Sidon',(1,2,5,11,13,18)),('B3',(1,4,16,64,256)),
        ('lacunary',(1,3,8,21,55)),('tower',(3,10,12,40,48,160)),
        ('coprime',(2,3,5,7,11,13)),('high',(23,24,25,26,27)),
        ('dense',(1,2,3,4,5,7,8,9)),('strict',(1,2,3,4,5,7,8,10,11))]
    assert bh(data[6][1],2) and bh(data[7][1],3)
    assert all(gcd(a,b)==1 for a,b in combinations(data[10][1],2))
    data += [('random'+str(i),tuple(sorted(rng.sample(range(1,43),6)))) for i in range(6)]
    stats=[family(*row) for row in data]
    assert stats[0]==stats[1]
    for i in (0,2,3,6,10,11,12,13):
        print('theta',data[i][0],*stats[i])
    for v,s,n,target in [((1,2,3,4,5),(0,46,38,47,72),94,F(15,94)),
                         ((2,3,4,5,6,8),(0,29,17,0,16,22),30,F(2,15))]:
        shift=[F(x,n) for x in s]
        assert ML(v,shift)[0]==farkas(v,shift)==target<F(1,len(v)+1)
    for k in range(2,6):
        for v in combinations(range(1,10),k):
            L,t=ML(v)
            assert L==farkas(v)
            if L<F(1,2):
                cap=F(k,4*(F(1,2)-L)**2)
                # rational thresholds including the actual maximum when small
                if cap<=26:
                    assert odds(v,(cap.numerator-1)//cap.denominator,2)
            if k<=4:
                cyclic(v,8,3)
            if k<=3:
                s=[F(rng.randrange(11),11) for _ in v]
                assert ML(v,s)[0]==farkas(v,s)
    print('finite cyclic DFT and two exact optimizers passed')
    extra()

if __name__=='__main__':
    from structural import extra
    main()

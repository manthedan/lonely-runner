"""Exact path minima, two contact budgets, and the scalar threshold."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from base_native import oracle

def check(condition, reason):
    if not condition:
        raise ValueError(reason)

R0=F(20,33)
K=20
HALF=F(1,2)

def states(r):
    return sorted({F(0),1-r,r,F(1)})

def step(opt, grid, c, h, out, w):
    return {z:min(cost for y,cost in opt.items() if y+z>=1)
            + c*z + max(0,z+h-1) + w*max(0,out-z) for z in grid}

@lru_cache(None)
def path(k,d,e,w,r,s=0):
    # s=0 uses only scalar marginals. s=1,2 normalizes the left digit to 1.
    u=3*r/2 if s else r
    check(HALF<=u<=1, "density")
    grid=states(u)
    total=F(0)
    for m in range(3 if s else 1):
        opt={x:e*x for x in grid}
        for j in range(1,k+d+1):
            v=m<<j
            h=u if not s or (1+v)%3 else 0
            out=u if d and j==k and (not s or (s-2*v)%3) else 0
            opt=step(opt,grid,w if j<=k else 0,h,out,w)
        total+=min(opt.values())
    return total/(3 if s else 1)

@lru_cache(None)
def bound(k,d,e,w,s,boost):
    z=path(k,d,e,w,R0,s)
    if not boost:
        return z
    check(w>=2,"weight")
    r=R0
    theta=r-F(1,3) if s else F(4,5)*r*r
    chi=(F(3,2) if s else 1)*r*r
    if (k,d)==(1,1):
        z=max(z,w*r+theta+e*(1-r))
    if (k,d,e)==(2,1,1):
        z=max(z,w+2*r+theta-chi)
    if (k,d,e)==(4,0,1):
        z=max(z,2*w+r+theta)
    return z

def pieces(k,a):
    L=F(1,2**(k+1))
    for d,lo,hi in [(0,L*(1+a),2*L),(1,L,L*(1+a))]:
        cut=min(max(lo,a),hi)
        yield d,1,cut-lo
        yield d,0,hi-cut

def price(a,w,s,boost,r=R0):
    v=-a-w*(1-r)
    for k in range(K):
        for d,e,length in pieces(k,a):
            v+=length*(bound(k,d,e,w,s,boost) if boost else path(k,d,e,w,r,s))
    return v/2

def contacts():
    cuts={F(1,2**i) for i in range(1,K+1)} | {F(1,2**i-1) for i in range(1,K+1)}
    results=[]
    for s in (0,1,2):
        switch=F(11,40) if s else F(1,4)
        for lo,hi,w in [(F(0),F(1,8),1),(F(1,8),switch,2),(switch,F(3,10),3)]:
            for a in sorted({lo,hi}|{x for x in cuts if lo<x<hi}):
                val=price(a,w,s,w>=2)
                results.append((val,a,s,w))
    print("CRT endpoints",len(results),"minimum (gap, width, digit, weight)",min(results))
    check(len(results)==125,"endpoint count")
    check(min(results)==(F(194467,2768240640),F(11,40),2,3),"CRT lower bound")
    check(R0*F(33,10)/6==F(1,3),"large width cutoff")
    check(F(1,16)+F(1,8)<F(1,5),"odd prime tail")
    # Exhaust binary choices for the strengthened short paths.
    for w in (2,3):
        for k,d,e in ((1,1,0),(1,1,1),(2,1,1),(4,0,1)):
            l=k+d
            for mask in range(1<<(l+1)):
                h=[(mask>>j)&1 for j in range(l+1)]
                b=h[0]
                if k==1:
                    rhs=w*b+h[1]*h[2]+e*(1-b)
                elif k==2:
                    rhs=w+b*(1+h[2])+max(h[1],h[3])-b
                else:
                    rhs=2*w+h[1]+h[3]*h[4]
                for bits in range(1<<(l+1)):
                    v=[(bits>>j)&1 for j in range(l+1)]
                    if any(v[j]+v[j-1]<1 for j in range(1,l+1)):
                        continue
                    cost=e*v[0]+sum(v[j]*h[j] for j in range(1,l+1))
                    cost+=w*(sum(v[1:k+1])+d*b*(1-v[k]))
                    check(cost>=rhs,"binary bonus")
                    slope=sum(v[1:k+1])+d*b*(1-v[k])
                    check(slope>=(b if k==1 else k//2),"bonus slope")

def scalar(a,w,r):
    check(F(1,5)<=a<=F(1,3) and r in (HALF,1),"central domain")
    v=-a-w*(1-r)
    for k in range(8):
        for d,e,length in pieces(k,a):
            v+=length*path(k,d,e,w,r)
    grid=states(r)
    opt={x:x for x in grid}
    snapshots=[]
    for i in range(12):
        snapshots.append(opt)
        opt=step(opt,grid,w,r,0,w)
    for k in (8,9):
        inc={snapshots[k+1][x]-snapshots[k-1][x] for x in grid}
        check(len(inc)==1,"tail state periodicity")
        delta=inc.pop()
        for d,e,length in pieces(k,a):
            if length:
                check(e==1 and path(k+2,d,e,w,r)-path(k,d,e,w,r)==delta,"terminal increment")
                v+=length*(F(4,3)*path(k,d,e,w,r)+F(4,9)*delta)
    return v/2

def threshold():
    formulas={2:(-19,32,-7,8,24),3:(-107,175,-29,49,96),
              F(5,2):(-61,101,-19,27,64)}
    for a in (F(1,5),F(1,4),F(1,3)):
        for r in (HALF,F(1)):
            for w,(b,c,d,f,n) in formulas.items():
                check(scalar(a,w,r)==F(b+c*r+(d+f*r)*a,n),"closed form")
            check(2*scalar(a,F(5,2),r)==scalar(a,2,r)+scalar(a,3,r),"common optimizer")
    poly=lambda r:28*r*r+37*r-33
    for r in (F(0),HALF,F(1)):
        check((32*r-19)*(49*r-29)-(175*r-107)*(8*r-7)==6*poly(r),"resultant")
    lo,hi=F(61015,100000),F(61016,100000)
    check(poly(lo)<0<poly(hi) and R0<lo<hi<F(11,18),"root isolation")
    for r in (lo,hi):
        check(F(1,5)<(32*r-19)/(7-8*r)<F(1,4),"critical width")
    low=min(price(a,w,0,False,F(61,100)) for w,x,y in [(1,F(0),F(1,8)),(2,F(1,8),F(1,5))]
            for a in {x,y}|{F(1,2**i-j) for i in range(1,K+1) for j in (0,1) if x<F(1,2**i-j)<y})
    check(low==F(4182443,1048576000),"small widths")
    print("small scalar widths",low)
    # Check the scalar bound at 11/18 using a dual on (common gap, width).
    r=F(11,18)
    A=[]; b=[]
    for w in (2,3):
        p,q,d,f,n=formulas[w]
        A.append([1,-F(d+f*r,n)])
        b.append(F(p+q*r,n))
    g=oracle.verify_lp_dual_exact(A,b,[1,0],[F(17,169),F(152,169)])
    check(g==F(11,6084),"contact dual")
    print("scalar two-row margin at 11/18",g)

def witness():
    # Signed budget upper bounds at S={3,5}, both endpoints 1 mod 15.
    a=F(1,3)
    L,R=-a,-F(7,15)
    for k in range(12):
        for d,e,length in pieces(k,a):
            if not length:
                continue
            for m in range(15):
                opt={0:(0,0,0),1:(2*e,e,0)}
                for j in range(1,k+d+1):
                    nxt={}
                    for v in (0,1):
                        _,l,r=min(cost for x,cost in opt.items() if x+v>=1)
                        l+=v*(gcd(1+(m<<j),15)==1)
                        r+=v*(j<=k)+(1-v)*d*(j==k)*(gcd(1-(m<<(j+1)),15)==1)
                        nxt[v]=(2*l+3*r,l,r)
                    opt=nxt
                _,l,r=min(opt.values())
                L+=length*l/15
                R+=length*r/15
    L=(L+F(15,4096))/2
    R=(R+F(13,4096))/2
    check((L,R)==(F(-69,2048),F(-2059,368640)),"mod 15 witness")
    print("reduced contacts at 8/15 upper bounds",L,R)
    for r in (HALF,F(1,3),F(0)):
        check(max(F(1,2)+r-1,0)==max(r-F(1,2),0)==0,"half chain")
        check(F(1,4)<=(1-r)/2,"small density")

def counts():
    # Right prefix cancellation and the disjoint next interval.
    checked=0
    for n in range(16,129):
        for D in range(1,n//4+2):
            if (2*n+D)%2==0:
                continue
            q=2*n+D
            check(4*D<q,"right range")
            evens=set(range(2,D+1,2))
            rest={2*h for h in evens if 2*h>D}
            check(not rest&evens and len(rest)==len(evens)-D//4,"right split")
            paired={v for v in evens if 2*v<=D and (v&-v).bit_length()%2==0}
            check(not paired.intersection(2*v for v in paired),"odd valuation pairs")
            free={v for v in evens if 2*v>D and v%4==2}
            check(not free.intersection(paired|{2*v for v in paired}),"retained top")
            check(all((q-2*v)%8==(q-4)%8 for v in free),"left odd class")
            for h in range(1,D+1):
                if h%2:
                    continue
                for z in range(4):
                    check(max(0,z-1)-(z==0)==z-1,"signed telescope")
                checked+=1
    check(checked>0,"empty replay")
    print("index checks",checked)

def endpoints():
    # Enumerate the outward comparison, including q just beyond height.
    cases=0
    for n in range(40,121):
        cap=9*n//4
        for D in range(1,n//4+2,2):
            q=2*n+D
            check(q+cap<5*n and 4*D<q,"compact endpoint")
            for h in range(1,q//2+1):
                for v in [2*h+j*q for j in (-2,-1,0,1)]:
                    if abs(v)>cap:
                        continue
                    classified=(v==2*h and h<=D) or (v==2*h-q and
                                  (-v<=D or n-D<=h<=3*n//4))
                    if abs(v)<=D:
                        check(classified,"small lift")
                        cases+=1
                        continue
                    for ell in (3,4):
                        for j in range(-3,2):
                            t=ell*h+j*q
                            if abs(t)<=cap and t*v<0 and (ell*n-q)*abs(v)<=D*abs(t):
                                check(classified,"outward escape")
                                cases+=1
    check(cases>0,"endpoint coverage")
    print("endpoint lift comparisons",cases)

def stress():
    for C in [F(9,4),F(17,8),F(33,16),F(201,100)]:
        b=C-2
        check(2*b<=HALF and 2-2*b>=F(3,2) and C+2*b<3,"windows")
        for Q in (12,24,36,72,120):
            r=F(2*sum(gcd(j,Q)==1 for j in range(Q)),Q)
            if Q==120:
                check(r==F(8,15),"mixed residue density")
            else:
                check(r==F(2,3) and 3*r==2,"prime 3 boundary")
    print("four heights, five modulus densities OK")

if __name__=="__main__":
    contacts()
    threshold()
    witness()
    counts()
    endpoints()
    stress()

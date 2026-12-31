"""Exact finite tests for the scattered-hole formula and the variational calculation."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import sys
# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N,exact_L,euler_phi

def check(ok,*why):
    if not ok:
        raise ArithmeticError(why)

def terms(N,Q,H,extras):
    base=[w for w in range(1,N) if w not in H]
    cuts=[(v//gcd(v,Q),Q//gcd(v,Q)) for v in extras]
    p=F(0)
    counted=0
    for q in H:
        d=N-q
        retain=max([F(q,w) for w in base if w%q==0]+[F(0)])
        for h in range(q):
            if gcd(h,q)!=1: continue
            f=d+((-pow(h,-1,q)-d)%q)
            check(d<=f<N and (h*f+1)%q==0)
            cap=F(d,f)
            for j in range(Q):
                a0=h+q*j
                lo=max([retain]+[F(q*b,a) for a,b in cuts if a%q==0 and a0%b==0])
                p+=F(2,Q*N*q)*max(0,cap-lo)
                counted+=1
    return p,counted

def finite():
    cases=rows=below=above=0
    witnesses={}
    for N in range(5,13):
        for m in (1,2):
            for H in combinations(range(1,N),m):
                for Q,ext in ((1,[2*N+1-j for j in range(m)]),
                              (2,[2*j+1 for j in range(m)]),
                              (3,[2*N+1+j*3+(N%3==1) for j in range(m)])):
                    V=[Q*t for t in range(1,N) if t not in H]+ext
                    check(len(set(V))==N-1 and all(v%Q or v>=N*Q for v in ext))
                    c,n=terms(N,Q,H,ext)
                    p=exact_p_N(V,N)
                    check(-12*m*m<=(p-c)*N*N<=12*m*(m-1))
                    if p<c:
                        below+=1
                        witnesses.setdefault("below",(N,Q,H,ext,p,c))
                    if p>c:
                        above+=1
                        witnesses.setdefault("above",(N,Q,H,ext,p,c))
                    if p==0:
                        a,t=exact_L(V)
                        check(a>=F(1,N))
                        witnesses.setdefault("closed",(N,Q,H,ext,p,c,a,t))
                    cases+=1
                    rows+=n
    check(above and below and len(witnesses)==3)
    print("Scattered full races, lift intervals, strict length below/above central prediction",cases,rows,below,above)
    for kind in sorted(witnesses): print(kind,*witnesses[kind])
    # One extra at 6/5 has central contacts on the holes 2 and 3 for all y.
    N,Q,H=19,5,(2,3)
    check(all(6%q==0 and 6//q<5 for q in H))
    for q in H:
        for h in range(1,q):
            check(sum((h+k*q)%5==0 for k in range(5))==1)
    c,_=terms(N,Q,H,[6,11])
    V=[Q*t for t in range(1,N) if t not in H]+[6,11]
    print('Two low holes sharing one row, N, actual and central',N,exact_p_N(V,N),c)

def residuals():
    total=0
    for N in (13,23,40):
        for q in range(1,N):
            for b in (1,2,6,17):
                for a in (1,q,2*q,3*q+1,N-1,N*N*q+1):
                    if gcd(a,b)!=1: continue
                    g=gcd(a,q)
                    limit=(b*q+a)//N
                    if a>N*N:
                        n=2*(limit//g)*g
                        check(F(n,1)*min(F(1,N*q*b),F(2,N*a))<=F(6,N*N))
                        total+=1
                        continue
                    counts={}
                    charge=F(0)
                    for h in range(q):
                        if gcd(h,q)!=1: continue
                        for j in range((a*h-limit)//q,(a*h+limit)//q+1):
                            f=a*h-q*j
                            if not f or abs(f)>limit: continue
                            check(gcd(f,q)==g)
                            counts[f]=counts.get(f,0)+1
                            t1=max(0,F(-b*q-N*f,a))
                            t2=min(1,F(b*q-N*f,a))
                            charge+=F(max(0,t2-t1),N*q*b)
                    check(len(counts)<=2*(limit//g) and max(counts.values(),default=0)<=g)
                    check(charge<=F(6,N*N))
                    total+=1
    print('Individual residual tests including large-numerator inequalities',total)

def tilted(P,nu,diagnose=False):
    mass=F(0)
    cost=F(0)
    area=F(0)
    full=F(0)
    reached=set()
    for bits in product((False,True),repeat=len(P)):
        w=F(1)
        for p,on in zip(P,bits):
            w*=F((p-1)**2 if on else p,p*p-p+1)
        full+=w
        qs=[p for p,on in zip(P,bits) if on]
        A=[F(1)]
        for p in qs: A.append(A[-1]*F(p-1,p))
        limits=[F(1-i*nu,u) for i,u in enumerate(A)]
        z=max(limits)
        j=limits.index(z)
        check(j==sum(nu*(p+i)<1 for i,p in enumerate(qs)))
        starts=[F(0)]+[F(nu*p,A[i]) for i,p in enumerate(qs[:j])]+[z]
        check(starts==sorted(starts))
        reached.update(qs[:j])
        for i,(x,y) in enumerate(zip(starts,starts[1:])):
            for t in (x,y):
                check(t*A[i]+i*nu==min(t*a+k*nu for k,a in enumerate(A)))
            mass+=w*(y-x)
            cost+=w*(y-x)*i
            area+=w*A[i]*(y*y-x*x)
    check(full==1 and area==mass-nu*cost)
    if diagnose: print("Active primes",sorted(reached))
    return mass,cost,area,reached

def constants():
    for P,v,e in (((2,3,5,7,11,13),F(6415,47571),F(3024966,5245085)),
                  ((3,5,7,11,13),F(4865,45992),F(41127,60500))):
        r,n,z,J=tilted(P,v,True)
        check(J==set(p for p in P if p<=7) and min(P[-2:])*v>1)
        check(r==n and F(z,r*r)==e)
        print("Price, mass, cost, sharp coefficient times Euler product",v,r,n,e)
        for p in sorted(J):
            rr,nn,zz,T=tilted(tuple(q for q in P if q!=p),v)
            # The dual objective loses integrated savings strictly if p is banned.
            check(rr-v*nn<r-v*n)
            print("Omitted prime and strict gap in scaled lower bound",p,F(r-v*n-rr+v*nn,r*r))

def finite_optimum():
    # Distinct sites. The compulsory charge of one unit per new site cannot be
    # allocated to two holes. Compare a dynamic program to direct enumeration.
    counts=0
    for N in (20,23,30):
        for k in (2,3):
            P=(2,3,5,7)
            D=tuple(range(1,9))
            opts={}
            for d in D:
                q=N-d
                w=F(d*euler_phi(q),q)
                allowed=[p for p in P if q%p]
                opts[d]=[w*prod(F(p-1,p) for p in allowed[:j]) for j in range(k+1)]
            dp={(0,0):F(0)}
            for d in D:
                tmp=dict(dp)
                for (n,l),x in dp.items():
                    if n<k:
                        for i in range(k-l+1):
                            tmp[n+1,l+i]=min(tmp.get((n+1,l+i),x+opts[d][i]),x+opts[d][i])
                dp=tmp
            val=min(sum(opts[d][i] for d,i in zip(site,a)) for site in combinations(D,k)
                    for a in product(range(k+1),repeat=k) if sum(a)==k)
            check(val==dp[k,k])
            counts+=1
    print("Finite allocation cross-checks",counts)

if __name__=='__main__':
    finite()
    residuals()
    constants()
    finite_optimum()


def prices():
    # Derivative test at the old price after a second resource becomes available.
    for P,v,j0 in (((2,3,5,7),F(6415,47571),F(10895,6321)),
                   ((3,5,7),F(4865,45992),F(280,129))):
        check(F(1,10)<v<F(1,7))
        total=F(0)
        for bits in product((False,True),repeat=len(P)):
            t=prod(F((p-1)**2 if on else p,p*p-p+1) for p,on in zip(P,bits))
            eligible=[p for p,on in zip(P,bits) if on]
            j=sum(v*(p+i)<1 for i,p in enumerate(eligible))
            total+=t*j
        check(total==j0>1)
        print('Mean terminal row count before extra resource',P,total)
    # r is in Q[sqrt(2)]. Store a+b sqrt(2) by the pair (a,b).
    def mul(u,v):
        a,b=u
        c,d=v
        return a*c+2*b*d,a*d+b*c
    r=(0,F(1,2))
    check(mul(r,r)==(F(1,2),0) and F(4,9)<F(1,2)<F(16,25))
    # Unit expected occupancy is equivalent to prod of two odds ratios = 1.
    check(mul(r,(0,1))==(1,0))
    normal=mul((F(2,3),F(1,3)),(F(3,7),F(3,7)))
    check(mul(normal,(7,0))==mul((6,4),r))
    t=F(4,5)
    used3=F(2*t,1+2*t)
    used5=F(4*t,1+4*t)
    check(used3+F(105,208)*used5==1)
    check(2*t*F(35,39)==F(56,39))
    print('Limiting CK times exp(1+h), all and odd','7/(3+2 sqrt(2))',F(56,39))
    # Finite trials showing the competition with noncentral hits. No optimality claim.
    for N in (11,15):
        costs=[]
        for Q,extra in ((2,1),(3,N-1)):
            speeds=[Q*i for i in range(1,N-1)]+[extra]
            check(len(set(speeds))==N-1)
            p=exact_p_N(speeds,N)
            c,_=terms(N,Q,[N-1],[extra])
            costs.append((p,c))
        check((costs[0][0]<costs[1][0])==(N==11) and costs[0][1]>costs[1][1])
        print('Prime competition actual and central',N,*[str(x) for pair in costs for x in pair])

def budgets():
    primes=[p for p in range(2,130) if all(p%d for d in range(2,p))]
    checked=0
    for k in range(1,8):
        for omitted,nextp in (((2,),3),((2,3),5),((2,3,5),7)):
            D=prod(omitted)
            sites=[D*(1+j*nextp) for j in range(k)]
            H=[(0 if p<=11 else sites[i%k],p) for i,p in enumerate(primes)]
            M=prod(p for _,p in H)
            N=M+sum(d*(M//p)*pow(M//p,-1,p) for d,p in H)%M
            for i,d in enumerate(sites):
                q=N-d
                check(q%D==0 and q%nextp!=0 and all(N%p==a%p for a,p in H))
                check(all(N%p==d%p for j,(_,p) in enumerate(H) if p>11 and j%k==i))
                check(gcd(q,nextp)==1)
                checked+=1
    print('Prescribed reductions and excluded primes, checked sites',checked)

if __name__=='__main__':
    prices()
    budgets()

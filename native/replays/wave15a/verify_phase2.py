"""Wave 15A, Phase 2. Exact finite checks, not a proof of limiting estimates."""
import sys
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import gcd, isqrt
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'base_phase2'))
import oracle

def check(ok, why):
    if not ok:
        raise ValueError(why)

c=F(1003,1000)
mu=2*c
T=10**10
K=10**9
rho=F(1,1000)
p=F(1,8)
z=F(1,3)
x=mu-z
check(F(1,2*K*rho)<=rho,'Fejer tail')
main=(1+p)*z*z/2+x-5*x*x/12+((x+2*rho)/(1-rho))**3/12
check(main+mu/(p*K)+5*mu/(12*K)+15*mu/(12*K)<F(29,30),'capped cubic margin')
check(x*x-x-16*mu/K>1,'quadratic supported score')
for r in range(1001):
    triple=r*(r-1)*min(5,max(0,r-2))
    rhs=12*r-5*r*(r-1)+triple
    check(rhs>=12*int(r>0),'cubic majorant')
    check((rhs-12==(r-1)*(r-3)*(r-4)) if r<=7 else (rhs==12*r),'polynomial identity')
    check(r*(r-1)-r<=triple<=5*r*(r-1),'pair load and score lower bound')

def bt(V):
    n=len(V)
    return mu**2*oracle.exact_B_T(V,T*n/mu)

# Exact integration of the audited positive part. Result is a rational plus
# a finite sum coeff[R]*sqrt(R) with nonnegative rational coefficients.
def owner_integral(V):
    D=mu/len(V)
    d=D/2
    rational=F(0)
    radicals=defaultdict(F)
    for v in V:
        windows={}
        for u in V:
            if u==v:
                continue
            ends=[]
            for i in range(v):
                R=(i+d)/v
                j=(u*R+d)//1
                end=min(F(1,v),(R-(j-d)/u)/D) if u*R<=j+d else F(0)
                ends.append(end)
            windows[u]=ends
        for u,w in combinations(windows,2):
            mult=2*v*D**3
            hist=Counter(min(a,b) for a,b in zip(windows[u],windows[w]) if a and b)
            count=sum(hist.values())
            lo=F(0)
            for hi,times in sorted(hist.items()):
                check(hi<=min(F(1,v),F(1,u),F(1,w)),'containment knot')
                h=count/(v*D**2)
                # Q(t) = h - (1-ut)(1-wt), increasing on this interval.
                A=u+w
                B=u*w
                def Q(t):
                    return h-1+A*t-B*t*t
                def primitive(t):
                    return (h-1)*t+A*t*t/2-B*t**3/3
                if Q(lo)>=0:
                    rational+=mult*(primitive(hi)-primitive(lo))
                elif Q(hi)>0:
                    # Smaller root r=mid-sqrt(R)/(2B).
                    # Integral from r to mid is R^(3/2)/(12 B^2).
                    mid=F(A,2*B)
                    disc=A*A+4*B*(h-1)
                    check(disc>0 and Q(mid)==disc/(4*B),'quadratic discriminant')
                    rational+=mult*(primitive(hi)-primitive(mid))
                    radicals[disc]+=mult/(12*B**2)*disc
                lo=hi
                count-=times
    return rational,radicals

def bounds(V):
    val,terms=owner_integral(V)
    low=high=val
    for disc,coeff in terms.items():
        check(coeff>=0,'radical sign')
        den=2**16
        a=isqrt((disc*den**2)//1)
        check(a*a<=disc*den**2<(a+1)**2,'radical enclosure')
        low+=coeff*F(a,den)
        high+=coeff*F(a+1,den)
    return low,high

V=[*range(51,64),64,128,256]
check(bt(V)==mu**2*F(15,16),'finite B_T')
low,high=bounds(V)
check(2<=low<=high<3,'finite B3')
print('B_T =',bt(V),'and floor(B3) range',low//1,high//1)
# The i=0 lower bound holds at every s when the anchor is fastest.
for vset in ([1,2,3,4,5],[i*i for i in range(1,10)], [7,13,15,21], [1,3,4,7]):
    D=mu/len(vset)
    zero=sum(max(F(0),D/v-D**3) for v,u,w in permutations(vset,3) if v>max(u,w))
    low,high=bounds(vset)
    check(high>=zero and low>=0,'common-center bound')

# Verify centered overlap and cap using exact event cells, preserving lifts.
def check_cells(V):
    D=mu/len(V)
    ell=z/sum(V)
    check(ell*max(V)<D,'unclipped test')
    events=defaultdict(list)
    for v in V:
        for i in range(v+1):
            l=max(F(0),(i-D/2)/v)
            r=min(F(1),(i+D/2)/v-ell)
            if l<r:
                events[l].append((v,i,1))
                events[r].append((v,i,-1))
    active={}
    mass=defaultdict(F)
    separated=defaultdict(F)
    cap=defaultdict(F)
    last=F(0)
    for t in sorted(events):
        dt=t-last
        k=len(active)
        for v,u in permutations(active,2):
            mass[v,u]+=dt
            if active[v]*u!=active[u]*v:
                separated[v,u]+=dt
        for triple in permutations(active,3):
            if len({F(active[v],v) for v in triple})==3:
                cap[triple]+=dt*min(1,F(5,k-2))
        for v,i,sign in events[t]:
            if sign==1:
                active[v]=i
            else:
                del active[v]
        last=t
    for v,u in permutations(V,2):
        H=max(v,u)//gcd(v,u)
        ideal=(D-v*ell)*(D-u*ell)
        check(abs(mass[v,u]-ideal)<=D/H,'centered overlap discrepancy')
        check(separated[v,u]<=ideal,'distinct pair bound')
        for j in range(3):
            load=F(0)
            for w in V:
                if w in (v,u):
                    continue
                row=[v,u]
                row.insert(j,w)
                load+=cap[tuple(row)]
            check(load<=5*D**2,'three pair capacities')

for V0,_ in oracle.CANONICAL_SETS.values():
    check_cells(V0)
check_cells(V)

# Finite member of the separated block construction. Small coefficient cutoff
# exercises the Vandermonde separation, rather than its asymptotic threshold.
n=24
L=n**3
M=n**14
A={M+j*L+j*j*L*L+i:j for j in range(1,5) for i in range(1,7)}
check(len(A)==n and bt(A)==0,'block heights')
for a,b,d in combinations(A,3):
    if A[a]==A[b]==A[d]:
        continue
    for i in range(-n,n+1):
        if not i:
            continue
        for j in range(1,n+1):
            k,rem=divmod(-i*a-j*b,d)
            check(rem!=0 or k==0 or abs(k)>n,'mixed block resonance')
print('Phase 2 exact owner integration, cubic, pair capacities and block separation OK')

check((8*mu-mu**3)/3000>F(1,1000),'quadratic excess')
for prime in (5,13,17,29,73,101):
    n=prime-1
    V=[i*(i+prime) for i in range(1,n+1)]
    a=next(x for x in range(2,prime) if pow(x,n//2,prime)==prime-1)
    check(min(oracle.dist_to_int(F(a*v,prime)) for v in V)>=F(2,prime)>c/n,'nonsquare')
    by_ratio=Counter()
    for i,j in combinations(range(1,prime),2):
        g=gcd(V[i-1],V[j-1])
        a,b=V[i-1]//g,V[j-1]//g
        X,Y=2*i+prime,2*j+prime
        check(b*X*X-a*Y*Y==(b-a)*prime**2,'conic')
        by_ratio[a,b]+=1
    check(max(by_ratio.values())<=68,'small ratio multiplicities')
    for h in range(1,n+1):
        check(sum(v%h==0 for v in V)>=n//h,'quadratic divisors')
    if prime==13:
        check(oracle.exact_L(V)[0]==F(4,17),'quadratic L')
        check(oracle.exact_p_N(V,n)==F(607510429,6177956400),'quadratic p')
print('Quadratic family OK')

# Shifted-grid upper sum, including the peak cost per common-center residue.
def check_wing(v,u,D,ell):
    a,b=D/v,D/u
    A=min(a,ell)
    g=gcd(v,u)
    period=(v*u)//g
    def length(h):
        return max(F(0),min(A,h/p)-max(0,b-h,(h-b)/p))
    peak=min(A,b/p)
    check(length(b)==peak,'wing peak')
    first=min(A,b/(1+p))
    area=(1+p)*first**2/2+(A-first)*b
    half=(b-a)/2
    start=(-half*period)//1-1
    end=((b+p*A-half)*period)//1+2
    total=g*sum(length(F(i,period)+half) for i in range(start,end))
    check(total<=v*u*area+g*peak,'wing shifted grid')
    check(g*peak<=D*g/(p*max(v,u)),'wing height')
    return area
for v,u in combinations(range(1,22),2):
    for D in (mu/23,mu/100):
        for ell in (D,D/7,D/31):
            a,b=D/v,D/u
            area=check_wing(v,u,D,ell)+check_wing(u,v,D,ell)
            check(area<=(1+p)*min(a,ell)*min(b,ell),'orientation sum')
print('Wing grid and both orientations OK')

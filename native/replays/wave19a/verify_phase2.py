"""Wave 19A phase 2. Finite regressions for the fourth energy and tail sieve."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import sys

def check(test,reason):
    if not test:
        raise ValueError(reason)

root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'base_native'))
import oracle
check(sys.flags.optimize==1 and sys.dont_write_bytecode,'use python3 -OB')
check(sha256((root/'blueprint.md').read_bytes()).hexdigest()=='6b64e21034739fd2873ee5c5df18569e5dcce76bb86e0b94e4f0329f9afdfd1d','phase one intact')
check(len((root/'blueprint_phase2.md').read_text().splitlines())<=100,'phase two cap')

def H(x,y):
    return max(x,y)//gcd(x,y)

def pencil(x,y,z,w,abc,defg,N):
    a,b,c=abc
    d,e,f=defg
    h=max(abc)
    k=max(defg)
    check(a*x+b*y==c*z and d*x+e*y==f*w,'source equations')
    check(H(x,y)>N and max(h,k)<=N,'shared height')
    R,S=N//h,N//k
    seen=set()
    for r,s in product(range(1,R+1),range(1,S+1)):
        if gcd(r,s)>1:
            continue
        raw=(r*a+s*d,r*b+s*e,r*c,s*f)
        A,B,C,D=tuple(t//gcd(*raw) for t in raw)
        check(A*x+B*y==C*z+D*w and max(A,B,C,D)<=2*N,'projective witness')
        proper=A*x not in (C*z,D*w)
        check(proper==(s*d*x!=r*b*y and s*e*y!=r*a*x),'cancellations')
        if r==s:
            check(proper and abs(C-D)<=abs(c-f),'subdivision')
        if proper:
            check((A,B,C,D) not in seen,'primitive injectivity')
            seen.add((A,B,C,D))
            check(A*c*f==a*C*f+d*D*c and B*c*f==b*C*f+e*D*c,'same plane')
            if (a+b-c)*(d+e-f)>0:
                check(A+B!=C+D,'defect sign')
    check(16*len(seen)>=R*S,'primitive count')
    check(sum(F(1,max(v)) for v in seen)*128*h*k>=N,'reciprocal height lower bound')

for x,y,N in ((103,107,32),(103,211,64),(1009,2017,64)):
    data=[]
    for a,b,c in product(range(1,9),repeat=3):
        z,rem=divmod(a*x+b*y,c)
        if rem==0 and gcd(a,b,c)==1 and z not in (x,y):
            data.append((z,(a,b,c)))
    for (z,p),(w,q) in list(combinations(data[:8],2)):
        if z!=w:
            pencil(x,y,z,w,p,q,N)
for R,S in product(range(1,41),repeat=2):
    coprime=sum(gcd(i,j)==1 for i in range(1,R+1) for j in range(1,S+1))
    check(4*coprime>=R*S and 16*max(1,coprime-2)>=R*S,'primitive ratio bound')

for delta,deg in ((F(1,6),2),(F(1,5),1)):
    check(3-4*delta==2+deg*delta,'minimum exponent')
check(2+2*F(1,4)==F(5,2) and 2+F(1,4)==F(9,4),'low-energy exponents')
check(2+2*F(1,3)==F(8,3) and 2+F(1,3)==F(7,3),'polynomial exponents')

def firstprime(q):
    if q<2:
        raise ValueError('missing obstruction')
    i=2
    while i*i<=q:
        if q%i==0:
            return i
        i+=1
    return q

def sieve(G,M):
    r=len(G)
    box=list(product(*(range(m) for m in M)))
    diffs={k:sum(i*g for i,g in zip(k,G)) for k in box}
    check(len(set(diffs.values()))==len(box),'proper box')
    total=F()
    for k,h in diffs.items():
        if not h:
            continue
        D=[gcd(h,*G[:j]) for j in range(r+1)]
        selected=set()
        for j,m in enumerate(M):
            primes=set()
            for tail in product(*(range(t) for t in M[j:])):
                u=sum(t*g for t,g in zip(tail,G[j:]))
                if u%D[j+1]==0 and u%D[j]:
                    p=firstprime(D[j]//gcd(D[j],u))
                    check((D[j]//D[j+1])%p==0,'layer factor')
                    primes.add(p)
            check(sum(F(1,p) for p in primes if p>m**(r+1))<=1,'large primes')
            for p in primes:
                hits=0
                for a in range(m):
                    v=h+(a-k[j])*G[j]
                    check(gcd(v,*G[:j+1])==D[j+1],'fixed denominator')
                    hits+=int(v!=0 and gcd(v,*G[:j])%(p*D[j+1])==0)
                check(hits<=(m+p-1)//p,'one residue')
            selected.update(primes)
        for u in diffs.values():
            if 0<u<h:
                check(any((h//gcd(h,u))%p==0 for p in selected),'no earlier coincidence')
        retained=prod(F(p-1,p) for p in selected)
        if h<2000:
            check(retained==F(sum(all(a%p for p in selected) for a in range(h)),h),'CRT density')
        total+=sum(F(1,p) for p in selected)
    check(total<=r*(r+4)*len(box),'sieve average')
    for step in box[1:]:
        starts=sum(any(a<b for a,b in zip(k,step)) for k in box)
        check(starts<=sum(F(t,m) for t,m in zip(step,M))*len(box),'chain starts')

for G,M in (((1,),(16,)),((3,17),(5,4)),((42,385,1009),(4,3,2)),((210,2311,2),(5,3,1)),((10**6,1009,1),(6,3,2))):
    sieve(G,M)
K=10**9
d=F(1003,1000)+F(1,4*K)
check(2*d*(F(49,100)+F(1,10000))+F(1,10000)<F(99,100),'chain margin')
for n in (8,17):
    # A finite shifted AP diagnostic uses the native exact oracle.
    A=list(range(7*n,8*n))
    check(oracle.exact_p_N(A,F(1000*n,1003))>0,'finite AP')
print('Wave 19A P2: primitive pencils, scale exponents, tail sieve, chains OK')

# Balanced-block example with sufficient separation already at finite scale.
N=10**12
R=6
check(3*K*N*max(R*R,N)<N**3,'no carries on three digits')
check((R*R*N**6+R*N**3+N)*4*K*N<=N**14,'short core')
check(len({(a+b,a*a+b*b) for a in range(R) for b in range(a,R)})==R*(R+1)//2,'pair-sum uniqueness')
for a,b,c in combinations(range(R),3):
    det=(b-a)*(c-a)*(c-b)
    check(det>0 and det==(b*c*c-c*b*b)-a*(c*c-b*b)+a*a*(c-b),'Vandermonde')
print('Wave 19A P2: separated near-cubic obstruction OK')

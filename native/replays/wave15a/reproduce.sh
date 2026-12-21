#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
python3 -OB - <<'PY'
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, comb
from collections import defaultdict
from hashlib import sha256
from tempfile import TemporaryDirectory
import subprocess, sys
import yaml

def check(test, msg):
    if not test:
        raise ValueError(msg)

# Native snapshot 39f79ede2b0ef75e699f06b59828ae5deab861a6 includes Phase 1.
base = Path('base_phase2').resolve()
check(sha256(Path('blueprint.md').read_bytes()).hexdigest()=='2db1f4d996cdd39aef2f174e95ef2834765cd1166b65217115efb27222759ba0','Phase 1 blueprint changed')
check(len(Path('blueprint_phase2.md').read_text().splitlines())<=120,'phase 2 cap')
pins = {
 'PROTOCOL.md':'c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24',
 'claims.jsonl':'533369db9ca96cb392fff78470370e8c9912ccd5cd9dcc6f30c86511ff6fbe80',
 'objects.yaml':'29219b8edee2e7b3481aa38ee02976b477144a617f937373856d4c56ae0c2e0a',
 'oracle.py':'f9a57b501ef01ae4e61ced9506ba216ed04276958bc92da35727e4eb57c3a083',
 'query_graph.py':'b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69',
 '../base_native/blueprints/THM_COPRIME_SHELLS.md':'aecc3ef6a6ed16dd38b8e52ff4587e8e1213f160ed9d474a1efb0cf37be6bc6f',
 '../base_native/blueprints/THM_PRIME_FIBERS.md':'43a89f87aa2b028ffae101da98cf7813a61fd8c8c31c5960530e97640301bab3',
}
for name,digest in pins.items():
    check(sha256((base/name).read_bytes()).hexdigest()==digest, name)
sys.path.insert(0,str(base))
import oracle as o
import query_graph as graph
check(o.run_all_checks(verbose=False),'pinned oracle')
print('Canonical suite OK (EX_239_240 mass only)',flush=True)
check(len(Path('blueprint.md').read_text().splitlines())<=150,'line cap')
with TemporaryDirectory(dir=Path.cwd()) as t:
    out=Path(t)
    (out/'query_graph.py').write_bytes((base/'query_graph.py').read_bytes())
    (out/'claims.jsonl').write_bytes((base/'claims.jsonl').read_bytes()+b'\n'+Path('delta_claims.jsonl').read_bytes())
    old=yaml.load((base/'objects.yaml').read_text(),Loader=graph.CardLoader)
    add=yaml.load(Path('delta_objects.yaml').read_text(),Loader=graph.CardLoader)
    check(old.keys()==add.keys(),'object sections')
    for k in old:
        old[k].extend(add[k])
    (out/'objects.yaml').write_text(yaml.safe_dump(old,allow_unicode=True))
    subprocess.run([sys.executable,'-OB','query_graph.py','--validate'],cwd=out,check=True)

def box(r,s,M,D,B=()):
    n=4*r*s
    check(D%lcm(*range(1,r+1))==0,'common denominator')
    tail=[D*u//d for d in range(1,r+1) for u in range(1,s+1) if gcd(u,d)==1]
    m=n-len(tail)-len(B)
    v=sorted([*range(M+1,M+m+1),*B,*tail])
    check(m>0 and len(set(v))==len(v)==n and 4*len(tail)>=r*s,'cardinalities')
    return v,m,tail

V,_,_=box(2,2,50,128)
val,witness=o.exact_L(V)
p=o.exact_p_N(V,16)
check(val==F(1,3)==min(o.dist_to_int(F(v,96)) for v in V),'L and witness')
check(p==F(17215046792153139,141936461211184640),'p_16')
check(o.exact_B_T(V,16)==F(7,64),'B_16')
print('EX_W15A_FINITE_16',val,witness,p,o.exact_B_T(V,16))

# Exact third factorial count for the translated sublist, inheriting V's owners.
owner={}
for v in V:
    for j in range(v):
        owner.setdefault(F(j,v),v)
events=defaultdict(int)
for x,v in owner.items():
    if v>63:
        continue
    radius=F(1,16*v)
    for y in (x,x+1):
        lo,hi=max(0,y-radius),min(1,y+radius)
        if hi>lo:
            events[lo]+=1
            events[hi]-=1
active=0
last=moment=F(0)
for x in sorted(events):
    moment+=(x-last)*comb(active,3)
    active+=events[x]
    last=x
check(active==0 and moment==F(204329163738547613,479035556587748160),'owner triple integral')

# Step 38: arithmetic checks of the two quotient transforms.
for n in (31,120,231):
    check(sum((F(n//p,p-1) for p in range(2,n+1) if o.euler_phi(p)==p-1),F(0))<=n,'totient loss')
    for g in (1,6,60):
        for v in range(1,3*n+1):
            a,b=v//gcd(g,v),g//gcd(g,v)
            direct={q for q in range(1,n+1) if a%q==0 and a<=4*q*b}
            flipped={a//i for i in range(1,4*b+1) if a%i==0 and a//i<=n}
            check(direct==flipped,'quotient reindexing')
            q=a
            for p in (2,3,5,7):
                while q%p==0:
                    q//=p
            check(a%q==0 and gcd(q,210)==1,'smooth part')
            if a//q>=3:
                check(q<=n and v*b<=g*q*(a//q),'reverse quotient')
print('Owner triple and quotient transforms OK')

# Independent finite parameters for the exact combinatorial identities.
for r,s,z,k in [(4,4,0,1),(4,16,0,1),(8,8,10,4),(16,16,12,6)]:
    n=4*r*s
    M=n**7
    D=n**10*lcm(*range(1,r+1))
    J=lcm(*range(1,z+1))
    E=[x for x in range(1,n+1) if gcd(x,J)<k] if z else []
    j=n//k if z else 0
    B=[*E,*(J*i for i in range(1,j+1))]
    V,m,tail=box(r,s,M,D,B)
    check(D//r>n*(M+n) and all(n*b<M for b in B),'range separation')
    for h in range(1,n+1):
        totals=(M+m)//h-M//h+sum(x%h==0 for x in E)+j*gcd(J,h)//h
        totals+=sum(x%h==0 and x<=n**19 for x in tail)
        check(totals==sum(x%h==0 and x<=n**19 for x in V) and totals>=m//h,'divisor law')
        if z:
            check(any(x%h==0 and x<=J*h for x in B),'compressed quotient')
    counts=sum(w*(w-1) for w in (len(E),j,len(tail)))
    counts+=2*sum(J*i<=n*gcd(h,J*i) for h in E for i in range(1,j+1))
    check(o.exact_B_T(V,n)==F(counts,n*n),'exact pair formula')
    for gp in [1,J,D//r,D,*(D//d for d in range(1,r+1))]:
        Z,l=D//gcd(D,gp),gp//gcd(D,gp)
        for d in range(1,r+1):
            for u in range(1,s+1):
                if gcd(u,d)>1:
                    continue
                x=D*u//d
                if x%gp==0 and x<=gp*n:
                    check(u%l==0 and Z%d==0 and Z<=r*n,'box divisors')
print('Divisor, quotient, pair and box identities OK')

# Exact clipped lengths on the unfolded grid, checking both signs and the origin.
def overlap(lo,hi,j,U):
    return max(0,min(hi,U-j)-max(lo,-U-j))

cases=0
for Q in (1,2,3,4,5,6,11,30,42):
    H=F(o.euler_phi(Q),Q)
    for b in (1,3,7):
        N=b*Q
        for T in (F(1,5),F(1,2),F(5,4),F(17,3),F(19)):
            for delta in (F(1,100),F(1,2*N+1),F(1,7)):
                U=N*delta
                for rho in (F(1,1000),F(1,5),F(1,2)):
                    hi=(T+U)//1
                    mass=F(0)
                    mid=F(0)
                    for j in range(-hi,hi+1):
                        if gcd(j,Q)!=1:
                            continue
                        w=overlap(rho*T,T,j,U)/((1-rho)*T*N*H)
                        if j:
                            mass+=w
                        else:
                            mid+=w
                    check(mass<=2*delta/((1-rho)*H),'noncentral')
                    check(mid<=F(1,b) and (not mid or (Q==1 and rho*T<=U)),'central')
                    check(T+U>=1 or not mass,'silence')
                    cases+=1
rho=F(1,1000)
c=F(98,100)*F(201,200)/(1-rho)
check(1-c/F(199,200)>F(1,200),'pointwise slack')
check(c*F(501,500)+rho<1,'multiscale slack')
for R in (1,2,11):
    for kappa in (F(1,100),F(1,8),F(2,5)):
        t=kappa/(1000*R)
        check(24*R*t+(1-kappa)*(1+t)/(1-t)**2<=1-kappa/2,'mixture slack')
print(cases,'shifted grids OK')
PY
python3 -OB verify_phase2.py

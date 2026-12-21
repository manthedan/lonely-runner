#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 TMPDIR="$PWD" PYTHONPATH="$PWD/base_native:$PWD/w24b"
A=/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-13b18f56
sha256sum --check --status <<EOF
560a0e428489c40bc90eb4b57f86f02ea90b78e3db848b5efeeeb9cb0bae11cc  $A/reproduce.sh
00d81a77b9dcff472b3bcf67813664e0ad22c396543b1a7ecec307311da8f69c  w24b/verify.py
c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24  base_native/PROTOCOL.md
ec2d52ff3fc7f2bf38b60cd15eb3bb460f3ac3ddca9db7c769108c437a0d5758  base_native/claims.jsonl
39891c9a6186e6c6eec64731ab937dbcdd33cb38085ee55f56763547f194641a  base_native/objects.yaml
f9a57b501ef01ae4e61ced9506ba216ed04276958bc92da35727e4eb57c3a083  base_native/oracle.py
b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69  base_native/query_graph.py
EOF
bash "$A/reproduce.sh"
python3 -OB w24b/verify.py
python3 -OB - "$A" <<'PY'
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt,factorial
from itertools import combinations,product
from pathlib import Path
import json,shutil,sys,subprocess,tempfile,yaml
import oracle,query_graph as graph,verify
A=Path(sys.argv[1])
base=Path('base_native')
def check(x,msg):
    if not x: raise ValueError(msg)
def merge(p):
    objects=yaml.load((p/'delta_objects.yaml').read_text(),Loader=graph.CardLoader)
    check(set(objects)=={'objects','counterexamples'},'sections')
    full=yaml.load((base/'objects.yaml').read_text(),Loader=graph.CardLoader)
    for k in full: full[k]+=objects[k]
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
        root=Path(tmp)
        shutil.copyfile(base/'query_graph.py',root/'query_graph.py')
        (root/'claims.jsonl').write_text((base/'claims.jsonl').read_text().rstrip()+'\n'+(p/'delta_claims.jsonl').read_text())
        (root/'objects.yaml').write_text(yaml.safe_dump(full,sort_keys=False))
        subprocess.run([sys.executable,'-OB',str(root/'query_graph.py'),'--validate'],check=True)
merge(Path('w24b'))
check(sys.flags.optimize and sys.dont_write_bytecode,'require -OB')
oracle.run_all_checks(verbose=False)
check(oracle.exact_p_N([1,3,4,7],5)==0 and oracle.exact_L([1,3,4,7])[0]==F(1,5),'coprime line')
for k in range(5,1201):
    n=k+1
    for h,J in ((k//2+3,(k-5)//3+1 if k%2 else (2*k-12)//7+1),((k+1)//2+1,2*(k-2)//3+1)):
        check(J>=1 and 2*(k-h)*(J+2)<=n*J,'shell')
    check(6*(k//2-((k-5)//3+1 if k%2 else (2*k-12)//7+1))>=k-6,'height')
    check((k-1)*(4**(k-1)-1)//3-(2**(k-1)-1)**2<=14**(k-3),'Gram')
for K in (11,17,31):
    for w in ([],[(1,0)],[(1,0)]*7,[(2,0)]*3+[(1,1)],[(1,1),(1,-1)]*3,[(0,-1),(-1,0)]):
        bad=0
        for i,j in product(range(K),repeat=2):
            z=w+[(0,0)]*(K-len(w))
            z[i]=(z[i][0]+1,z[i][1])
            z[j]=(z[j][0],z[j][1]+1)
            bad+=all(a*d==b*c for (a,b),(c,d) in combinations(z,2))
        check(bad<=9*K,'conditioned rank')
for m in (2,5):
    W,R=verify.split([1,2,5,10],m)
    for a,b in verify.good_components(W,F(1,5)):
        cost=sum(F(verify.ceil_fr((b-a)*(v//gcd(v,m))),v//gcd(v,m)) for v in R)
        check(b-a<=F(2,5)*cost,'ceiling reversal')
for s in range(1,4):
    N=2*s+2
    m=N-1
    W=list(range(1,s+1))
    Q=N*lcm(*W)
    mu=oracle.exact_p_N(W,N)
    for sign in (-1,1):
        R=[j*m*Q+sign for j in range(1,s+2)]
        gain=mu
        for v in R:
            cost=mu-oracle.exact_p_N([m*w for w in W]+[v],N)
            check(cost==F(2,N)*mu*(1+F(sign,m*v)),'signed grid')
            gain-=cost
        check(sign*gain<0,'opposite signs')
        check(oracle.exact_p_N([m*w for w in W]+R,N)>=gain,'exact gain')
def prime(p):return p>=2 and all(p%j for j in range(2,isqrt(p)+1))
def build(m):
    k=4*m
    small=[p for p in range(2,k//2+1) if prime(p)]
    big=[p for p in range(k//2+1,k+1) if prime(p)]
    a=lcm(210,2*lcm(*range(1,k//2+1)),*(max(p**i for i in range(k.bit_length()+1) if p**i<=k) for p in small))
    while a<=2**k:a*=2
    rows=[{j:1} for j in range(m)]
    for d in (1,2,3):
        rows.append({0:1 if d==1 else 210*d,d:1})
        rows.extend({j:1,(j+d)%m:210*d} for j in range(1,m))
    check(len({tuple(sorted(r)) for r in rows})==k,'simple')
    check(max(sum(j in r for r in rows) for j in range(m))<=7,'degree')
    c=[a]
    prev=[a]
    rough=factorial(10000)
    for j in range(1,m):
        p=1 if j==1 or j>len(big)+1 else big[j-2]
        future=big[j-1:]
        step=p*210
        start=p*pow(p,-1,210)
        if j>=2:
            start+=step*(((-3*a//2-start)*pow(step,-1,Q))%Q)
            step*=Q
        x=start+step*((630**2*k*c[-1]-start)//step+1)
        forms=[(r[j],sum(r[t]*c[t] for t in r if t<j)) for r in rows if max(r)==j]
        check(all(u*b!=v*d for (u,d),(v,b) in combinations(forms,2)),'distinct roots')
        while True:
            added=[u*x+d for u,d in forms]
            if (j!=1 or gcd(2*a+x,rough)==1) and gcd(prod(added),prod(prev)*prod(future))==1 and all(gcd(u,v)==1 for u,v in combinations(added,2)):break
            x+=step
        c.append(x)
        if j==1:Q=2*a+x
        prev+=added
    V=[sum(c[j]*u for j,u in r.items()) for r in rows]
    check(all(gcd(u,v)==1 for u,v in combinations(V,2)) and min(V)>2**k,'CRT')
    check(all(sum(v%p==0 for v in V)==1 for p in small+big),'carriers')
    t=F(((Q-1)//3*pow(a,-1,Q))%Q,Q)
    check(min(oracle.dist_to_int(t*v) for v in V)==F(Q-1,3*Q),'exact L lower')
    check(oracle.exact_B_T(V,1000)==0,'pair noise')
    print('Sharp CRT',m,'L =',F(Q-1,3*Q))
for m in (7,8):build(m)
for m in range(3,13):
    U=[]
    for j in range(1,4*m+1):
        q,s=divmod(j,m)
        u=[0]*m
        if j<=m:u[j-1]=1
        elif s:u[s-1],u[-1]=1,q
        else:u[0],u[-2],u[-1]=1,1,q-1
        U.append(tuple(u))
        check(sum(a*i for i,a in enumerate(u,1))==j and sum(u)<=5 and gcd(*u)==1,'line model')
    check(len(set(U))==4*m and oracle.exact_p_N(range(1,4*m+1),4*m+1)==0,'zero transfer')
for k in range(4,42):
    for q in range(1,k):
        for r in range(k-q,k):
            if gcd(q,r)!=1:continue
            p=(-pow(r,-1,q))%q
            y=F(p,q)+F(1,3*q*r)
            a=q*y-p
            b=F(p*r+1,q)-r*y
            pts=sorted(i*y%1 for i in range(k))
            check(sorted(x-z for x,z in zip(pts[1:]+[1],pts))==sorted([a]*(k-q)+[b]*(k-r)+[a+b]*(q+r-k)),'Farey gaps')
            if 2*q<k:
                x,z=F(q,k),F(r,k)
                avg=(1-z)*(1-2*x)**2/(2*x)+(x+z-1)*(1-2*x)**2*z/(2*x*(z-x))
                check(avg==(1-2*x)**2*(2*z-1)/(2*(z-x)) and (2*z-1)/(z*(z-x))<=(1-x)/(1-2*x),'gap integral')
check(F(5,4)/F(31,10)**2<1/F(11,4)**2,'pi>31/10, e<11/4')
for d in range(1,21):
    check(1+2*sum(F(i,d)**2 for i in range(1,d))>=F(d,2),'Fejer norm')
for b in range(4,31):
    for v in range(b+b%2,201,2):
        e=(3*v-4)//2
        check(6*(1+e-v)-(2*e-b)==b-2,'frame curvature')
cards=lambda p:[json.loads(l) for l in (p/'delta_claims.jsonl').read_text().splitlines()]
new={c['id']:c for c in cards(Path.cwd())}
for c in cards(A)+cards(Path('w24b')):
    check(new[c['id']]['status']==('AUDITED' if c['status']=='PROVED_UNAUDITED' else c['status']),'audit status')
check(len(Path('blueprint.md').read_text().splitlines())<=150,'line cap')
merge(Path.cwd())
print('Wave 26B exact checks passed. Analytic estimates and the general finite-patch proof require mathematical review.')
PY
python3 -OB verify_phase2.py

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 LC_ALL=C
work=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
export TMPDIR="$work"
mkdir "$work"/{native,w11b,w13b,graph}
python3 -OB - "$work" <<'PY'
import hashlib, subprocess, sys
from pathlib import Path
root=Path(sys.argv[1])
commits={'w13b':('154431cf0ca94ab704a48ee0a9d31bbd9a2bea44','wave11b_fable','w13b'),
         'native':('cbe85a8109a99c8d60acc9845a88e36594718d55','native','base_native'),
         'w11b':('b7968173a62f31ce8258a2702c350e8b324bd4e8','wave11b_fable','w11b')}
for row in """
059ffe681111187399f952a1bcccca0b2fa991fd80409ad4939d6f31479c12ae  w13b/blueprint_phase2.md
8d6fe8e93b413a54e45c33ff2948edf4ff230d965df3bc2d4aa491dd1d60bf2f  w13b/delta_claims.jsonl
fe2430422361a5e41df3e94d4dabbbd607fde65f0937b090e5f77860838df04a  w13b/delta_objects.yaml
aa9d6d23c61350b4b2c98954ecbeb1d079e992fc859c4bcc9f11a0dcaf6178aa  w13b/verify_phase2.py
c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24  native/PROTOCOL.md
42ebee4b5e52d5625b5671329beaa8c3430c9a3c4accdc65aef1c752b670304e  native/claims.jsonl
a6ec886adc7574a571d0c5032e9891357d9e642e2163e6cea7148a8f2e0c4558  native/objects.yaml
f52dad6e04f2e36097b5f286e543d77fada400f87996b5a7b14690863a288411  native/oracle.py
b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69  native/query_graph.py
a55cccfb56400731a3820a1d9181c1bd4b214c04fb5de33f83990d2afa51deca  w11b/blueprint.md
e1169c9c51a9ac2544869fcd8a64b34803095c6fbd974007c7b7315e70441622  w11b/delta_claims.jsonl
626f6495d91dd53ca7afe0cdfd909236a9ce7dc115d3675b3a058ec39b8fcdbf  w11b/delta_objects.yaml
b05b13ae9622c789985fa07f198e399a6a7f4d4716ef6887b03b979a6e46f926  w11b/reproduce.sh
5d983857f767b3425db68d04e6f16583998f15797ba0329e16b4449631980ee7  w11b/verify.py
""".strip().splitlines():
    digest,path=row.split()
    group,name=path.split('/')
    sha,folder,cache=commits[group]
    file=Path(cache)/name
    out=root/path
    if file.is_file():
        out.write_bytes(file.read_bytes())
    else:
        url=f'https://raw.githubusercontent.com/manthedan/lonely-runner/{sha}/{folder}/{name}'
        subprocess.run(['curl','-fsSL','--retry','3',url,'-o',out],check=True)
    if hashlib.sha256(out.read_bytes()).hexdigest()!=digest: raise ValueError(path)
PY
export PYTHONOPTIMIZE=1
bash "$work/w11b/reproduce.sh"
PYTHONPATH="$work/w11b" python3 -OB "$work/w13b/verify_phase2.py"
python3 -OB - "$work" <<'PY'
import sys, yaml, json, subprocess, shutil
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, floor, ceil
root=Path(sys.argv[1])
base,old,graph=[root/p for p in ('native','w11b','graph')]
sys.path[:0]=[str(base),str(old)]
import oracle, verify, query_graph
def check(test,why):
    if not test: raise ValueError(why)
check(oracle.run_all_checks(verbose=False),'native')
check(len(Path('blueprint.md').read_text().splitlines())<=150,'cap')
shutil.copy(base/'query_graph.py',graph)
import hashlib
check(hashlib.sha256(Path('blueprint.md').read_bytes()).hexdigest()=='68443e71d9120f8e9911946294225f111fffe59334add446853cd66edab0a89f','phase 1 unchanged')
check(len(Path('blueprint_phase2.md').read_text().splitlines())<=100,'phase 2 cap')
for delta in (old,root/'w13b',Path('.')):
    a,b=[yaml.load(p.read_text(),Loader=query_graph.CardLoader)
         for p in [base/'objects.yaml',delta/'delta_objects.yaml']]
    check(a.keys()==b.keys(),'sections')
    merged={s:a[s]+b[s] for s in a}
    (graph/'objects.yaml').write_text(yaml.safe_dump(merged))
    (graph/'claims.jsonl').write_text((base/'claims.jsonl').read_text()+'\n'+(delta/'delta_claims.jsonl').read_text())
    subprocess.run([sys.executable,'-OB',graph/'query_graph.py','--validate'],check=True)
    cards={c['id']:c for c in map(json.loads,(delta/'delta_claims.jsonl').read_text().splitlines())}
    if delta==old: original=cards
    if delta==root/'w13b': cross=cards
check(all(cards[k]['status']==('OPEN' if k.startswith('OPEN') else 'AUDITED') for k in original),'audit')
def sums(w,v):
    return [sum(w[(i+j)%len(w)] for j in range(v)) for i in range(len(w))]
def cyclic(w,V,q,p):
    return min(min(x%q,(-x)%q) for v in V for x in sums(w,v))>=p
check(cyclic([0,0,1],(3,),2,1) and cyclic([1],(3,),2,1),'rotation example')
mixed=(F(1,3)+1)/2
check(oracle.dist_to_int(3*mixed/2)<F(1,2),'mixture outside qG_a')
U=(1,3,4,7)
check(oracle.exact_L(U)[0]==F(1,5),'U')
for q,p,w in [(4,1,[1,3,3,3]),(9,2,[6,4,5,5,2,4,5,5]),(14,3,[9,6,8,8,3,6,8,8]),
              (13,3,[9,6,7,7,3,6,7,7]),(12,3,[3,9,3,3])]:
    check(cyclic(w,U,q,p) and max(w)-min(w)==2*p,'literal witness')
    jumps=[v for v in U if len({x//q for x in sums(w,v)})>1]
    check(jumps==([3] if q==4*p else [4]),'jump')
    # Independent rejection by finite prefix exhaustion (no SCC code).
    for a in range(q):
        paths={()}
        for i in range(13):
            paths={z for y in paths for e in range(a,a+2*p) for z in [y+(e,)]
                   if all(p<=sum(z[-v:])%q<=q-p for v in U if v<=len(z))}
            if not paths: break
        check(not paths,('Y',a,q))
for u in range(1,50):
    for v in range(u+1,55):
        g=gcd(u,v)
        X=[i*v%(u+v) for i in range((u+v)//g)]
        check(sorted(X)==list(range(0,u+v,g)) and max(X)==u+v-g,'walk')
for V in [(1,),(2,),(3,6),(6,10,14),(10**40,10**40+1)]:
    H=max(V)
    check(max([H]+[u+v-gcd(u,v) for u,v in combinations(V,2)])<=max(H,2*H-2),'bound')
for q in range(2,7):
    for p in range(1,q//2+1):
        for m in range(1,2*p+1):
            for a in (-2*q-1,-1,3*q):
                for V in ((1,),(2,4),(2,3)):
                    g=verify.essential_graph(V,q,p,a,m)
                    cls=verify.lonely_class(V,F(p,q),F(a,q),F(a+m-1,q))
                    check(verify.classify_sft(g)==cls,'translated cell')
                    if cls=='FINITE':
                        for node in g:
                            x=node
                            for _ in range(max(V)):
                                x=g[x][0]
                                if x==node:break
                            check(x==node,'period bound')
xs=sorted({F(i,j) for j in range(1,9) for i in range(j+1)})
for x,y in combinations(xs,2):
    A,B=map(verify.christoffel,(x,y))
    for z,C in [(x,A),(y,B)]:
        for i in range(len(C)+1):
            check(sum(C[:i])==floor(i*z) and sum(C[len(C)-i:])==ceil(i*z),'prefix suffix')
    codes=set()
    for blocks in product((A,B),repeat=4):
        w=tuple(sum(blocks,[]))
        check(w not in codes,'free')
        codes.add(w)
        prefix=[0]
        for e in w:prefix.append(prefix[-1]+e)
        for v in range(1,len(w)+1):
            lo,hi=floor(v*x),ceil(v*y)
            check(all(lo<=prefix[i+v]-prefix[i]<=hi for i in range(len(w)+1-v)),'factor')
for q in range(4,19):
    P=4*(q//2); V=[v for v in range(1,q+1) if v!=2]
    f=[2*(i//4)+i%2 for i in range(P)]
    w=[(f[(i+1)%P]-f[i])%q for i in range(P)]
    check(cyclic(w,V,q,1) and not any(set(w)<={i,(i+1)%q} for i in range(q)),'period')
    check(all(min(oracle.dist_to_int(F(i*v,P)) for v in V)<F(1,q) for i in range(P)),'period gap')
print('Audit OK: literal witnesses, walks, shifts, crystal periods, codes, period counterfamily')
def interpolation(V,endpoints):
    signatures=[]
    for q,p,w,width in endpoints:
        check(cyclic(w,V,q,p) and max(w)-min(w)==width,'endpoint')
        signatures.append([[z//q for z in sums(w,v)] for v in V])
    check(signatures[0]==signatures[1],'affine branches')
interpolation(U,[(q,1,[3,2,q-2,q-2,1,2,q-2,q-2],2) for q in (5,4)])
for P in (4,8,16,32):
    speeds=[v for v in range(1,P*P+1) if v%2 or v%P==P//2]
    for p in {1,P//4}:
        f=[i*(P//2)+p*(2*i//P%2) for i in range(P+1)]
        check(all(p<=(f[(i+v)%P]-f[i])%P<=P-p for i in range(P) for v in speeds),'W')
V=(2,3,6,8,10)
check(oracle.exact_L(V)[0]==F(2,9),'L')
check(all(y-x in V for x,y in combinations([0,2,8,10],2)),'clique')
interpolation(V,[(18,4,[6,-1,6,-1,6,7,-3,7],10),(4,1,[1,0,1,0,1,2,-1,2],3)])
# Difference bounds for 19 vertices, indexed newest first.
# In units 1/(18*N), A[i][j] bounds theta_i-theta_j from above.
N=19
scale,margin,strict,span=18,4,1,15
def tighten(A,i,j,c):
    if A[i][j]<=c:return A
    if A[j][i]+c<0:return None
    # Shortest paths newly improved traverse the new edge once.
    return tuple(tuple(min(x,t+y) for x,y in zip(row,A[j])) if (t:=row[i]+c)<row[j]
                 else row for row in A)
def branches(A,index=0):
    if index==len(V) or V[index]>=len(A):
        yield A
        return
    v=V[index]
    for j in range((-A[v][0])//(scale*N),A[0][v]//(scale*N)+1):
        C=tighten(A,0,v,(scale*(j+1)-margin)*N-strict)
        if C:C=tighten(C,v,0,-(scale*j+margin)*N-strict)
        if C:yield from branches(C,index+1)
def enumerate_slab(l):
    states={((0,),)}
    for size in range(2,N+1):
        out=set()
        for A in states:
            row=(0,)+tuple(x+(l+span)*N for x in A[0])
            C=(row,)+tuple((r[0]-l*N,)+r for r in A)
            out.update(branches(C))
        states=out
    return states
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cycle(edges,u):
    # Bellman-Ford with integer strictness. Return the actual cycle inequality.
    W=[(i,j,z,dot(z,u)*(N+1)-1) for i,j,z in edges]
    D=[0]*N
    prev={}
    for _ in range(N):
        x=None
        for i,j,z,c in W:
            if D[j]>D[i]+c:
                D[j]=D[i]+c
                prev[j]=(i,z)
                x=j
        check(x is not None,('feasible interior',u))
    for _ in range(N):x=prev[x][0]
    y=x
    terms=[]
    while True:
        y,z=prev[y]
        terms.append(z)
        if x==y:break
    T=tuple(map(sum,zip(*terms)))
    check(dot(T,u)<=0,'nonseparating cycle')
    return T
def rule_out(A):
    edges=[]
    for i in range(N):
        if i:
            edges.extend([(i,i-1,(7,1,-1)),(i-1,i,(0,-1,0))])
        for v in V:
            if i+v>=N:continue
            j=A[i][i+v]//(18*N)
            check(-A[i+v][i]>(18*j+4)*N and A[i][i+v]<(18*j+14)*N,'unique branch')
            edges.extend([(i+v,i,(-1,0,j+1)),(i,i+v,(-1,0,-j))])
    # Homogeneous (d,alpha,1), positive last coordinate. Clip by necessary cycle cuts.
    P=[(2,-9,9),(1,-4,4),(1,4,4),(2,9,9)]
    while True:
        T=cycle(edges,tuple(map(sum,zip(*P))))
        if max(dot(T,a) for a in P)<=0:return
        Q=[]
        for a,b in zip(P,P[1:]+P[:1]):
            x,y=dot(T,a),dot(T,b)
            if x>=0:Q.append(a)
            if x*y<0:
                z=tuple(abs(x)*j+abs(y)*i for i,j in zip(a,b))
                g=gcd(*z)
                Q.append(tuple(c//g for c in z))
        check(len(Q)>=3,'polygon')
        P=Q
counts=[]
for l in range(-7,4):
    states=enumerate_slab(l)
    counts.append(len(states))
    for A in sorted(states):rule_out(A)
print('19-site exclusions by slab:',counts,'total',sum(counts))
check(counts==[8,48,48,32,0,32,48,48,0,0,48],'slabs')
# Palette upper constructions, the cyclic gap inequality and the r=0 distinction.
from math import factorial
for q in range(3,18):
    T=factorial(q)
    for extra in (1,q*T+1):
        R=[T*i for i in range(1,q-1)]+[extra]
        check(min(oracle.dist_to_int(v*F(T+1,q*T)) for v in R)>=F(1,q),'palette ceiling')
    for V0,word in [(range(2,q+1),[n//2 for n in range(2*q)]),
                    ([1]+[2*i for i in range(1,q)],[(n//2+2*(n%2))%q for n in range(2*q)])]:
        check(all(word[i]!=word[(i+v)%(2*q)] for v in V0 for i in range(2*q)),'r=0')
    for b in range(2,q+1):
        for s in range(1,q//b+1):
            P=[set(range(i*q//b,i*q//b+s)) for i in range(b)]
            check(len(set.union(*P))==b*s,'disjoint')
            D={(y-x)%q for i in range(b) for x in P[i] for y in P[(i+1)%b]}
            m=2*s-1+int(q%b!=0)
            check(m<q and D==set(range(q//b-s+1,q//b-s+1+m)),'palette interval')
    if q<=10:
        for s in range(1,q//2+1):
            for A in combinations(range(q),s):
                for t in range(1,q):
                    cover={(i+j)%q for i in A for j in range(t)}
                    check(len(cover)>=min(q,t+s-1),'gap bound')
                    if t>1 and len(cover)==t+s-1==q-s:
                        check(any({(i+j)%q for j in range(s)}==set(A) for i in A),'equality')
print('Palette and forbidden-zero checks OK')
def trap(q,B,s,unit):
    D=4*q
    M=3*D+1
    V=[M*i for i in range(1,q-1)]+([1] if unit else [(q-1)*M+D])
    H=max(V)
    check(gcd(*V)==1 and len(V)==q-1,'speeds')
    b=s or q
    t=(b-F(b-1,M))/q
    check(all(oracle.dist_to_int(v*t)>=F(1,q) for v in V),'global mechanical solution')
    check({floor(q*t)%q,ceil(q*t)%q}<=B,'alphabet')
    if unit:
        r=next(x for x in range(q) if x not in B and x!=(s+1)%q)
        h=0
        X=[x for x in range(q) if x not in {0,(r-s)%q}]
        Z=[0]+X[1:]
        head=[]
    else:
        h=1
        X=[0]+list(range(2,q))
        Z=[0,1]+X[2:]
        head=[s*j%q for j in range(D)]
    Y=X[1:]+[h]
    cols=[]
    def shift(X,c):return [(x+c)%q for x in X]
    for j in range(D):
        cols.append(shift(X if j<D-1 else Z,s*j))
    # Lifts of Y in the order of the entries of Z, with nonnegative motion.
    T=Y[:]
    for i in range(1,len(T)):
        if T[i]<T[i-1]:T[i]+=q
    check(all(0<=y-x<=2*q for x,y in zip(Z,T)) and T[-1]<T[0]+q,'steering order')
    offset=-s
    for j in range(1,2*q+1):
        offset+=s-1
        cols.append(shift([min(x+j,y) for x,y in zip(Z,T)],offset))
    for a in sorted(B):
        offset+=a
        cols.append(shift(Y,offset))
    n=M-(D if not unit else 1)-len(cols)+1
    need=(-offset+n*(1-s)-(s if unit else 0))%q
    check(n>=q-1,'padding')
    for j in range(n):
        offset+=s-1+int(j<need)
        cols.append(shift(Y,offset))
    if not unit:
        for j in range(1,D):cols.append(shift(Y,s*j))
    check(len(cols)==M and cols[-1]==shift(Y,-s),'seams')
    f=head+[c for row in zip(*cols) for c in row]
    check(len(f)==H and all(f[i]!=f[i-v] for v in V for i in range(v,H)),'history')
    check({(y-x)%q for x,y in zip(f,f[1:])}==B,'saturated alphabet')
    for j in range(D):
        legal={(f[-1]+a)%q for a in B}-{f[-v] for v in V}
        check(legal==({(s*j+h)%q} if j<D-1 else set()),('forced',q,B,j,legal))
        if legal:f.append(legal.pop())
cases=0
for q in range(3,14):
    for unit in (False,True):
        for m in range(2,q-int(unit)):
            for a in range(q):
                B={(a+i)%q for i in range(m)}-({0} if unit else set())
                for s in sorted(B):
                    if (s-1)%q in B and (s+1)%q not in B:
                        trap(q,B,s,unit)
                        cases+=1
print('Forced-delay histories checked:',cases)
# Phase 2. Raw mirror also validated, final cards replace both raw deltas.
for cid,c in cross.items():
    if cid.startswith('THM_W13B'):
        check(cards[cid]['status']=='AUDITED','13B audit status')
sys.path.insert(0,str(root/'w13b'))
import verify_phase2 as phase
for q in range(4,22):
    for nus in ((1,),(2,),(5,),(1,2),(1,4),(2,3),(1,2,3),(1,2,4)):
        r=len(nus)
        if q<2**(r+1):continue
        speeds=[2**j for j in nus]+[3*2**j for j in nus]+[1,3,5,7]
        theta,_,period=phase.layered_flip(speeds,F(1,q))
        A=2**(r-1)
        Fq=[floor(q*theta(n)) for n in range(period+1)]
        steps=[y-x for x,y in zip(Fq,Fq[1:])]
        check((min(steps),max(steps))==(q//2-A,q//2+2*A-1),'sharp layered range')
        check(cyclic(steps,speeds,q,1),'layered clearance')
        if r==1:
            g=2**nus[0]
            check(all(Fq[n]==(q*n+(-1 if n//g%2 else 1))//2 for n in range(period+1)),'D parity')
            for u in (1,3,5,7):
                for v in speeds[:2]:
                    def gap(n,v):return sum(steps[i%period] for i in range(n,n+v))//q
                    costs=[gap(n,v)-gap(n+u,v)+gap(n+v,u)-gap(n,u) for n in range(period)]
                    check(sum(map(abs,costs))==2*min(u%period,-u%period),'square density')
# Exhaust all 4-block patterns of the independent choices, repeated periodically.
for q in range(5,12):
    for g in (2,4,8):
        words=set()
        for signs in product((-1,1),repeat=4):
            P=8*g
            def color(n):
                i,j=divmod(n,2*g)
                z=0 if j<g else (signs[i%4] if q%2==0 or j==g else 1)
                return q*n//2+z
            w=tuple(color(n+1)-color(n) for n in range(P))
            check(set(w)<=set(range((q+1)//2-1,(q+1)//2+2)),'entropy interval')
            check(cyclic(w,[g,3*g]+list(range(1,4*g,2)),q,1),'entropy word')
            words.add(w)
        check(len(words)==16,'injective entropy blocks')
for speeds in ([1,3,4,7],[1,3,4,5,9],[1,2,3,4,5,7,12]):
    q=len(speeds)+1
    check(oracle.exact_L(speeds)[0]==F(1,q),'tight')
    check(any(verify.classify_sft(verify.essential_graph(speeds,q,1,a,3))=='POSENT' for a in range(q)),'first entropy')
T=(3,4,5,7)
check(verify.lonely_class(T,F(1,5),F(1,5),F(4,5))=='EMPTY','binary omits zero')
check(all(min(oracle.dist_to_int(F(i*v,8)) for v in T)<F(1,5) for i in range(8)),'period 8')
check(min(oracle.dist_to_int(F(v,10)) for v in T)==F(3,10),'binary existence')
print('Phase 2 parity, layered range, square density, entropy and binary barriers OK')
# Finite-word rounding at unchanged width, including a negative left endpoint.
for speeds in ((1,),(2,3),(1,2,4)):
    H=max(speeds)
    for Q in range(2,11):
        for alpha,width in ((F(-2,7),F(1,4)),(F(3,10),F(0)),(F(1,6),F(2,5))):
            m=floor(Q*width)+1
            n=m**(H-1)+H-1
            D=[alpha+width*F((i*i+3*i)%11,10) for i in range(n)]
            y=[ceil(Q*alpha)+floor(Q*(x-alpha)) for x in D]
            check(max(y)-min(y)<m and all(abs(x*Q-e)<1 for x,e in zip(D,y)),'quantization')
            seen={}
            for i in range(n-H+2):
                state=tuple(y[i:i+H-1])
                if state in seen:
                    w=y[seen[state]:i]
                    break
                seen[state]=i
            else:raise ValueError('missing repeated state')
            d=min(oracle.dist_to_int(sum(D[i:i+v])) for v in speeds for i in range(n-v+1))
            check(cyclic(w,speeds,Q,Q*d-H),'periodic bound')
# Literal witnesses and direct tight cycle on S.
S=(2,3,6,8,10)
T=(2,5,6,7,8,10)
for family in (S,T):
    levels=[]
    for t0 in sorted({F(i,v) for v in family for i in range(v)}):
        B=[v for v in family if (v*t0).denominator==1]
        if all(v//gcd(*B)%2 for v in B):
            levels.append(min(oracle.dist_to_int(t0*v) for v in family if v not in B)/2)
    check(max(levels)==F(1,6),'flip level')
for speeds,q,w in [(S,4,[2,0,1,0,2,1,2,3,2,0,3,0,2,3,2,1]),
                    (T,5,[0,3,4,4,0,1,0,4,3,0,4,2,0,3,0,2,1,1,0,4,0,1,2,0,1,3,0,2]),
                    (T,5,[3,1,2,0,3,0,2,1,0,1,2,0,3,0,2,1,3,0,2,0,3,3,0,3,3,0,2,0])]:
    check(sum(w)%q==0 and cyclic(w,speeds,q,1),'literal B witness')
check(max(w)-min(w)==3 and oracle.exact_L(T)[0]==F(1,6),'second width')
for q,p,w in [(18,4,[6,-1,6,-1,6,7,-3,7]),(4,1,[1,0,1,0,1,2,-1,2])]:
    C=(1,11,5,6,12,9,15,14,4,1)
    X=[sum((2*w)[:i]) for i in range(16)]
    K=R=P=M=0
    for i,j in zip(C,C[1:]):
        z=X[j]-X[i]
        if abs(j-i)==1:
            P+=int(j>i);M+=int(j<i)
            check(z==(max(w) if j>i else -min(w)),'unit saturation')
        else:
            check(abs(j-i) in S and z%q==q-p,'speed saturation')
            K+=z//q+1;R+=1
    check((K,R,P,M)==(1,7,1,1),'balanced cycle')
# At clearance 1/5 suppose steps lie strictly in (alpha,alpha+3/5).
# In units of 1/5, an edge has cost r*a+s, a=5*alpha, strict iff t=1.
V=T
N=25
scale,margin,strict,span=10,2,0,7
def exclude_second(A):
    edges=[]
    for i in range(N):
        if i:edges.extend([(i,i-1,1,3,1),(i-1,i,-1,0,1)])
        for v in V:
            if i+v>=N:continue
            j=A[i][i+v]//(10*N)
            check(-A[i+v][i]>=(10*j+2)*N and A[i][i+v]<=(10*j+8)*N,'second branch')
            edges.extend([(i+v,i,0,5*j+4,0),(i,i+v,0,-5*j-1,0)])
    lo,hi=F(-5),F(5)
    while hi>lo:
        a=(lo+hi)/2
        weights=[(i,j,r,s,t,(r*a.numerator+s*a.denominator)*(N+1)-t) for i,j,r,s,t in edges]
        D=[0]*N
        prev={}
        for _ in range(N):
            x=None
            for i,j,r,s,t,c in weights:
                if D[j]>D[i]+c:
                    D[j]=D[i]+c
                    prev[j]=(i,r,s,t)
                    x=j
            check(x is not None,'feasible second branch')
        for _ in range(N):x=prev[x][0]
        y=x
        r=s=t=0
        while True:
            y,u,v,b=prev[y]
            r+=u;s+=v;t+=b
            if x==y:break
        check(r*a+s<0 or (t>0 and r*a+s==0),'cycle inequality')
        if r>0:lo=max(lo,F(-s,r))
        elif r<0:hi=min(hi,F(-s,r))
        else:return
    # Every nonconstant cut uses a strict unit edge, so equality also excludes.
counts=[]
for l in range(-3,2):
    states=enumerate_slab(l)
    counts.append(len(states))
    for A in sorted(states):exclude_second(A)
check(counts==[44,44,112,112,0],'second ramp counts')
print('25-site threshold exclusions:',counts,'total',sum(counts))
print('WAVE 13A PHASES 1+2 OK')
PY

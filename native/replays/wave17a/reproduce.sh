#!/bin/sh
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
python3 -OB - <<'PY'
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd
import hashlib, shutil, subprocess, sys, tempfile, urllib.request
import yaml

def check(condition, why):
    if not condition:
        raise ValueError(why)

pin='39f79ede2b0ef75e699f06b59828ae5deab861a6'
base=Path('base_native')
base.mkdir(exist_ok=True)
hashes={
'PROTOCOL.md':'c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24',
'claims.jsonl':'533369db9ca96cb392fff78470370e8c9912ccd5cd9dcc6f30c86511ff6fbe80',
'objects.yaml':'29219b8edee2e7b3481aa38ee02976b477144a617f937373856d4c56ae0c2e0a',
'oracle.py':'f9a57b501ef01ae4e61ced9506ba216ed04276958bc92da35727e4eb57c3a083',
'query_graph.py':'b5a69ec48f83376f5d728e4839771509b31db0a29d68448ee3126da62dd88c69'}
for name,sha in hashes.items():
    p=base/name
    if not p.exists():
        data=urllib.request.urlopen('https://raw.githubusercontent.com/manthedan/lonely-runner/'+pin+'/native/'+name).read()
        check(hashlib.sha256(data).hexdigest()==sha,name)
        p.write_bytes(data)
    check(hashlib.sha256(p.read_bytes()).hexdigest()==sha,name)
sys.path.insert(0,str(base.resolve()))
import oracle, query_graph
check(oracle.run_all_checks(verbose=False) is True,'pinned oracle')
check(len(Path('blueprint.md').read_text().splitlines())<=150,'line cap')

# Entire open hole intervals, including both choices of parity at the lower end.
C=F(7,3)
h=F(1,1000)
holes={0:[F(3,20),F(17,20),F(21,20),F(19,10)],
       1:[F(3,20),F(17,20),F(3,10)]}
for r in holes:
    for x in holes[r]:
        check(abs(x-1)>h and abs(x-2)>h+F(1,100),'strip boundary')
        if x<1:
            check(2*(x+h)<C and all(abs(2*x-z)>3*h for z in holes[0]),'doubling holes')
        else:
            check(r==0,'upper holes must be even')
            for u,v in product(holes[1],repeat=2):
                check(abs(x-u-v)>3*h,'Band 1 hole sums')
def val(x,r):
    check(all(abs(x-u)!=h for u in holes[r]),'open witness')
    return int(0<x<C and all(abs(x-u)>h for u in holes[r]))
def mean(x):
    return F(val(x,0)+val(x,1),2)
for y,x,expected in [(F(19,10),F(17,20),[0,F(1,2),F(1,2)]),
                     (F(29,10),F(3,20),[0,F(1,2)])]:
    kmax=int(y)
    check(0<x<y/2 and 4*y-kmax*x>C,'lift cutoff')
    forms=[j*y+k*x for j in range(-3,4) for k in range(-kmax,kmax+1) if j or k]
    check(all(z not in (0,C) for z in forms),'boundary')
    vals=sorted(mean(z) for z in forms if 0<z<C)
    check(vals==expected and sum(vals)-vals[-1]*sum(vals[:-1])<1,'Haar forest failure')
check(val(F(3,20),1)==val(F(3,10),1)==0,'unit HW failure')
check(1+F(3,4)*F(1,100)>1 and F(17,10)<2-F(1,100),'unit strip')

# Separate mod-4 witness. Band 0 has only x and 2x on the whole interval.
x=F(17,20)
check(2*(x+h)<C<3*(x-h) and x+h<1 and 2*(x-h)>F(3,2),'mod 4 ranges')
lower=[r%2 for r in range(4)]
upper=[int(r==0) for r in range(4)]
for r,s in product(range(4),repeat=2):
    check(lower[r]+upper[2*r%4]>=1,'pointwise Band 0')
    if gcd(gcd(r,s),4)==1:
        check(lower[r]+lower[s]>=1,'primitive summands')
check(F(sum(lower)+sum(upper),4)==F(3,4),'Haar Band 0 failure')
for z in (x,2*x,F(19,10),F(21,20),F(3,20),F(3,10)):
    check(z<2-F(1,100),'unit projection')

# u,v triangle with strict interior 1<u<v, u+v<3. Every signed lift
# has coefficients (j+k,j). Check extrema exactly on the closed hull.
tri=[(1,1),(1,2),(F(3,2),F(3,2))]
check(3*2-2*F(3,2)>F(5,2),'large j')
retained=set()
for j,k in product(range(-2,3),range(-2,3)):
    a,b=j+k,j
    values=[a*u+b*v for u,v in tri]
    if max(values)>0 and min(values)<F(5,2):
        retained.add((a,b))
check(retained=={(-1,1),(1,0),(0,1),(2,0),(0,2),(1,1)},'difference forms')
slopes=sorted(a+b for a,b in retained if (a,b)!=(-1,1))
check(slopes==[1,1,2,2,2],'determinants against difference')
check(3-F(1,2)==F(5,2) and 3-2*F(1,4)==F(5,2),'free HW endpoints')

# Normalize g-a=1. For g=a the inequalities are homogeneous with RHS zero.
rows=[[0,2,F(3,2)],[F(3,2),0,F(1,2)]]
dual=oracle.verify_lp_dual_exact
check(dual(rows,[1,1],[1,F(2,3),F(5,6)],[F(1,3),F(2,3)])==1,'sharp tail')
check(dual(rows,[1,1],[F(3,4),1,1],[F(1,2),F(1,2)])==1,'low slack')
# The low column requires lambda >= 1/3. Above the ceiling the
# extra tail column is affine increasing and already exceeds one there.
lo=1-F(2,3)
check(lo==F(1,3) and F(3,2)*lo+(1-lo)==F(7,6),'column obstruction')
# One-sided short regimes. Exact affine extremum checks on the closed
# parameter hulls. Strict endpoint claims use the open ranges in the proof.
for e in [0,F(1,4),F(3,8),F(1,2)]:
    t=2-e
    check(e<t/2 and 2*t>F(5,2) and 3*t-t/2>F(5,2),'Band 1 images')
    check(t/2-e+e+e/2==1,'strip budget')
    if e<=F(3,8):
        p=min(2*e,F(1,2))
        check(t-e>=F(5,4) and p<t/2,'short B1 range')
        check(p-e>=e/3 and F(3,4)-F(7,4)*e>=F(3,32),'extended zero interval')
        check(t-e/2-(F(5,4)+e/4)==F(3,4)-F(7,4)*e,'last width')
    if e>=F(3,8):
        check(t-e<=F(5,4),'free lower end')
        for d in [0,e/2]:
            check(min(t-d,F(3,2)-d/2)-F(5,4)>=F(1,4)-d>=e/2-d,'free length')
        check(F(1,4)-e/2==(F(1,2)-e)/2,'open continuation')
# Normalize e=1. Both charges give strictly positive coeff of A.
for A in [0,F(1,6)]:
    for cost,slack in [(2,F(1,3)),(F(3,2),F(1,2))]:
        a=F(1,2)-cost*A
        check(0<a<=F(1,2) and a+F(2,3)*(F(1,2)-a)+A==F(1,2)+slack*A,'short dual')
y,x=F(3,2),F(2,3)
check(F(1,2)<x<y/2 and F(1,2)<y-x<y and min(y+x,2*y-x)>2,'wide equality')
# General G columns (L_o,L_e,H,U_e,U_o), combined RHS R+1/2+W.
check(dual([[0,0,2,2,1],[1,2,0,0,1]],[1,1],[1,2,2,2,2],[1,1])==2,'Haar columns')
check(2*F(1,2)==1 and F(1,4)*2==F(1,2),'index and slack interval')
# CRT finite illustration of the exact 2-adic pushforward for arbitrary odd factors.
for q in (8,24,120,840):
    for b in (1,3,5):
        for offset in (0,2*b,b):
            counts=[0]*q
            for c in range(q):
                counts[(2*c+offset)%q]+=1
            check(all(n==2*int((i-offset)%2==0) for i,n in enumerate(counts)),'parity fiber')
    counts=[0]*q
    for r in range(1,q,2):
        counts[(1-4*r)%q]+=1
    check(all(n==4*int(i%8==5) for i,n in enumerate(counts)),'5 mod 8 fiber')
    check(sum(n for i,n in enumerate(counts) if gcd(i,q)==1)==oracle.euler_phi(q),'odd prime factors')
print('Pinned oracle and exact finite identities passed. Analytic steps require proof review.',flush=True)

with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
    out=Path(tmp)
    shutil.copyfile(base/'query_graph.py',out/'query_graph.py')
    (out/'claims.jsonl').write_text((base/'claims.jsonl').read_text().rstrip()+'\n'+Path('delta_claims.jsonl').read_text())
    groups,extra=[yaml.load(p.read_text(),Loader=query_graph.CardLoader) for p in (base/'objects.yaml',Path('delta_objects.yaml'))]
    check(groups.keys()==extra.keys(),'delta sections')
    for key in groups:
        groups[key].extend(extra[key])
    (out/'objects.yaml').write_text(yaml.safe_dump(groups,sort_keys=False,allow_unicode=True))
    subprocess.run([sys.executable,'-OB',str(out/'query_graph.py'),'--validate'],check=True)
PY

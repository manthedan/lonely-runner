#!/bin/sh
set -eu
cd "$(dirname "$0")"
export TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
python3 -OB - <<'PY'
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd
import hashlib, json, shutil, subprocess, sys, tempfile, urllib.request
import yaml

def check(condition, why):
    if not condition:
        raise ValueError(why)

pin='bc1375f08f687eba5dcb7d2b2ef4d565bf953ad7'
base=Path('base_native_bc1375f0')
base.mkdir(exist_ok=True)
hashes={
'PROTOCOL.md':'c2660eb798bf953f81685fb9437c3398aefa82cc64a4b7dd3a6bc274f86b3f24',
'claims.jsonl':'f6d0dff54d837d54469eb5353bb5bb6be90da9409917992b54ccac1885cda149',
'objects.yaml':'d7bd1a26bb8adf7e6f8d3b49e612809fd4eac54a64dfdf97e14f070d91ae5c1f',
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
sys.path.insert(0,str(Path.cwd().resolve()))
import oracle, query_graph, verify_phase2
check(oracle.run_all_checks(verbose=False) is True,'pinned oracle')
check(len(Path('blueprint.md').read_text().splitlines())<=150,'phase1 line cap')

# ---------- Part 1: Independent Replay Audit of Wave 17A ----------
C=F(7,3); h=F(1,1000)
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

tri=[(1,1),(1,2),(F(3,2),F(3,2))]
check(3*2-2*F(3,2)>F(5,2) and 3*2-2*F(3,2)>=3,'large j')
retained={(j+k,j) for j,k in product(range(-3,4),range(-2,3))
          if max((j+k)*u+j*v for u,v in tri)>0 and min((j+k)*u+j*v for u,v in tri)<F(5,2)}
check(retained=={(-1,1),(1,0),(0,1),(2,0),(0,2),(1,1)},'difference forms')
for a,b in retained:
    if (a,b)!=(-1,1):
        check((-1)*b-1*a in (-1,-2),'center-leaf determinant')
retained_3={(j+k,j) for j,k in product(range(-3,4),range(-2,3))
            if max((j+k)*u+j*v for u,v in tri)>0 and min((j+k)*u+j*v for u,v in tri)<3}
check(retained_3==retained,'difference forms up to C<3')
dual=oracle.verify_lp_dual_exact
rows=[[0,2,F(3,2)],[F(3,2),0,F(1,2)]]
check(dual(rows,[1,1],[1,F(2,3),F(5,6)],[F(1,3),F(2,3)])==1,'sharp tail')
check(dual(rows,[1,1],[F(3,4),1,1],[F(1,2),F(1,2)])==1,'low slack')

# Surgical repair of BARRIER_W17_COLUMNS on U_2 = int_{5/2}^C f (5/2 < C < 3)
for Ctest in [F(21,8), F(11,4), F(23,8)]:
    l1,r1=(3-Ctest)/2, F(1,4)
    l2,r2=3-Ctest, F(1,2)
    check((r1-l1)*2==Ctest-F(5,2) and (r2-l2)==Ctest-F(5,2),'U_2 coeffs')
    check((r1<=l2)==(Ctest<=F(11,4)),'x-preimage overlap iff C > 11/4')
check(F(1,2)+1==F(3,2),'exact Step 20 U_2 coeff 3/2')
for lam in [F(0), F(1,3), F(1,2), F(1)]:
    check(F(3,2)*lam+F(3,2)*(1-lam)==F(3,2)>1,'exact weighted U_2 load is 3/2')
    check(F(3,2)>=F(3,2)*lam+(1-lam)==1+lam/2,'Wave 17A 1+lam/2 weaker')

for e in [0,F(1,4),F(3,8),F(1,2)]:
    t=2-e
    check(e<t/2 and 2*t>F(5,2) and 3*t-t/2>F(5,2),'Band 1 images')
    check(t/2-e+e+e/2==1,'strip budget')
    if e<=F(3,8):
        p=min(2*e,F(1,2))
        check(t-e>=F(5,4) and p<t/2 and p-e>=e/3 and F(3,4)-F(7,4)*e>=F(3,32),'short B1')
    if e>=F(3,8):
        check(t-e<=F(5,4),'free lower end')
        for d in [0,e/2]:
            check(min(t-d,F(3,2)-d/2)-F(5,4)>=F(1,4)-d>=e/2-d,'free length')
for A in [0,F(1,6)]:
    for cost,slack in [(2,F(1,3)),(F(3,2),F(1,2))]:
        a=F(1,2)-cost*A
        check(0<a<=F(1,2) and a+F(2,3)*(F(1,2)-a)+A==F(1,2)+slack*A,'short dual')
check(dual([[0,0,2,2,1],[1,2,0,0,1]],[1,1],[1,2,2,2,2],[1,1])==2,'Haar columns')

# ---------- Part 2: Wave 18B Phase 1 Exact Checks ----------
col_sum=[a+b for a,b in zip([0,0,0,0,2,2,1],[1,2,0,1,0,0,1])]
check([2-v for v in col_sum]==[1,0,2,1,0,0,0],'sharpened remainder')
eps,m=F(1,10),F(1,5)
M_ex=1+F(3,2)*eps*m; R_ex=F(1,2)
D_o=F(1,8)-eps*m/2; D_24=F(1,16); D_4=F(1,16); D_ex=D_o+D_24+D_4
E_24=F(1,16); E_4=F(1,16); L1o=F(1,8); L2o=F(1,8); L2e=F(1,8); W_ex=eps*m/4
check(D_ex==F(1,4)-eps*m/2 and 2*M_ex==2+3*eps*m,'EX_HALF 2M')
check(L2o==D_24+E_24 and L2e==D_4+E_4,'Band 0 exact on EX_HALF')
check(F(3,2)+R_ex-2*D_ex+W_ex+L1o+2*L2o+L2e==2+F(5,4)*eps*m,'sharpened EX_HALF 2+5em/4')
check(F(3,2)+R_ex-2*D_o-D_4+2*E_24+E_4+eps*m/4==F(15,8)+F(5,4)*eps*m,'D_{2+4G}-free bound')
check(2*M_ex>=F(3,2)+R_ex-2*D_o-D_4+2*E_24+E_4+eps*m/4,'D_{2+4G}-free validity')
for k in range(1,12):
    check(sum((-1)**r * F(1,2**(r+1)) for r in range(2*k))==F(1,3)*(1-F(1,4**k)),'Band 0 floor')
for Q in range(1,41):
    Mmod=2*Q
    cnt=sum(1 for r in range(1,Mmod,2) if gcd((1-4*r)%Q,Q)==1)
    expected=F(oracle.euler_phi(2*Q),2*Q)
    check(F(cnt,Mmod)==expected,f'm_Q mismatch at Q={Q}')
    check(expected==(F(oracle.euler_phi(Q),Q) if Q%2==0 else F(oracle.euler_phi(Q),2*Q)),'m_Q parity')
for q in (8,24,120):
    for b in (1,3,5):
        c_e=[c for c in range(0,q,2)]; c_o=[c for c in range(1,q,2)]
        check(all((b-c)%2==1 and (b+c)%2==1 for c in c_e),'Q=2 parity (1,0)')
        check(all((b-c)%2==0 and (b+c)%2==0 for c in c_o),'Q=2 parity (1,1)')
        imgs=[0]*q; imgs_e=[0]*q
        for c in c_o: imgs[(2*c)%q]+=1
        for c in c_e: imgs_e[(2*c)%q]+=1
        check(all(n==2*int(i%4==2) for i,n in enumerate(imgs)),'2*(1+2G)')
        check(all(n==2*int(i%4==0) for i,n in enumerate(imgs_e)),'2*(2G)')
    for b in (0,2,4):
        check(all((b-c)%2==1 and (b+c)%2==1 for c in range(1,q,2)),'Q=2 parity (0,1)')
for eQ in [F(1,100), F(1,8), F(1,4)]:
    tQ=2-eQ
    check(eQ<=1-eQ<=1-eQ/2<=1<=tQ-eQ<=tQ<=2,'Q=2^k partition')
    check(tQ+(1-eQ)>=F(5,2) and 2*tQ-(1-eQ/2)>=F(5,2),'Q=2^k cutoffs')
A_q2=[[F(3,2),0,F(1,2),0,0,0,0,F(1,2)],[F(1,2),1,F(1,2),0,0,0,0,F(1,2)],
      [0,0,0,0,0,2,F(3,2),0],[0,0,0,0,1,1,1,F(1,2)],[0,0,1,1,1,0,0,0],
      [1,0,0,0,0,0,0,0],[0,1,0,0,0,0,0,0]]
y_q2=[F(1,3),F(2,3),F(1,3),F(1,3),F(1,2),F(1,6),F(1,3)]
for a0,a1 in product([0,1],repeat=2):
    check(dual(A_q2,[1+F(a0,2),1,1-a0,1-a1,1,a0,a1],[1]*8,y_q2)==F(13,6),'Q=2 wide dual')
for e in [F(1,100), F(1,4), F(1,3), F(3,8)]:
    t=2-e; p=min(2*e,F(1,2))
    check(t-e>=F(5,4) and e<p<t/2 and p/2<=e and p/2<=F(1,4) and F(3,4)-F(7,4)*e>=F(3,32),'Q=2 short')
for A0,A1 in [(0,0),(F(1,6),0),(0,F(1,6)),(F(1,12),F(1,12))]:
    a=F(1,2)-A1-F(1,2)*A0
    check(a>=0 and F(2,3)+F(2,3)*a+A0+A1==1+F(2,3)*A0+F(1,3)*A1,'Q=2 short A0=A1=0')
e_s=F(1,20)
def f0s(z):
    if not (0<z<2): return F(0)
    if 1-e_s<z<1-e_s/2: return F(0)
    if 1-e_s/2<z<1: return F(1)
    if 2-2*e_s<z<2-e_s: return F(1)
    if 2-e_s<z<2: return F(0)
    return F(1,2)
def f1s(z):
    if not (0<z<2+e_s): return F(0)
    if 1-e_s<z<1-e_s/2: return F(0)
    if 1-e_s/2<z<1: return F(1)
    if 2-2*e_s<z<2-e_s: return F(0)
    if 2-e_s<z<2+e_s: return F(1)
    return F(1,2)
bps=sorted({F(0),1-e_s,1-e_s/2,F(1),2-2*e_s,2-e_s,F(2),2+e_s,C})
m0s=sum((b-a)*f0s((a+b)/2) for a,b in zip(bps,bps[1:]))
m1s=sum((b-a)*f1s((a+b)/2) for a,b in zip(bps,bps[1:]))
check(m0s==1 and m1s==1+e_s and (m0s+m1s)/2==1+e_s/2,'swap profile mass')
yw,xw=F(23,16),F(11809,25360)
forms_w=[(j,k,j*yw+k*xw) for j in range(-2,4) for k in (-1,0,1) if (j or k) and 0<j*yw+k*xw<C]
check([(j,k) for j,k,_ in forms_w]==[(0,1),(1,-1),(1,0),(1,1)],'swap fail forms')
for b,c in [(0,1),(1,0)]:
    vs=[(f0s(v) if (j*b+k*c)%2==0 else f1s(v)) for j,k,v in forms_w]
    check(vs[2]==F(1,2) and vs[0]+vs[1]+vs[3]==F(1,2) and vs[2]+(1-vs[2])*(vs[0]+vs[1]+vs[3])==F(3,4)<1,'swap fail')

# ---------- Part 3: Wave 18B Phase 2 Exact Checks ----------
check(verify_phase2.run_phase2_checks(oracle) is True,'phase2 exact checks')

print('Pinned oracle, Wave 17A audit (with BARRIER_W17_COLUMNS repair), and Wave 18B Phase 1+2 exact checks passed.',flush=True)

# Upsert delta cards onto base_native_bc1375f0 and validate merged DAG
with tempfile.TemporaryDirectory(dir=Path.cwd()) as tmp:
    out=Path(tmp)
    shutil.copyfile(base/'query_graph.py',out/'query_graph.py')
    base_claims={}
    order=[]
    for line in (base/'claims.jsonl').read_text().splitlines():
        if line.strip():
            card=json.loads(line)
            base_claims[card['id']]=card
            order.append(card['id'])
    for line in Path('delta_claims.jsonl').read_text().splitlines():
        if line.strip():
            card=json.loads(line)
            if card['id'] not in base_claims:
                order.append(card['id'])
            base_claims[card['id']]=card
    (out/'claims.jsonl').write_text('\n'.join(json.dumps(base_claims[k],ensure_ascii=False) for k in order)+'\n')

    groups,extra=[yaml.load(p.read_text(),Loader=query_graph.CardLoader) for p in (base/'objects.yaml',Path('delta_objects.yaml'))]
    check(groups.keys()==extra.keys(),'delta sections')
    for key in groups:
        pos={item['id']:i for i,item in enumerate(groups[key])}
        for item in extra[key]:
            if item['id'] in pos:
                groups[key][pos[item['id']]]=item
            else:
                groups[key].append(item)
    (out/'objects.yaml').write_text(yaml.safe_dump(groups,sort_keys=False,allow_unicode=True))
    subprocess.run([sys.executable,'-OB',str(out/'query_graph.py'),'--validate'],check=True)
PY

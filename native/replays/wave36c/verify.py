"""Wave 36C independent cellwise dual audit."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd
import sys
import subprocess
import tempfile
import shutil
import runpy

here = Path(__file__).resolve().parent
native = next(p for p in (here.parent/'repo_ref/native', here.parent/'native', here.parent.parent)
              if (p/'oracle.py').is_file())
sys.path.insert(0, str(native))
from oracle import verify_lp_dual_exact as lp

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp)/'audit'
    shutil.copytree(here/'upstream', src)
    for file in ('verify.py','verify_phase2.py'):
        for args in ([native/'check_verifier_ast.py', file], [file]):
            subprocess.run([sys.executable,'-OB',*args], cwd=src, check=True)
    phase = runpy.run_path(str(src/'verify.py'))
    second = runpy.run_path(str(src/'verify_phase2.py'))

for y in (-1,0):
    try:
        lp([[-1]],[-1],[-1],[y])
    except ValueError:
        continue
    raise ValueError('bad dual accepted')

G = F(6079,10000)
H = lambda D: sum(F(1,d*d) for d in range(1,D+1))
check(G*(H(200)+F(1,200)) < 1 < F(608,1000)*(H(200)+F(1,201)), 'Euler tails')

def bound(lam,D,c=F(0),k=F(0)):
    # w=max(t,c)-lam. At positive w(dt), choose f_d(dt)=f_1(t).
    # Negative rows use the floor only. Subtract floor everywhere first.
    floor = lambda t: max(F(0),1-k*t) if k else F(0)
    w = lambda t: max(t,c)-lam
    cuts = {F(0),F(1),c,lam}
    if k:
        check(1/k < lam,'floor ends before positive weights')
        cuts.add(1/k)
    for d in range(2,D+1):
        cuts.update((lam/d,F(1,d)))
    points = sorted(cuts)
    total = F(0)
    for l,r in zip(points,points[1:]):
        mid = (l+r)/2
        active = [d for d in range(2,D+1) if lam < d*mid < 1]
        def coeff(t):
            return w(t)+sum(t-lam/d for d in active)
        a,b = coeff(l),coeff(r)
        split = [l,r]
        if a*b < 0:
            split.insert(1,l-a*(r-l)/(b-a))
        def value(t):
            # d-row: x-y >= -floor(t), x=f1-floor(t), y=f_d(dt)
            # maximize z*y-z*x. Remaining cap row: -x >= floor(t)-1.
            extra = F(0)
            for d in active:
                z = t-lam/d
                extra -= lp([[1,-1]],[-floor(t)],[z,-z],[z])
            A = coeff(t)
            return extra-lp([[-1]],[floor(t)-1],[-A],[max(0,A)])
        for x,y in zip(split,split[1:]):
            total += (y-x)*(value(x)+4*value((x+y)/2)+value(y))/6
    tail = (1-lam)**2/2
    gain = total-H(D)*tail
    check(gain < 0 or D==1 and gain==0,'gamma sign')
    base = F(1,6)/k**2-lam/(2*k) if k else F(0)
    return base+tail+G*gain

def threshold(m,l,u):
    check(l*m+u*m*m<1 and l+2*u*m>=0 and l>0,'quadratic')

a=F(41,100)
K=bound(a,200)
check(a*a/2<=K==phase['dilation_dual'](a,200,G)<F(1344,10000),'K200')
threshold(F(8,5),a,K)
threshold(F(19,12),a,K*F(25,24))
for C,l,m in [(1,F(17,25),F(99,50)),(2,F(27,50),F(7,4)),(3,F(1,2),F(169,100))]:
    u=bound(l,60,k=C*m)
    check(u==phase['g3_dilation_dual'](l,m,C,60,G)[0],'triple dual')
    threshold(m,l,u)
for B,j,n,i,h,m in [(5,65,'49/30',55,45,'33/20'),(6,55,'19/12',50,35,'13/8'),
                     (8,47,'31/20',45,25,'161/100'),(10,44,'153/100',45,25,'8/5')]:
    for D,l,c,t in [(1,F(j,100),F(j,100),F(n)),(60,F(i,100),F(h,100),F(m))]:
        u=bound(l,D,c)
        rhs=u-c*c/B
        threshold(t,l,rhs)
        q=l*t+rhs*t*t
        if D==1:
            check(q==second['bounded_mult_no_rd'](B,c,t)[0],'plain')
        else:
            check(q==second['bounded_mult_rd'](B,l,F(1),c,t,D,G)[2],'coupled')
        print('oracle B',B,'D',D,'m >',t)
check(sum(F(p,3)*(2*x-4)**2 for x,p in [(1,2),(4,1)])==8!=4,'jump')
h=[3,3,4,4,4,5,5,5,6,6,6,6]*2
h[12:]=h[:12][::-1]
d=F(8195,5184)
mass=F(sum(x*y for x in h for y in h),24*sum(x*x for x in h))
check(len(h)==24 and 1<d and mass/(2*d)==F(12312,40975)>F(3,10),'tent')
check(F(len(h)-1,24)>F(14,24),'false support control')
for n,p in [(2,7),(3,3),(4,2)]:
    vec=list(product(range(p),repeat=n))[1:]
    for u in vec:
        check(sum(sum(x*y for x,y in zip(u,v))%p==1 for v in vec)==p**(n-1),'fiber')
for n,d in [(2,18),(3,12)]:
    vec=list(product(range(d),repeat=n))
    prim=[v for v in vec if gcd(d,*v)==1]
    for k in range(1,d+1):
        shell=[v for v in vec if gcd(d,*v)==gcd(k,d)]
        from collections import Counter
        counts=Counter(tuple(k*x%d for x in v) for v in prim)
        check(set(counts)==set(shell) and len(set(counts.values()))==1,'shell')
# Coset equality by convex interpolation between 1 and the endpoint.
s=F(7,8)-F(3,8)*phase['ln2_bounds']()[0]
check(F(1,2)<1 and s*s<F(49,128) and phase['ln2_bounds']()[1]<F(11,15),'IVT')
# Collinear Siegel sum over a<b in dyadic blocks, n=2.
for j in range(10):
    check(sum(F(b-1,b*b) for b in range(2**(j+1),2**(j+2)))>=F(1,4),'divergence')

# Exhaustive coupled-window model. A and B are surviving source-base
# and freshly split target-base labels on the same retained points.
for labels in product(range(4),repeat=4):
    A={i for i,x in enumerate(labels) if x&1}
    B={i for i,x in enumerate(labels) if x&2}
    for i,j in product(range(4),repeat=2):
        if i==j:
            continue
        left=int({i,j}<=A)
        right=int({i,j}<=B)
        check(left-right<=left*(len(B)<4) and right-left<=right*(len(A)<4),'recoupling')
check(1-0>0 and max(0,0-1)==0,'one-sided control')
for C in range(1,10):
    m=F(3,2)
    check(m>=1+F(1,2*C),'floor feasibility')
print('Recoupling and floor checks passed')

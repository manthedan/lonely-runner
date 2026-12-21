"""Exact finite controls for report.md. Large D is used through lower bounds."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from collections import Counter

# Branch constants. Use D >= 10^100 and t <= 10^-100 to bound
# monotone inequalities, retaining t=D^-1000 in the edit count.
T=F(1,10**100)
eta=F(1,10**9)
assert 10**10*eta/2>1
assert (F(1,10000)-5*10000*T)/24>F(1,10**6)>eta+3*T**4
assert 2*F(2,10**10)<eta/2
assert F(2,10**10)+F(20,10**25)<eta/2
assert 2*10**30*40+2*3200**2*T < 10**34
assert 64*42+10**34+41 <10**35
assert 32*10**35 < (10**100)**(1000-201)
assert 10**10*10**160 < (10**100)**98
assert 10**3*(18000*100)**2<10**18
assert F(4*10**18+25000,10**70)<1
assert 3*2*(F(1,1000)+F(3,1000)) < F(1,14)
assert F(2,11)>F(1,7)
# The two elementary product bounds after clearing denominators.
for p in range(5,1000):
    assert (1-F(3,p))/(1-F(1,p))**3>=1-F(6,p*p)
    assert 16*p<=(p-1)**4
for p in range(2,1000):
    assert (1-F(1,p))**-2-1 <= F(6,p)
print('scale, sieve, concentration, edit and replacement constants passed')

def band(q,h,H,k):
    return {v for v in range(1,H+1) if any((v-i*h)%q==0 for i in range(-k,k+1))}
def b2(q,h,H):
    return {v for v in (q,h,2*h,q-h,q-2*h,q+h,q+2*h,2*q-h,2*q-2*h) if 1<=v<=H}
for n in range(4,35):
    for q in range(n,3*n):
        for h in range(1,(q+1)//2):
            H=3*n-1
            if q<2*n:
                pred={q,2*q}|{abs(h+j*q) for j in range(-3,3)}
                assert band(q,h,H,1)=={a for a in pred if 1<=a<=H}
            else:assert b2(q,h,H)==band(q,h,H,2)
assert b2(21,3,29)-{21,3,6,18,15}=={24,27}
# A modulus dividing d with no extra p-adic digit cannot test exact valuation.
assert 2%2==4%2 and 2%4!=4%4
def kill(x,C):
    if C/2<x<2 or F(2,3)<x<C/4:return True
    while 0<x<F(1,4):x*=4
    return F(1,4)<x<F(1,2)
for C in [F(14,5),F(8,3)+T,3-T]:
    assert not any(kill(F(v,60),C) for v in band(150,70,179,2))
    assert not any(kill(F(v,100),C) for v in band(115,97,299,1))
assert F(11,12)+(3-F(14,5))/4==F(29,30)
assert F(1,4)/(1-F(1,4))==F(1,3)
assert not any(kill(F(v,20),F(14,5)) for v in band(50,23,56,2))
print('complete finite Band 1 and 2 lifts, extra wraps, and separation witnesses passed')

# Every tree, all Boolean and half-valued masks. Product values of C2(b).
trees=[]
for edges in combinations([p for p in combinations(range(4),2) if p!=(0,1)],3):
    seen={0}
    for _ in range(3):
        for i,j in edges:
            if i in seen or j in seen:seen.update([i,j])
    if len(seen)==4:trees.append(edges)
assert len(trees)==8
for vals in product((F(0),F(1,2),F(1)),repeat=4):
    if max(vals)==1 or sum(vals)>=F(3,2) or vals[:2]==(F(1,2),)*2:
        for edges in trees:assert sum(vals)-sum(vals[i]*vals[j] for i,j in edges)>=1
for a in product([F(x,4) for x in range(5)],repeat=3):
    h=[x-F(1,2) for x in a]
    assert sum((1-x)*(sum(a)-x-1) for x in a)==sum(h)-2*sum(x*y for x,y in combinations(h,2))
# Signed surplus and reflection logic on all small binary sets, deliberately
# including unbalanced inputs, and the 0->1 inversion bound used for sorting.
for q in (5,7,9,11):
    for mask in product((0,1),repeat=q-1):
        if 2*sum(mask)>q:continue
        X=(0,)+mask
        A=[X[i]+X[-i] for i in range(q)]
        assert sum(A[i]>0 and A[2*i%q]==2 for i in range(q))<=sum(A[i]==0 and A[2*i%q]<=1 for i in range(q))
        a=sum(mask[sum(mask):])
        assert a*a<=sum(x<y for x,y in combinations(mask,2))
print('8 HW trees, star identity, signed surplus and inversion controls passed')

# Grid family and matching. Enumerate actual admissible d,x including g=2
# nonintegral representatives. Enumeration is a check, not the analytic proof.
count=0
for n in range(30,161):
    H=7*n//3
    for d in range(1,n):
        D=n-d
        for z in range(D//20+1,(D+9)//10):
            x=n+z
            if gcd(x,6*d)!=1 or (d%2 and (x+d)%4):continue
            count+=1
            assert D<20*z and 10*z<D
            q=2*x+d
            assert 2*n<q<3*n and gcd(x,2*q)==1
            assert band(q,x,H,2)=={w for w in (d,x,2*x,x+d,q,q+d) if w<=H}
            odd={w for w in range(1,H+1,2) if (w*pow(x,-1,2*q))%(2*q) in (1,3,5,2*q-1,2*q-3,2*q-5)}
            assert odd=={w for a in (-5,-3,-1,1,3,5) for j in (-1,0,1) if 1<=(w:=a*x+2*j*q)<=H}
            for w in (x,2*x,x+d,q,q+d):
                k=2 if n<w<2*n else 3 if 2*n<w<=H else None
                if k and w%k==0:
                    child=w//k
                    assert 2*child>n and 20*(n-child)>9*D if k==2 else 3*child>2*n and 9*child<=7*n
                    if k==2: assert w==x+d and d%2==1 and child%2==0
                    if k==3: assert w in (q,q+d) and 2*d<=n
assert count>1000
print('assignment geometry passed for',count,'admissible pairs')

# Local laws from section 8. Check both endpoint biases and an interior point.
for p in (5,7,11,13,17,19):
    for alpha in (F(0),1-F(4,p),F(1,10)):
        dist=Counter()
        for r in range(1,p):dist[r,0]=alpha/(p-1)
        for b in range(1,p):
            A={(-j*b)%p for j in (-2,-1,0,1)}
            for r in range(p):
                dist[r,b]=(F(1,p) if r in A else (1-alpha-F(4,p))/(p-4))/(p-1)
        assert min(dist.values())>=0 and sum(dist.values())==1 and not dist[0,0]
        for j in (-2,-1,0,1):
            out=Counter()
            for (r,b),v in dist.items():out[(r+j*b)%p]+=v
            assert set(out.values())=={F(1,p)}
print('four Haar marginals under prime bias passed')

# Section 9: affine identities. Equality of degree-one forms at the origin
# and basis vectors is equality of coefficients. Extra boundary checks
# at e=1/2 and e=2/3 cover the changes of real interval order.
for e,am,ap in [(F(0),F(0),F(0)),(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1))]:
    w=1-e
    M=am+3*ap
    A=am+ap
    a1=(e-M)/2
    a2=2*(w-M)/3
    assert e/4+a1/2+A == e/2+A/4+am/2
    assert w/4+a2/2+F(1,2)-w-am/2+A == e/2+w/12+am/6
for e in (T,F(1,4),F(1,2)-T,F(1,2),F(1,2)+T,F(2,3)):
    t=2-e
    w=1-e
    assert e<=2*w<=t
    assert t-2*e==2-3*e
    if e<=F(1,2):
        assert 2*e<=2*w
        x=e/2+min(e/10,F(1,100))
        y=(max(2-3*e+x,1+x/2)+t-x)/2
        assert e/2<x<e and 2*y-x>2 and 2-3*e<y-x<y+x<t
    else:assert e/2<=w<F(1,2) and 2*w<1<t
print('support-two measurable proof: affine coefficients and endpoint tests passed')

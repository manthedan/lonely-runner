#!/usr/bin/env python3
"""Wave 31B. Run with python3 -OB. Pure integer and Fraction witnesses."""
import ast
import json
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, comb, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "base_native"))
import oracle

def check(test, detail):
    if not test:
        raise ValueError(str(detail))

def protocol():
    check(Path(oracle.__file__).resolve() == ROOT / 'base_native/oracle.py', 'oracle')
    check((ROOT/'native/oracle.py').read_bytes() == (ROOT/'w29b_audit/base_native/oracle.py').read_bytes()
          == (ROOT/'base_native/oracle.py').read_bytes(), 'oracle parity')
    for f in [Path(__file__),*ROOT.glob('w*_audit/verify*.py')]:
        for x in ast.walk(ast.parse(f.read_text())):
            check(not isinstance(x,ast.Assert), (f,'assert'))
            if isinstance(x,ast.Constant):
                check(type(x.value) in (int,str,bytes,bool,type(None)),(f,x.lineno))
            if isinstance(x,ast.Name):
                check(x.id not in ('float','complex'), (f,x.lineno))
    check(len((ROOT/'blueprint.md').read_text().splitlines())<=150,'length')
    def cards(p):
        return [json.loads(line) for line in (ROOT/p/'claims.jsonl').read_text().splitlines()]
    base=cards('base_native')
    check(len(base)==649 and sum(c['status']=='AUDITED' for c in base)==305 and
          sum(c['status']=='DOUBLE_AUDITED' for c in base)==185,'baseline')
    src=[json.loads(line) for f in ROOT.glob('w*_audit/delta_claims.jsonl') for line in f.read_text().splitlines()]
    dst=[json.loads(line) for line in (ROOT/'delta_claims.jsonl').read_text().splitlines()]
    index={c['id']:c for c in dst}
    check(len(src)==24 and len(index)==len(dst) and not set(index)&{c['id'] for c in base},'IDs')
    for c in src:
        check(index[c['id']]['status']==('AUDITED' if c['status']=='PROVED_UNAUDITED' else c['status']),c['id'])
    print('Protocol: 4 verifiers, 0 assert statements, 0 floating literals/conversions. Delta',dict(Counter(c['status'] for c in dst)))

def audit():
    # Independent checking of all tied minimizers with integer arc endpoints on [0,1].
    import importlib.util
    spec=importlib.util.spec_from_file_location('fable',ROOT/'w27a_audit/verify.py')
    w=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    ties=[]
    for m,(N,rows) in w.TABLE.items():
        for key,(val,_) in rows.items():
            d=w.threshold(key,m)
            M=lcm(*range(1,N+1))
            den=M*d.denominator
            arcs={u:[(j*den//u-d.numerator*(M//u),j*den//u+d.numerator*(M//u))
                     for j in range(u+1)] for u in range(1,N+1)}
            tied=0
            for U in combinations(range(1,N+1),m):
                if gcd(*U)!=1:
                    continue
                hi=width=0
                for a,b in sorted(e for v in U for e in arcs[v]):
                    if a>hi:
                        width=max(width,a-hi)
                    hi=max(hi,b)
                diff=width*max(U)*val.denominator-val.numerator*den
                check(diff>=0,(U,key))
                if diff==0:
                    check(min(U)==1 and (m==2 or max(U)>m),'tie')
                    tied+=1
            check(tied>0,key)
            ties.append(tied)
    check(sum(ties)==24 and len(ties)==21,'minimizers')
    # Strict falsifications and repaired inequalities.
    check(oracle.exact_p_N([1,2,3],8)==F(11,24)<1-4*F(1,8),'star')
    for i in range(101):
        t=F(i,101)
        check(sum(max(0,min(t+F(1,2),F(j,2)+F(1,4))-max(t,F(j,2))) for j in range(4))==F(1,4),'zero excess')
    check(sum(F(1,p*p) for p in (2,3,5,7))+F(1,14)<F(1,2),'coprime')
    for k in range(3,4000):
        r=(411*k+400)//800
        check(2*r>=k and 400*r<211*(k+1) and 400*r*(k-r)*(k-1)<661*k*(2*r-k+1)*(211*(k+1)-400*r),k)
    check(F(80000,121)*(1-(F(11,400)-F(1,4000))**2)<661,'tail')
    x=F(211,400)
    u=F(51834,100000)
    check(2*u*(1-u)<40517*(x-u)*(2*u-1)**2,'G1')
    u=F(5137,10000)
    check((1-u)*u*u<474**2*(2*(x-u)*(2*u-1))**2,'G2')
    check(F(314,1500)-F(22,105)**3/6>F(1,5) and -14621+10*601<0,'weighted budget')
    check(F(7,5)**2<2 and F(12,5)==6*F(2,5),'sqrt2 lower')
    m=2**18
    X=2**24
    check(X-25>=24*m and m//4096==64 and 2**64>2*m*(1+24*m),'Gamma witness')
    print('Audit repairs: 21 minima, 24 minimizers, kernel, star, G1/G2, weighted and prime bounds passed')

def paired(V,q,P):
    # alpha=2qa/P. An odd center is killed exactly inside its open length-two cell.
    M=2*q
    for a in range(1,P//2+1):
        available=set(range(1,q+1,2))
        for v in V:
            z=M*(a*v%P)
            if min(z,M*P-z)<P:
                break
            if z%(2*P):
                j=2*(z//(2*P))+1
                available.discard(min(j,M-j))
            if not available:
                break
        else:
            return a,min(available)
    return None

def word(q,P,a,s,phase=0):
    def color(x):
        return (x//2+(x%2)*((1-s)//2))%q
    return [color((2*q*n*a+phase)//P) for n in range(P)]

def proper(C,V):
    return all(x!=C[(i+v)%len(C)] for v in V for i,x in enumerate(C))

def steps(C,q):
    return {(x-C[i-1])%q for i,x in enumerate(C)}

def allowed(V,q,b,r):
    return set(range(q))-{(-(w//b))%q for v in V for w in (v,-v) if w%b==r}

def layers(V,q,b):
    if any(v%(b*q)==0 for v in V):
        return None
    A=allowed(V,q,b,1)
    if b==3:
        return next(((x,y,(1-x-y)%q) for x in A for y in A if (1-x-y)%q in A),None)
    B=allowed(V,q,4,2)
    for x in A:
        for y in A:
            z=(1-2*x-y)%q
            if z in A and (x+y)%q in B:
                if (x+z)%q in B:
                    return x,y,x,z
                if (2*x)%q in B:
                    return x,x,y,z
    return None

def samples(q):
    for i in range(1,min(4,q-1)):
        for fast in combinations((2*q,4*q,6*q),i):
            for slow in combinations(range(1,q+2),q-1-i):
                yield slow+fast

def runs():
    rows=[]
    for q in range(4,11):
        total=three=four=0
        for V in samples(q):
            total+=1
            check(not paired(V,q,2*q),(V,'loop'))
            for b in (4,3,5,8,7,11,13):
                P=q*b
                sol=paired(V,q,P)
                if sol:
                    C=word(q,P,*sol)
                    check(proper(C,V) and len(steps(C,q))<=3,(q,V,sol))
                    break
            else:
                raise ValueError(V)
            for b in (3,4):
                seq=layers(V,q,b)
                if seq:
                    C=[(n//b+sum(seq[:n%b]))%q for n in range(q*b)]
                    check(proper(C,V) and len(steps(C,q))<=3,(V,seq))
                    three+=int(b==3)
                    four+=int(b==4)
                elif b==4 and all(v%(4*q) for v in V):
                    check(3*sum(v%2 for v in V)>=q or 2*sum(v%4==2 for v in V)>=q,V)
        rows.append((q,total,three,four))
    check(sum(r[1] for r in rows)==4766,'count')
    print('q,total,3-layer,4-layer (all pass paired after changing grid)',rows)
    for q in range(4,8):
        for P in range(2,20):
            for a in range(1,P):
                for s in range(1,q+1,2):
                    for phase in {0,1,P//2,P-1}:
                        C=word(q,P,a,s,phase)
                        for v in range(1,P+1):
                            good=all(P<=(2*q*a*v-j*P)%(2*q*P)<=2*q*P-P for j in (0,s,-s))
                            check(good==proper(C,(v,)),(P,q,a,s,phase,v))
    print('Paired necessity incl. intercepts passed')

def triple(A,q,z):
    return any((z-x-y)%q in A for x in A for y in A)

def quotient():
    count=0
    for q in range(2,15):
        divisors=[d for d in range(2,q+1,3) if q%d==0]
        worst=0
        for size in range(q//3+1,q+1):
            for seq in combinations(range(q),size):
                A=set(seq)
                for z in (0,1):
                    fail=not triple(A,q,z)
                    test=False
                    for d in divisors:
                        B={a%d for a in A}
                        if 3*len(B)==d+1 and not triple(B,d,z%d):
                            test=True
                            break
                    check(fail==test,(q,z,seq))
                    if fail:
                        worst=max(worst,len(A))
                    count+=1
        check(worst==(q*(min(divisors)+1)//(3*min(divisors)) if divisors else 0),q)
    print('Triple quotient and sharp size:',count,'cases')

def periods():
    for q in range(4,11):
        g=2*q
        V=[g*j for j in range(1,q-1)]+[g+1]
        for b in range(1,41):
            P=b*q
            N=P//gcd(P,g)
            ok=q*(N//(q-1))>=N
            linear=any(all(b<=a*v%P<=P-b for v in V) for a in range(P))
            check(ok==linear,(q,P))
        if q in (6,10):
            check(oracle.exact_L(V)[0]==F(1,q-1),'lift')
    V=[20*j for j in range(1,9)]+[21]
    for b in (11,32):
        check(all(v%(10*b) for v in V) and paired(V,10,10*b) is None,'loop-free failure')
    check(paired(V,10,1280) is not None,'dyadic recovery')
    check(oracle.exact_L([6*j for j in range(1,6)])[0]==F(1,6),'full clique')
    print('Prime and dyadic period obstructions, oracle lifts passed')

def sharpenings():
    # All translates and both signs are covered by bounding the floor correction.
    for q in range(4,121):
        R=1+isqrt(q-1)
        for a in range(q):
            r=min(range(1,R+1),key=lambda j:abs((j*(2*a-1)+q)%(2*q)-q))
            C=(r*(2*a-1)+q)%(2*q)-q
            h=gcd(r,q)
            check(abs(C)*(R+1)<=2*q,(q,a))
            lifts=(0,(r+C)//2,(r-C)//2)
            check(tuple(t%q for t in lifts)==(0,r*a%q,r*(1-a)%q),'parity')
            check(max(lifts)-min(lifts)+2*h-1<=4*R-1,'width')
            check(len({(r*x+x//(q//h))%q for x in range(q)})==q,'permutation')
    for k in range(4,101):
        def law(p):
            U=k*(k-1)*p**2
            M=k*p
            w=((U-6*M+12)/6,(4*M-4-U)/2,(U-3*M+3)/3)
            check(min(w)>=0,'dual probabilities')
            for j in range(3):
                check(sum(c*comb(s,j) for s,c in zip((1,3,4),w))==comb(k,j)*p**j,'dual moment')
            f=1-M+F(5,6)*comb(k,2)*p**2-F(1,2)*comb(k,3)*p**3
            check(sum(c*comb(s,3) for s,c in zip((1,3,4),w))-comb(k,3)*p**3==2*f,'third moment')
            return f
        lo,hi=F(2,k+1),F(2,k-1)
        check(law(lo)>0>law(hi),'bracket')
        for _ in range(10):
            mid=(lo+hi)/2
            if law(mid)>0:
                lo=mid
            else:
                hi=mid
    print('Paired width through q=120 and exact triple dual through k=100 passed')

if __name__=='__main__':
    protocol()
    audit()
    runs()
    quotient()
    periods()
    sharpenings()

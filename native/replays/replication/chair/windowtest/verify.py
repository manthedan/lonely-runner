"""Exact checks for the phase-four projection, inverse-fraction argument and windows."""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product
from pathlib import Path
import sys
# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N

def check(ok,*detail):
    if not ok:
        raise ArithmeticError(detail)

def controls():
    ct=0
    for N in [24,32,40]:
        H=[N-3,N-2,N-1]
        for Q in [1,2,3,6]:
            eligible=[Q*N+1,Q*(N-3)*2,Q*(N-1)*2,Q*(N-3)*(N-1),Q*(N-2)*3]
            if Q>1:
                eligible.extend([N-1,N-2])
            eligible=[v for v in eligible if v%Q or v>=Q*N]
            for triple in [eligible[:3],eligible[-3:],[eligible[1],eligible[3],eligible[-1]]]:
                if len(set(triple))!=3:
                    continue
                coupling(N,Q,H,triple,3)
                ct+=1
    print('Races checked against the project oracle and the set comparison',ct)

def bands(N,Q,q,j,h,v,phase):
    # For z in [0,1], time is (q*j+h+z/N)/(Q*q).
    D=N*Q*q
    p=N*v*(q*j+h)-D*phase
    start=(p-Q*q)//D
    stop=(p+v+Q*q)//D
    for a in range(start,stop+1):
        low=F(D*a-p-Q*q,v)
        high=F(D*a-p+Q*q,v)
        if high>0 and low<1:
            yield max(F(0),low),min(F(1),high),p==D*a

def coupling(N,Q,H,extra,T):
    R=set()
    chosen={}
    for q in H:
        for t in range(2,T+1):
            if Q*t*q in extra:
                chosen[q]=Q*t*q
                break
        if q not in chosen:
            R.add(q)
    for v in extra:
        if v%Q:
            a=v//gcd(v,Q)
            divisor=next((q for q in H if a%q==0),None)
            if divisor:
                R.add(divisor)
    alt=[2*Q*q if q in R else chosen[q] for q in H]
    ground=[Q*s for s in range(1,N) if s not in H]
    totals=[F(0),F(0)]
    err=F(0)
    for q in H:
        d=N-q
        for f in range(d,N):
            if gcd(f,q)>1:
                continue
            h=pow(-f,-1,q)
            cap=F(d,f)
            top=F(1) if f in H and f>q else cap
            for j in range(Q):
                segs=[[c for v in rows for c in bands(N,Q,q,j,h,v,F(0))] for rows in [extra,alt]]
                pts=sorted({cap,F(0),top}|{p for L in segs for l,r,_ in L for p in (l,r) if p<top})
                for l,r in zip(pts,pts[1:]):
                    z=(l+r)*F(1,2)
                    safe=[int(not any(a<z<b for a,b,_ in L)) for L in segs]
                    e=int(q in R and z<cap and not any(a<z<b and c for a,b,c in segs[0]))
                    mass=2*(r-l)*F(1,Q*N*q)
                    err+=mass*abs(safe[0]-safe[1]-e)
                    for i in range(2):
                        totals[i]+=mass*safe[i]
    check(err<=F(100*len(R)*(N-min(H)),N*N))
    for i,rows in enumerate([extra,alt]):
        check(len(set(rows+ground))==N-1)
        check(exact_p_N(rows+ground,N)==totals[i],N,Q,H,rows,totals[i])

def reciprocity():
    count=0
    for q in range(9,50):
        for b in range(1,9):
            for f in range(1,18):
                if gcd(q,b*f)!=1:
                    continue
                h=pow(-f,-1,q)
                j=(-h*pow(q,-1,b))%b
                a=(q*j+h)//b
                check((F(a,q)-F(pow(q,-1,b*f),b*f)+F(1,q*b*f))%1==0,q,b,f)
                count+=1
    print('Lifted inverse identities',count)

def finite_differences():
    primes=[5,7,11,13,17,19,23]
    tests=0
    for base in primes:
        for steps in [(2,),(-2,),(2,4),(-2,2),(2,-4,6),(2,2,-2),(-2,2,2,4)]:
            cube=[(base+sum(s*b for s,b in zip(steps,B)),(-1)**sum(B),sum((i+1)*b for i,b in enumerate(B)))
                  for B in product(range(2),repeat=len(steps))]
            if min(p for p,_,_ in cube)<1:
                continue
            num=sum(F(c,p) for p,c,_ in cube)
            check(num!=0)
            for x in [31,37,41,43,77,91]:
                if any(gcd(p,x)!=1 for p,_,_ in cube):
                    continue
                for n in [-10**16+13,3,4,5,6,11]:
                    if any(gcd(n+x*u,p*x)!=1 for p,_,u in cube):
                        continue
                    direct=sum(F(c*pow(n+x*u,-1,p*x),p*x) for p,c,u in cube)
                    shared=F(pow(n,-1,x)*num.numerator*pow(num.denominator,-1,x),x)
                    local=sum(F(c*pow(x*(n+x*u),-1,p),p) for p,c,u in cube)
                    check((direct-shared-local)%1==0)
                    tests+=1
    hist=0
    for p in [23,29,31,37,41,43]:
        for a in range(1,p):
            for b in range(p):
                row=[0]*p
                for t in range(1,p):
                    row[(a*pow(t,-1,p)+b*t)%p]+=1
                check(max(row)<=2)
                hist+=1
    print('Nonzero cube and exact splitting checks',tests,'complete local histograms',hist)

def shifted():
    count=0
    for N in (41,52,83,126):
        L=4
        for Q in (1,2,6):
            for v in (1,2,18,N-1,2*(N-3)*Q,N*N+1,2*N*N*Q-3):
                for phase in (F(0),F(1,3),F(2,9),F(N-1,N)):
                    total=F(0)
                    a,b=v//gcd(Q,v),Q//gcd(Q,v)
                    D=max(F(b),F(a,N))
                    for q in range(N-L,N):
                        for delta in range(1,3*L+1):
                            if gcd(delta,q)>1:
                                continue
                            h=pow(-delta,-1,q)
                            for j in range(Q):
                                for l,r,_ in bands(N,Q,q,j,h,v,phase):
                                    total+=F(1,Q*N*q)*(r-l)
                                    z=(r+l)*F(1,2)
                                    c=(F(a,b)*(j+F(h,q)+z*F(1,N*q))-phase+F(1,2))//1
                                    n=a*(h+j*q)-c*b*q
                                    check(gcd(q,n)==gcd(q,a) and abs(n-phase*q*b)<=2*D)
                                    check((delta*n+a)%q==0)
                    check(total*N*N<=100*L)
                    count+=1
    print('Translated positive strip families',count)

def boundaries():
    # Check the non-coverage of one exceptional order even though 2,3 are the only multipliers.
    for m in range(6,31):
        q=2**m
        N=q+2*m
        rows=[2*(N-2*i) for i in range(1,m)]+[3*(q+2)]
        check(len(set(rows))==m and min(rows)>=N and all(v%q for v in rows))
    for m,N in [(3,600),(4,12000)]:
        K=lcm(*range(1,2*m+1))
        length=F(0)
        for d in range(1,m+1):
            q=N-d
            for f in range(d,2*d):
                if gcd(q,f)!=1:
                    continue
                h=pow(-f,-1,q)
                p=F(K*h,q)
                upper=F(K*(h*N+1),N*q)
                target=K if f==1 else K*pow(q,-1,f)//f
                check(abs(p-target)<F(1,8) and abs(upper-target)<F(1,8))
                cap=F(d,f)
                if f%2:
                    length+=F(2,N*q)*(cap-F(1,2))
        check(length>0)
        print('All-double support within 1/8 of zero at multiplier',K,'protected length at least',length)
    print('Duplicated-site checks',25)
controls()
reciprocity()
finite_differences()
shifted()
boundaries()

def later():
    single=pair=mins=0
    for N in (37,50,63,108):
        for d in range(1,N//6):
            q=N-d
            for dep in range(d+1,N//4+1):
                for t in range(2,(N-1)//(2*dep)+1):
                    for f in range(d,N):
                        if gcd(f,q)>1:
                            continue
                        on_pair=f>q
                        if not on_pair and 2*f>=N:
                            continue
                        h=pow(-f,-1,q)
                        a,b=(F(d,f),F(1)) if on_pair else (F(0),F(d,f))
                        for l,r,_ in bands(N,1,q,0,h,t*(N-dep),F(0)):
                            check(min(b,r)<=max(a,l),N,d,dep,f,t)
                        single+=int(not on_pair)
                        pair+=int(on_pair)
    for m in [2,3,4,5,6,7]:
        t=2**m
        q=1+lcm(*range(1,m*t+1))
        N=q+m
        # q=1 modulo every relevant F, so the numerator h is (q-1)/F.
        for f in range(m,t*m):
            h=pow(-f,-1,q)
            check(h*f==q-1 and F(h*N+1,N*q)<=F(1,m))
            mins+=1
    print('Later paired insertions excluded, single and pair intervals',single,pair)
    print('One exceptional site concentrated at zero, cells',mins)

def rough():
    cases=0
    for t in range(2,130):
        for m in [4,9,35]:
            a=0
            for f in range(1,3*m+1):
                h=gcd(f,t)
                ds=sum(1 for d in range(2,min(f,2*m)+1) if t*(d-1)%f==0)
                check(ds<h)
                a+=h
            check(a<=3*m*sum(1 for g in range(1,t+1) if t%g==0))
            cases+=1
    print('Per-source divisor bounds',cases)
later()
rough()

def limits(N,colors,T,cut,method):
    L=len(colors)
    H={i+1:t for i,t in enumerate(colors) if t}
    totals=F(0)
    for d in H:
        for delta in range(1,T*L+1):
            pair=delta<d
            if pair and d-delta not in H:
                continue
            if gcd(delta,gcd(N-d,cut))!=1:
                continue
            cap=F(1) if pair else F(d,delta)
            blocks=[]
            if method==0:
                for e,t in H.items():
                    j,r=divmod(t*(d-e),delta)
                    if not r and 0<=j<=t:
                        blocks.append((F(j-1,t),F(j+1,t)))
            else:
                # Index by reduced slope, not by the deleted position.
                slopes={F(j,u) for u in range(2,T+1) for j in range(0,u+1)}
                for slope in slopes:
                    den=slope.denominator
                    if delta%den:
                        continue
                    e=d-slope.numerator*(delta//den)
                    val=H.get(e,0)
                    if val and val%den==0:
                        blocks.append((slope-F(1,val),slope+F(1,val)))
            start=F(0)
            for l,r in sorted(blocks):
                totals+=max(0,min(cap,l)-start)
                start=max(start,r)
            totals+=max(0,cap-start)
    return 2*totals

def colored():
    checks=compares=0
    for colors in product([0,2,3,4],repeat=4):
        if not any(colors):
            continue
        for c in (6,30,30030):
            expected=limits(71,colors,4,c,0)
            check(limits(71,colors,4,c,1)==expected)
            check(limits(71+c,colors,4,c,1)==expected)
            checks+=1
        if colors[0]==2 and colors[-1] in (3,4):
            N=71
            V=[(colors[i-1] or 1)*(N-i) if i<=4 else N-i for i in range(1,N)]
            val=exact_p_N(V,N)*N*N
            check(abs(val-expected)<=F(500,N),colors,val,expected)
            compares+=1
    # Two isolated far holes, checking both divisibility and the absence of pairs.
    ds=[5]
    for j in range(2):
        d=ds[-1]
        primes=[p for p in range(2,2*d+1) if all(p%x for x in range(2,p) if x*x<=p)]
        P=1
        for p in primes:
            P*=p
        ds.append(d+P)
    N=ds[-1]
    for i,d in enumerate(ds[:-1]):
        q=N-d
        check(all(gcd(f,q)>1 for f in range(d,2*d)))
        check(all(gcd(q,N-e)>1 for e in [1,2,3]+ds[:i]))
    print('Sieved local scores, congruence repetitions',checks,'full race comparisons',compares,'extra tower sites',len(ds)-1)
colored()

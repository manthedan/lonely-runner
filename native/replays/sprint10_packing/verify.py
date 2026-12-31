"""Exact finite checks for sprint10_packing: the sprint review script (round4/pack/verify.py)."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_k_eff, exact_L, exact_p_N, euler_phi

def require(ok, *info):
    if not ok:
        raise ArithmeticError(info)

def races():
    for n in (8,16,24,32):
        odds = [i for i in range(1,n//4+1,2)]
        evens = [i for i in range(2,3*n//4+1,2)]
        v = odds+evens
        half = list(range(1,n//2+1))
        require(len(v)==len(half))
        secondary = [a for a in range(n//4+1,3*n//8+1) if a%2]
        effective = sum(F(euler_phi(a),a) for a in v)+sum(F(euler_phi(a),2*a) for a in secondary)
        require(exact_k_eff(v)==effective)
        for w in (half, v):
            require(1-exact_p_N(w,n)==F(2,n)*exact_k_eff(w))
        print("Equal raw count, N",n,"half-grid union",1-exact_p_N(half,n),"parity union",1-exact_p_N(v,n))
    for n in (6,8,10,12):
        for m in (n-1,n):
            v = list(range(1,m+1))
            require(exact_p_N(v,n)==0 and exact_L(v)[0]==F(1,m+1))
            require(1-exact_p_N(v,2*n)==F(1,n)*exact_k_eff(v))
    print("Endpoint comparisons",8)
    for d,L,w in ((3,6,[1,2,3,4,5]), (5,6,[1,2,4,7,9]), (10,6,[1,4,5,6,10])):
        actual,projected = ([s*i for i in w] for s in (d,L))
        for scale in (7,10,20):
            require(exact_p_N(actual,scale)==exact_p_N(projected,scale))
            require(exact_k_eff(actual)==exact_k_eff(projected))
    print("Nonintegral time multipliers",9)
    n=8
    g=list(range(1,5))
    small=[1,2,3]
    target=exact_p_N(g,n)*exact_p_N(small,n)
    for L in (n*lcm(*g),n**4):
        v=g+[L*i for i in small]
        miss=exact_p_N(v,n)
        require(abs(miss-target)<=F(6,L))
        if L==n*lcm(*g):
            require(miss==target)
        require(F(2,n)*exact_k_eff(v)>1-miss)
        print("Separated grids, dilation",L,"miss minus product",miss-target)
    primes=(2,3,5,7,11,13)
    for s in range(2,len(primes)+1):
        rho=prod(1-F(1,2*p) for p in primes[:s])
        square=4**s*rho
        n=isqrt(square.numerator//square.denominator)
        v=[n]
        for p in primes[:s]:
            v=v+[p*i for i in v]
        require(len(v)>n and exact_k_eff(v)==2**s*rho)
    print("Scaled divisor residuals",len(primes)-1)

def monotone(divs, bound, h):
    if len(h)==len(divs):
        yield h
        return
    d=divs[len(h)]
    lower=max((h[t] for t in h if d%t==0), default=0)
    for val in range(lower, bound+1):
        yield from monotone(divs,bound,{**h,d:val})

def profile_tests():
    # Uniform residues model a Haar input. Condition two residues on joint
    # primitivity for P_*. The gcd of a separate pair models k modulo powers.
    count=Counter()
    for L in (2,3,4,6,8,9,10,12,18,30):
        divs=[d for d in range(1,L+1) if L%d==0]
        primes=[p for p in divs if sum(p%i==0 for i in divs)==2]
        W=Counter(gcd(a,b,L) for a in range(L) for b in range(L))
        P=Counter(gcd(a,L) for a in range(L) for b in range(L) if gcd(a,b,L)==1)
        U=Counter(gcd(a,L) for a in range(L))
        for z in divs:
            require(sum(P[u]*W[k] for u in divs for k in divs if gcd(u*k,L)==z)==U[z]*L*sum(P.values()))
        def losses(h,charge):
            # Heights in eighths. Integrate the maximum on cells of a cut at
            # all h[k]/k, and the minimum-index bound on unit layers of s.
            # Return I, intermediate, J each multiplied by 8 L^2.
            edges=sorted({0}|{h[k]*(L//k) for k in divs})
            area=sum((b-a)*max(L//k for k in divs if b*k<=L*h[k]) for a,b in zip(edges,edges[1:]))
            r=[min(k for k in divs if h[k]>j) for j in range(h[L])]
            mid=sum((L//i)**2 for i in r)
            upper=sum(h[k]*W[k] for k in divs)
            require(area<=mid<=upper,L,h)
            if charge:
                for p in primes:
                    cost=0
                    for k in divs:
                        for j in range(h[k],min(2*h[k],h[gcd(p*k,L)])):
                            cost+=W[k]
                            t,s=r[j],r[j//2]
                            case=1 if p*k%t else 2 if k%s else 3 if 2*s<=t else 4
                            count["charge "+str(case)]+=1
                    require(cost<=(3+5*p*p)*(upper-area),L,h,p)
            return area,mid,upper
        principal=[{d:4*t if d%t==0 else 0 for d in divs} for t in divs]
        rows=list(monotone(divs,8 if L<12 else 6,{}))
        rows.extend(row for row in principal if row[L]>(8 if L<12 else 6))
        for h in rows:
            count["isotone"]+=1
            base=losses(h,True)
            xs=[x for x in range(L) if h[gcd(x,L)]]
            if not xs:
                continue
            feasible=all(h[i]+h[j]<=8*gcd(i,j) for i in divs for j in divs if h[i]*h[j])
            disjoint=all(h[gcd(x,L)]+h[gcd(y,L)]<=8*(y-x) for x,y in zip(xs,xs[1:]+[xs[0]+L]))
            require(feasible==disjoint,L,h)
            if not feasible:
                continue
            count["packings"]+=1
            raw=F(sum(h[d]*U[d] for d in divs),4*L)
            sums=[0,0,0]
            for u in divs:
                vals=base if u==1 else losses({k:h[gcd(k*u,L)] for k in divs},False)
                for i,v in enumerate(vals):
                    sums[i]+=P[u]*v
            merged,mid,total=(F(z,4*L*L*sum(P.values())) for z in sums)
            require(merged<=mid<=total==raw<=1,L,h)
            require((merged==1)==(h in principal),L,h,merged)
            count["sharp"]+=int(merged==1)
            count["raw ties losing"]+=int(raw==1 and merged<1)
            if (L==2 and h=={1:2,2:6}) or (L==6 and h=={1:0,2:4,3:4,6:4}):
                expected=(F(11,12),1,1) if L==2 else (F(5,8),F(5,8),F(2,3))
                require((merged,mid,total)==expected)
                count["isolated loss tests"]+=1
                print("L",L,"normalized merged, middle, raw",merged,mid,total)
    require(count["isolated loss tests"]==2 and all(count["charge "+str(a)] for a in range(1,5)))
    for k in sorted(count):
        print(k,count[k])

races()
profile_tests()

print('Established: on finite lists, union = merged mean when no two centres are active, the half-grid and parity-list unions,')
print('the projection at nonintegral time multipliers, and on 38,532 finite isotone profiles the chain I<=T<=J of Step 7')
print('and the loss inequality of Step 9 with constant 3+5p^2.')
print('Not established: the limit 6/pi^2, the valuation-measure limits of Steps 3-6, or the equality case (Steps 10-12).')

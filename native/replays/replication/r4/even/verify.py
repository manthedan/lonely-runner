"""Independent phase-4 tests. Only the frozen project's elementary oracle is imported."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import sys

# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_L, exact_p_N

Z, O, H, D = F(0), F(1), F(1,2), F(1,3)


def check(ok, *why):
    if not ok:
        raise ArithmeticError(why)


def ceil_ratio(n, d):
    return -((-n)//d)


def gaps(left, right, blocks):
    for a, b in sorted(blocks):
        if a > left:
            yield left, min(a, right)
        left = max(left, b)
        if left >= right:
            return
    if left < right:
        yield left, right


def race(N, Q, holes, added):
    check(N%2 == 0 and len(added) == len(holes) == len(set(holes)))
    check(all(N//2 < q < N and q%2 == 0 for q in holes))
    check(not (set(added) & set(range(Q, Q*N, Q))))
    V = [Q*i for i in range(1, N) if i not in holes] + list(added)
    check(len(V) == len(set(V)) == N-1 and min(V) > 0)
    return V


def cells(N, Q, m, added):
    # Sum positive orientations on all lifts. Enumerate actual signed residuals
    # by a progression depending on each lift, separately average the Z masks.
    holes = [N-2*i for i in range(1,m+1)]
    V = race(N, Q, holes, added)
    rows = [(v//gcd(v,Q), Q//gcd(v,Q)) for v in added]
    true = center = Z
    multi = False
    for q in holes:
        nonzero = [Z]*m
        weight = F(2, N*q*Q)
        central = [(F(b*q,a), b) for a,b in rows if a%q == 0]
        masks = sorted(max([Z]+[d for d,b in central if k%b == 0]) for k in range(Q))
        bs = [b for _,b in central if b>1]
        multi |= len(bs) >= 2
        avoid = sum(all(k%b for b in bs) for k in range(Q))
        check(F(avoid,Q) >= prod(F(b-1,b) for b in bs), 'association', bs)
        for f in range(N-q,N):
            if gcd(f,q) != 1:
                continue
            h, cap = pow(-f,-1,q), F(N-q,f)
            tested = []
            for lift in range(Q):
                blocks = []
                central_cap = Z
                for k,(a,b) in enumerate(rows):
                    step = b*q
                    residue = a*(q*lift+h)
                    low = ceil_ratio(-step-a,N)
                    start = low + (residue-low)%step
                    for r in range(start,step//N+1,step):
                        left,right = F(-step-N*r,a),F(step-N*r,a)
                        blocks.append((left,right))
                        if r:
                            nonzero[k] += weight*max(Z,min(right,cap)-max(Z,left))
                        else:
                            central_cap = max(central_cap,right)
                tested.append(central_cap)
                true += weight*sum(b-a for a,b in gaps(Z, cap, blocks))
            check(sorted(tested)==masks, 'joint mask', q, f, rows)
            center += weight*sum(max(0,cap-z) for z in masks)
        check(max(nonzero) <= F(12,N*N), 'residual', N, q, nonzero)
    check(true == exact_p_N(V,N), 'full oracle', N,Q,V,true)
    check(0<=center-true<=F(12*m*m,N*N))
    return true,center,multi


def finite():
    total = multi = exact_zero = 0
    for N in (10,14,18):
        for Q in (1,2,3,5):
            pool = sorted({1, Q*N, Q*N+1, 2*Q*(N-2), 3*Q*(N-4),
                           Q*(N-2)*(N-4), N-2, N-4, 4*Q*N-1} - set(range(Q,Q*N,Q)))
            for S in combinations(pool,2):
                p,_,has = cells(N,Q,2,S)
                total += 1
                multi += has
                exact_zero += p == 0
    for N,Q,S in ((38,15,(32*5,32*3,32,15*39)), (24,21,(20*7,20*3,20)),
                  (14,5,(5*24,5*20,1)), (20,9,(16*3,16,9*72)),
                  (12,2,(1,12007)), (16,1,(14*12*10,16,7921))):
        p,_,has = cells(N,Q,len(S),S)
        total += 1
        multi += has
        exact_zero += p == 0
    check(multi>=3)
    print('A3 full oracle comparisons',total,'multiple fractional center masks',multi,'zero strict',exact_zero)


def primitive(N,m,K,a):
    # Q=KN+1 and one very high primitive row. On x=Qt, precisely
    # 2K + 1_{||a*x|| <= 1/N} lifts fail a, off finitely many endpoints.
    Q=K*N+1
    holes = [N-2*i for i in range(1,m+1)]
    check(gcd(Q,a)==1 and all(a%q==0 for q in holes))
    V = race(N,Q,holes,[2*Q*q for q in holes[:-1]]+[a])
    base = [v//Q for v in V if v%Q==0]
    check(len(base)==N-2)
    bad = [(F(N*j-1,N*v),F(N*j+1,N*v)) for v in base for j in range(v+1)]
    def cum(x):
        d,r = divmod(a*x,1)
        return F(F(2*d,N)+min(r,F(1,N))+max(Z,r-1+F(1,N)),a)
    value = raw = Z
    for l,h in gaps(Z,O,bad):
        raw += h-l
        value += F((Q-2*K)*(h-l)-(cum(h)-cum(l)),Q)
    check(raw == exact_p_N(base,N))
    if Q < 100:
        check(value==exact_p_N(V,N))
    cen = Z
    for q in holes:
        d0 = max([Z]+[F(q,v) for v in base if v%q==0])
        d1 = max(d0,F(Q*q,a))
        for f in range(N-q,N):
            if gcd(f,q)==1:
                cap=F(N-q,f)
                cen += F(2,N*q*Q)*((Q-1)*max(Z,cap-d0)+max(Z,cap-d1))
    check(0<value<=cen and cen-value<=F(12*m*m,N*N))
    return Q.bit_length(),a.bit_length(),(value*10**9)//1


def low_block(N,m,i,l,t,f):
    # Every speed in the actual N-1 race is clipped, without X3.
    holes=[N-2*j for j in range(1,m+1)]
    V=race(N,1,holes,[(t if j==i else 3 if j==l else 2)*q for j,q in enumerate(holes,1)])
    q=holes[l-1]
    check(3*i<l and 3*l<m and f>2*l and gcd(f,q)==1)
    h=pow(-f,-1,q)
    blocks=[]
    for v in V:
        r=v*h
        for k in range(ceil_ratio(N*r-q,N*q),(N*r+v+q)//(N*q)+1):
            a=max(D,F(N*(k*q-r)-q,v))
            b=min(H,F(2*l,f),F(N*(k*q-r)+q,v))
            if b>a:
                check(v==t*holes[i-1])
                blocks.append((a,b))
    check(len(blocks)==1)
    return blocks[0]


def boundaries():
    V=race(8,1,[6],[12])
    check(exact_p_N(V,8)==0 and exact_L(V)==(F(1,8),F(1,8)))
    vals={}
    for t,u in product((2,3,5),(2,3)):
        vals[t,u]=exact_p_N(race(212,1,[210,208],[210*t,208*u]),212)
    improvement=min(vals[t,u] for t,u in product((2,3),repeat=2))-vals[5,2]
    check(improvement==F(107,23150400))
    print('E3 strict zero closed 1/8 at N=8. E2 binary improvement at N=212',improvement)
    for N,m,l in ((2000,21,6),(2002,13,4)):
        lo,hi=low_block(N,m,1,l,5,5*(l-1))
        a,b=low_block(N,m,1,l,3,3*(l-1))
        h,k=low_block(N,m,1,l,15,5*(l-1))
        check(lo==D and b==H and a-lo==F(2*(l+1),3*(N-2)) and h<a<k)
        if N==2000:
            check(a-lo==F(7,2997))
        else:
            check((hi-lo)-(b-a)==F(1,600))
        print('B7',N,'low pointwise miss t=5,15 and signed t=5 length deficit',a-lo,a-h,(hi-lo)-(b-a))
    for m in (5,6,7):
        q=1<<m
        N=q+2*m
        holes=[N-2*j for j in range(1,m+1)]
        # Only the first index lies below either Y threshold here.
        chosen=[3*holes[0]]+[2*w for w in holes[1:]]
        changed=chosen[:-1]+[3*holes[-2]]
        check(all(v%q for v in changed) and len(set(chosen)-set(changed))==1)
        p0=exact_p_N(race(N,1,holes,chosen),N)
        p1=exact_p_N(race(N,1,holes,changed),N)
        check(p1>p0)
        print('A2 one omitted partner with only {2,3}, N, floor(excess P * 10^6)',
              N,F((p1-p0)*N*N*10**6,2*m*m)//1)
    # Compare the first boundary tail directly for each g and each Q.
    for g in (1,2):
        m=5
        N=(1<<m)+g*m
        holes=[N-g*j for j in range(1,m+1)]
        chosen=[(3 if g==2 and j==1 else 2)*v for j,v in enumerate(holes,1)]
        base=[v for v in range(1,N) if v not in holes]
        for Q in (1,2):
            added=[Q*v for v in chosen[:-1]]+[1 if Q==2 else N+1]
            V=[Q*v for v in base]+added
            check(len(V)==len(set(V))==N-1 and not any(v%(Q*holes[-1])==0 for v in added))
            check(exact_p_N(V,N)>exact_p_N(base+chosen,N))
    q=8
    check([w for w in (12,10) if 2*w%q==0]==[12])
    print('E1 four exceptional races at m=5 and the N=14 central overlap')
    prim=2+2*3*5*7*11
    for second in (2,3):
        improved=check_menu(prim,(5,second))[0]
        check(all(check_menu(prim,(t,second))[0]>improved for t in (2,3)))
    print('E2 first primorial N',prim,'all four binary choices improved')
    print('A3 primitive Q bits, numerator bits, floor(10^9 p)',primitive(12,2,1,80))
    w=prod(40-2*i for i in range(1,6))
    print('A3 primitive Q bits, numerator bits, floor(10^9 p)',primitive(40,5,w**24,w**100))


# Logarithms via -log(1-r), r in [0,1/2]. 64 terms rounded down.
# Tail <= 2^(-64)/65, so tenable with one extra 2^(-66) unit.
SCALE = 1<<66


@lru_cache(None)
def unit_log(z):
    check(1 <= z <= 2)
    num = z.numerator-z.denominator
    den = z.numerator
    lower = sum((SCALE*num**j)//(j*den**j) for j in range(1,65))
    return F(lower,SCALE),F(lower+65,SCALE)


@lru_cache(None)
def log_bounds(z):
    check(z>=1)
    k=(z.numerator//z.denominator).bit_length()-1
    return tuple(c+k*d for c,d in zip(unit_log(F(z,1<<k)),unit_log(F(2))))


def G(y,up=0):
    if not y:
        return F(1,6)
    check(0<y<=D)
    return F(1-3*y,6)+F(2*y,3)*log_bounds(F(1-y,2*y))[up]


def thresholds():
    aa=[v-F(1,6) for v in log_bounds(F(3,2))]
    bb=[v-H for v in log_bounds(F(2))]
    check(aa[0]>F(1,36) and aa[1]<D and bb[0]>0)
    ds=[Z,Z]
    for c,(k,gamma) in enumerate(((243576440,H),(220847231,D))):
        for j in (0,1):
            y=F(k+j,10**9)
            f=y*(aa[1-j]-F(c,36))-gamma*G(y,j)
            check(f<0 if j==0 else f>0, 'root sign', c,j,f)
            ds[j] += (1+2*c)*gamma*(F(log_bounds(F(1,1-y))[j],3)-F(y,4))
        print('Y root type',c,'between billionths',k,k+1)
    check(F(114030,10**6)<F(ds[0],2*bb[1])<=F(ds[1],2*bb[0])<F(114031,10**6))
    print('Y strict saving between 114030 and 114031 millionths')


def incoming():
    # Use the printed rational caps, not the possibly tighter series values.
    P,R=F(1,5),F(1,7)
    slices=((D,H,172),(P,D,148),(R,D,194),(Z,H,446),(Z,D,298),(F(1,4),H,243))
    vals=[]
    for a,b,cap in slices:
        val=F(b,100)
        for g in range(1,101):
            val += F(min(b-a,F(2*b,2*g-1))*(1-F(2*g*a,2*g+1)),2*g)
        check(val<F(cap,1000))
        vals.append(ceil_ratio(10**6*val.numerator,val.denominator))
    for v,b,fee,margin in ((3,2,172,60),(4,2,243,190),(6,3,298,190),
                           (5,2,320,290),(7,2,446,290),(5,3,148,220),(7,3,194,460)):
        check(log_bounds(F(v,b))[0]+F(1,v)-F(1,b)>F(fee+margin,1000))
    print('C1 six upper bounds rounded up to millionths',*vals)
    n=0
    for t in range(2,65):
        for g in range(1,(t+1)//2):
            for a,b,_ in slices:
                width=Z
                for s in range(g,(t+1)//2,g):
                    h=max(Z,min(b,F(2*s+1,t))-max(a,F(2*s-1,t)))
                    if h:
                        check(F(2*s,t)>=F(2*g*a,2*g+1))
                    width+=h
                check(width<=min(b-a,F(2*b,2*g-1)))
                n+=1
    print('B3 slice and index implications with fixed t,g',n)


def contact_rows(t):
    # Iterate by reduced denominator instead of the old contact index.
    for v in range(3,t+1,2):
        if t%v:
            continue
        for u in range(1,(v+1)//2):
            if gcd(u,v)==1:
                a=F(2*u,v)
                yield u,v,a,a-F(1,t),a+F(1,t)


def screen():
    check(log_bounds(F(2))[1]<F(7,10) and 2*(1+17*F(7,10))*19<512)
    # index t//2 represents 2j+1
    score=[0]*(1<<17)
    for v in range(3,1<<18,2):
        units=10+7*(v.bit_length()-1)
        for j in range(v//2,len(score),v):
            score[j]+=units
    cand=[2*j+1 for j in range(2,len(score)) if 19*score[j]>=10*(2*j+1)]
    check((len(cand),max(cand))==(136,1155))
    fine=[]
    peak=(Z,0)
    for t in cand:
        rows=list(contact_rows(t))
        check(len(rows)==t//2 and {F(t*a,2) for _,_,a,_,_ in rows}==set(range(1,1+t//2)))
        high=low=Z
        for u,v,a,l,h in rows:
            high+=F(max(Z,1-F(D,1-a)),u*t)
            low+=F(max(Z,h-max(l,H))+D*max(Z,min(h,H)-max(l,D)),2*u)
        peak=max(peak,(high,t))
        if low>=F(1,19):
            fine.append(t)
    check(peak[0]<F(29,300))
    check(fine==[5,7,9,11,13,15,21,25,27,33,35,39,45])
    check(F(1,18)-F(1,19)>F(1,2000))
    print('C2 odd survivors',len(cand),'last',cand[-1],'maximum high bound and t',*peak)
    print('C2 refined odd survivors',*fine)
    return fine


def x_area(y,a,b,c,R):
    # Horizontal slices, dual to C3. Integrate in x, first full width,
    # then (a-b)+ay/(x-y) until the upper cap hits b.
    if y==0:
        return R*max(Z,min(a,c)-b)
    start=F(y,1-a)
    if start>=R:
        return Z
    def last(z):
        return R if z<=a else min(R,F(y*z,z-a))
    left,right=last(c),last(b)
    check(start<=left<=right<=R and y<left)
    full=(left-start)*(c-b)
    part=(a-b)*(right-left)+a*y*log_bounds(F(right-y,left-y))[1]
    check(part>=0)
    return full+part


def proof_c():
    leaves=depth=0
    min_margin=O
    for t in screen():
        rows=list(contact_rows(t))
        p=F(22 if t==5 else 46,100)
        for typ,gamma in enumerate((H,D)):
            def floor_cost(y):
                return p*y+gamma*G(y)
            check(min(floor_cost(Z),floor_cost(D))>=F(1,18))
            stack=[(Z,D,0)]
            passed=[]
            while stack:
                l,h,k=stack.pop()
                margin=min(floor_cost(l),floor_cost(h))
                for u,v,a,A,B in rows:
                    coef=F(1,2*u)*(F(2,3) if typ and v%3==0 else O)
                    for r,s,R in ((D,H,D),(H,O,O)):
                        b,c=max(A,r),min(B,s)
                        if b>=c:
                            continue
                        bound=x_area(h,a,b,c,R)+F((h-l)*(c-b),1-a)
                        bound=min(bound,R*(c-b))
                        if r==D and t in (5,15) and a==F(2,5):
                            # Only the low piece, never a second row.
                            sub=max(Z,bound-(c-b)*4*h*D)
                            bound-=(1-typ*D)*sub
                        margin-=coef*bound
                if margin>=F(1,2000):
                    passed.append((l,h))
                    leaves+=1
                    min_margin=min(min_margin,margin)
                    depth=max(depth,k)
                else:
                    check(k<16,'C4 depth',t,typ,l,h,margin)
                    m=(l+h)*H
                    stack.extend([(l,m,k+1),(m,h,k+1)])
            stop=Z
            for left,right in sorted(passed):
                check(stop==left and left<right)
                stop=right
            check(stop==D)
    check((leaves,depth)==(155,10))
    print('C3-C4 independent x integrals, full cover leaves, depth, floor(margin*10^6)',
          leaves,depth,(min_margin*10**6)//1)


def proof_h7():
    primes=[p for p in range(3,316,2) if all(p%v for v in range(3,p,2))]
    check(prod(F(p-1,p) for p in primes)>F(19,100))
    for t,b,k in ((3,2,0),(4,3,0),(315,3,1)):
        check(F(19,100)*(log_bounds(F(t,b))[0]+F(1,t)-F(1,b))>F(1,300)+F(k,6))
    check(12**3<8*315 and 2048**2>160**3 and log_bounds(F(2))[0]>F(2,3))
    check(F(2,160)*(D+F(11,2)*log_bounds(F(2))[1])<F(1,18))
    # Count by d|t odd, with each reciprocal rounded UP before dividing by t.
    scale=10**10
    vals=[0]*2048
    for d in range(3,2048,2):
        w=sum(ceil_ratio(scale,a) for a in range(1,(d+1)//2) if gcd(a,d)==1)
        for t in range(d,2048,d):
            vals[t]+=w
    peak,t=max((F(vals[t],scale*t),t) for t in range(316,2048))
    check(peak<F(1,18))
    print('H7 short tail maximum upper (divisor sieve) and t',peak,t)


def h9mesh(u,c,gamma,base,bands):
    # In units 1/(6u), all hard edges are integers. At r=j/8 use
    # cap 12hj/(j-8B), B=1 or 3. Round derivative contributions UP.
    scale=10**10
    def slope(j,tail):
        total=0
        for h,B,left,right,num,den in bands:
            # Active only at r > Bu/(u-2h).
            if (j+1)*(u-2*h)<=8*B*u:
                continue
            if B==3 and j>=72 and 5*h==u and u in (5,15):
                num,den=c,6
            rem=j-8*B
            check(rem>0)
            adj=max(0,min(right*rem,12*h*j)-left*rem)
            total+=ceil_ratio(scale*num*adj,den*B*6*u*rem)
        credit=gamma*(F(1,6)+(Z if tail else F(16,3*(j+1-8))))
        return total-(scale*credit)//1
    acc=peak=0
    for j in range(3*8,200*8):
        acc+=slope(j,False)
        peak=max(acc,peak)
    check(3*u<=200 and slope(200*8,True)<0,'tail',u,c)
    return base+F(peak,8*scale)


def proof_h9():
    proof_h7()
    coarse=0
    fine=[]
    smallest=O
    for c,gamma in enumerate((H,D)):
        for u in range(5,316,2):
            base=env=Z
            bands=[]
            for h in range(1,1+u//2):
                g=gcd(u,h)
                rho=F(g,2*h)*(F(2,3) if c and (u//g)%3==0 else O)
                for B,A,C in ((1,3*u,6*u),(3,2*u,3*u)):
                    left,right=max(6*(2*h-1),A),min(6*(2*h+1),C)
                    if left>=right:
                        continue
                    bands.append((h,B,left,right,rho.numerator,rho.denominator))
                    upper=rho*F(right-left,6*u)
                    env+=F(upper,B)
                    if B==1:
                        base+=upper*max(Z,3-F(u,u-2*h))
            if env>F(gamma,6):
                fine.append((u,c))
                bound=h9mesh(u,c,gamma,base,bands)
            else:
                coarse+=1
                bound=base
            z=F(u-3,u+3)
            own=F(19,100)*(2*sum(F(z**k,k) for k in range(1,24,2))+F(1,u)-D)
            smallest=min(smallest,own-bound)
            check(own-bound>F(1,300),'H9',u,c,own-bound)
    check(coarse==297 and len(fine)==15)
    print('H9 coarse pairs, subdivided pairs, floor(margin*10^6)',coarse,len(fine),(smallest*10**6)//1)
    print('H9 derivative envelopes at step 1/8',*fine)


def check_menu(N,ts,full=False):
    # Return m^2 P after a direct positive-side residual computation, plus
    # all exact nonempty incoming intervals on post-own cells.
    m=len(ts)
    check(N>(6*max(ts)+2)*m)
    q=[N-2*i for i in range(m+1)]
    v=[a*t for a,t in zip(q[1:],ts)]
    V=race(N,1,q[1:],v)
    hits={}
    value=Z
    for l,t in enumerate(ts,1):
        for f in range(2*l,2*l*t):
            if gcd(f,q[l])!=1:
                continue
            h=pow(-f,-1,q[l])
            lo,hi=F(1,t),F(2*l,f)
            blocks={}
            for i,speed in enumerate(v,1):
                u=ts[i-1]
                # q_l > max(ts)+1, so only the least nonnegative j is possible.
                j=(-speed*h)%q[l]
                if j>u or i==l:
                    continue
                a=max(lo,F(N*j-q[l],speed))
                b=min(hi,F(N*j+q[l],speed))
                if a>=b:
                    continue
                check(i<l and j%2==0 and 0<j<u and j*f==2*u*(l-i))
                if u%2==0:
                    check(u>2 and (-(speed//2)*h)%q[l]==j//2)
                check((l,f,i) not in hits)
                hits[l,f,i]=(a,b)
                blocks[i]=(a,b)
            for i,j in combinations(blocks,2):
                if ts[i-1]==ts[j-1]:
                    check(max(blocks[i][0],blocks[j][0])>=min(blocks[i][1],blocks[j][1]))
            value+=F(N,q[l])*sum(b-a for a,b in gaps(lo,hi,blocks.values()))
    if full:
        check(value==F(N*N,2)*exact_p_N(V,N))
    return value,hits


def binary(N,ts):
    p=Z
    for l,t in enumerate(ts,1):
        q=N-2*l
        raw=sum(F(2*l,f)-F(1,t) for f in range(2*l,2*l*t) if gcd(f,q)==1)
        for i,s in enumerate(ts,1):
            if s==3 and 3*i<l and gcd(3*(l-i),q)==1:
                raw-=F(2*l,3*(l-i))-H
                if t==3:
                    raw-=H-F(N+2*l,3*(N-2*i))
        p+=F(N,q)*raw
    return p


def simultaneous(N,ts):
    # B6-7 with exact endpoints on both lists. Price units m^2 P.
    m=len(ts)
    changed={i for i,t in enumerate(ts,1) if t>=5}
    check(all(3*i<m for i in changed) and all(3*i<m or t==2 for i,t in enumerate(ts,1)))
    bs=tuple(min(3,t) for t in ts)
    old,hits=check_menu(N,ts)
    if N==4000:
        check(hits[7,15,2]==(F(18007,29970),F(7331,9990)))
        check(hits[7,15,6]==(F(1,5),F(5993,29910)))
    new,triples=check_menu(N,bs)
    check(new==binary(N,bs))
    extra=loss=high=credit=Z
    for l in changed:
        q=N-2*l
        t=ts[l-1]
        for f in range(2*l,2*l*t):
            if gcd(f,q)!=1:
                continue
            blocks=[hits[l,f,i] for i in range(1,l) if (l,f,i) in hits]
            extra+=F(N,q)*sum(b-a for a,b in gaps(F(1,t),min(D,F(2*l,f)),blocks))
    for (l,f,i),(a,b) in triples.items():
        if i in changed:
            high+=F(N,N-2*l)*max(Z,b-max(a,H))
    check(high==sum(F(N,N-2*l)*(F(2*l,3*(l-i))-H)
        for i in changed for l in range(3*i+1,m+1) if gcd(3*(l-i),N-2*l)==1))
    used=set()
    counts=[0,0,0]
    contacts={}
    for (l,f,i),(a,b) in hits.items():
        if i not in changed:
            continue
        q=N-2*l
        w=F(N,q)
        loss+=w*max(Z,b-max(a,F(1,bs[l-1])))
        contacts.setdefault((l,f),[]).append((a,b))
        if (ts[i-1] not in (5,15) or f!=5*(l-i) or l<=3*i
                or bs[l-1]!=3 or min(H,b)<=max(D,a)):
            continue
        if q%3==0:
            check((N-2*i)%3!=0)
            counts[-1]+=1
            continue
        key=(l,3*(l-i))
        check(key not in used)
        used.add(key)
        low_new,top_new=triples[l,key[1],i]
        old_width=min(H,b)-max(D,a)
        new_width=min(H,top_new)-max(D,low_new)
        check(old_width-new_width<=F(2*(l+i),3*(N-2*i)))
        credit+=w*min(old_width,new_width)
        counts[ts[i-1]==15]+=1
    overlaps=sum(max(a,c)<min(b,d) for lst in contacts.values() for (a,b),(c,d) in combinations(lst,2))
    check(old-new>=extra+high+credit-loss)
    return counts,overlaps


def menu_tests():
    for N,ts in ((130,(3,4,5,2)),(146,(7,2,6)),(186,(15,3)),(116,(3,3,2,2,3))):
        check_menu(N,ts,True)
    bchecks=0
    for N in (104,106,112):
        for ts in product((2,3),repeat=5):
            check(check_menu(N,ts)[0]==binary(N,ts))
            bchecks+=1
    print('X3 full oracle races',4,'Y2 binary identities',bchecks)
    stats=[0]*4
    for N in (4000,4002,4004,4006,4008,4010):
        t=(5,15,7,3,9,15,5,3,7)+(2,)*19
        counts,overlaps=simultaneous(N,t)
        stats=[a+b for a,b in zip(stats,counts+[overlaps])]
    check(min(stats)>0,stats)
    print('B6-7 six simultaneous comparisons with uses t=5,15, forbidden at 3, overlapping old pairs',*stats)


def irregular(N,depths,S):
    # Alternative arbitrary.A3,A9,A10 with Q=1. Count singles by
    # reflection and ordered double cells at half the reflected weight.
    m=len(depths)
    holes=[N-d for d in depths]
    base=[v for v in range(1,N) if v not in holes]
    check(min(holes)*2>N and min(S)>=N and len(S)==m==len(set(S)))
    check(len(set(base+S))==N-1)
    actual=F(exact_p_N(base+S,N)*N*N,2)
    raw=singles=pairs=Z
    r=[]
    count=large=0
    for q in holes:
        d=N-q
        w=F(N,q)
        r.append(min([v//q for v in S if v%q==0]+[max(S)+1]))
        own=max([Z]+[F(q,v) for v in S if v%q==0])
        losses=[Z]*m
        for f in range(d,N):
            if gcd(f,q)>1:
                continue
            cap=F(d,f)
            raw+=w*max(Z,cap-own)
            h=pow(-f,-1,q)
            blocks=[]
            for k,v in enumerate(S):
                for j in range((-v*h)%q, v//N+2,q):
                    l=max(Z,F(j*N-q,v))
                    u=min(O,F(j*N+q,v))
                    if u<=l:
                        continue
                    blocks.append((l,u))
                    if j:
                        losses[k]+=w*(u-l)
                        large+=j>=q and (l<cap or f in holes)
            singles+=w*sum(b-a for a,b in gaps(Z,cap,blocks))
            if f in holes:
                count+=1
                pairs+=H*w*sum(b-a for a,b in gaps(cap,O,blocks))
        check(max(losses)<=4)
    check(actual==singles+pairs and raw-4*m*m<=actual<=raw+m*m)
    for B in (3,4):
        check(B*max(depths)<N)
        clipped=[min(z,B)*q for z,q in zip(r,holes)]
        check(len(set(base+clipped))==N-1)
        cap=F(exact_p_N(base+clipped,N)*N*N,2)
        check(actual>=cap-4*m*sum(z>B for z in r))
    return count,large


def irregular_controls():
    rows=[(41,(1,2,6,7),[80,117,35*34,42]),
          (38,(1,2,3,4),[74,72,35*34,38*38+1]),
          (37,(1,2,4),[36*35,37,67]),
          (39,(1,2,3,5),[76,39,37*36*2,34*3])]
    stats=[irregular(*row) for row in rows]
    counts=[sum(z) for z in zip(*stats)]
    check(min(counts)>0)
    print('Alternate irregular full races, oriented pairs, contacts with j >= q, cap tests',
          len(rows),*counts,2*len(rows))


if __name__=='__main__':
    finite()
    boundaries()
    menu_tests()
    thresholds()
    incoming()
    proof_c()
    proof_h9()
    irregular_controls()

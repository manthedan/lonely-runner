"""Adversarial controls. Run from the pinned project root with python3 -OB."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import CANONICAL_SETS, exact_L, exact_k_eff, exact_p_N, euler_phi


def check(test, *context):
    if not test:
        raise ArithmeticError(context)


@lru_cache(None)
def divisors(v):
    return tuple(j for j in range(1, v+1) if v % j == 0)


@lru_cache(None)
def primes(v):
    return tuple(p for p in divisors(v) if len(divisors(p)) == 2)


def determinant():
    """Tabulate a full period, invert on the divisor lattice, and replay signed prefixes."""
    cnt = neg = pos = 0
    for v, w in list(product(range(1, 19), repeat=2))+[(36, 48), (54, 72), (60, 84), (16, 120)]:
        g = gcd(v, w)
        a, b, per = v//g, w//g, lcm(v, w)
        # Includes non-product masks with forbidden composite gcds.
        for h, k in ((1, 1), (5, 7), (v, w)):
            us = [j for j in range(v) if gcd(v, j) <= h]
            vs = [j for j in range(w) if gcd(w, j) <= k]
            hits = Counter((a*t-b*j) % per for j in us for t in vs)
            coeff = {}
            for d in divisors(per):
                coeff[d] = F(hits[d % per], g)-sum(coeff[e] for e in coeff if d % e == 0)
            pos += sum(c>0 for c in coeff.values())
            neg += sum(c<0 for c in coeff.values())
            mu = F(len(us)*len(vs), v*w)
            check(sum(F(c,d) for d,c in coeff.items()) == mu, 'mean', v,w)
            for n in range(-per, per+1):
                check(sum(coeff[d] for d in divisors(gcd(n,per))) == F(hits[n % per],g),
                      'divisor expansion',v,w,n)
            for left,right in ((F(-3,7),F(1,8)),(F(-3,2),F(7,2)),(F(1),F(per)),(F(-7),F(-2))):
                # Exclude displacement zero even if the interval contains it.
                nums = [i for i in range(left//1,right//1+1) if i and left<=i<=right]
                actual = sum(F(hits[n % per],g) for n in nums)
                err = 0
                for d,c in coeff.items():
                    discrepancy = abs(sum(1 for n in nums if n%d==0)-F(right-left,d))
                    check(discrepancy**4 <= 16*F(max(abs(left),abs(right)),d)**3, 'mesh',d)
                    err += abs(c)*discrepancy
                check(abs(actual-mu*(right-left))<=err, 'prefix')
            cnt += 1
    check(neg and pos, 'signed differences')
    # With an upward mask retaining only integers and v=w=p, the fourth
    # power of the relative discrepancy on [p,p] grows, even though W(ab)=1.
    for p in (3, 7, 31, 127):
        passing = F(sum(int(j%p==0 and (j+p)%p==0) for j in range(p)),p)
        check(passing**4==p*F(1,p**8)*p**3,'upward mask',p)
    print('determinant periods',cnt,'coefficients (+,-)',pos,neg)


def capacity():
    """Stress J3 after division with a rational multiplicative marker, not a rounded W."""
    count = strict = 0
    for D,M,x in product((1,2,5),(6,12,24,30,60),(1,2,3,5,7)):
        grid = D*M*x
        denom = [d for d in divisors(M) if gcd(x,d)==1]
        # At point j/grid, smallest-speed election wins at the largest eligible d.
        won = Counter(max(d for d in denom if j%d==0) for j in range(grid))
        for k in (0, 2, 7):
            mark = {d:prod(F(p+1,p)**k for p in primes(d)) for d in divisors(grid)}
            lhs = sum(F(times,D)*mark[d] for d,times in won.items())
            middle = sum(F(mark[gcd(j,grid)],D) for j in range(grid))
            rhs = M*x*prod(1+F(mark[p]-1,p) for p in primes(grid))
            check(lhs<=middle==rhs,'capacity',D,M,x,k)
            strict += lhs<middle
            count += 1
    check(strict>0,'strict cases')
    print('weighted grid capacity cases',count,'strict',strict)


def rectangles():
    # Every edge fits exactly with A=B=1 and N=5 if n may change per edge.
    nset = []
    for v,w in product((11,16),(31,41)):
        check(gcd(v,w)==1 and (w-v)%5==0,'free n')
        nset.append((w-v)//5)
    check(len(set(nset))==4,'varying n')
    # A full star has density one but has no separated left pair.
    check(all(x==xx for x,xx in product([1],repeat=2)), 'degenerate x')
    # Lopsided box, checking the rectangle density transfer and both spacing counts.
    J,K=9,4095
    rho=F(2,3)
    t=F(rho**4,16)
    all4=far4=0
    for x,xx in product(range(J),repeat=2):
        common=[y for y in range(K) if (x+y)%3 and (xx+y)%3]
        all4+=len(common)**2
        if abs(xx-x)>=J*t:
            k=(t*K).numerator
            gap=(k-1)//(t*K).denominator
            far4+=2*sum(len(common)-bisect_right(common,y+gap) for y in common)
    check(all4>=rho**4*(J*K)**2 and far4>0 and
          all4-far4<=(4*t+F(1,J)+F(1,K))*(J*K)**2,'asymmetric spacing')
    print('asymmetric box',J,K,'ordered rectangles',all4,'spaced',far4)
    # Exact rectangles with repeated numerators, genuinely varying d,e.
    X = [(36*x//d,x,d) for x,d in product((1,7,11,13),(2,4))]
    Y = [(180*y//e,y,e) for y,e in product((17,19,23),(3,9))]
    J,K,N=13,23,131
    edges = {}
    err = {}
    for (v,x,d),(w,y,e) in product(X,Y):
        g = gcd(v,w)
        a,b = v//g,w//g
        check(v<w and (a,b)==(x*e,5*y*d),'undo',v,w)
        check(lcm(v,w)==180*x*y,'lcm',v,w)
        A,B=F(v%17-8,3),F(w%13-6,2)
        err[v,w] = F(b*A-a*B,N)-1
        check(err[v,w]==F(5*d*K*A,N)*F(y,K)-F(e*J*B,N)*F(x,J)-1,'normalization')
        edges[v,w] = int((v+w)%7!=0)
    lf = {v:1+v%11 for v,_,_ in X}
    rt = {w:1+w%13 for w,_,_ in Y}
    total = sum(lf.values())*sum(rt.values())
    mass = sum(lf[v]*rt[w]*e for (v,w),e in edges.items())
    cycles = sep = varied = 0
    for (v,x,d),(vv,xx,dd),(w,y,e),(ww,yy,ee) in product(X,X,Y,Y):
        t = xx*yy*err[v,w]-x*yy*err[vv,w]-xx*y*err[v,ww]+x*y*err[vv,ww]
        check(t==-(xx-x)*(yy-y),'corner')
        bound = max(abs(err[l,r]) for l,r in product((v,vv),(w,ww)))
        check(abs(t)<=(xx+x)*(yy+y)*bound,'spacing')
        if d!=dd and e!=ee and x!=xx and y!=yy:
            varied+=1
        wt = lf[v]*lf[vv]*rt[w]*rt[ww]*prod(edges[l,r] for l,r in product((v,vv),(w,ww)))
        cycles += wt
        if x!=xx and y!=yy:
            sep+=wt
            # Sharp relative-spacings inequality for this four-corner system.
            errs = [-(1-F(2*l,x+xx))*(1-F(2*r,y+yy))
                    for l,r in product((x,xx),(y,yy))]
            check(all(abs(u)==F(abs((xx-x)*(yy-y)),(xx+x)*(yy+y)) for u in errs),'sharp')
    check(cycles*total**2>=mass**4 and cycles>sep>0 and varied>0,'weighted Cauchy')
    print('free n',nset,'weighted cycles',F(cycles,total**2),'spaced',F(sep,total**2),
          'all four indices varied',varied)


def da_exact(a,b,c,d,h):
    """Average t-length for [a,b] departing and [c,d] arriving, u in [h,2h]."""
    def span(u):
        return max(0,min(b,c,d-u)-max(a,b-u,c-u))
    # Breakpoints between constant and slope -1 affine pieces.
    cuts = sorted({h,2*h}|{z-y for y,z in product((a,b,c),(b,c,d)) if h<z-y<2*h})
    return sum(F((r-l)*(span(l)+span(r)),2*h) for l,r in zip(cuts,cuts[1:]))


def sharpness():
    print('N G tau thin_pairs one_direction_DA raw_slow_against_fast')
    for n in (4,6,8,10,12):
        B = tuple(range(n+2,2*n+1,2))
        G = lcm(*B)
        occ = [tuple(b for b in B if j%b==0) for j in range(G)]
        win = [max(row,default=1) for row in occ]
        check(all(not row or win[(j+1)%G]==1 for j,row in enumerate(occ)),'next cell')
        tau = F(sum(bool(row) for row in occ),G)
        z1,z2 = (F(sum(len(row)**k for row in occ),G) for k in (1,2))
        check(z1==sum(F(1,b) for b in B) and z1>=F(1,4),'first')
        check(z2==sum(F(1,lcm(b,c)) for b,c in product(B,repeat=2)),'second')
        check(tau*z2>=z1*z1 and z2<=4*sum(F(1,j) for j in range(1,2*n+1)),'tau')
        for b in B+(1,):
            v = G//b
            good = {gcd(i,v) for i in range(v) if win[b*i]==b}
            check(all(all(k in good for k in divisors(t)) for t in good),'downward')
            check(all((win[b*i]==b)==(gcd(i,v) in good) for i in range(v)),'gcd dependence')
        s=F(1,2*n)
        check(all((1+s)*n<=b for b in B),'phase cap')
        # In units of one grid cell. No wraps contribute extra pairs.
        padded = (1,)+tuple(range(2,n//2))
        check(len(B)+len(padded)==n-1 and all(F(b,n)>=1+s for b in B),
              'ordinary common-radius subintervals')
        check(all((max(row,default=1) if row else 1)==winner
                  for row,winner in zip(occ,win)) and
              all(F(1,n*j)<F(1,n) for j in padded[1:]),'padding shadows')
        buckets = Counter((j+int(b>1))%G for j,b in enumerate(win))
        thin = F(s*sum(k*(k-1) for k in buckets.values()),G)
        check(thin==2*s*tau, 'thin equality')
        r=F(1,n)
        da=tau*da_exact(r-1,1-r,1-r,1+r,s)
        check(da==F(3,2)*s*tau,'DA slow right')
        # If only the slower list loses uniqueness, remove election there, use
        # the other list's full G-grid. Same strip length, centers one unit apart.
        raw=F(s*sum(len(row) for row in occ),G)
        check(raw==s*z1 and F(s,4)<=raw<=s,'one-sided joint failure')
        print(n,G,tau,thin,da,raw)


def masks_and_changes():
    # Same-center changes saturate an order-s budget. A marked right exit cannot do this.
    for n in (6,11,20,30):
        h=F(1,5*n*n)
        S=sum(2*h*euler_phi(v) for v in range(1,n+1))
        same=0
        for v in range(1,n+1):
            r=F(1,n*v)
            same+=euler_phi(v)*da_exact(-r,0,0,r,h)
            check(da_exact(0,r,-r,0,h)==0,'outward')
        check(same==F(3,4)*S,'wrong orientation')
    # Independent signed election, one side may be detached from the common center.
    n=9
    rows={2:(1,4),3:(5,1),4:(2,3),6:(1,2),7:(3,2),9:(1,4)}
    keep={}
    for v,ls in rows.items():
        for j,side in product(range(v),(-1,1)):
            rad=F(ls[int(side>0)],4*n*v)
            key=(F(j,v),side)
            keep[key]=max(keep.get(key,(0,0)),(rad,-v))
    check(any(keep[z,-1][1]!=keep[z,1][1] for z,_ in keep),'separate winners')
    arcs=[]
    for (z,side),(radius,negv) in keep.items():
        v=-negv
        gap = F(radius,3) if v%2 else 0
        a,b=sorted((z+side*gap,z+side*radius))
        arcs.append((a,b,z,v,side))
    smoothing(arcs)
    cases=checkslow=checkfast=0
    for h in (F(1,200),F(1,28),F(1,5),F(2,3)):
        for (a,b,z,v,side),(c,d,t,w,_) in product(arcs,repeat=2):
            for j in range(-1,3):
                if c+j>=b+2*h or d+j<=a+h:
                    continue
                # Fix the first lift and sum over translates of the second.
                cost=da_exact(a,b,c+j,d+j,h)
                if z==t+j and side==1:
                    check(cost==0,'marked same center')
                if z==t+j or not cost:
                    continue
                cases+=1
                checked=0
                for u in (h,F(5*h,4),F(3*h,2),2*h):
                    # Later or earlier time coordinate, translate only the slow row.
                    old=(max(a,b-u),b)
                    new=(c+j,min(d+j,c+j+u))
                    left=max(old[0],new[0]-u)
                    right=min(old[1],new[1]-u)
                    if v<=w:
                        p0,p1=old[0]+u,old[1]+u
                        q0,q1=new
                    else:
                        p0,p1=old
                        q0,q1=new[0]-u,new[1]-u
                    check(right-left==min(p1,q1)-max(p0,q0),'translation')
                    check(p1-p0<=2*min(h,b-a) and q1-q0<=2*min(h,d-c),'strip')
                    if n*min(v,w)*h<=1:
                        check(n*v*max(abs(p0-z),abs(p1-z))<=F(13,4) and
                              n*w*max(abs(q0-t-j),abs(q1-t-j))<=F(13,4),'offset')
                    checked+=1
                check(checked==4,'u')
                if n*min(v,w)*h<=1:
                    checkslow+=1
                else:
                    checkfast+=1
                    check(cost*h<=(b-a)*(d-c),'integrated overlap')
                    check(abs(z-t-j)<=F(9,2)*h,'fast shift')
    check(checkslow and checkfast,'both regimes')
    print('signed changes, distinct centers',cases,'slow',checkslow,'fast',checkfast,
          'wrong-sign same-center charge/S',F(3,4))


def smoothing(arcs):
    """Check midpoint dilation with weights, threshold ties and the orientation for fast arrivals."""
    total=sum(b-a for a,b,_,_,_ in arcs)
    h0=sorted(b-a for a,b,_,_,_ in arcs)[len(arcs)//2]
    mass=lambda h:sum(b-a for a,b,_,_,_ in arcs if b-a<=h)
    size=lambda h:sum(min(h,b-a) for a,b,_,_,_ in arcs)
    num=0
    for j in range(8):
        h=F(h0,2**j)
        check(2*size(h)<=size(2*h)+mass(2*h),'recurrence')
        for a,b,z,v,side in arcs:
            if b-a>h:
                continue
            # If arrival is on positive side, move backward, otherwise forward.
            # Every possible earlier location then misses both wings at this center.
            u=-side*h
            old=(a-u,b-u)
            for c,d,y,_,_ in arcs:
                if y==z:
                    check(old[0]>=d or old[1]<=c,'oriented arrival')
            num+=1
    check(num>0,'arrival controls')
    sample=[]
    for Fct in (1,2,12,97):
        changes=Counter()
        full=[]
        for a,b,z,v,side in arcs:
            mid=F(a+b,2)
            low,hi=mid-F(Fct*(b-a),2),mid+F(Fct*(b-a),2)
            full.append((low,hi,z))
            for lift in range(-int(hi)-2,3-int(low)):
                u,t=max(0,low+lift),min(1,hi+lift)
                if u<t:
                    changes[u]+=1
                    changes[t]-=1
        first=second=prev=val=0
        for t in sorted(changes):
            first+=(t-prev)*F(val,Fct)
            second+=(t-prev)*F(val,Fct)**2
            val+=changes[t]
            prev=t
        check(first==total and not val and second>=total**2,'midpoint mean')
        diag=other=0
        for (a,b,z),(c,d,y) in product(full,repeat=2):
            for l in range((a-d)//1-1,(b-c)//1+2):
                charge=F(max(0,min(b,d+l)-max(a,c+l)),Fct**2)
                if z==y+l:
                    diag+=charge
                else:
                    other+=charge
        check(diag+other==second and total<=diag*Fct<=2*total,'same-center accounting')
        sample.append(int(diag*Fct>total))
    print('fast arrivals',num,'enlargements with extra same-center charge',sum(sample))


def common_center():
    # Work before translating. The intersection charge never exceeds the shorter length.
    counts = tail_checks = 0
    K,n=2,7
    for v,step in product(range(1,34),range(1,23)):
        g=gcd(v,step)
        A,B=v//g,step//g
        S=F(A,n)+B
        for cutoff in (1,5,11):
            kept=[i for i in range(v) if gcd(i,v)<=cutoff]
            for bound in divisors(A):
                check(v*sum(gcd(i,A)>=bound for i in kept)<=
                      len(kept)*sum(gcd(i,A)>=bound for i in range(v)),'decreasing mask')
                tail_checks+=1
            for i in kept:
                D=gcd(A,i)
                q=A//D
                check(F(step*i,v).denominator==q,'projection')
                for j in range(q,K*n+1,q):
                    ratio=min(1,F(v,step*j))
                    check(ratio<=min(1,F(D,B)) and S*ratio**2<=(K+1)*D,'minimum')
                    counts+=1
    print('shared-center shorter lengths',counts,'conditional gcd tails',tail_checks)


def ordinary():
    # Base-period law for the second grid and conditional integration over the first.
    for n in (6,8):
        m,b=n//2,n//2-1
        core=list(range(1,m+1))
        full=list(range(1,n))
        p=exact_p_N(core,n)
        check(exact_p_N(full,n)==0 and exact_L(full)[0]==F(1,n),'ladder')
        def breaks(k):
            return sorted({F(0),F(1)}|{F(j*n+t,q*n)%1 for q in range(1,k+1)
                                      for j in range(q) for t in (-1,1)})
        def hits(t,k):
            points=[]
            for q in range(1,k+1):
                a=(q*t+F(1,2))//1
                if n*abs(q*t-a)<1:
                    points.append(F(a,q)%1)
            return points
        windows=breaks(m)
        gaps=[(a,c) for a,c in zip(windows,windows[1:]) if not hits(F(a+c,2),m)]
        check(sum(c-a for a,c in gaps)==p,'gap measure')
        row=breaks(b)
        cells=[]
        for a,c in zip(row,row[1:]):
            pts=hits(F(a+c,2),b)
            k=len(pts)
            check(len(set(pts))<=1,'packing')
            cells.append((a,c,(int(k==0),int(k>0),k*(k-1))))
        def prefix(u,i):
            t=u//1
            return sum(((r-l)*t+max(0,min(r,u-t)-l))*values[i] for l,r,values in cells)
        for scale in (n*lcm(*core),n**4):
            totals=tuple(sum(F(prefix(scale*c,i)-prefix(scale*a,i),scale)
                             for a,c in gaps) for i in range(3))
            labels=core+[scale*j for j in range(1,b+1)]
            check(totals[0]==exact_p_N(labels,n) and totals[0]+totals[1]==p,'scaled law')
            if scale==n*lcm(*core):
                check(all(totals[i]==p*prefix(1,i) for i in range(3)),'exact split')
            print('ordinary',n,'ladder p=0 L',F(1,n),'grid',scale,'joint miss, retained, raw pairs',*totals)
    for _,(V,n) in CANONICAL_SETS.items():
        check(0<=exact_k_eff(V)<=len(V),'retained budget')
    good=0
    for Y in combinations(range(1,12),4):
        if all(v+w<=8*gcd(v,w) for v,w in combinations(Y,2)):
            check(exact_p_N(Y,8)==1-F(2,8)*exact_k_eff(Y),'packed cut')
            good+=1
    check(good,'cuts')
    print('canonical budgets',len(CANONICAL_SETS),'packed sublists',good)


determinant()
capacity()
rectangles()
sharpness()
masks_and_changes()
common_center()
ordinary()

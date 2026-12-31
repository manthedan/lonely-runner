"""Hostile checks for the one-sided placement reduction. Python 3.10+, exact."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import sys

for parent in Path(__file__).resolve().parents:
    roots = (parent / "native", parent / "base" / "native")
    if any((r / "oracle.py").is_file() for r in roots):
        sys.path.insert(0, str(next(r for r in roots if (r / "oracle.py").is_file())))
        break
from oracle import CANONICAL_SETS, exact_p_N, exact_L, dist_to_int


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


stats = Counter()


@lru_cache(None)
def physical(n, speeds):
    stats["physical_oracle"] += 1
    return n*n*exact_p_N(speeds, n)


@lru_cache(None)
def pieces(n, base):
    """Positive orientations at the FIRST failing original, in X=Q time mod 1."""
    strips = []
    for q in sorted(set(range(1, n)) - base):
        tested = base | set(range(1, q))
        for h in range(q):
            if gcd(h, q) != 1:
                continue
            # Cut only a 1/(n*q) window. At z in (0,1), X=(h+z/n)/q.
            cuts = {F(0), F(1)}
            active = set()
            for v in tested:
                j0 = -((q-n*v*h)//(n*q))
                j1 = (n*v*h+q+v)//(n*q)
                for j in range(j0, j1+1):
                    active.add(v)
                    for sign in (-1, 1):
                        z = F(n*(q*j-v*h)+sign*q, v)
                        if 0 < z < 1:
                            cuts.add(z)
            mesh = sorted(F(h,q)+z*F(1,n*q) for z in cuts)
            for lo, hi in zip(mesh, mesh[1:]):
                mid = (lo+hi)*F(1,2)
                if all(dist_to_int(v*mid) > F(1,n) for v in active):
                    strips.append((lo,hi))
    check(2*n*n*sum((y-x for x,y in strips),F(0)) == physical(n,base),
          ("strip measure",n,base))
    stats["first_failure_strips"] += len(strips)
    return tuple(strips)


def floor_primitive(z):
    k = z.numerator // z.denominator
    return k*z - F(k*(k+1),2)


def huge_row(n, Q, base, w):
    """Exact strict price after adding physical speed w to Q*base, no height loop."""
    a, b = w//gcd(w,Q), Q//gcd(w,Q)
    def primitive(x):
        return (floor_primitive(a*x+F(b,n))-floor_primitive(a*x-F(b,n)))*F(1,a*b)
    loss = F(0)
    for lo, hi in pieces(n, base):
        inc = primitive(hi)-primitive(lo)
        check(0 <= inc <= hi-lo, ("lift integral",n,Q,w,lo,hi))
        loss += inc
    out = physical(n,base)-2*n*n*loss
    check(out >= 0, "negative")
    stats["independent_row_integrals"] += 1
    if w.bit_length() > 95 or Q.bit_length() > 95:
        stats["giant_row_integrals"] += 1
    else:
        check(out == physical(n,frozenset({Q*v for v in base}|{w})),
              ("lift check",n,Q,w,base))
        stats["compared_whole_list"] += 1
    return out


def centers(n,Q,H,rows,paired,price):
    """Test every subset lower bound by summing positive summands. Joint, not iid."""
    m = len(H)
    scaled = [(v//gcd(v,Q),Q//gcd(v,Q)) for v in sorted(rows)]
    costs = {}
    for d in H:
        q = n-d
        r = max((F(1,t) for t in range(2,(n-1)//q+1) if n-t*q not in H), default=F(0))
        terms = [(F(b*q,a),b) for a,b in scaled if a%q == 0]
        if r:
            terms.append((r,1))
        # E min(x,D) by inclusion-exclusion of the nested threshold intervals.
        ex = []
        for j in range(1,len(terms)+1):
            for ss in combinations(terms,j):
                ex.append((min(v for v,_ in ss),F((-1)**(j+1),lcm(*(b for _,b in ss)))))
        if len({b for _,b in terms if b>1})>1:
            stats["different_denominators_same_center"] += 1
        c = F(0)
        for f in range(d,n):
            if gcd(q,f) == 1:
                x = F(d,f)
                miss = x-sum((min(x,v)*pr for v,pr in ex),F(0))
                check(0<=miss<=x, "center")
                c += miss
        costs[d]=F(2*n,q)*c
    check(sum(max(0,c-12*m) for c in costs.values())<=price<=sum(costs.values())+12*m*(m-1),
          ("centers bound",n,Q,H,rows,price,costs))
    for T in (2,3,7):
        expense = F(0)
        for d,t in paired.items():
            q=n-d
            charge=sum((F(1,b) for a,b in scaled if b>1 and a%q==0 and a<T*b*q),F(0))
            expense += charge
            if charge<=F(1,2):
                z = min(t,T)
                shell=sum((max(F(0),F(d,f)-F(1,z)) for f in range(d,n) if gcd(f,q)==1),F(0))
                check(costs[d]>=F(n,q)*shell, ("local shell",n,Q,H,rows,d))
                stats["local_bounds"] += 1
        check(expense<=T*(m-len(paired)), "weighted row count")
    stats["center_sites"] += m


def race(n,Q,H,rows):
    orig = {Q*q for q in range(1,n)}
    check(len(H)==len(rows) and set(H)<=set(range(1,n)) and all(v>0 for v in rows)
          and orig.isdisjoint(rows),("illegal race",n,Q,H,rows))
    return frozenset((orig-{Q*(n-d) for d in H})|set(rows))


def project(n,Q,H,rows,L,T,reverse=False,w=None):
    m=len(H)
    check(m<=L and 4*L<n and T>=2, ("bounds",n,m,L,T))
    start=race(n,Q,H,rows)
    paired={}
    for d in H:
        v=Q*(n-d)
        mult=[u//v for u in rows if u%v==0 and 2*(u//v)*d<n]
        if mult:
            paired[d]=min(mult)
            check(min(mult)>=2 and all((t*(n-d)+n-1)//n==t for t in mult),"ceiling")
    spare=set(rows)-{Q*t*(n-d) for d,t in paired.items()}
    u=m-len(paired)
    check(len(spare)==u and sum(v%Q!=0 for v in rows)<=u,"unpaired count")
    kept={d:t for d,t in paired.items() if d<=L}
    ell=m-len(kept)
    stats["later_discarded"] += ell-u
    if not u and ell:
        stats["later_only"] += 1
    designated=set()
    for v in sorted(spare):
        a=v//gcd(v,Q)
        target=[d for d in kept if a%(n-d)==0]
        if target:
            designated.add((max if reverse else min)(target))
            check((len(target)-1)*(n-L)**2<=a*L,"shared row")
            if len(target)>1:
                stats["shared_rows"] += 1
    def realize(labels):
        return race(n,Q,labels,{Q*t*(n-d) for d,t in labels.items()})
    for d in designated:
        kept[d]=2
    v1=realize(kept)
    k=sum(t>T for t in kept.values())
    capped={d:(2 if t>T else t) for d,t in kept.items()}
    v2=realize(capped)
    for d in sorted(set(range(1,m+1))-set(capped),reverse=reverse)[:ell]:
        capped[d]=2
    v3=realize(capped)
    check(len(capped)==m and len(v3)==n-1 and len(set(H)^set(capped))<=2*ell,"holes")
    check(len(set(rows)-v3)<=ell+k+u, "insertions")
    def price(s):
        if w is not None and w in s:
            rem=s-{w}
            check(all(v%Q==0 for v in rem),"integral complement")
            return huge_row(n,Q,frozenset(v//Q for v in rem),w)
        if all(v%Q==0 for v in s):
            return physical(n,frozenset(v//Q for v in s))
        return physical(n,s)
    seq=[start,v1,v2,v3]
    prices=[price(v) for v in seq]
    centers(n,Q,H,rows,paired,prices[0])
    gains=[]
    for i,bound in enumerate((40*L*u,12*m*k,6*m*ell)):
        g=prices[i+1]-price(seq[i]|seq[i+1])
        check(0<=g<=bound and prices[i+1]-prices[i]<=g,
              ("directed",n,Q,H,rows,i,prices,g,bound))
        if g:
            stats["strict_gain_stage_"+str(i+1)] += 1
        if prices[i+1]>prices[i]:
            stats["price_rise_stage_"+str(i+1)] += 1
        gains.append(g)
    check(prices[-1]-prices[0]<=40*L*u+12*m*k+6*m*ell,"total projection")
    stats["projections"] += 1
    stats["nonintegral"] += int(any(v%Q!=0 for v in rows))
    return prices,gains


def controls():
    for name,(V,n) in sorted(CANONICAL_SETS.items()):
        c=physical(n,frozenset(V))
        check(0<=c<=n*n, name)
        if name in {"EX_CONSEC_12","EX_DOUBLES_12","EX_TWOGRID_ZERO"}:
            check(not c, name)
        stats["canonical"]+=1
    for n,Q,d in ((8,1,2),(8,2,2),(14,1,2)):
        V=race(n,Q,{d},{2*Q*(n-d)})
        check(exact_L(V)[0]==F(1,n) and physical(n,V)==0,"strict vs equality")
        project(n,Q,{d},{2*Q*(n-d)},(n-1)//4,2)
    print("Strict length zero at equality: N=8 at td=N/2, N=14 at td<N/2.")
    orig={13,20,22}
    s,g=project(13,1,{1,2,3},orig,3,2)
    check(s[0]==F(7561,2310) and s[1]==F(52,15) and g[0]==F(273,110),"stage 1")
    print("N=13 insert 13,20,22 instead of 10,11,12. Stage 1 P",s[0],"to",s[1],"directed gain",g[0])
    s,g=project(13,1,{1,3},{20,36},3,2)
    all_double=min(physical(13,race(13,1,{13-q for q in qr},{2*q for q in qr}))
                   for qr in combinations(range(7,13),2))
    check(s[0]==F(13,9)<all_double==F(39,22) and s[2]>s[1],"finite all doubles")
    print("N=13 insert 20,36 instead of 10,12. Mixed P",s[0],"best doubled P",all_double)
    # Shared divisibility with nested and coprime lift moduli at q=25.
    for Q,b in ((6,3),(12,4),(12,6)):
        project(26,Q,{1,2,4,5},{Q*25*3,Q*24*4,Q*25//2,Q*25//b},4,2)
    for n in (17,21,25,29):
        e=(n-1)//4
        for t in (2,3,(n-1)//2):
            project(n,1,{1,2,e},{t*(n-1),3*(n-2),2*(n-e)},3,2)
    for Q in (3,5,17):
        for x in (3,7,12):
            for w in (1,Q*13+1,Q*169+1,132):
                project(13,Q,{1,2,x},{Q*48,Q*33,w},3,2,reverse=x==7,w=w)
    # Two eligible integral rows at the same site. Prefer the smaller.
    project(23,2,{1,2,3},{88,132,126},3,2)
    for rev in (False, True):
        project(27,17,{1,3,5,11},{17*26*3,17*24*4,17*22*2,312},4,2,rev,312)
        Q=17**55
        w=312*(Q//32+1)
        project(27,Q,{1,3,5,11},{Q*26*3,Q*24*4,Q*22*2,w},4,2,rev,w)


def high_tests():
    for Q in (1,2**127,29*2**127):
        n=29
        H={1,2,3}
        w=Q*2**320+1
        keep={Q*2*(n-i) for i in (1,2)}
        s,g=project(n,Q,H,keep|{w},3,2,w=w)
        p0=physical(n,race(n,1,H,{2*(n-i) for i in H}))
        check(s[-1]==p0<s[0],"single giant change")
        if Q%n==0:
            base=frozenset(set(range(1,n-3))|{2*(n-i) for i in (1,2)})
            check(s[0]==physical(n,base)*F(n-2,n),"complete lift turns")
        print("Same three omissions N=29, Q="+str(Q)+", w=Q*2^320+1. P before",p0,
              "after in",s[0]//1,"to",1+s[0]//1)
    # One deep omission, huge height, and a prime central index without any central hit.
    p=43
    n,Q=2*p,2**127
    w=2**521*p+1
    s,g=project(n,Q,{1,2,p},{Q*2*(n-1),Q*2*(n-2),w},3,2,w=w)
    check(s[0]>=2*n*sum(F(1,i) for i in range(p+1,n))-36 and s[0]>100,"deep center")
    print("N=86, Q=2^127, omit 43,84,85 in grid units, add 43*2^521+1 and two doubles.",
          "P in",s[0]//1,"to",1+s[0]//1,"after projection",s[-1])
    # Move one double far past the cap. No unpaired rows. The loss can be substantial.
    n=89
    s,g=project(n,1,{1,2,18},{176,174,142},3,2)
    check(g[0]==0 and s[0]>s[-1], "moving one double")
    print("N=89, all doubled, replace depth 3 by 18. P",s[-1],"to",s[0])


def ranks():
    # Stress the counting step at the two envelope extremes, not the calibration equation.
    period=210
    def V(q):
        z=F(1)
        for p in (3,5,7):
            if q%p==0:
                z*=F(p,p-1)
        return z
    for upper in (False,True):
        def rho(q):
            return F(51,50)*V(q) if upper else F(1)
        M=sum(rho(q) for q in range(period))*F(1,period)
        emass=sum(rho(q)*V(q) for q in range(period))*F(1,period)
        tol=sum(V(q) for q in range(period))
        for n in (2**512,2**512+1,2**512+209):
            m=2309
            flags=[(F(i,m)*M*F(1,rho(n-i)),V(n-i)) for i in range(1,3*m)]
            sub=[(a,v) for a,v in flags if a<1]
            check(abs(sum(v for a,v in sub)-m*emass*F(1,M))<=tol, "inverse weight sum")
            for t in (F(1,3),F(1,2),F(99,100),F(1)):
                check(abs(sum(a<t for a,v in sub)-t*m)<=period,"rank")
            cheap=sorted(sub,key=lambda av:-av[1])[:m//3]
            check(len(cheap)**2<=sum(F(1,v) for a,v in cheap)*sum(v for a,v in sub),"weight")
            missing=sorted(sub,reverse=True)[:m//5]
            check(len(missing)<=10*sum(1-a for a,v in missing)+F(m,10)+2*period,"missing")
            stats["rank_controls"] += 1


if __name__=="__main__":
    controls()
    high_tests()
    ranks()
    for key in ("shared_rows","different_denominators_same_center","giant_row_integrals",
                "later_only","price_rise_stage_1","price_rise_stage_2","price_rise_stage_3"):
        check(stats[key]>0,key)
    for key,val in sorted(stats.items()):
        print(key,val)
    print("PASS. Finite directed comparisons and rank controls only. No calibration audit.")

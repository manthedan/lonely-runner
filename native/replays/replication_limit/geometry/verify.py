"""Independent geometry checks. Only exact arithmetic. See blueprint.md for scope."""
import sys
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache
from math import gcd, prod, isqrt

for parent in Path(__file__).resolve().parents:
    candidates = [parent.joinpath(t, "native") for t in ("", "base")]
    paths = [path for path in candidates if path.joinpath("oracle.py").is_file()]
    if paths:
        sys.path.insert(0, str(paths[0]))
        break
import oracle


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def controls():
    for name, (v, n) in oracle.CANONICAL_SETS.items():
        require(oracle.exact_p_N(v, n) == oracle.exact_p_N([2*i for i in v], n), name)
    require(oracle.verify_239_240_exact() and oracle.verify_g2_barrier_exact()
            and oracle.verify_f_kill_mass(), "oracle controls")
    require(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5)
            and not oracle.exact_p_N([1, 3, 4, 7], 5), "1347 equality")
    print("Canonical dilations, barrier controls", len(oracle.CANONICAL_SETS), 4)


def race(n, colors, scale=1):
    v = [scale*(n-i) for i in range(1, n) if i not in colors]
    w = [scale*(n-i)*t for i, t in colors.items()]
    require(len(set(v+w)) == n-1 and min(w) >= n*scale, "illegal race", n, colors)
    return v+w


def cut_length(lo, hi, blocked):
    length = F(0)
    for a, b in sorted(blocked):
        if lo >= hi:
            break
        length += max(0, min(hi, a)-lo)
        lo = max(lo, b)
    return length+max(0, hi-lo)


def exact(n, colors, forget_wrap=False):
    # Compute j directly at the physical center, with no triangular assumption.
    cost = F(0)
    for d, t in colors.items():
        q = n-d
        require(2*q > n, "cell domain")
        cells = [(w, F(0), F(d,w), w) for w in range(d, min(t*d,n))]
        cells += [(n-k, F(d,n-k), F(1), d-k) for k in colors if k < d]
        for f, lo, hi, delta in cells:
            if gcd(f,q) != 1:
                continue
            h = -pow(f,-1,q) % q
            hits = []
            for i, a in colors.items():
                speed = a*(n-i)
                for j in range(-h*speed % q, a+1, q):
                    if forget_wrap and j*delta != a*(d-i):
                        continue
                    hits.append((F(j*n-q,speed), F(j*n+q,speed)))
            cost += F(2*n,q)*cut_length(lo, hi, hits)
    return cost


def physical():
    cases = [(n, {1:6, 5:2}) for n in range(14,22)]
    cases += [(n, {1:a, d:b}) for n in (13,17,22,27)
              for d in (2,3,4) for a in (2,3,5) for b in (2,3,4) if a*(n-1)!=b*(n-d)]
    cases += [(21,{4:2,5:3}), (32,{1:3,2:2,3:3}), (17,{1:3,2:3,3:3,4:3}),
              (125,{16:2,4:7}), (151,{46:2,23:2}), (182,{2:2,16:2}), (182,{2:3,16:2})]
    changed = 0
    for n, colors in cases:
        val = exact(n, colors)
        require(val == n*n*oracle.exact_p_N(race(n,colors),n), n, colors, val)
        changed += val != exact(n, colors, True)
    require(exact(182,{2:2,16:2})-exact(182,{2:3,16:2}) == F(143,249), "fixed")
    field = []
    for a,b in combinations(range(1,7),2):
        colors = {a:2,b:2}
        val = oracle.exact_p_N(race(13, colors),13)
        require(val*169 == exact(13,colors), "all-double enumeration")
        field.append((val,a,b))
    mixed = oracle.exact_p_N(race(13,{1:3,3:2},7),13)
    require(min(field)==(F(3,286),1,2) and mixed==F(1,117)<min(field)[0], "N=13")
    # N=13 single d=1 with F=1. Confirm the two intervals directly.
    v = race(13,{1:3,3:2})
    for x in (F(1,13),F(19,234),F(215,234),F(12,13)):
        require(min(oracle.dist_to_int(s*x) for s in v) == F(1,13), "strict end",x)
    for a,b in ((F(1,13),F(19,234)),(F(215,234),F(12,13))):
        require(all((a*s)//1==(b*s)//1 and a*s-(a*s)//1>=F(1,13)
                    and (b*s)//1+1-b*s>=F(1,13) for s in v), "interval")
    print("Physical cell totals vs oracle", len(cases), "changed by erasing wraps", changed)
    print("N=13 mixed and best of all", len(field), "doubled lengths", mixed, min(field))
    print("N=182 fixed-position triple gain in P", F(143,249))


def points():
    H = {1:7,14:7,10:13,5:13}
    # A point in the interior of each contested interval. Check every physical label.
    examples = [
        (14,{1:6,5:2},1,5,F(11,60),{1},{5}),
        (32,{1:3,2:2,3:3},3,31,F(5,12),{1,3},{2}),
        (17,{1:3,2:3,3:3,4:3},4,16,F(5,12),{1,4},{3}),
        (311,H,14,310,F(4,13),{1,14},{10}),
        (311,H,14,310,F(9,13),{1,14},{5}),
        (907,{151:3,1:401},151,401,F(150,401),{151},{1}),
        (125,{16:2,4:7},16,21,F(4,7),{16},{4}),
        (151,{46:2,23:2},46,46,F(2,3),{46},{23})]
    Q = 10**100 + 267
    for n, colors, d, f, z, old, new in examples:
        v = race(n,colors,Q)
        q = n-d
        h = -pow(f,-1,q) % q
        x = F(Q-1,Q)+F(h+F(z,n), q*Q)
        def hit(speed):
            a, b = x.numerator*speed, x.denominator
            err = n*min(a%b,-a%b)
            require(err!=b, "endpoint",n,speed)
            return err < b
        require({j for j in range(1,n) if hit(Q*(n-j))} == old, "old labels", n)
        require({i for i,t in colors.items() if hit(Q*t*(n-i))} == new, "new labels", n)
        require(sum(map(hit,v))==len(new), "actual race", n)
    # The first wrap on this particular single when decreasing N through 14.
    for n in range(14,22):
        require(((5+8)%(n-1)==0)==(n==14), "j=1")
        require(2*(n-5)*F(1,5) < 2*n-(n-1), "j=2")
    require(exact(14,{1:6,5:2}) < exact(14,{1:6,5:2},True), "wrap costs")
    print("Interior physical witnesses, Q digits", len(examples), len(str(Q)))
    print("Wrap N=14, even pair midpoint, excluded 3, both sides of 13, far 401, first stop 3 before 7, even single midpoint")


I = (3,5,7,11)
O = prod(I)
P = 2*O
MASKS = [d for d in range(1,O+1) if O%d==0]
PS = tuple(p for p in range(3,402,2) if all(p%j for j in range(2,isqrt(p)+1)))
RUNIT = 2*prod(PS)
A, B0, Y = F(51,50), F(193,1000), F(11,8)
half = F(1,2)
BANDS = ((F(1,3),half,3), (F(1,7),F(1,3),O))


@lru_cache(None)
def beta(m,d):
    return prod((F(p-1,p) for p in I if d%p==0 and m%p),start=F(1))


@lru_cache(None)
def price(s):
    H = min(2,F(1,beta(1,s)))
    g = max(1, F(sum((b-a)*beta(s,f) for a,b,f in BANDS),B0))
    return H,g


def residues():
    # Counts indexed by the full flags, and by actual difference rather than a reduced row.
    slopes = [(1,2),(1,3),(2,3),(3,4),(2,5),(5,6),(4,7),(5,11),(11,13),
              (7,15),(13,25),(15,28),(21,55),(35,121),(150,401)]
    copies = joint = dependent = 0
    over = 0
    for src in (s*factor for s in MASKS for factor in (1,2)):
        s = gcd(src,O)
        W = beta(1,s)
        bill = 0
        for low, high, f in BANDS:
            eligible = [j for j in range(1,P,2) if gcd(j,src,P)==gcd(j,f)==1]
            require(len(eligible)==O*W*beta(s,f), "pair density",src,f)
            bill += 2*len(eligible)*(high-low)
            for sign in (-1,1):
                hist = Counter(gcd(src+sign*j,O) for j in eligible)
                for mask in MASKS:
                    prob = F(1)
                    for p in I:
                        flag = F(0) if not src%p else F(1,p-int(f%p==0))
                        prob *= flag if mask%p==0 else 1-flag
                    require(hist[mask]==len(eligible)*prob, "A3",src,f,sign,mask)
        over += bill > B0*W*P
        require(bill<=B0*W*P*price(s)[1], "budget",src)
        for u,v in slopes:
            hist = Counter()
            filters = Counter()
            stops_by_mask = Counter()
            for n in range(1,P+1):
                delta, q = v*n, src-u*n
                if gcd(delta,q,P)!=1:
                    continue
                hist[(delta%2,gcd(q,O))] += 1
                if delta%2:
                    first = next((p for p in I if delta%p==0), 13)
                    stops_by_mask[first,gcd(q,O)] += 1
                    for f in (3,O):
                        filters[f]+=gcd(delta,f)==1
            for par in (0,1):
                feasible = bool((par and v%2) or (not par and (v%2==0 or src%2)))
                count = int(feasible)*O*W*beta(s,v)
                for mask in MASKS:
                    prob = F(1)
                    for p in I:
                        flag = F(1,p) if (src*u*v)%p else F(int(gcd(src,u)%p==0))
                        prob *= flag if mask%p==0 else 1-flag
                    require(hist[par,mask]==count*prob, "A4-5",src,u,v,par,mask)
                    copies += 1
            if v%2:
                # 13 denotes no stop in I. Keep later flags at their ordinary
                # conditional counts. A stop forces the current flag off.
                for mask,first in product(MASKS,I+(13,)):
                    num = 1
                    for p in I:
                        choices = p-int(src*v%p==0)
                        on = choices if gcd(src,u)%p==0 else int(src*u*v%p!=0)
                        stop = choices if v%p==0 else int(src%p!=0)
                        take = on if mask%p==0 else choices-on
                        if p==first:
                            take = 0 if mask%p==0 else stop
                        if p<first and mask%p:
                            take -= stop
                        num *= take
                    require(stops_by_mask[first,mask]==num, "first prime joint",src,u,v,first,mask)
                    joint += 1
                dependent += (sum(m for (p,r),m in stops_by_mask.items() if p==3)>0
                              and sum(m for (p,r),m in stops_by_mask.items() if r%3==0)>0)
            for f in (3,O):
                expected = O*W*beta(s,v*f) if v%2 and gcd(v,f)==1 else 0
                require(filters[f]==expected, "A8",src,u,v,f)
    require(0<over<32, "unscaled payment")
    require(dependent>0, "false-independence control")
    print("First divisor joint counts",joint,"cases with mutually exclusive positive 3-stop and 3-flag",dependent)
    print("Modulo 2310 attack flag counts", copies, "payer masks incl parity over budget without g", over)


def stops():
    # Each first-divisor class owns an interval in [0,1]; test all endpoints,
    # interiors and the final leftover interval on every small mask.
    tests = 0
    strict = 0
    for s in MASKS:
        hist = Counter(next((p for p in I if j%p==0),0)
                       for j in range(1,P,2) if gcd(j,s)==1)
        total = sum(hist.values())
        b = F(1)
        pieces = {}
        for p in I:
            if s%p:
                a = b*F(p-1,p)
                pieces[p] = (a,b)
                b = a
        pieces[0] = (F(0),b)
        for key,(a,b) in pieces.items():
            require(hist[key]==(b-a)*total, "partition")
            for z in (a,(a+b)*half,b):
                # z=AV/x clipped at 1. Original weight at no stop is 1.
                raw = new = F(0)
                for p,(l,h) in pieces.items():
                    share = max(F(0),min(z,h)-l)
                    f = max(0,min(1,F(p*z,h)-(p-1))) if p else F(1)
                    if p:
                        require(f*(h-l)==share,"fractional stop")
                    new += hist[p]*F(share,h-l)
                    raw += hist[p]*f
                require(new==z*total<=raw, "price",s,z)
                strict += new<raw
                tests += 1
    require(strict, "finite cutoff gap")
    print("Conditional odd weights", tests, "strict overpayments at exhausted product incl z=0", strict)


@lru_cache(None)
def V(q):
    return prod((F(p,p-1) for p in PS if q%p==0),start=F(1))


def height(q):
    # Rational stand-in only; varies across the entire allowed range.
    return V(q)*(A if q%2 else 1)


def odd_price(q, f, x):
    w = F(x,A*V(q))
    if w<=1:
        return F(1)
    for p in PS:
        if q%p:
            if f%p==0:
                return min(1,max(0,F(p,w)-(p-1)))
            w *= F(p-1,p)
    return F(1)


def edge(n,D,d,k):
    q, r = n-d, n-k
    return (gcd(q,2*r,RUNIT)==1 and d<=D*A*V(q)
            and d*height(r)<k*height(q))


def potential(n,D,C):
    # Compute oriented payments independently of unordered physical charts.
    raw = missing = F(0)
    for i,t in C.items():
        if t==2:
            continue
        for k in range(1,2*D):
            h,g = price(gcd(n-k,O))
            if k>=h*(D-g*i) or gcd(i-k,2)!=1 or gcd(i-k,n-i,RUNIT)!=1:
                continue
            require(k<D*height(n-k) and i<D, "missing credit eligibility")
            for l,r,f in BANDS:
                if gcd(i-k,f)==1:
                    value = 2*max(0,r-max(l,F(1,t)))
                    raw += value
                    if k not in C:
                        missing += value
    return raw,missing


def attack(n,D,C,d,w,kind,band,i,j,lo,hi,stats):
    t = C[i]
    require(t>2 and 0<j<t and i<d, "incorrect charge", kind, d, w, i)
    a = F(j,t)
    u,v = a.numerator,a.denominator
    h = w//v
    require(w==v*h and d-i==u*h and gcd(h,n-i,RUNIT)==gcd(v,n-d,RUNIT)==1, "row")
    x,y = F(d,D),F(i,D)
    x0 = F(y,1-a)
    require((w>=d)==(x>=x0) and hi<=a+F(a*y,x-y), "A4 lens")
    if kind=="even":
        require(v!=2 and height(n-d)>2 and x<=A*V(n-d) and lo>=half, "A5")
    else:
        require(v%2 and h%2, "parity")
        if kind=="odd":
            p = next(p for p in PS if w%p==0)
            p0 = next(p for p in PS if v%p==0)
            stats["cofactor"] += p<p0
            require(p<=p0 and x>=x0 and lo>=half, "A6")
        elif kind=="far":
            require(v>=401 and gcd(h,RUNIT//401)==1 and y<x and x>Y, "A2")
        else:
            require(gcd(v*h,band)==1, "filter")
            if kind=="upper":
                require(hi>half and x<min(x0,2), "A8 upper")
            elif band==3 and v%5==0:
                require(kind=="lower" and x<min(1,x0), "A8 pair only")
                stats["5 only"]+=1
            else:
                require(x<=Y and hi<=half and ((x<x0)==(kind=="lower")), "A8 lower")
    stats[kind]+=1


def ledger(n,D,C,stats,pure=False):
    # Full unsampled leading cells. Test the exact finite inequality before
    # replacing any sums by integrals. Count overlapping deductions in full.
    score = genuine = loss = F(0)
    raw = Counter()
    for d,t in C.items():
        q = n-d
        for w in range(1,t*d):
            k = d-w
            if (k>0 and k not in C) or gcd(q,w,RUNIT)>1:
                continue
            lo = F(1,t)
            hi = F(d,w) if k<=0 else 1-F(1,C[k])
            hits = []
            for i,b in C.items():
                j,r = divmod(b*(d-i),w)
                if not r and 0<j<b:
                    hits.append((F(j-1,b),F(j+1,b),i,j))
            value = 2*cut_length(lo,hi,[(l,h) for l,h,i,j in hits])
            score += value
            if gcd(q,w)==1:
                genuine += value
            pieces = []
            if k<=0:
                if w%2:
                    weight = odd_price(q,w,F(d,D))
                    pieces.append((half,hi,weight,"odd",1))
                    if t>2:
                        if d>Y*D:
                            if gcd(w,RUNIT//401)==1:
                                pieces.append((lo,half,1,"far",1))
                        else:
                            for l,h,f in BANDS:
                                if gcd(w,15 if f==3 else O)==1:
                                    pieces.append((l,h,1,"near",f))
                else:
                    mid = d-w//2
                    if mid not in C and edge(n,D,d,mid):
                        pieces.append((half,hi,1,"even",1))
            elif w%2:
                for source,other in ((d,k),(k,d)):
                    h,g = price(gcd(n-other,O))
                    if other>=h*(D-g*source):
                        continue
                    for l,r,f in BANDS:
                        if gcd(w,f)==1:
                            if source==d:
                                pieces.append((l,r,1,"lower",f))
                            else:
                                pieces.append((1-r,1-l,1,"upper",f))
            last = lo
            local = paid = F(0)
            for l,h,c,kind,band in sorted(pieces):
                left,right = max(l,lo),min(h,hi)
                if left>=right or c==0:
                    continue
                require(left>=last and 0<c<=1,"double spend",n,d,w)
                last = right
                local += 2*c*(right-left)
                raw[kind] += 2*c*(right-left)
                stats["fractional"]+=int(c<1)
                paid_pieces = []
                for a,b,i,j in hits:
                    p,r = max(a,left),min(b,right)
                    if p<r:
                        attack(n,D,C,d,w,kind,band,i,j,p,r,stats)
                        stats["overlap"]+=any(max(p,f)<min(r,g) for f,g in paid_pieces)
                        paid_pieces.append((p,r))
                        paid += 2*c*(r-p)
            require(local-paid<=value, "overclaim",n,d,w)
            loss += paid
    B = int(D*A*V(RUNIT))
    signed = sum(F(k,d-k)*(int(d in C)-int(k in C)) for d in range(2,B+1)
                 for k in range(1,d//2+1) if edge(n,D,d,k))
    require(signed<=raw["even"], "signed baseline")
    stats["negative edges"]+=signed<raw["even"]
    row,missing = potential(n,D,C)
    require(row-missing==raw["lower"]+raw["upper"],"partners")
    stats["absent partners"]+=missing>0
    rhs = raw["odd"]+signed+raw["near"]+raw["far"]+row-missing-loss
    require(score>=rhs and score>=genuine,"finite ledger")
    if pure:
        require(score==rhs and loss==row==0, "calibrated indicator")
        stats["pure cut"]+=signed>0
    return score,genuine


def ties():
    huge = RUNIT*10**70
    n,d,k,D = huge+665,560,256,251
    require(gcd(n-d,2*(n-k),RUNIT)==1 and 2*k<d and d<D*A*V(n-d)
            and d*height(n-k)==k*height(n-d) and not edge(n,D,d,k), "equal ranks")
    for D in (5,6):
        raw,missing = potential(huge+16,D,{2:7,3:2})
        require(raw-missing==(0 if D==5 else F(5,7)), "partner cutoff")
    for D in (7,8,9):
        stats = Counter()
        ledger(huge+39,D,{11:3,7:13},stats)
        require(stats["near"]==int(D>=8), "Y equality",D)
    print("Strict rank tie excluded, strict partner tie excluded, Y equality in near band")


def ledgers():
    stats = Counter()
    huge = 10**70*RUNIT
    cases = [(311,40,{1:7,14:7,10:13,5:13}), (907,8,{151:3,1:401}),
             (151,24,{46:2,22:23}), (151,24,{23:5}), (125,11,{16:2,4:7}),
             (31,8,{1:5,2:5,5:3}), (125,16,{1:13,5:7,10:5}),
             (29,24,{1:3,4:5,6:3}), (37,8,{1:5,11:7,12:3})]
    for seed in range(16):
        c = {d:(2,3,5,7,11,13)[(d*d+seed*d+seed)%6] for d in range(1,19)
             if (d+seed)%5 and (d*d+seed)%7}
        cases.append((203+seed,8,c))
    for r,D,C in cases:
        n = huge+r
        _,cost = ledger(n,D,C,stats)
        require(abs(cost-exact(n,C))<F(1,10**40), "height limit",r,D,C)
    for r,D in ((151,22),(123,8),(409,50)):
        n = huge+r
        C = {d:2 for d in range(1,int(D*A*V(RUNIT))+1) if d<D*height(n-d)}
        ledger(n,D,C,stats,True)
    n = 409*huge+1432
    s,g = ledger(n,8,{205:2},stats)
    require(s-g==F(1,409),"first excluded prime",s-g)
    print("Large N exact-to-leading comparisons",len(cases),"plus three rational sublevel tests")
    print("Ledger diagnostics",sorted(stats.items()))
    print("First omitted prime 409 at R=401, sieved excess",s-g)
    for name in ("odd","even","near","far","lower","upper","cofactor","fractional",
                 "overlap","absent partners","negative edges","pure cut","5 only"):
        require(stats[name]>0, "untested", name)


if __name__=="__main__":
    controls()
    physical()
    points()
    residues()
    stops()
    ties()
    ledgers()

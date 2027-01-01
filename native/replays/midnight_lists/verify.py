"""Exact tests of the physical gate, divisor accounting and repeated binary labels."""
from pathlib import Path
import sys

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents
                            if (p / "native" / "oracle.py").is_file())))
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from native.oracle import CANONICAL_SETS, exact_k_eff, exact_p_N


def check(ok, why):
    if not ok:
        raise ArithmeticError(why)


def cal(w, n):
    check(n >= 5 and n < 2*len(w) <= 2*n, ('invalid calibration', n, w))
    budget = F(2*len(w)-n, 5)
    active = sorted(w)
    for j in range(len(w)):
        x = F(budget-j, sum(active))
        if active[-1]*x <= 1:
            break
        active.pop()
    b = {v: max(F(0), 1-v*x) for v in w}
    r = 1+F(3*(2*len(w)-n), 5*n)
    check(x > 0 and 2*sum(b.values()) == n*r, 'calibration')
    return x, b, r


def triple(items):
    (u, i), (v, j), (w, k) = items
    a = (v*k-w*j, w*i-u*k, u*j-v*i)
    z = gcd(*a)
    check(all(a) and z, ('centers', items))
    a = tuple(x//(z if a[0] > 0 else -z) for x in a)
    check(sum(s*c for (s, _), c in zip(items, a)) == 0 and
          sum(i*c for (_, i), c in zip(items, a)) == 0, ('center row', items, a))
    return (u,v,w), a


def main_sweep(V, W, n):
    x, b, r = cal(W, n)
    # A single integer coordinate for the exact endpoints on [0,1].
    L = lcm(x.denominator, *V)
    unit = n*L
    shift = x.numerator*(L//x.denominator)
    events = defaultdict(list)
    for u in V:
        step = L//u
        rejects = {u//gcd(u,v) for v in V if v < u}
        for i in range(u+1):
            if any(i % d == 0 for d in rejects):
                continue
            for tag, width in ((0,step),(1,step-shift if u in W else 0)):
                if width > 0:
                    events[max(0,n*step*i-width)].append((tag,u,i,1))
                    events[min(unit,n*step*i+width)].append((tag,u,i,-1))
    hist, rows = Counter(), Counter()
    hits = [{}, {}]
    last = 0
    for pos in sorted(events):
        size = pos-last
        D, Z = map(len, hits)
        if size:
            hist[D,Z] += size
            if Z >= 3:
                for items in combinations(sorted(hits[1].items()), 3):
                    rows[(D,)+triple(items)] += size
        for tag,u,i,op in events[pos]:
            if op == 1:
                check(u not in hits[tag], 'overlap within speed')
                hits[tag][u] = i
            else:
                check(hits[tag].pop(u) == i, 'endpoint')
        check(hits[1].items() <= hits[0].items(), 'short outside full')
        last = pos
    check(last == unit and not hits[0] and not hits[1] and sum(hist.values()) == unit, 'end')
    return {k:F(v,unit) for k,v in hist.items()}, {k:F(v,unit) for k,v in rows.items()}, r


def independent(V,W,n):
    # Re-solve the calibration by a different active-set formula.
    x = max(F(2*len(W)-n-5*(len(W)-j), 5*sum(sorted(W)[:j]))
            for j in range(1,len(W)+1))
    cuts = {F(0), F(1)}
    for v in V:
        for i in range(v+1):
            for term in (F(1,v), F(1,v)-x if v in W else F(0)):
                if term > 0:
                    for s in (-1,1):
                        p = F(i,v)+s*F(term,n)
                        if 0 < p < 1:
                            cuts.add(p)
    hist, rows = Counter(), Counter()
    cuts = sorted(cuts)
    for left,right in zip(cuts,cuts[1:]):
        mid = F(left+right,2)
        a, d = mid.numerator, mid.denominator
        by_center = {}
        for v in sorted(V,reverse=True):
            i = (2*a*v+d)//(2*d)
            residual = n*abs(a*v-i*d)
            if residual < d:
                z = gcd(i,v)
                by_center[i//z,v//z] = (v,i,v in W and
                                          residual*x.denominator < d*(x.denominator-v*x.numerator))
        # Key 0 and key 1 cannot be hit at the same time.
        D = len(by_center)
        shorts = sorted((v,i) for v,i,hit in by_center.values() if hit)
        hist[D,len(shorts)] += right-left
        for items in combinations(shorts,3):
            (u,i),(v,j),(w,k) = items
            # Solve for the last two coefficients with the first set to one.
            B = F(u*k-w*i,w*j-v*k)
            C = F(u*j-v*i,v*k-w*j)
            h = lcm(B.denominator,C.denominator)
            row = (h, B.numerator*(h//B.denominator), C.numerator*(h//C.denominator))
            rows[D,(u,v,w),row] += right-left
    return hist, rows


def divisors(m):
    out = set()
    for v in range(1,isqrt(m)+1):
        if m % v == 0:
            out.update((v,m//v))
    return out


def prices(rows, n, gate=5, limit=2):
    # Select the most-used fixed ratios once, then recompute retained loads.
    weights = Counter()
    for (D,speeds,row), val in rows.items():
        if D <= gate:
            weights[speeds,row] += val * F(n*n,8*(gate-2))
    def entries(key):
        v,a = key
        for i,j,k in ((0,1,2),(0,2,1),(1,2,0)):
            yield (v[i],v[j]), F(a[i],a[j]), abs(a[k]), abs(a[i]), abs(a[j])
    raw = defaultdict(Counter)
    for key,t in weights.items():
        for pair,ratio,_,_,_ in entries(key):
            raw[pair][ratio] += t
    lists = {p:set(sorted(rs,key=lambda r:(-rs[r],r))[:limit]) for p,rs in raw.items()}
    loads, mods, double = Counter(), Counter(), Counter()
    retained = {key:t for key,t in weights.items() if
                all(r in lists[p] for p,r,_,_,_ in entries(key))}
    for key,t in retained.items():
        check(t*max(map(abs,key[1])) <= 1, ('single weight', key,t))
        for pair,r,c,_,_ in entries(key):
            loads[pair,r] += t
            for q in divisors(c):
                mods[pair,r,q] += t
    for (pair,r,q), val in mods.items():
        check(q*val <= 1, ('primitive pair price', pair, r, q, val))
    threshold = F(1,20000)
    direct = 1
    for key,t in retained.items():
        if any(loads[p,r] < threshold for p,r,_,_,_ in entries(key)):
            continue
        # Direct control on the surviving rows, regardless of pair orientation.
        direct = max(direct, *(gcd(x,y) for x,y in combinations(key[1],2)))
        for p,r,c,a,b in entries(key):
            # q can divide the first OR the second coefficient of a sorted pair.
            # Primitivity makes these cases disjoint when q also divides c.
            for q in (divisors(gcd(c,b)) | divisors(gcd(c,a))) - {1}:
                check((r.denominator%q == 0 and gcd(a,q) == 1) or
                      (r.numerator%q == 0 and gcd(b,q) == 1), ('primitive gcd',key,q))
                double[p,r,q] += t
    check(max((q for p,r,q in double),default=1) == direct, ('all shared factors',direct))
    shared = Counter()
    for (p,r,q),value in double.items():
        check(q*value <= 1 and loads[p,r] >= threshold, ('common-factor charge',p,r,q))
        shared[q] += value
    for q,value in shared.items():
        # Each divisible coefficient belongs to two unordered pairs and
        # contributes once at its opposite pair. Each sorted ratio is counted once.
        charged = sum(t for (p,r),t in loads.items()
                      if r.denominator%q == 0 or r.numerator%q == 0)
        opposed = sum(t for (p,r,d),t in mods.items() if d == q)
        check(q*value*threshold <= charged <= 2*opposed and
              q*q*value*threshold <= limit*n*n, ('double price',q,value))
    return (len(weights),len(retained),len(mods),len(double),
            max((q for p,r,q in double),default=0),max(map(len,raw.values()),default=0))


def cube(z):
    return z*(z-1)*(z-2)


def race(name,V,W,n,primes,compact=False):
    V,W = tuple(sorted(V)),tuple(sorted(W))
    hist, rows, r = main_sweep(V,W,n)
    check((hist,rows) == independent(V,W,n), ('second method',name))
    check(hist.get((0,0),0) == exact_p_N(V,n), ('oracle length',name))
    check(sum(D*t for (D,Z),t in hist.items()) == F(2,n)*exact_k_eff(V), ('oracle mean',name))
    check(sum(hist.values()) == 1 and all(Z<=D for D,Z in hist), 'histogram')
    mask = {v:sum((v%p!=0)<<i for i,p in enumerate(primes)) for v in V}
    scored = {K:sum((cube(Z)*t for (D,Z),t in hist.items() if D<=K),F(0))
              for K in (4,5,12)}
    for K,value in scored.items():
        check(value == 6*sum(t for (D,s,a),t in rows.items() if D<=K), ('triple census',name,K))
    diag = [F(0)]*6
    for (D,s,a),t in rows.items():
        i = int(D>5)
        if mask[s[0]] ^ mask[s[1]] ^ mask[s[2]] == 0:
            diag[i] += 6*t
            if sum(a) and all(mask[v] for v in s):
                diag[2+i] += 6*t
        if max(gcd(b,c) for b,c in combinations(a,2)) > 1:
            diag[4+i] += 6*t
    ctr = prices(rows,n)
    if (name,n) in {('repeated-rays',13),('per-index-residues',13)}:
        check(ctr[4] == (10 if name=='repeated-rays' else 4), ('shared max',name,ctr))
    if not compact:
        e = sum(i*i for i in Counter(v+w for v in W for w in W).values())
        print('race',name,'n',n,'V',V,'W',W,'moduli',primes,'E/n^3',F(e,n**3))
        print('  r3',r**3,'K4',scored[4],'K5',scored[5],'K12',scored[12],'K5 excess',scored[5]-r**3)
        print('  XOR on/off, nonflat XOR with no zero word on/off, shared gcd on/off',*diag)
        print('  all/selected rows, congruences, double charges, max shared q, max ratios',*ctr)
    return scored,r,diag,ctr


def races():
    for name,(V,n) in CANONICAL_SETS.items():
        if n>=5 and n<2*len(V)<=2*n:
            race(name,V,V,n,(2,3),True)
        else:
            # Canonical non-majority or tiny denominators still check full ownership.
            first = {}
            for v in sorted(V):
                for i in range(v):
                    first.setdefault(F(i,v),v)
            check(sum(F(1,v) for v in first.values()) == exact_k_eff(V), ('effective',name))
    print('canonical controls',len(CANONICAL_SETS))
    U = [s*k for k in (1,2,3,4) for s in (133,80,71)]
    totals = Counter()
    for n in (13,23):
        a,r,d,c = race('repeated-rays',U,U,n,(5,7))
        totals.update({'on':d[2],'off':d[3],'double':c[3]})
    check(totals['on'] and totals['double'] and not totals['off'], ('compact rays',totals))
    # At heights 1..4 the same ray gives only coincident centers on these hits.
    V = [v+35*i for i in range(4) for v in (133,80,71)]
    a,r,d,c = race('shifted-for-tail',V,V,13,(5,7))
    check(d[2] > 0 and d[3] > 0, 'require both sides of gate on shifted rays')
    core, extra = sorted(V)[:7], sorted(V)[7:]
    full = race('exterior',core+extra,core,13,(5,7))[0]
    sub = race('recomputed',core,core,13,(5,7))[0]
    check(full[5]<sub[5], 'full gate must matter')
    V = list(range(401,413))
    a,r,d,c = race('dense-control',V,V,13,(2,3,5))
    check(a[12]>r**3 and a[5]<r**3,'high energy')
    V = [20,55,85,125,33,48,102,114,19,41,59,128]
    race('per-index-residues',V,V,13,(3,5))
    V = [4,8,9,15,20,25,27,32,45,50,60,72,75]
    race('unequal-powers',V,V,17,(4,9,25))
    V = [1,2,3,4,5,6,7,140,280]
    race('silent',V,V,10,(2,3))
    check(any(x == 0 for x in cal(V,10)[1].values()), 'silent')
    V = [4,5,7,8,10,12,14,15,16,20,21,28]
    race('small-rays',V,V,19,(5,7))


def plane_tests():
    # A primitive plane with basis (m,0,1),(0,1,1). No floating square roots.
    for m,l,y,n in ((7,181,1700,11),(9,139,1497,12),(15,103,1181,11)):
        U = (m*l,y,l+y)
        c = (1,m,-m)
        check(gcd(l,y)==1 and sum(x*w for x,w in zip(c,U))==0, 'plane basis')
        b = (F(3,4),F(1),F(9,10))
        grid = n*lcm(*(v*a.denominator for v,a in zip(U,b)))
        widths = [(grid//(n*v*a.denominator))*a.numerator for v,a in zip(U,b)]
        counts = Counter()
        large = 0
        for k in range(U[2]+1):
            # Each candidate numerator lies within 1 of its prediction by coordinate 3.
            for i,j in product(*[range(k*v//U[2],k*v//U[2]+2) for v in U[:2]]):
                nums = (i,j,k)
                centers = [a*(grid//v) for a,v in zip(nums,U)]
                if len(set(centers))!=3:
                    continue
                left = max(0,max(x-w for x,w in zip(centers,widths)))
                right = min(grid,min(x+w for x,w in zip(centers,widths)))
                if right<=left:
                    continue
                level = sum(x*z for x,z in zip(c,nums))
                counts[level]+=right-left
                _,row=triple(tuple(zip(U,nums)))
                h=max(map(abs,row))
                check(h*n<=2*max(U), 'height vs cross product')
                if h>2*n:
                    check(level!=0, 'noncentral level')
                    large+=right-left
        shift = F(2*m,max(U))
        check(shift**2*sum(v*v for v in U)>=sum(x*x for x in c),'transverse translation')
        radii = [F(x,n)+shift for x in b]
        a = [x*abs(v) for x,v in zip(radii,c)]
        def density(index):
            area = sum((-1)**sum(bits)*max(F(0),index+sum(a)-2*sum(z*v for z,v in zip(bits,a)))**2
                       for bits in product((0,1),repeat=3))
            return F(area,2*prod(map(abs,c)))
        tails = sum(density(j) for j in range(-5,6) if j)
        check(sum(a)<5 and tails<=prod(2*x for x in radii), 'unimodal slice sum')
        for j,t in counts.items():
            check(F(t,grid)<=density(j),('slice',U,j,t))
        check(large and counts[0] and F(large,grid)<=tails,'both slice regimes')
        print('plane',U,'A=2 high-row mass',F(large,grid),'nonzero upper',tails,
              'levels',sorted(counts))


def congruence_tests():
    # Count all numerator pairs directly over [0,q), modulo simultaneous periods.
    count = charged = 0
    distinct = Counter()
    for u,v in ((4,7),(8,21),(12,18),(30,42),(15,44),(28,39),(56,77),(35,70)):
        for n in (5,11):
            g = gcd(u,v)
            U,V = u//g,v//g
            for q in range(1,10):
                for A,B in ((1,1),(1,-2),(-2,3),(3,4),(5,-7)):
                    e = gcd(A*U+B*V,q)
                    hist = Counter()
                    for i in range(q*u):
                        # Only the near lifts of the second grid can overlap.
                        for j in range(i*v//u-6,i*v//u+7):
                            det = V*i-U*j
                            if not det or n*abs(det)>U+V or (A*i+B*j)%q:
                                continue
                            hist[det] += 1
                    for det in range(-(U+V)//n,(U+V)//n+1):
                        if det and n*abs(det)<=U+V:
                            check(hist[det] == (g*e if det%e==0 else 0),
                                  ('unimodular',u,v,n,q,A,B,det,hist[det]))
                            charged += 1
                    count += 1
                    distinct['zero' if not hist else ('partial' if 1<e<q else 'endpoint')] += 1
    check(all(distinct[k] for k in ('zero','partial','endpoint')),distinct)
    print('lift tests',count,'determinants',charged,sorted(distinct.items()))


def election_tests():
    for h in (3,5,8,11,15):
        ds = tuple(range(h,2*h+1))
        L = lcm(*ds)
        powers = []
        z = L
        for p in range(2,2*h+1):
            if z%p:
                continue
            e = 0
            while z%p == 0:
                z //= p
                e += 1
            powers.append((p,e))
        check(z == 1,'grid factor')
        winners = Counter()
        for exps in product(*(range(e+1) for p,e in powers)):
            g = prod(p**j for (p,e),j in zip(powers,exps))
            cnt = prod((p-1)*p**(e-j-1) for (p,e),j in zip(powers,exps) if j<e)
            key = max((d for d in ds if g%d==0),default=0)
            winners[key] += cnt
        check(sum(winners.values()) == L, 'gcd partition')
        if h <= 5:
            speeds = [L//d for d in ds]
            check(sum(F(winners[d]*d,L) for d in ds)==exact_k_eff(speeds),'window oracle')
            literal = Counter(max((d for d in ds if j%d==0),default=0) for j in range(L))
            check(winners == literal,'grid literal')
        mass = F(L-winners[0],L)
        naive = sum(F(1,d) for d in ds)
        retained = sum(2*d*winners[d]>=L for d in ds)
        check(mass < naive and F(retained,4*h) <= mass,'window overlap')
        print('divisor window',h,2*h,'raw',naive,'union',mass,'beta>=1/2 count',retained)


def kernel():
    values = []
    for k in (2,3):
        counts = Counter()
        for basis in product(range(8),repeat=k):
            images = [0]
            for a in basis:
                images += [v^a for v in images]
            c = sum(x.bit_count() <= 1 for x in images)-1
            counts[c] += 1
        val = F(sum(v*cube(z) for z,v in counts.items() if z <= 5),sum(counts.values()))
        values.append(val)
        print('abstract kernel', k, sorted(counts.items()), 'score',val)
    check(values == [F(15,16),F(2373,128)],'abstract enumeration')
    p = F(2,3)*prod(1-F(1,2**i) for i in range(2,6))*F(31,32)
    eps = F(1,100000)
    score = p*(values[0]+F(2,21)*values[1])
    margin = score - 60*(2*eps+F(4,5)*eps) - (1+F(6,5)*eps)**3
    check(score==F(17456565,16777216) and margin>F(3,100),'abstract lower bound')
    print('abstract only, same widths, limiting lower bounds',score,margin)


def projection_tests():
    # Compare the conditional formula for exact-valuation layers to literal lifts.
    tests = 0
    kinds = Counter()
    for p,J in ((2,4),(3,4),(5,3),(11,1),(31,1)):
        Q = p**J
        n = 17
        V = [1,2,3,4,5,7,9,12,15,18,20,24,25,27,36,55,81]
        _,b,_ = cal(V,n)
        for a in range(J):
            c, d = p**a, p**(J-a)
            layer = sorted(v//c for v in V if v%c==0 and (v//c)%p)
            if not layer:
                continue
            kinds['small' if 2*d<=n else ('moderate' if d<=2*n else 'large')] += 1
            for h in (1,5,31,53,60):
                x = F(h,61)
                literal = Counter()
                for j in range(d):
                    s = F(x+j,d)
                    centers = set()
                    for u in layer:
                        k = (2*u*s.numerator+s.denominator)//(2*s.denominator)
                        t = F(k,u)
                        if t not in centers and n*abs(u*s-k)<b[c*u]:
                            literal[u]+=1
                        centers.add(t)
                for u in layer:
                    mid = (x*u)//1
                    radius = d//n+2
                    from_formula = sum(n*abs(u*x-i)<d*b[c*u]
                                       and not any((v*i)%u==0 for v in layer if v<u)
                                       for i in range(mid-radius,mid+radius+1))
                    check(literal[u]==from_formula, ('projection',p,J,a,u,x,literal[u],from_formula))
                    tests += 1
    check(len(kinds)==3, 'all layer sizes')
    print('projected row checks',tests,'groups',sorted(kinds.items()))


def restriction_controls():
    # Repeated first three bits. The fourth bit distinguishes the two copies.
    labels = tuple(x+8*y for x in (1,2,3,4,5) for y in range(2))
    maps = []
    hist = Counter()
    pair = Counter()
    for images in product(range(8),repeat=4):
        table = [0]
        for z in images:
            table += [x^z for x in table]
        maps.append(table)
        active = tuple(v for v in labels if not table[v])
        hist[len(active)] += 1
        pair.update(combinations(active,2))
    check(len(pair)==45 and set(pair.values())=={64}, 'pair law')
    groups = 0
    for a in range(1,8):
        hyper = [i for i in range(16) if not ((a&i).bit_count()%2)]
        outside = [i for i in labels if i not in hyper]
        restrictions = defaultdict(Counter)
        for tab in maps:
            count = restrictions[tuple(tab[i] for i in hyper)]
            count.update(i for i in outside if tab[i]==0)
        check(len(restrictions)==512,'number of restrictions')
        for cnt in restrictions.values():
            check(cnt==Counter(outside),'one image zero out of eight')
            groups += 1
    print('abstract finite repeated labels, pair tests',len(pair),'hyperplane restriction groups',groups,
          'full-count histogram',sorted(hist.items()))
    # One-column conditioning holds asymptotically only for the physical problem.
    V = sorted(v+35*i for i in range(4) for v in (133,80,71))
    n = 13
    x,b,r = cal(V,n)
    events = defaultdict(Counter)
    owned = set()
    for v in V:
        for j in range(v+1):
            c = F(j,v)
            if c in owned:
                continue
            owned.add(c)
            width = F(b[v],n*v)
            events[max(F(0),c-width)][v] += 1
            events[min(F(1),c+width)][v] -= 1
    for p in (5,7):
        last = ex = ey0 = joint = F(0)
        X = Y = 0
        for t in sorted(events):
            ex += (t-last)*X
            if Y==0:
                ey0 += t-last
                joint += (t-last)*X
            for v,jump in events[t].items():
                if v%p:
                    X += jump
                else:
                    Y += jump
            last = t
        check(X==Y==0 and last==1,'balance')
        diff = joint-ex*ey0
        check(diff!=0,('expected a finite conditioning error',p))
        print('actual finite restriction, p, E[X 1{Y=0}] - E[X]P(Y=0)',p,diff)


def isprime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def multipliers(r):
    M = 2**r
    H = M*r*r
    small = [p for p in range(2,M+1) if isprime(p)]
    for i in range(H,2*H-2*M+2,2*M):
        choices = []
        for k in range(i,i+2*M):
            n = k
            for p in small:
                while n%p == 0:
                    n //= p
            if n == 1:
                choices.append(k)
        if len(choices)>=M:
            return choices[:M]
    return []


def large_multiplier_test():
    r = 13
    M = 1 << r
    H = M*r*r
    residuals = list(range(H,H+2*M))
    for p in range(2,M+1):
        if isprime(p):
            for i in range((-H)%p,2*M,p):
                while residuals[i]%p == 0:
                    residuals[i] //= p
    selected = [H+i for i,x in enumerate(residuals) if x == 1]
    check(len(selected) >= M, 'smooth multiplier count')
    print('F3 smooth multipliers',r,M,H,'available',len(selected),'chosen span',selected[0],selected[M-1])


def rays(r):
    # Direct modular construction. Only the finite CRT and row properties are tested.
    # For finite feasibility choose smaller prime thresholds than the F4 existence proof.
    j = 2*r+1
    M,N = 2**r,2**(j+r)
    words = [x for x in range(1,2**j) if (x&7).bit_count()<=1]
    more = [x for x in range(1,2**j) if (x&7).bit_count()>1]
    words += more[:1+(2**j+99999)//100000]
    kset = multipliers(r)
    fallback = not kset
    if not kset:
        kset = list(range(M+1,2*M+1))
    ps = []
    z = 2*M*r*r+3
    while len(ps)<2**j-1:
        if isprime(z):
            ps.append(z)
        z+=1
    P=3*prod(ps)
    idempotents = [(P//p)*pow(P//p,-1,p) for p in [3]+ps]
    def rep(residues):
        return P+sum(a*b for a,b in zip(residues,idempotents))%P
    def bit(x,i):
        return (x&i).bit_count()&1
    tags = {x:sum(bit(x,i)<<(i-1) for i in range(1,2**j)) for x in words}
    def transform(x):
        ans=0
        for i in range(3,j,2):
            u,v=(x>>i)&1,(x>>(i+1))&1
            ans |= (v<<i)|((u^v)<<(i+1))
        return ans
    bases = {}
    orbits=[]
    for x in words:
        if x in bases:
            continue
        if x&7:
            bases[x] = rep([1]+[bit(x,i)*(1+(x+i)%(p-1)) for i,p in enumerate(ps,1)])
            continue
        y=transform(x)
        z=x^y
        check(y in words and z in words and transform(y)==z and transform(z)==x,'orbit')
        pairs=[(bit(x,i),bit(y,i)) for i in range(1,2**j)]
        a=rep([1]+[u*(1 if v else 3) for u,v in pairs])
        b=rep([2]+[v*(-1 if u else 3) for u,v in pairs])
        check((a+b)%3==0,'divisible by three')
        bases.update({x:a,y:b,z:(a+b)//3})
        orbits.append((x,y,z))
    labels = {k*bases[x]:x for x in words for k in kset}
    check(len(labels)==len(words)*M and N<2*len(labels)<=2*N,'word count')
    cols = len(ps)
    for speed,x in labels.items():
        check(all(int(speed%p!=0)==bit(x,i) for i,p in enumerate(ps,1)),'mask CRT')
    for x,y in combinations(words,2):
        u,v=tags[x],tags[y]
        check((u&v).bit_count()==(u&~v).bit_count()==(v&~u).bit_count()==2**(j-2),
              'pair frequencies')
    designated = 0
    max_g = 0
    for x,y,z in orbits:
        check(tags[x]^tags[y]^tags[z]==0,'parity')
        for k,l,d in product(kset,repeat=3):
            a,b,c=l*d,k*d,-3*k*l
            check(a*k*bases[x]+b*l*bases[y]+c*d*bases[z]==0,'general row')
            max_g=max(max_g,gcd(a,b)//gcd(a,b,c))
            designated+=1
    check(designated == (2**(j-3)-1)*M**3//3,'orbit count')
    X,b,r0=cal(labels,N)
    check(min(b.values())>0,'silent ray')
    print('CRT rows only r,j,M,N',r,j,M,N,'words',len(words),'primes',cols,ps[0],ps[-1],
          'bits of product',P.bit_length(),'designated',designated,'max primitive gcd',max_g,
          'k',tuple(kset),'fallback small k',fallback, 'r3',r0**3)


def list_controls():
    # Two distinct ratios can have disjoint double-pattern witnesses at alpha=2/3.
    bits=[(0,0,0,0)]+2*[(1,0,1,1),(0,1,1,1),(1,1,0,1),(1,1,1,0)]
    for i,j in combinations(range(4),2):
        check(Counter((t[i],t[j]) for t in bits)==Counter({(0,0):1,(0,1):2,(1,0):2,(1,1):4}),
              'boundary pair')
    S=[{i for i,t in enumerate(bits) if (t[0],t[1],t[j])==(1,1,0)} for j in (2,3)]
    check(all(len(x)==2 for x in S) and not S[0]&S[1], 'overlap barrier')
    # Verify the determinant divisor at a p-power gap, including nonunit labels.
    cases=0
    for p,m,e in ((2,2,3),(3,1,2),(5,2,1),(7,0,1)):
        Q=p**(m+e)
        for u in (p**m,2*p**m if p!=2 else 3*p**m):
            for v in (1,p**m,p**m+1):
                rs=[(a,b) for a,b in product(range(1,10),range(-9,10))
                    if b and (a*u+b*v)%Q==0]
                for (a,b),(c,d) in combinations(rs,2):
                    det=a*d-b*c
                    if det:
                        check(det%p**e==0,('determinant',p,m,e))
                        cases+=1
    check(cases>0,'power coverage')
    # Actual failure if the product condition is dropped. Two speed rows with
    # the same third label 7 give determinant magnitude 7 on the same pair of units.
    u,v=1,3
    a,b,c,d=1,2,4,1
    check(a*u+b*v==7 and c*u+d*v==7 and abs(a*d-b*c)==7, 'short ratio counterexample')
    print('p-power determinant checks',cases,'alpha=2/3 disjoint supports',sorted(map(sorted,S)),
          'insufficient product at p=7', (a,b),(c,d))


if __name__ == '__main__':
    kernel()
    restriction_controls()
    large_multiplier_test()
    for r in (2,3,4):
        rays(r)
    plane_tests()
    congruence_tests()
    election_tests()
    projection_tests()
    list_controls()
    races()
    print('PASS exact controls')

"""Independent finite controls for the inverse review. Exact throughout."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod, isqrt
from pathlib import Path
import sys
# The isolated replay supplies the same oracle through PYTHONPATH.
if Path(__file__).resolve().parents[4].name == "native":
    sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from oracle import exact_p_N, exact_L, dist_to_int, euler_phi


def require(ok, *details):
    if not ok:
        raise ArithmeticError(details)


def primes(limit):
    return [p for p in range(2, limit + 1) if all(p % a for a in range(2, isqrt(p)+1))]


def geometry(N, m):
    L = N-1-m
    seq = sorted({F(r, u) for u in range(1, L+1) for r in range(u+1)})
    cells = []
    for lo, hi in zip(seq, seq[1:]):
        u, v = lo.denominator, hi.denominator
        s, h = u + v, lo.numerator + hi.numerator
        require(s > L and (hi-lo)*u*v == 1)
        if s >= N:
            continue
        D = N-s
        left, right = lo+F(1, N*u), hi-F(1, N*v)
        require(left == F(h, s)-F(D, N*u*s) and right == F(h, s)+F(D, N*v*s))
        require((h*u-1) % s == 0 and right-left == F(D, N*u*v))
        cells.append((s, u, v, h, left, right))
    return cells


def test_gaps():
    gaps = orders = cases = 0
    for N in range(8, 44):
        for m in range(1, N//8+1):
            cells = geometry(N, m)
            total = sum(y-x for s,u,v,h,x,y in cells)
            require(total == exact_p_N(range(1,N-m), N), N, m)
            trimmed = sum(y-x for s,u,v,h,x,y in cells if min(u,v) < m)
            require(trimmed <= F(6*m*m, N*N))
            for s in range(N-m, N):
                actual = {u for t,u,v,h,x,y in cells if t == s and min(u,v) >= m}
                require(actual == {u for u in range(m,s-m+1) if gcd(s,u) == 1})
                tau = sum(s % d == 0 for d in range(1,s+1))
                disc = F(0)
                for u in range(m, s//2+1):
                    disc += F(s*int(gcd(s,u)==1)-euler_phi(s), s*u)
                    require(abs(disc) <= F(2*tau, m))
                orders += 1
            cases += 1
            gaps += len(cells)
    print('A4-A5, A9: prefixes, gaps, discrete discrepancy runs', cases, gaps, orders)


def floor_area(x):
    n = x//1
    return n*x - F(n*(n+1), 2)


def row_mass(N, a, b, left, right):
    # Integral of floor(ax+b/N)-floor(ax-b/N) over the gap, times 1/b.
    d = F(b,N)
    A = floor_area(a*right+d)-floor_area(a*left+d)
    B = floor_area(a*right-d)-floor_area(a*left-d)
    return F(1,a*b)*(A-B)


def costs(N,m,cells,a,b):
    require(gcd(a,b)==1)
    bands = {}
    centers = {s:F(0) for s in range(N-m,N) if a%s==0}
    count = 0
    for s,u,v,h,x,y in cells:
        if min(u,v)<m:
            continue
        D, g = N-s, gcd(a,s)
        U = m
        while 2*U <= min(u,v):
            U *= 2
        j0 = -((-a*x+F(b,N))//1)
        j1 = (a*y+F(b,N))//1
        n = j1-j0+1
        require(n>=0)
        mass = row_mass(N,a,b,x,y)
        if a%s == 0:
            z = F(h,s)
            central = (min(y,z+F(b,N*a))-max(x,z-F(b,N*a)))*F(1,b)
            require(central<=F(2,N*a) and j0<=a*h//s<=j1)
            centers[s] += central
            n -= 1
            mass -= central
        require(n>=0 and mass>=0)
        # Even a huge block of consecutive j can be integrated without a loop.
        if j1-j0 < 15:
            direct = F(0)
            for j in range(j0,j1+1):
                f = a*h-s*j
                require(gcd(f,s)==g and (u*f-a)%s==0)
                require(abs(f)<=b+F(a*D,N*U))
                if f:
                    direct += F(1,b)*(min(y,F(j*N+b,N*a))-max(x,F(j*N-b,N*a)))
            require(direct==mass)
        key = (s,U,u>v)
        oldn, oldsum = bands.get(key,(0,F(0)))
        bands[key] = oldn+n, oldsum+mass
        count += n
    for (s,U,flip),(n,p) in bands.items():
        require(n<=2*(b+F(a*(N-s),N*U)))
        require(p<=F(10*(N-s),N*N*U))
    off = sum((p for n,p in bands.values()), F(0))
    require(off<=F(40*m,N*N))
    extra = F(0)
    if centers:
        require(len(centers)-1<=F(a*m,(N-m)**2))
        extra = sum(centers.values()) - min(centers.values())
        require(extra<=F(3*m,N*N))
    return off, extra, count


def test_heights():
    cases = repeated = 0
    largest = heights = 0
    for N,m in ((8,1),(17,2),(37,4),(49,6)):
        cells = geometry(N,m)
        shared = lcm(*range(N-m,N))
        huge = shared*(2**1024+1)
        for b in (1,2,3,6,N+3,2**211+1):
            for a in (1,2,N-m,N-1,2*N-2,N*(N-1),shared,huge,huge+1,b*huge+1):
                if gcd(a,b)!=1:
                    continue
                p,extra,n = costs(N,m,cells,a,b)
                cases += 1
                repeated += int(extra>0)
                largest = max(largest,n.bit_length())
                heights = max(heights,a.bit_length())
    require(repeated>0 and largest>=1000)
    print('A6-A7: single rows, positive repetition costs, max numerator/contact count bits',
          cases,repeated,heights,largest)


def price(N,m,rows,choice):
    Q = lcm(*(b for a,b in rows))
    cells = geometry(N,m)
    tests = {}
    for a,b in rows:
        possible = [s for s in range(N-m,N) if a%s==0]
        if choice and possible:
            possible = [choice(possible)]
        for s in possible:
            tests.setdefault(s,[]).append((a//s,b))
    total = F(0)
    for s,u,v,h,x,y in cells:
        if min(u,v)<m:
            continue
        bound = F(N-s,u)
        local = tests.get(s,[])
        cuts = sorted({F(0),bound}|{F(b,t) for t,b in local if F(b,t)<bound})
        for start,end in zip(cuts,cuts[1:]):
            active = [b for t,b in local if t*end <= b]
            count = sum(all((s*k+h)%b for b in active) for k in range(Q))
            plain = sum(all(k%b for b in active) for k in range(Q))
            require(count==plain)
            if 1 not in active:
                require(F(count,Q) >= prod(1-F(1,b) for b in active))
            total += 2*(end-start)*F(count,N*s*Q)
    return total


def test_joint():
    fixtures = [
        (13,[(156,1)]),
        (17,[(15,1),(16,1)]), (17,[(30,1),(32,1)]),
        (17,[(240,1),(19,1)]), (19,[(306,1),(17,2)]),
        (25,[(23,2),(23,3),(23,6)]),
        (27,[(25,2),(25,4),(25,3)]),
        (33,[(29,2),(58,3),(29,4),(31,1)]),
        (35,[(31,2),(31,3),(31,6),(32,1)]),
        (36,[(35,2),(35,3),(35,4),(35,6)]),
        (37,[(33,2),(34,1),(17,2),(35,1)]),
    ]
    effects = changes = 0
    for N,rows in fixtures:
        m = len(rows)
        Q = lcm(*(b for a,b in rows))
        V = [Q*w for w in range(1,N-m)] + [Q*a//b for a,b in rows]
        require(len(set(V))==N-1)
        direct = exact_p_N(V,N)
        cells = geometry(N,m)
        trim = sum(y-x for s,u,v,h,x,y in cells if min(u,v)<m)
        off = repeat = F(0)
        for a,b in rows:
            o,r,n = costs(N,m,cells,a,b)
            off += o
            repeat += r
        all_price = price(N,m,rows,None)
        low, high = sorted(price(N,m,rows,f) for f in (min,max))
        require(all_price-off<=direct<=all_price+trim)
        require(all_price<=low<=high<=all_price+repeat)
        require(high-direct<=F(43*m*m,N*N))
        effects += int(all_price>direct)
        changes += int(high>all_price)
    require(effects and changes)
    print('A8-A11: actual races, all-center overestimates, assignments changing value',
          len(fixtures),effects,changes)


def test_crt():
    count = bits = 0
    for Y in (17,53,131,211):
        ps = primes(Y)
        P = prod(ps)
        for m in range(1,min(8,isqrt(Y))+1):
            for k in range(1,m+1):
                loads = [F(1)]*k
                residues = {}
                for p in ps:
                    if p<=m:
                        residues[p]=0
                        continue
                    j = loads.index(min(loads))
                    loads[j] *= F(p,p-1)
                    residues[p] = j+1
                require(max(loads)<=2*min(loads))
                N = P+sum((P//p)*pow(P//p,-1,p)*r for p,r in residues.items())%P
                require(P<=N<2*P and all((N-r)%p==0 for p,r in residues.items()))
                for D in range(1,k+1):
                    local = prod(F(p,p-1) for p in ps if (N-D)%p==0)
                    require(local>=loads[D-1])
                charge = prod(F(p,p-1)**sum((N-D)%p==0 for D in range(1,m+1)) for p in ps)
                require(charge<=prod(F(p,p-1)**(m//p+1) for p in ps))
                witness = F(N,2*(N-1))
                require(F(1,N-1)>F(1,N) and N-k-1<=N-2)
                require(all(dist_to_int(j*witness)>F(1,N) for j in range(1,2*k,2)))
                count += 1
                bits = max(bits,N.bit_length())
    print('D2-D4: exact CRT allocations and odd witnesses, largest N bits',count,bits)



def test_private():
    private = controls = links = weighted = 0
    for N,m,T in ((29,3,2),(53,4,3),(79,5,4)):
        shared = lcm(*range(N-m,N))
        for a,b in ((shared,shared+1),(shared,1),(shared*(2**180+1),2**205)):
            if gcd(a,b)!=1:
                continue
            active = [s for s in range(N-m,N) if a%s==0 and a<=4*T*b*s]
            require(F(len(active),b)<=F(1,b)+F(4*T*N*m,(N-m)**2))
            weighted += int(len(active)>1)
        for D in range(1,m+1):
            s = N-D
            costs_by_band = {}
            for u in range(D,s):
                if gcd(u,s)>1:
                    continue
                h = pow(u,-1,s)
                hi = F(h,s)
                lo = hi-F(D,N*s*u)
                for w in range(1,N):
                    if w!=s:
                        j = (lo*w)//1
                        require(j+F(1,N)<=w*lo<w*hi<=j+1-F(1,N))
                private += 1
                U = D
                while 2*U<=u:
                    U *= 2
                for a,b in ((1,2),(s,1),(s*(s+1),1),(shared,shared+1),(shared*2**150+1,2)):
                    mass = row_mass(N,a,b,lo,hi)
                    if a%s==0:
                        mass -= F(1,b)*min(hi-lo,F(b,N*a))
                    require(mass>=0)
                    key = (U,a,b)
                    costs_by_band[key] = costs_by_band.get(key,F(0))+mass
                if u+2*m*T>=s:
                    continue
                for d,t in product(range(1,m+1), range(1,T+1)):
                    a = t*(N-d)
                    first = -((-a*lo+F(1,N))//1)
                    last = (a*hi+F(1,N))//1
                    for j in range(first,last+1):
                        f = a*h-s*j
                        require(f>=0 and f*u==t*(D-d))
                        if f:
                            require(d<D and f%gcd(s,D-d)==0)
                            links += 1
                    controls += 1
            for (U,a,b),p in costs_by_band.items():
                require(p<=F(8*D,N*N*U))
    require(links>0 and weighted>0)
    print('Rigidity: private wings, small row tests, positive links, weighted repeats',
          private, controls, links, weighted)


def exact_cover(N,ts):
    # Evaluate the short interval criterion in the extension.
    m = len(ts)
    require(3*m*max(ts)<N-m)
    total = F(0)
    masked = 0
    for D,t in enumerate(ts,1):
        s = N-D
        for u in range(m+1-D,t*D):
            if gcd(u,s)>1:
                continue
            upper = F(t*D-u,t*s)
            blocked = []
            for d,b in enumerate(ts[:D-1],1):
                if b*(D-d)%u:
                    continue
                low = F(b*d-u,b*(N-d))
                high = F(b*d+u,b*(N-d))
                if low<upper:
                    blocked.append((max(F(0),low),min(upper,high)))
                    masked += 1
            start = F(0)
            for low,high in sorted(blocked):
                total += F(2,N*u)*max(F(0),low-start)
                start = max(start,high)
            total += F(2,N*u)*(upper-start)
    return total, masked


def labels(N,ts):
    V = list(range(1,N-len(ts)))+[(N-d)*t for d,t in enumerate(ts,1)]
    require(len(set(V))==N-1)
    return V


def prime_obstruction(N,ts):
    for D,t in enumerate(ts,1):
        if t<=1:
            continue
        if D==1:
            return True
        for p in primes(t*D):
            u = p
            while u<D:
                u *= p
            if u<t*D and (N-D)%p:
                return True
    return False


def test_cover():
    cases = masks = tight = forced = 0
    for N,m,T in ((21,2,3),(31,3,3),(33,3,3),(41,4,2),(43,4,3),(62,4,2)):
        for ts in product(range(1,T+1),repeat=m):
            V = labels(N,ts)
            expected,num = exact_cover(N,ts)
            direct = exact_p_N(V,N)
            require(expected==direct,N,ts,direct,expected)
            require(all(dist_to_int(F(w,N))>=F(1,N) for w in V))
            if prime_obstruction(N,ts):
                require(direct>0,N,ts)
                forced += 1
            tight += int(not direct and max(ts)>1)
            masks += num
            cases += 1
    require(tight and masks)
    print('Rigidity: full races, masking intervals, forced strict, nontrivial ties',
          cases,masks,forced,tight)


def single(N,D,t):
    # Integrate each private half-wing directly, also for t>N.
    s = N-D
    ans = F(0)
    for u in range(D,N):
        if gcd(u,s)>1:
            continue
        span = F(t*D,N*u)
        q = span//1
        r = span-q
        ok = q*F(N-2,N)+max(F(0),min(r,1-F(1,N))-F(1,N))
        ans += F(2,t*s)*ok
    return ans


def test_single():
    cases = tight = 0
    for N in (8,11,14,20,25,33):
        for D in range(1,min(N//3,5)+1):
            s = N-D
            w = next(u for u in range(D,N) if gcd(s,u)==1)
            for t in (1,2,3,5,N+3):
                ts = (1,)*(D-1)+(t,)
                V = labels(N,ts)
                p = exact_p_N(V,N)
                require(single(N,D,t)==p and (p==0)==(t*D<=w),N,D,t)
                tight += int(not p and t>1)
                cases += 1
    for N,D in ((8,2),(14,2)):
        V = labels(N,(1,)*(D-1)+(2,))
        require(exact_L(V)[0]==F(1,N) and exact_p_N(V,N)==0)
    large = 0
    for D,t in ((2,2),(3,2),(8,2),(21,2),(32,2),(2,33)):
        s = prod(primes(2*t*D))
        N = s+D
        ts = (1,)*(D-1)+(t,)
        require(all(gcd(w,s)>1 for w in range(D,t*D)))
        require(exact_cover(N,ts)[0]==0 and not prime_obstruction(N,ts))
        large = max(large,N.bit_length())
    print('Rigidity: one-hole lengths, nontrivial ties, largest primorial N bits',
          cases,tight,large)



def test_deep():
    deep = wings = units = 0
    for N in (9,13,19,24,37,56):
        for s in range(1,N):
            D = N-s
            by_row = {}
            for u in range(D,min(N,(4*D+2)//3)):
                if gcd(u,s)>1:
                    continue
                h = pow(u,-1,s) if s>1 else 1
                lo,hi = F(4*N*h-3,4*N*s), F(2*N*h-1,2*N*s)
                for w in range(1,N):
                    if w!=s:
                        j = (lo*w)//1
                        require(j+F(1,N)<=w*lo<w*hi<=j+1-F(1,N), N,s,u,w)
                wings += 1
                units += int(s==1)
                for a,b in ((s,1),(2*s,1),(s,2*s+1),(N+1,1),(2**180,3)):
                    amount = row_mass(N,a,b,lo,hi)
                    if a%s==0:
                        z = F(h,s)
                        amount -= F(1,b)*max(F(0),hi-max(lo,z-F(b,N*a)))
                    require(amount>=0)
                    by_row[a,b] = by_row.get((a,b),F(0))+amount
            require(all(p<=F(6,N*N) for p in by_row.values()))
            deep += int(s<=N//2)
    print('Rigidity: low orders, wings across all orders, unit-order wings',deep,wings,units)


def test_arbitrary():
    actual = positive = crowded = 0
    for N in (17,23,29):
        for missing in ((1,2),(1,N//2,N-1),(3,N-3),(N//3,N-3,N-2)):
            for Q in (1,2,6):
                # Integer replacements or small, overlapping nonintegral tests.
                if Q==1:
                    extras = [N+2*j for j in range(len(missing))]
                else:
                    extras = [Q*missing[0]//b for b in (2,3,6)
                              if Q%b==0 and gcd(b,missing[0])==1][:len(missing)]
                    extras += [Q*(N+j) for j in range(len(missing)-len(extras))]
                V = [Q*w for w in range(1,N) if w not in missing]+extras
                require(len(set(V))==N-1)
                direct = exact_p_N(V,N)
                estimate = F(0)
                for s in missing:
                    D = N-s
                    losses = F(0)
                    zero_only = F(0)
                    for u in range(D,min(N,(4*D+2)//3)):
                        if gcd(u,s)!=1:
                            continue
                        h = pow(u,-1,s) if s>1 else 1
                        hi = F(2*N*h-1,2*N*s)
                        lo = F(4*N*h-3,4*N*s)
                        tests = []
                        for speed in extras:
                            reduced = F(speed,Q)
                            a,b = reduced.numerator,reduced.denominator
                            losses += row_mass(N,a,b,lo,hi)
                            if a%s==0 and a<2*s*b:
                                require(b>1)
                                tests.append(b)
                                losses -= F(1,b)*max(F(0),hi-max(lo,F(h,s)-F(b,N*a)))
                        if len(tests)>=2:
                            crowded += 1
                        zero_only += (hi-lo)*F(sum(all((s*k+h)%b for b in tests)
                                                    for k in range(Q)),Q)
                    require(0<=losses<=F(6*len(missing),N*N))
                    estimate += max(F(0),zero_only-losses)
                require(estimate<=direct and direct>0,N,missing,Q)
                positive += int(estimate>0)
                actual += 1
    require(positive and crowded)
    print('Rigidity: arbitrary-deletion races, positive lower estimates, multi-test wings',
          actual,positive,crowded)


def test_spacing():
    # A prime-power test need not see a composite private denominator.
    for D,u in ((10,15),(700,1225)):
        nested = []
        for p in primes(2*D):
            v = p
            while v<D:
                v *= p
            if v<2*D:
                nested.append(p)
        s = prod(nested)
        N = D+s
        require(gcd(u,s)==1 and D<=u<2*D and 3*D<s)
        require(not prime_obstruction(N,(1,)*(D-1)+(2,)))
        lam = (F(1,2)+F(D,u))*F(1,2)
        x = (pow(u,-1,s)-lam*F(1,N))*F(1,s)
        require(dist_to_int(2*s*x)>F(1,N) and u*lam<D)
    # Minimal blocker t would be i = u/g. Every prime of g must exceed i.
    certs = 0
    for p,q in ((3,5),(5,7),(11,13),(13,23),(17,31)):
        for a,b in product(range(2,6),repeat=2):
            u = p**a*q**b
            for i,j in product(range(a+1),range(b+1)):
                g = p**i*q**j
                if 1<g<u:
                    require(min(r for r in (p,q) if g%r==0)<=u//g)
            certs += 1
    print('Rigidity: undetected composite denominators 15,1225. Two-prime certificates',certs)


def test_nested():
    Ds = []
    D = 2
    primorials = []
    for j in range(1,4):
        Ds.append(D)
        ps = primes(2*D)
        P = prod(ps)
        N = D+P
        primorials.append(P)
        require(2*D<N and all((N-d)%p==0 and (N-d)%2==0 for d,p in zip(Ds,primorials)))
        # Cover all w by prime multiples using a sieve rather than reducing N repeatedly.
        struck = set()
        for p in ps:
            struck.update(range(p,2*D,p))
        require(all(u in struck for u in range(D,2*D)))
        if j==2:
            ts = tuple(2 if d in Ds else 1 for d in range(1,D+1))
            require(exact_cover(N,ts)[0]==0)
        D = N
    print('Rigidity: nested primorial depths',Ds,'last N bits',N.bit_length())


if __name__ == '__main__':
    test_gaps()
    test_heights()
    test_joint()
    test_crt()
    test_private()
    test_deep()
    test_cover()
    test_single()
    test_arbitrary()
    test_spacing()
    test_nested()

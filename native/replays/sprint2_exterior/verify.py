"""Run from the base checkout root. Finite diagnostics and exact constant checks."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(test, data):
    if not test:
        raise ValueError(data)


def row(n, H, t):
    a, b = t.numerator, t.denominator
    return {v for v in range(1, H+1) if n*min(v*a % b, -v*a % b) < b}


def council(n, x):
    """Astra at 9n/4. Label R means the last ordinary branch."""
    H = 9*n//4
    for h in range(n+1+n%2, 2*n+1, 2):
        if gcd(h, x) > 1:
            continue
        if h > n+x:
            if 2*h-x <= H:
                continue
            j, q, speeds = "P", h, {x,h,h-x,h+x}
        elif 2*h+x <= 3*n:
            j, q, speeds = "S", h-x, {x,h,h+x,2*h,2*h+x}
        else:
            j, q, speeds = "R", h+x, {x,h,h+x,h+2*x}
        t = F(pow(-x,-1,q)*n+1,n*q) if j == "S" else F(pow(x,-1,q),q)
        yield j, h, q, t, {v for v in speeds if v <= H}


def trials(n, x):
    """Steps 5-7 at 5n/2. T is S3. B records an extra odd-hole trial, used only in the council comparison."""
    H = 5*n//2
    high = 2*x > n
    if high and (6*x > 5*n or (not x%2 and 4*x > 3*n)):
        return
    for h in range(n+1+n%2, H+1, 2):
        if gcd(h,x) > 1:
            continue
        if high:
            if h <= 3*(n-x) or h > 3*n-x or 3*n-2*x < h <= n+x:
                continue
            if 2*h <= 5*n-4*x:
                j, q, speeds = "Y", h+x, {x,h,h+x,h+2*x}
            else:
                j, q = "T", x
                speeds = {x,2*x,h} | {v for v in (h-x,h+x) if v>3*(n-x)}
        elif h > 2*n:
            continue
        elif not x%2 and h > 2*n-x:
            j, q, speeds = "E", h, {x,h,h-x,h+x}
        elif x%2 and h > n+x:
            j, q, speeds = "A", h, {x,h,h-x,h+x,2*h,2*h-x,2*h+x}
        elif x%2 and h > 2*n-2*x:
            j, q, speeds = "B", h+x, {x,h,h+x,h+2*x}
        else:
            continue
        t = F(3*n*pow(-h,-1,q)+1,3*n*q) if j == "T" else F(pow(x,-1,q),q)
        yield j, h, q, t, {v for v in speeds if v <= H}


def screen():
    oracle.verify_f_kill_mass()
    oracle.verify_g2_barrier_exact()
    oracle.verify_239_240_exact()
    check(oracle.exact_L([1,3,4,7])[0] == F(1,5), "1347")
    num = Counter()
    for V,n in list(oracle.CANONICAL_SETS.values()) + [([1,3,4,7],5)]:
        for gen,H,xs in [(council,9*n//4,range(1,n//2+1,2)), (trials,5*n//2,range(1,n+1))]:
            A = {v for v in V if v <= H}
            for x in xs:
                for j,h,q,t,speeds in gen(n,x):
                    hit = {v for v in A if n*oracle.dist_to_int(v*t) < 1}
                    check(hit == speeds & A, (n,x,j,h,hit))
                    num[gen.__name__] += 1
    print("Oracle canonical + 1347 clipped",sorted(num.items()),"F_KILL, G2, 239/240 passed")


def odd_lambda(x):
    return F(oracle.euler_phi(x)*(2-x%2), x)


def price(n, x):
    if not x%2 and 2*x <= n:
        return F(x,2*n)
    if 3*x <= n:
        return F(n-x,2*n)
    if 3*x <= 2*n:
        return F(x,n)
    return F(2*(n-x),n)


def check_rows(gen, last):
    counts = Counter()
    maxload = [0,0]
    maxindex = 0
    for n in range(3,last+1):
        astra = gen is council
        H = 9*n//4 if astra else 5*n//2
        indices = Counter()
        for x in range(1,n//2+1,2) if astra else range(1,n+1):
            if 2*x > n and (6*x > 5*n or (not x%2 and 4*x > 3*n)):
                continue
            loads = Counter()
            removed = {x,2*x} if 2*x > n else {x}
            size = 0
            for j,h,q,t,speeds in gen(n,x):
                tag = (n,x,j,h,q,t)
                check(q <= (n if j in ("S","T") else 2*n), tag)
                hit = row(n,H,t)
                check(hit == speeds, (tag,hit,speeds))
                check(min(hit-removed) > n, (tag,hit))
                indices[(j in ("S","T"),q,t)] += 1
                counts[j] += 1
                loads.update(hit-removed)
                size += 1
            for v,k in loads.items():
                cap = 2-v%2 if x%2 and 2*x<=n else 1+int(not x%2 and 2*x>n)
                check(k <= cap and (x%2 or v%2), (gen.__name__,n,x,v,k))
                maxload[v%2] = max(k,maxload[v%2])
            # At most three subintervals, each inclusion-exclusion discrepancy <= 2 sqrt(x).
            gap = n*odd_lambda(x)*(F(7,16) if astra else price(n,x))-size
            check(gap <= 0 or gap*gap <= 36*x, (n,x,gap))
        maxindex = max([maxindex] + list(indices.values()))
    check(maxindex <= (1 if gen is council else 2), "index multiplicity")
    print(gen.__name__,"n=3..",last,sorted(counts.items()),
          "max even/odd reuse",maxload,"max index multiplicity",maxindex)
    if gen is council:
        cases = {h:sorted(speeds) for j,h,q,t,speeds in gen(48,21) if h in (55,65,73)}
        check(cases == {55:[21,55,76],65:[21,65,86,107],73:[21,52,73,94]}, cases)
        print("n=48 x=21 full council rows",cases)


def auxiliary(last):
    # Step 4: even at the largest height, low third-shift gaps give bare pairs.
    pairs = reservations = multipliers = 0
    for n in range(3,last+1):
        H = 5*n//2
        for q in range(1,n//4+1):
            top = 3*(n-q)
            for v in range(max(H-q,top-q)+1,top+1):
                if gcd(q,v) == 1:
                    t = F(3*n*pow(-v,-1,q)+1,3*n*q)
                    check(row(n,H,t) == {q,2*q}, ("pair",n,q,v))
                    pairs += 1
        for w in range(n+2-n%2,H+1,2):
            count = sum(w % k == 0 and n < 2*(w//k) <= 2*n for k in range(2,5))
            check(count <= 2, ("charge",n,w))
            multipliers += 1
        # Step 14: all possible reserved speeds are excluded.
        for x in range(1,15*n//16+1):
            uses = Counter()
            for q in range(n+x+1,2*n+1):
                if not q%2 or gcd(x,q) != 1 or any(15*n < 8*r <= 16*n for r in (q+x,q-x)):
                    continue
                hits = row(n,H,F(pow(x,-1,q),q)) - {x}
                check(all(v > n and (v%2 or not 15*n < 8*v <= 16*n) for v in hits), (n,x,q,hits))
                uses.update(hits)
                reservations += 1
            check(max(uses.values(),default=0) <= 9, ("reserved",n,x))
    print("n=3..",last,"bare S3 pairs",pairs,"high even charges",multipliers,"reservation trials",reservations)


def continuous(last):
    # Step 15, delta=1/25. Enumerate every possible left endpoint of a right trap.
    checks = Counter()
    for n in range(3,last+1):
        H = 5*n//2
        for j in (0,3):
            for q in range(1,(n if j else 2*n)+1):
                for a in range(q):
                    if gcd(a,q) > 1:
                        continue
                    t = F(3*n*a+1,3*n*q) if j else F(a,q)
                    b,d = t.numerator,t.denominator
                    for v in range(1,H+1):
                        r = (-v*b) % d
                        if 10*d <= 10*n*r <= 11*d:
                            if j:
                                k = (v*b+r)//d
                                check(k*q-a*v == 1 and 0 <= 10*(3*(n-q)-v) <= 3*q, (n,q,a,v))
                            else:
                                check(5*min(abs(q-n),abs(q-2*n)) <= n, (n,q,a,v))
                            checks[j] += 1
    print("Right-trap necessary conditions n=3..",last,sorted(checks.items()))


def envelope():
    M = prod(1+F(1,p*(p-1)) for p in (3,5,7,11))*F(22,21)
    kappa = F(3,4)*M
    check(M == F(1591,1200) and kappa == F(1591,1600), M)
    check(2 == F(3200,9)*(1-kappa), kappa)
    # Endpoints of the piecewise-linear upper bounds.
    for a in (0,F(1,4)):
        check(2*a*F(1,3) <= F(3,4)*a, a)
    for a in (F(1,4),F(1,3)):
        low = F(1,3)-(F(1,2)-a)*F(1,2)-(1-3*a)*F(1,6)
        check(low == a-F(1,12) and low <= F(3,4)*a, a)
    for a in (F(1,3),F(1,2),F(2,3),F(1)):
        low = F(1,3)-max(0,F(1,2)-a)*F(1,2)
        high = (max(0,a-F(1,2))+a*F(1,2)-F(1,6))*F(1,2)
        check(low+high == F(3,4)*a, a)
    # Chain packing against an explicit path independence DP, all initial segments.
    tests = 0
    for m in range(1,513):
        for start in (0,1):
            dp = 0
            for u in range(1,m+1,2):
                prev,cur = 0,0
                y = u << start
                while y <= m:
                    prev,cur = cur,max(cur,prev+1)
                    y *= 2
                dp += cur
            bound = sum(((m>>r)+1)//2 for r in range(start,m.bit_length(),2))
            check(bound == dp, (m,start,bound,dp))
            tests += 1
    print("Euler mean upper",M,"coefficient",kappa,"chain DP checks",tests)


def stronger(last):
    # Low odd holes now also test every coprime order in the full and terminal intervals.
    total = terminal = pairs = 0
    for n in range(3,last+1):
        H = 5*n//2
        for x in range(1,n//2+1,2):
            loads = Counter()
            ends = Counter()
            for q in range(n+x+1,2*n+1):
                if gcd(q,x) > 1:
                    continue
                hit = row(n,H,F(pow(x,-1,q),q)) - {x}
                expected = {q,q+x,q-x,2*q,2*q+x,2*q-x}
                check(hit == {v for v in expected if v<=H} and min(hit)>n, (n,x,q,hit))
                loads.update(hit)
                total += 1
                if q > 2*n-x:
                    ends.update(hit)
                    terminal += 1
            check(max(loads.values(),default=0) <= 3 and max(ends.values(),default=0) <= 1, (n,x,loads,ends))
        H = 9*n//4
        for q in range(1,3*n//8+1):
            top = 3*(n-q)
            for v in range(max(H-q,top-q)+1,top+1):
                if gcd(q,v) == 1:
                    t = F(3*n*pow(-v,-1,q)+1,3*n*q)
                    check(row(n,H,t) == {q,2*q}, ("9/4 pair",n,q,v))
                    pairs += 1
    print("Low odd all/terminal orders",total,terminal,"9/4 bare pairs",pairs)


def window_tests():
    # A discrete version of G(X) with integer cutoff X. Include the gap's
    # upper endpoint in the gap, to match G(M)+G(top)-G(N0) exactly.
    count = 0
    for n in (120,240,480):
        top = 3*n//4
        for a in range(6,13):
            for b in range(6,min(8,a)+1):
                A = n*a//24
                D = max(0,n-4*A+2*(n*b//24))
                M = 2*(n*b//24)
                N0 = n-n*b//24
                def G(X):
                    baseline = sum(((X>>r)+1)//2 for r in range(1,X.bit_length(),2))
                    gains = sum((X>>(r+1)) < u <= (X>>r)
                                for u in range(1,A+1,2) if u >= D
                                for r in range(0,X.bit_length(),2))
                    return baseline+gains
                dp = 0
                for u in range(1,top+1,2):
                    prev,cur = 0,0
                    x = u
                    while x <= top:
                        allowed = (D <= x <= A) if x%2 else (x<=M or x>N0)
                        prev,cur = cur,max(cur,prev+int(allowed))
                        x *= 2
                    dp += cur
                check(dp == G(M)+G(top)-G(N0), ("window",n,a,b,dp))
                count += 1
    print("Two-window chain formula vs finite path DP",count)


def joint_mesh():
    # All lengths scaled by N. R is divisible by 12. N/R contains 4^8, so all
    # truncation endpoints and their halves at levels 0..7 divide without loss.
    R = 1200
    N = 12*R*4**8
    unit = N//R

    def gain(A,D,X):
        return sum(max(0,min(A,X//(4**k))-max(D,X//(2*4**k))) for k in range(8))

    def mass(i):
        # For (i-1)/R < alpha <= i/R.
        A = i*unit
        if i < R//4:
            return 2*A//3
        if i > R//2:
            return min(N//2,3*A//4)
        # beta < 1/4, so no high labels up to endpoints.
        value = min(A-N//12, N//12+A//2)
        for j in range(R//4,min(i,R//3)+1):
            B = j*unit
            D = max(0,N-4*A+2*(B-unit))
            bonus = gain(A,D,2*B)+gain(A,D,3*N//4)-gain(A,D,N-B)
            check(bonus%2 == 0, (i,j,bonus))
            value = max(value,B-N//12+bonus//2+N//4**8)
        return value

    head = [(1,1,1)]
    for p in (3,5,7):
        head = ([(r,q,m*(p-1)) for r,q,m in head] +
                [(r*p,q*(p-1),m) for r,q,m in head])
    check(sum(m for r,q,m in head) == 105, "head mass")
    check(sum(m*F(r,105*q) for r,q,m in head) == F(301,240), "head moment")
    check(max(F(r,10*q) for r,q,m in head) < F(1,4), "small argument")
    check(F(2,3)*F(301,240) < F(24,25) and F(3,4) < F(24,25), "two tails")
    bounds = [0]
    for i in range(1,max((800*r+q-1)//q for r,q,m in head)+1):
        bounds.append(max(bounds[-1],mass(i)))
    worst = (0,0)
    for i in range(121,801):
        value = sum(m*bounds[(i*r+q-1)//q] for r,q,m in head)
        ratio = F(value,105*(i-1)*unit)
        check(ratio < F(24,25), ("joint",i,ratio))
        worst = max(worst,(ratio,i))
    primes = [p for p in range(3,402,2) if all(p%d for d in range(3,p,2))]
    full = prod(1+F(1,p*(p-1)) for p in primes)*F(401,400)
    check(full < F(13,10), "full moment")
    k = F(24,25)*F(13,10)*F(240,301)
    check(k == F(7488,7525) and (1-k)*F(7525,37) == 1, k)
    check(worst == (F(108514327,114114560),399), worst)
    print("Joint 3,5,7 normalized ratio upper",worst[0],"at i",worst[1],"final coefficient",k)


def council_mesh():
    """Independent diagnostic of council/astra.md, not used for the theorem."""
    primes = [p for p in range(3,2001,2) if all(p%d for d in range(3,p,2))]
    masses = Counter({1000:1})
    for p in primes:
        if p > 199:
            break
        previous,masses = masses,Counter()
        for k,mass in previous.items():
            masses[k] += (p-1)*mass
            masses[k*(p-1)//p] += mass
    Q = prod(p for p in primes if p <= 199)
    check(sum(masses.values()) == Q and len(masses) == 808, "bucket mass")
    tau = (F(1,2000)+sum(F(1,p*p) for p in primes if p>199))*F(25,6)
    check(tau < F(1,200), "tail")

    def mu(a):
        if a < F(1,8):
            return 0
        if a <= F(7,52):
            return 7*a-F(7,8)
        return min(F(1,6),F(2,3)*a)
    vals = []
    for i in range(21,335):
        e = F(i,1000)
        ev = min(F(1,6),tau+sum(m*mu(F(i*50,47*k)) for k,m in masses.items())*F(1,Q))
        od = min(F(1,4),tau+sum(m for k,m in masses.items() if 47*7*k<=16*50*i)*F(1,4*Q))
        vals.append((ev+od-e,i))
    gap,index = max(vals)
    check(index == 127 and -122536 < gap*10**8 < -122535, (index,gap))
    check(gap+F(1,1000) < -F(1,5000), "mesh")
    print("Council 808 buckets, i=21..334, max at",index,"raw gap floor x10^8",gap*10**8//1)


def misses(n, V):
    H = 9*n//4
    return tuple([(q,a) for q in range(1,(n if j else 2*n)+1) for a in range(q)
                  if gcd(a,q)==1 and not V & row(n,H,F(j*n*a+1,j*n*q) if j else F(a,q))]
                 for j in (0,1,3))


def controls():
    for n,V,s1,L,U in [
        (12,{1,3,4,7,9,10,12,13,16,19,22,23},[],F(3,32),set()),
        (16,{2,3,5,8,9,11,12,14,15,17,20,23,26,29,31,32},[(11,3),(13,2)],F(3,37),set()),
        (22,{1,4,5,6,7,16,25,29}|set(range(34,48)),[],F(4,75),set(range(9,16)))]:
        check(len(V) == n and oracle.exact_L(V)[0] == L, n)
        check({q for q in range(1,n+1) if V.isdisjoint({q,2*q})} == U, n)
        check(misses(n,V) == ([],s1,[]), n)
        print("Size",n,"S1 misses (q,a)",s1,"U size",len(U),"exact L",L)
    for m in range(1,21):
        n = 3*m
        V = set(range(1,m))|set(range(4*m+1,6*m+1))
        p,s1,s3 = misses(n,V)
        check(len(V)==n-1 and not p and not s1 and s3, ("3m",m))
    for m in range(1,7):
        n = 12*m
        V = {v for v in range(1,2*n+1) if (v%2 and 3*v>2*n) or (not v%2 and n<2*v<=2*n)}
        check(len(V)==11*m and not misses(n,V)[0], ("plain",m))
        V = {v for v in range(1,2*n+1) if n<2*v and (v%2 or v<=n)}
        p,s1,s3 = misses(n,V)
        check(len(V)==n and not p and not s1 and s3, ("first",m))
        p,s1,s3 = misses(n,V-{n})
        check(0 < len(p)+len(s1) <= 9*n and s3, ("deletion",m))
    print("3m control m=1..20 and two zero-W families n=12m, m=1..6 passed")


if __name__ == "__main__":
    screen()
    check_rows(council,72)
    check_rows(trials,72)
    auxiliary(72)
    stronger(72)
    window_tests()
    joint_mesh()
    continuous(36)
    envelope()
    controls()
    council_mesh()

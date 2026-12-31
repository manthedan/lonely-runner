"""Exact finite checks for sprint10_transfer: the sprint review script (round4/probe/verify.py).
Its factorial-scale lines belong to the sprint's sparse examples, which are not packaged."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from oracle import exact_p_N, euler_phi


def check(truth, *detail):
    if not truth:
        raise ArithmeticError(detail)


def endpoints(n, grid, rows):
    """Sweep raw endpoints on an integer clock, maintain reference counts per center."""
    ticks = n*lcm(*grid, *rows)
    events = []
    for subset, flagged in ((grid, True), (rows, False)):
        for v in subset:
            step = ticks//(v*n)
            for a in range(v+1):
                key = -1 if flagged else a*n*step
                events.append((max(0, (a*n-1)*step), key, 1))
                events.append((min(ticks, (a*n+1)*step), key, -1))
    last = 0
    active = {-1: 0}
    total = [0]*8
    for pos, key, change in sorted(events):
        if pos > last:
            x = len(active)-1
            clear = active[-1] == 0
            raw = sum(active.values())-active[-1]
            marks = [clear, x >= 2, clear and x >= 2, clear and x > 0,
                     clear*x, clear*x*(x-1), clear*raw*(raw-1), x*(x-1)]
            for idx, good in enumerate(marks):
                total[idx] += good*(pos-last)
        active[key] = active.get(key, 0)+change
        check(active[key] >= 0, pos, key, change)
        if key >= 0 and not active[key]:
            del active[key]
        last = pos
    check(active == {-1: 0} and last == ticks)
    u, dg, du, hu, xu, fu, yu, fg = [F(a, ticks) for a in total]
    check(u == exact_p_N(grid, n))
    check(0 <= du <= dg and 2*du <= fu <= yu and hu <= xu)
    return u, dg, du, hu, xu, fu, yu, fg


def racing_controls():
    for n in (6, 8, 10, 12, 24, 36):
        m = n//2
        grid = list(range(1, m+1))
        ladder = list(range(m+1, n))
        u, dg, du, hu, xu, fu, yu, fg = endpoints(n, grid, ladder)
        check(hu == u and xu == hu+du and fu == yu == 2*du, n)
        check(exact_p_N(grid+ladder, n) == 0)
        check(min(min(v, n-v) for v in grid+ladder) == 1)
        if n <= 10:
            for step in (n*lcm(*grid), n**4):
                scale = [step*v for v in range(1, m)]
                u, dg, du, hu, xu, fu, yu, fg = endpoints(n, grid, scale)
                check(dg == du == fu == fg == 0 and 0 < hu == xu < u and yu > 0)
                # Raw pair expectation by common centers, as in the earlier gln review.
                y = F(4, n)*sum(F(gcd(i,j), j) for i,j in combinations(range(1,m), 2))
                mass = F(2,n)*sum(F(euler_phi(q), q) for q in range(1,m))
                if step == n*lcm(*grid):
                    check(yu == u*y and hu == u*mass)
                else:
                    err = F(1+sum(euler_phi(q) for q in grid), step)
                    check(abs(yu-u*y) <= err*y and abs(hu-u*mass) <= err*mass)
    print("Ladder controls 6, scaled controls 6 (both scale choices)")


def odd_bands():
    cases = 0
    witnesses = 0
    for n in (24, 36, 48, 60, 84, 120):
        band = [r for r in range(n,2*n) if r%2 and 4*n < 3*r and 2*r < 3*n]
        for m in (n//2, n-1-len(band)):
            grid = list(range(1,m+1))
            u,dg,du,hu,xu,fu,yu,fg = endpoints(n, grid, band)
            check(dg > 0 and du == fu == 0 and 0 < hu == xu < u)
            check(u-hu == exact_p_N(grid+band,n))
            check(all(v%(n-1) for v in grid+band))
            if m > n//2:
                check(len(grid+band) == n-1)
                for r in band:
                    for q in range(1,r):
                        if gcd(q,r) != 1 or not n < 36*(q-r+n) < 2*n:
                            continue
                        j = pow(q, -1, r)
                        # Check every grid inequality on the entire z interval.
                        for k in grid:
                            rem = j*k%r
                            check(20*n*rem+19*k > 20*r and n*(r-rem)-k > r)
                        witnesses += 1
            if n == 120:
                print("Odd band", n, "m", m, "D global, U single, U double", dg, hu, du)
            cases += 1
    check(witnesses > 0)
    print("Odd bands", cases, "including 6 full races, inverse windows", witnesses)


def divisor_fillers():
    trials = 0
    for n in (24,36,60,84,120,140,180,240,360,480,720):
        m = n//2
        rows = [r for r in range(n,2*n) if r%2 and 4*n < 3*r and 2*r < 3*n]
        p = next(d for d in range(2,n) if (n-1)%d == 0)
        primes = []
        ds = [1]
        for a in range(2,100):
            if a == p or euler_phi(a) < a-1:
                continue
            primes.append(a)
            ds += [a*d for d in ds]
            if len(ds) >= n:
                break
        check(n <= len(set(ds)) < 2*n)
        check(sum(F(euler_phi(d),d) for d in ds) == prod(2-F(1,a) for a in primes))
        filled = list(range(1,m+1))+rows+[(3*n-2)*d for d in ds[:n-1-m-len(rows)]]
        check(len(filled) == len(set(filled)) == n-1 and all(v%(n-1) for v in filled))
        trials += 1
    print("Squarefree padding identities and strict witnesses", trials)


def both_on_grid(n, grid, v, w):
    return (exact_p_N(grid,n)+exact_p_N(grid+[v,w],n)
            -exact_p_N(grid+[v],n)-exact_p_N(grid+[w],n))


def determinant_count(n,m,r,w):
    """Independent of the pool residues and of equations (3)-(4) in Probes.

    Given j=h/w mod r, loop over possible grid residues k, solve jq=k mod r.
    Count only noncommon centers and reflect once.
    """
    check(r>w>m and gcd(r,w)==1 and (r+w-1)//n < w)
    inv = pow(w, -1, r)
    total = joint = units = elected = F(0)
    count = 0
    for h in range(1,(r+w-1)//n+1):
        j = h*inv%r
        left = max(-1,F(-r-n*h,w))
        right = min(1,F(r-n*h,w))
        check(left < right)
        d = gcd(j,r)
        mod = r//d
        inv_j = pow(j//d,-1,mod)
        blocked = []
        bound = (r+m)//(n*d)
        for k0 in range(-bound,bound+1):
            k = d*k0
            first = k0*inv_j%mod or mod
            for q in range(first,m+1,mod):
                check((q*j-k)%r == 0)
                a = max(left, F(-r-n*k,q))
                b = min(right, F(r-n*k,q))
                if a < b:
                    blocked.append((a,b))
                    count += 1
        remain = F(0)
        cursor = left
        for a,b in sorted(blocked):
            remain += max(0,a-cursor)
            cursor = max(cursor,b)
        remain += right-cursor
        check(0 <= remain <= right-left)
        total += right-left
        joint += remain
        if gcd(r*w,h) == 1:
            units += remain
        if mod > m and w//gcd(h,w)>m:
            elected += right-left
        else:
            check(remain == 0)
    factor = F(n,2*r)
    check(0 <= units <= joint <= elected <= total and factor*total <= 1)
    return tuple(factor*s for s in (total,joint,units,elected)),count


def probes():
    small = 0
    for n in (17,24,37,64):
        for m in (n//4,n//3,n//2):
            grid = list(range(1,m+1))
            for w,r in ((n+1,2*n+1),(2*n+1,3*n+1),(3*n+2,11*n+7)):
                if gcd(w,r) != 1:
                    continue
                (glob,joint,unit,full),count = determinant_count(n,m,r,w)
                check(joint == F(n*n,4)*both_on_grid(n,grid,w,r),n,m,w,r)
                check(glob == F(n*n,4)*endpoints(n,grid,[w,r])[1])
                small += 1
    print("Independent congruence vs oracle and endpoint sweeps",small)
    for w,r in combinations((211,241,271),2):
        (glob,joint,unit,full),count = determinant_count(140,70,r,w)
        check(joint == unit == 0 and glob == full > 0)
        check(both_on_grid(140,list(range(1,71)),w,r) == 0)
        print("Zero",w,r,"global",glob,"joint",joint)
    for T,B,a,expected in ((4,7,3,(980769,346153,115384)),(8,11,3,(994047,488095,309523)),
                           (16,23,5,(998611,491666,380555)),(8,31,3,(997950,602459,377049)),
                           (4,139,7,(999097,611913,518050))):
        H = T*(B+a-1)+2
        n = factorial(H)
        r,w = (T*(2*x-1)*(n//2)+x for x in (B,a))
        check(r%(n-1) and w%(n-1))
        vals, count = determinant_count(n,n//2,r,w)
        floors = tuple(10**6*x//1 for x in vals)
        check(floors[:3] == expected and vals[0] == vals[3],H,floors)
        print("N =",H,"factorial, global joint unit and elected global floors per million",floors)


def marginal():
    trials = untrimmed = 0
    for n in (8,13,20,39,56):
        for m in sorted({n//4,n//3,n//2}):
            grid = list(range(1,m+1))
            safe = exact_p_N(grid,n)
            for v in (n+1,2*n,2*n+1,3*n+2,5*n-1,7*n+1,210,223):
                if v <= m:
                    continue
                # Reconstruct from primitive q-grid centers, including h=0.
                mass = F(0)
                coarse = 0
                for q in grid:
                    e = gcd(q,v)
                    qe = q//e
                    lifts = euler_phi(q)//euler_phi(qe)
                    bound = (v+q-1)//(n*e)
                    for b in range(-bound,bound+1):
                        if gcd(b,qe) != 1:
                            continue
                        h = e*b
                        lo = max(-1,F(-v-n*h,q))
                        hi = min(1,F(v-n*h,q))
                        check(hi > lo)
                        mass += lifts*(hi-lo)
                        untrimmed += int(h == 0)
                    coarse += sum(1 for h in range(1,v//n+1) if gcd(h,q)==1)
                blocked = mass*F(1,2*v)
                seen = (safe-exact_p_N(grid+[v],n))*F(n,2)
                check(seen+blocked == 1,n,m,v,blocked,seen)
                eps = sum((F(1,d) for d in range(2,v+1)
                           if v%d == 0 and euler_phi(d) == d-1), F(0))
                check(abs(blocked-F(2*coarse,v)) <= 3*eps+F(2*m,v))
                trials += 1
    print("Marginal primitive-row tests",trials,"including coincident rows",untrimmed)


def translated():
    congruences = windows = positive = oracle_cases = 0
    for n,m,ell in ((28,9,4),(30,15,6),(48,36,5),(64,56,3)):
        top = min(2,F(n-ell,m))
        z0,z1 = 1+F(top-1,4),1+F(3*(top-1),4)
        check(1 < z0 < z1 < 2 and m*z1+ell < n)
        for A,B in ((1,5),(7,8),(61,6),(307,1),(320,7),(5,31)):
            for i in (0,1,4):
                T = A+i*B
                f = gcd(T,ell)
                modulus = ell*B
                # Enumerate the image directly, with multiplicities.
                image = {}
                for a in range(modulus):
                    if gcd(a,ell) == 1:
                        image.setdefault(-T*a%modulus,[]).append(a)
                for b0 in range(modulus):
                    lifts = image.get(b0,[])
                    check(bool(lifts) == (gcd(b0,ell) == f))
                    if lifts:
                        check(len(lifts)*euler_phi(ell//f) == euler_phi(ell))
                    congruences += 1
                measured = F(0)
                for b in range(1,(2*T+modulus)//n+1):
                    low = max(z0,F(n*b-modulus,T))
                    high = min(z1,F(n*b+modulus,T+modulus))
                    if low >= high:
                        continue
                    for a in image.get(b%modulus,[]):
                        z = F(low+high,2)
                        u = F(n*a+z,n*modulus)
                        err = n*(T*u-round(T*u))
                        check(-1 < err < 0 < err+z < 1)
                        check(n*((T+modulus)*u-round((T+modulus)*u)) == err+z)
                        check(all(n*abs(q*B*u-round(q*B*u)) > 1 for q in range(1,m+1)))
                        measured += F(high-low,n*modulus)
                        windows += 1
                if measured:
                    positive += 1
                check(measured <= F(4,n*n))
                if i == 1 and B <= 6:
                    g = [B*k for k in range(1,m+1)]
                    check(2*measured <= both_on_grid(n,g,T,T+modulus))
                    oracle_cases += 1
    check(windows > 0 and positive > 0)
    print("Translated congruences",congruences,"nonempty lifts",windows,
          "positive pairs",positive,"oracle comparisons",oracle_cases)


def rational_brackets():
    k = 256
    def bounds(s):
        lo = sum(F(1,i**s) for i in range(1,k+1))
        return (lo+F(1,(s-1)*(k+1)**(s-1)),lo+F(1,(s-1)*k**(s-1)))
    a,b = bounds(2)
    c,d = bounds(3)
    low_p,high_p = 1-F(1,a),1-F(1,b)
    low_w,high_w = 1-F(b,4*c),1-F(a,4*d)
    check(F(392,1000) < low_p < high_p < F(393,1000))
    check(F(657,1000) < low_w < high_w < F(659,1000))
    print("Half-grid p and upper endpoint per 1000 in (392,393) and (657,659)")


def blocks(n,P,prime_factors):
    p0 = next(d for d in range(2,n) if (n-1)%d == 0)
    check(P == prod(prime_factors) and P%p0)
    ds = [i for i in range(1,P+1) if P%i == 0]
    width = len(ds)
    bases = [1+P*i for i in range(n,3*n) if (1+P*i)%p0]
    check(len(bases) >= n and width == 2**len(prime_factors))
    bases = bases[:(n+width-1)//width]
    Frows = [b*d for b in bases for d in ds]
    check(n <= len(Frows) == len(set(Frows)) < 2*n)
    check(all(n*P < v <= 3*n*P*P and v%(n-1) for v in Frows))
    check(all(gcd(d*b,P) == d for d in ds for b in bases))
    pair_sum = F(0)
    lifts = 0
    for v,w in combinations(Frows,2):
        e = gcd(v,w)
        d = gcd(e,P)
        check(gcd(v//e,d) == 1 and gcd(w//e,d) == 1)
        pair_sum += 2*F(euler_phi(d),d)
        if d > 1:
            # For each determinant the j-values sweep all residues modulo d equally.
            for a0 in (0,1,5):
                eligible = sum(gcd(a0+k*(v//e),d) == 1 for k in range(e))
                check(d*eligible == e*euler_phi(d))
                lifts += 1
    diagonal = len(bases)*sum(F(euler_phi(d),d) for d in ds)
    check(pair_sum+diagonal == len(bases)**2*prod(4-F(1,p) for p in prime_factors))
    eps = prod(1-F(1,4*p) for p in prime_factors)
    check(diagonal <= 2*n*eps and pair_sum <= 4*n*n*eps)
    return Frows, diagonal, pair_sum, lifts


def multiple_blocks():
    count = lifts = 0
    for P,prime_factors in ((6,(2,3)),(10,(2,5)),(15,(3,5)),(30,(2,3,5))):
        for n in (12,14):
            rows,diag,pairs,tests = blocks(n,P,prime_factors)
            # The single grid label is irrelevant to the last component.
            fg = endpoints(n,[1],rows)[-1]
            check(0 < fg <= F(4*pairs,n*n))
            count += 1
            lifts += tests
    print("Multiple blocks",count,"whole-list sweeps, lift fraction identities",lifts)


if __name__ == "__main__":
    racing_controls()
    odd_bands()
    divisor_fillers()
    probes()
    marginal()
    translated()
    rational_brackets()
    multiple_blocks()
    print('Established: the odd band of Step 9 has zero double length on U and positive double length globally (N=120, both m),')
    print('its padded full races clear strictly, the translated congruences of Step 6 have the stated lifts, and the ladder controls.')
    print('Not established: the transfer (T) itself, which is asymptotic and rests on the imported repo theorems.')

"""Exact finite controls for the sweep, division completion and split examples."""
try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    import os
    import sys
    from pathlib import Path
    sys.path.insert(0, os.path.relpath(Path(__file__).parents[2]))
    import oracle

from fractions import Fraction as F
from itertools import combinations, product


def check(ok, *info):
    if not ok:
        raise ValueError(info)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def powers(d):
    out = []
    p = 2
    while d > 1:
        r = 1
        while d % p == 0:
            r *= p
            d //= p
        if r > 1:
            out.append(r)
        p += 1
    return out


def centers(speeds):
    return {F(j, v) for v in speeds for j in range(v)}


def completion(speeds, d):
    return set.intersection(*(centers([v*(d//a) for v in speeds])
                              for a in powers(d) or [1]))


def flags(speeds, d):
    # Pull back over d ordinary periods, then compress into one period.
    for x in centers([d*v for v in speeds]):
        ns = [int(x*d*v) for v in speeds if (x*d*v).denominator == 1]
        yield x, ns


def valuation(n, p):
    # Zero numerators are divisible at every level.
    if n == 0:
        return None
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def projection_tests():
    primes = (2, 3, 5)
    for speeds in ((2, 3), (4, 6, 9), (5, 6, 10, 15)):
        for D in (1, 2, 6, 12):
            for d in (2, 3, 5, 6):
                projected = {}
                direct = {}
                for x, ns in flags(speeds, D*d):
                    # Y_D on d periods, then project by d.
                    y = x*d
                    marks = tuple(None if 0 in ns else
                                  max(valuation(n, p) for n in ns) - valuation(D, p)
                                  for p in primes)
                    if all(v is None or v >= valuation(d, p)
                           for p, v in zip(primes, marks)):
                        projected[y*F(1, d)] = tuple(
                            None if v is None else v - valuation(d, p)
                            for p, v in zip(primes, marks))
                # Independently build Y_{Dd} from the prime-power intersections.
                for x in completion(speeds, D*d):
                    nums = [int(x*D*d*v) for v in speeds if (x*D*d*v).denominator == 1]
                    direct[x] = tuple(None if not x else
                                      max(valuation(n, p) for n in nums) - valuation(D*d, p)
                                      for p in primes)
                check(projected == direct, speeds, D, d)
    print("Position and valuation projections passed")


def screens():
    # Four obstruction checks are finite controls only.
    check(oracle.verify_f_kill_mass() and oracle.verify_239_240_exact())
    check(oracle.verify_g2_barrier_exact() and oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for v, n in oracle.CANONICAL_SETS.values():
        check(0 <= oracle.exact_p_N(v, n) <= 1 and 1 <= oracle.exact_k_eff(v) <= n)
    # EX_W32A_SHEAR is excluded from the sparse conditional products.
    for n in (5, 10, 15):
        chart = [n*i for i in range(1, 2*n//5+1)]
        block = [n*n+1+n*i for i in range(1, 3*n//5+1)]
        check(0 < 2*oracle.exact_p_N(chart+block, n)
              < oracle.exact_p_N(chart, n)*oracle.exact_p_N(block, n))
        check(block[-1]-block[0] == (len(block)-1)*n)
    # EX_W76E_GATE_JOINING violates the joint action despite its factorial data.
    coeff = []
    for d in (1, 2):
        private = [(j, n) for j, n in product(range(1, 37), range(36))
                   if {i for i in (1, 2, 3) if j <= 12*i and n % i == 0}
                   == {1, 2, 3}-{d}]
        r = sum(12*d < j <= 18*d and n % (6*d) == 0 for j, n in private)
        coeff.append(F(r, 10**7*len(private)))
    check(coeff == [F(1, 20000000), 0])
    # EX_W79D_TWO_GATES. Only first vertical multiples fit the unit gate.
    check(F(5, 4) > 1 and 1 < 2*F(4, 5) and gcd(2, 6) != 1)
    check(6*2 % 6 == 0 and 6*F(4, 5) < 6)
    # EX_W79D_CUBE slice. Price obtained independently from mixed and pure centers.
    speeds = (5673, 5734, 5781)
    base = centers(speeds)
    extra = completion(speeds, 6)-base
    check(F(len(extra), 6) >= F(106, 3))
    check(completion(speeds, 12) == base | extra)
    check(completion(speeds, 18) == base | extra)
    print("Oracle and four obstruction screens passed, cube extra centers", len(extra))


def divisor_prices():
    tests = 0
    for size in range(1, 4):
        for speeds in combinations(range(1, 9), size):
            levels = (1, 2, 3, 4, 5, 6, 10, 12, 15, 18, 24, 30)
            sets = {d: completion(speeds, d) for d in levels}
            for d, sites in sets.items():
                rows = list(flags(speeds, d))
                direct = {x for x, ns in rows if all(any(n % r == 0 for n in ns)
                                                       for r in powers(d))}
                exact = {x for x, ns in rows if any(n % d == 0 for n in ns)}
                check(direct == sites and exact == sets[1])
                for t in levels:
                    if d % t == 0:
                        check(sets[t] <= sites)
                if len(powers(d)) == 2:
                    a, b = powers(d)
                    split = sum(any(n % a == 0 for n in ns) and any(n % b == 0 for n in ns)
                                and all(n % d for n in ns) for _, ns in rows)
                    check(len(sites) == len(sets[1])+split)
                    check(split == (a+b-1)*len(sets[1])-len(centers([i*v for i in (a,b)
                                                                     for v in speeds])))
                tests += 1
    # Pair templates. A bad edge has weighted price comparable to its reciprocal prime.
    for p, q in ((2, 3), (5, 7), (11, 13), (17, 19), (29, 31), (41, 43)):
        base = len(centers((p, q)))
        check(base == p+q-1 and len(completion((p, q), p*q)) == p*q)
        check((p-1)*(q-1)*F(1, 2*p**3) >= F(1, 8*p))
        check(oracle.exact_k_eff((p, q)) == 2-F(1, q))
    # Inclusion-exclusion at the good primes, and the independent shell weights.
    for k in (1, 2, 3, 4, 6, 9, 12):
        val = F(1, k)-F(1, 2*k)-F(1, 3*k)+F(1, 6*k)
        check(val == F(1, 3*k))
    for t in range(1, 10):
        s = sum(F(1, 2**i*3**j) for i,j in product(range(t), repeat=2))
        check(s == 3*(1-F(1, 2**t))*(1-F(1, 3**t)))
    print(tests, "completion and scaling tests passed")


def decoration():
    # On a in (pq)^(-1)K, write n=pqa mod pqD. Each residue class has mass 1/D.
    tests = 0
    for p, q in ((2, 3), (5, 7), (11, 13)):
        for d in (1, 2, 3, 4, 6, 9, 12, p*q, 2*p*q):
            letters = ordinary = separate = both = 0
            req = powers(d)
            for n in range(p*q*d):
                ns = [n//r for r in (p,q) if n % r == 0]
                if not ns:
                    continue
                letters += len(ns)
                ordinary += 1
                separate += all(any(a % b == 0 for a in ns) for b in req)
                both += any(a % d == 0 for a in ns)
            check(letters == d*(p+q) and ordinary == d*(p+q-1))
            check(both == p+q-1 and separate == (p*q if d % (p*q)==0 else both))
            tests += 1
    for j in range(100,200):
        m = F(j,100)
        s = (1-m*F(1,2))*F(1,7)
        check(0 < s and m+8*s < m+10*s < m+12*s < 2)
        check(F(1,3)+(2-m-8*s)**2 > F(1,3))
    print(tests, "adelic decoration cylinders and 100 conditional budget checks passed")


def chain_tests():
    # All possible intervals of sample indices. Actual witnesses can repeat intervals.
    total = 0
    for k in range(1, 6):
        spans = [(a,b) for a in range(k+1) for b in range(a, k+1)]
        for r in range(1, min(k+1,4)+1):
            for word in combinations(spans, r):
                if not all(any(a <= i <= b for a,b in word) for i in range(k+1)):
                    continue
                common = sum(a == 0 and b == k for a,b in word)
                cost = common
                for i in range(1, k+1):
                    dep = sum(a == 0 and b == i-1 for a,b in word)
                    arr = sum(0 < a <= i <= b for a,b in word)
                    cost += dep*arr
                check(cost >= 1, k, word)
                total += 1
    # Arbitrary partial hits. Shift to the first success, then telescope.
    meshes = 0
    for n in range(1, 10):
        for bins in ((1,)*n, tuple(range(n, 0, -1)), (4,)+(1,)*(n-1)):
            b = [F(sum(bins[:i]), sum(bins)) for i in range(n+1)]
            for mask in range(1, 1 << n):
                hits = [i+1 for i in range(n) if (mask >> i) & 1]
                mass = sum(b[i]-b[i-1] for i in hits)
                shifted = [b[i-hits[0]] for i in hits]
                increments = [v-u for u,v in zip(shifted, shifted[1:]+[F(1)])]
                gain = sum((v-u)*(1-v) for u,v in zip(shifted, shifted[1:]+[F(1)]))
                check(2*gain == 1-sum(x*x for x in increments))
                check(sum(x*x for x in increments) <= (1-mass)**2 + 2*b[1])
                meshes += 1
    print(total, "interval covers and", meshes, "weighted miss patterns passed")


def consequences():
    for size in range(1, 5):
        for row in product(range(11), repeat=size):
            c = F(sum(row), 40)
            if not F(1, 4) <= c < F(1, 2):
                continue
            P = F(1)
            for j in row:
                P *= 1-F(j, 20)
            check(P >= F(3, 4)-c)
    for z in range(1, 501):
        e = F(z, 1000)
        u = min(F(1), e*(1+e)*F(1, 1-e))
        check(2*u-u*u >= 2*e and (2*u-u*u == 2*e) == (z == 500))
    zeta = sum(F(1, j*j) for j in range(1, 101))
    for c, f in ((F(7, 20), F(31, 30)), (F(31, 75), F(16, 15))):
        check((f*F(1, zeta))**2 < 4*c-1)
    for n in (300, 600, 1200):
        two = [j for j in range(1,n+1) if gcd(j,6)==1 or (j%6==0 and 10*j<=n)]
        unit = [j for j in range(1,n+1) if 5*j<=n or gcd(j,30)==1]
        for v in (two,unit):
            check((2*oracle.exact_k_eff(v)*F(1,n))**2 < 4*F(len(v),n)-1)
    print("Light-chart, speed order, two-gate and unit-row exclusions passed")


def duty():
    # Horizontal step 1/M. Check all exceptional columns and per-residue duty.
    for M in (6, 30, 210):
        units = [l for l in range(1,M+1) if gcd(l,M)==1]
        check(len(units)==oracle.euler_phi(M))
        for l in range(M+1):
            check(not any(5*i+1 <= 5*l <= 5*i+2 for i in range(M)))
        for d in range(1,9):
            for r in range(d):
                # On one period of the shear phase the intervals have width 2d.
                length = sum(max(0, min(M*d, M*k+d)-max(0, M*k-d))
                             for k in range(-d,2*d+1) if k%d==r)
                check(length == 2*d)
        check(F(2*len(units),M) == sum(F(2,M) for _ in units))
    print("Finite sweep duties passed")


if __name__ == "__main__":
    projection_tests()
    screens()
    divisor_prices()
    decoration()
    chain_tests()
    consequences()
    duty()

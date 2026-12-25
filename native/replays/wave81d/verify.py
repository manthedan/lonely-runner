"""Exact arithmetic and finite regressions for Wave 81D."""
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


def check(ok, *context):
    if not ok:
        raise ValueError(context)


def prod(xs):
    result = 1
    for x in xs:
        result *= x
    return result


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def primes(n):
    return [k for k in range(2, n+1) if all(k % i for i in range(2, k))]


def controls():
    check(oracle.verify_g2_barrier_exact() and oracle.verify_f_kill_mass())
    check(oracle.verify_239_240_exact() and oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5))
    for speeds, n in oracle.CANONICAL_SETS.values():
        check(0 < oracle.exact_k_eff(speeds) <= len(speeds))
        if sum(speeds) < 10000:
            check(1-oracle.exact_p_N(speeds, n) <= F(2, n)*oracle.exact_k_eff(speeds))
    print("Oracle controls passed")


def gap_energy(weights, cuts):
    charge = part = 0
    for i, wt in enumerate(weights, 1):
        part += wt
        if i in cuts:
            charge += part**2
            part = 0
    return charge + part**2


def sweeps():
    tests = 0
    for n in range(2, 9):
        weights = tuple(range(n, 0, -1))
        for record in product(range(3), repeat=n-1):
            base = {i for i, k in enumerate(record, 1) if k}
            keep = {i for i, k in enumerate(record, 1) if k == 2}
            change = gap_energy(weights, keep) - gap_energy(weights, base)
            witness = 0
            for i in range(n):
                for j in range(i+1, n):
                    inside = base.intersection(range(i+1, j+1))
                    if inside and min(inside) not in keep:
                        witness += 2*weights[i]*weights[j]
            check(change <= witness)
            tests += 1
    # Finite cells for the prescribed Farey kernel on [2,4]. Shift by
    # delta*u at four sweep times on the shortened interval [2,4-delta].
    for n, x, delta in product(range(1, 13), (F(1, 31), F(1, 5), F(3, 4), F(5, 2)),
                               (F(1, 2), F(1, 7), F(1, 53))):
        limit = (4*x+delta)*n
        high = limit.numerator//limit.denominator
        ks = [k for k in range(-high, high+1) if k and gcd(k, n) == 1]
        def area(k, shift, width):
            left = max(2+shift, F(F(k, n)-delta, x))
            right = min(2+shift+width, F(F(k, n)+delta, x))
            return max(0, right-left)
        full = sum(area(k, 0, 2) for k in ks)
        check(full <= len(ks)*min(2, F(2*delta, x)) and full <= 20*n*delta)
        for j in range(1, 5):
            check(sum(area(k, delta*F(j, 4), 2-delta) for k in ks) <= full)
        if all(abs(z*x-F(k, n)) > delta for z in (2, 4) for k in ks):
            check(full == F(2*delta, x)*sum(2*x < F(k, n) < 4*x for k in ks))
        tests += 1
    # Even R and odd V give precisely one parity class per candidate cell.
    for modulus in (6, 10, 30, 210):
        for v in range(1, modulus, 2):
            for j in range(1, 8):
                check({(u-j*v) % modulus for u in range(0, modulus, 2)}
                      == set(range(j % 2, modulus, 2)))
    # Binary runs. Cost at a uniform prefix, then a nonuniform decreasing vector.
    for n in range(4, 15):
        for tail in product(range(2), repeat=n-3):
            bits = (0, 0, 0)+tail
            for weights in [(1,)*n, tuple(range(n, 0, -1))]:
                pieces = [0]
                for b, wt in zip(bits, weights):
                    if b:
                        pieces[-1] += wt
                    else:
                        pieces.append(0)
                # Keep first even-indexed cell per run. Extra even indices
                # charge the preceding odd index with at least as much mass.
                primary = sum(w**2 for w in weights[3::2])
                extra = 2*sum(b*w for b, w in zip(bits[4::2], weights[4::2]))
                rem = sum(x*x for x in pieces) - primary - extra**2
                check(rem <= 0 or rem**2 <= 4*primary*extra**2)
            tests += 1
    print("Gap coalescence and row patterns passed", tests)


def dual():
    # Integer units S. Profinite class of radical d has Haar mass phi(M/d)/M.
    n, S = 120, 10**6
    ps = primes(31)
    M = prod(ps)
    classes = []
    for mask in product((0, 1), repeat=len(ps)):
        d = prod(p for p, b in zip(ps, mask) if b)
        a = 50*prod(p-1 for p, b in zip(ps, mask) if b)-37*d
        if a > 0:
            wt = prod(p-1 for p, b in zip(ps, mask) if not b)
            classes.append((d, wt, F(a, 50*d)))
    kernel = [[S*n*(i+j-n)//(i*j) if i+j > n else 0
               for j in range(n)] for i in range(n)]
    def ceil_ratio(x, y):
        return (x+y-1)//y

    def degrees(ds):
        return [ceil_ratio(sum(b*c for b, c in zip(row, ds)), n*S*M)
                for row in kernel]

    ds = [S*sum(wt for _, wt, _ in classes)]*n
    for _ in range(5):
        ts = degrees(ds)
        factors = [[min(S, (S*S*w)//t) if t else S for _, _, w in classes]
                   for t in ts]
        ds = [sum(wt*f for (_, wt, _), f in zip(classes, row)) for row in factors]
    check(all(x <= t for x, t in zip(degrees(ds), ts)))
    for t, row in zip(ts, factors):
        for f, (_, _, w) in zip(row, classes):
            check(0 <= f <= S and t*f <= w*S*S)
    dp = [[sum(wt*f for (d, wt, _), f in zip(classes, row) if d % p == 0)
           for p in ps] for row in factors]
    tail = F(71, 10000)
    check(sum(F(1, p*p) for p in primes(1000) if p > 31)+F(1, 1000) < tail)
    total = lost = 0
    for i, row in enumerate(kernel):
        for j, k in enumerate(row):
            total += k*ds[i]*ds[j]
            lost += k*sum(a*b for a, b in zip(dp[i], dp[j]))
    budget = F(2, M)*sum(w*wt for _, wt, w in classes)
    paid = F(1, S**3*M**2*n**2)*((1-tail)*total-lost)
    check(budget-paid < F(96, 1000), budget-paid)
    print("Pair charge passed, upper constant times 10^6 rounded up",
          ceil_ratio((budget-paid).numerator*10**6, (budget-paid).denominator))


def thresholds():
    # log 2 by the positive atanh series.
    ell = F(693, 1000)
    check(2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(4)) > ell)
    lo, mid, hi = F(2729, 10000), F(276, 1000), F(1107, 4000)
    check(F(37, 25)*lo+F(96, 1000) < F(1, 2))
    check((1+ell)**2*(4*hi-1) > 4*hi**2)
    for a, b, r in [(lo, mid, F(3, 10)), (mid, hi, F(8, 25))]:
        check(4*a-1 > r*r)
        d = 2*b-ell*r
        e = (F(37, 25)*b + F(96, 1000)-F(1, 2))*F(25, 3)
        check(1-2*d-e > 0)
        z = F(e, 1-2*d-e)
        for k in range(4, 100):
            left = k*r - 2*z*((k-3)//2)
            check(left > 0 and left**2 > (k-2)//2, k, left)
        check(z+F(1, 10) < r)
    s = F(4, 15)+F(11, 15*20)
    low = F(1, sum(F(1, j*j) for j in range(1, 201))+F(1, 200))
    high = F(1, sum(F(1, j*j) for j in range(1, 201)))
    hit = 2*low*(F(5, 12)+F(7, 240))-(2*high-1)*F(1, 9)-F(1, 400)
    check(hit > F(1, 2) and F(4, 15)**2 < 4*s-1 < F(1, 4))
    for n in (120, 180):
        g = [j for j in range(1, n+1) if 20*j <= n or gcd(j, 30) == 1]
        x = 1-oracle.exact_p_N(g, n)
        check(x > F(1, 2) and x*x > F(4*len(g), n)-1, n, x)
    print("Both parity ranges and scalar survivor passed")


def prime_powers(d):
    for p in primes(d):
        a = 1
        while d % p == 0:
            a *= p
            d //= p
        if a != 1:
            yield p, a


def divisibility(n, p):
    a = 1
    while n % p == 0:
        n //= p
        a *= p
    return a


def spread(word, parts):
    value = 1
    for p, a in parts:
        levels = [divisibility(x, p) for x in word]
        value *= min(a, max(levels)//min(levels))
    return value


def join(word, parts):
    return all(any(x % a == 0 for x in word) for _, a in parts)


def packet_prices():
    # Finite arithmetic period. At base denominator q and numerator j coprime
    # to q, ratios of letter numerators are exactly those in the selected word.
    families = [(2, 3), (4, 6, 9), (6, 10, 15), (8, 9), (1, 2, 3, 4, 6, 12)]
    families += list(combinations(range(2, 9), 3))
    tests = 0
    for speeds in families:
        words = [(oracle.euler_phi(q), tuple(v for v in speeds if v % q == 0))
                 for q in range(1, max(speeds)+1) if any(v % q == 0 for v in speeds)]
        for d in (1, 2, 3, 4, 6, 12, 15, 18, 30, 36, 60, 72):
            parts = list(prime_powers(d))
            groups = [set(F(j, v*(d//a)) for v in speeds for j in range(v*(d//a)))
                      for _, a in parts or [(1, 1)]]
            h = len(set.intersection(*groups))
            moment = sum(w*spread(word, parts) for w, word in words)
            check(h <= moment <= (2**len(speeds)-1)*h, speeds, d)
            lhs = rhs = base = pair = 0
            for w, word in words:
                base += w
                for k in range(1, len(word)+1):
                    for a in combinations(word, k):
                        lhs += w*spread(a, parts)
                if len(word) == 2:
                    x, y = word
                    g = gcd(x, y)
                    pair += w*(gcd(x//g, d)-1)*(gcd(y//g, d)-1)
            # Independent count of actual marked subpackets over d periods.
            for c in set(F(i, v) for v in speeds for i in range(d*v)):
                ns = tuple(int(c*v) for v in speeds if (c*v).denominator == 1)
                for k in range(1, len(ns)+1):
                    rhs += sum(join(a, parts) for a in combinations(ns, k))
            check(lhs == rhs)
            if len(speeds) == 2:
                check(h == base+pair)
            tests += 1
    for p in (2, 3, 5):
        for a in range(1, 4):
            for m, M in combinations(range(7), 2):
                for first in (0, 1):
                    # F and projected F' either agree or drop at a zero minimum.
                    cost = p**min(a, M-m)
                    projected = p**min(a, M-max(1, m))
                    after = first if m == 0 else 1
                    check(cost-projected*after >= p**min(a, M)*(1-after))
    print("Price, subset identity and two-letter formula passed", tests)


def jump_checks():
    # Denominator 54, orientation split equally. Totals are moments of
    # a two-time law achieving the extremal bound, including the common count.
    atoms = [(a, b, c) for a in range(4) for b in range(a, 4)
             for c in range(5) if a+c and b+c]
    def penalty(z):
        return (z-2)*(z-3) if z >= 5 else 0

    support = [(0, 0, 1), (0, 0, 4), (0, 1, 3), (0, 1, 4),
               (0, 2, 1), (0, 3, 1), (1, 1, 0)]
    law = [(x, y, c, F(w, 108)) for (a, b, c), w in
           zip(support, (27, 2, 9, 6, 3, 1, 6)) for x, y in [(a, b), (b, a)]]
    def mean(fun):
        return sum(w*fun(a, b, c) for a, b, c, w in law)

    check(mean(lambda a, b, c: 1) == 1)
    means = (F(1, 3), F(1, 3), F(5, 3))
    for i, x in enumerate(means):
        check(mean(lambda *t: t[i]) == x)
        for j, y in enumerate(means):
            check(mean(lambda *t: t[i]*(t[j]-(i == j))) == x*y)
    check(mean(lambda a, b, c: penalty(a+c)) == F(1, 3))
    for a, b, c in atoms:
        diff = b-a
        in_h = sum(z not in (1, 4) for z in (a+c, b+c))
        check(2*in_h >= diff*(3-diff))
        check(diff >= a+b-2*a*b)
    for k in range(2, 40):
        for i in range(k+1):
            j = k-i
            if abs(i-j) not in (0, 3):
                continue
            charge4 = 4*i*j + i*(i-1)+j*(j-1)
            check(charge4 >= 2*k and (charge4 == 2*k) == (k in (2, 3)))
    check(F(4, 3) > F(6, 5) and 3*F(6, 7) > 2)
    print("Jump cluster costs passed")


if __name__ == "__main__":
    controls()
    sweeps()
    dual()
    thresholds()
    packet_prices()
    jump_checks()

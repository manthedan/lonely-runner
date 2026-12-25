"""Wave 77A. Exact certificates for the finite steps of blueprint.md."""
try:
    import oracle
except ModuleNotFoundError as error:
    if error.name != "oracle":
        raise
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle

from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

D = F(4, 69)
A = F(2624297270235239, 3418139716992000)
B = F(283585961, 422702280)
PRIMES = [p for p in range(2, 500) if all(p % j for j in range(2, p))]


def check(ok, message):
    if not ok:
        raise ValueError(message)


def multiply(values):
    value = 1
    for x in values:
        value *= x
    return value


def baseline():
    check(oracle.verify_f_kill_mass() and oracle.verify_239_240_exact()
          and oracle.verify_g2_barrier_exact(), "oracle adversaries")
    for speeds, n in [*oracle.CANONICAL_SETS.values(), ([1, 3, 4, 7], 5)]:
        for rho in [F(1), F(2, 3), F(3, 2)]:
            value, rect, raw, cells, _ = oracle.finite_atlas_two_primes(speeds, rho, n)
            check(raw <= value <= raw + cells * 2 * rect, "rectangle interpolation")
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "coprime corner")
    old = oracle.verify_prime_dilations()[-1]
    check(A > old == F(3873307, 5045040) > F(94, 125), "comparison")


def bernoulli(x):
    t = x % 1
    return t * (t - 1)


def intersection(a, b):
    return 4 * D * D + F(bernoulli((a-b)*D) - bernoulli((a+b)*D), a*b)


def ten():
    check(14 < 250 * D < 15, "digit width")
    eps = F(1, 10**6)
    base = 4 * D * D
    floor = base - F(1, 8000)
    # Full residue rectangle, allowing the two arcs arbitrary independent phases.
    costs = {}
    for t in range(2, 63):
        if t % 25:
            size = max(sum((i*t+j) % 125 < 15 for i in range(15)) for j in range(125))
            costs[t] = F(2*size, 125)*D + (5870 if t % 5 == 0 else 5260)*eps
    check(floor >= max(max(costs.values()), base-160*eps), "large reduced product")
    count = 0
    for a in range(1, 2001):
        for b in range(1, 2000//a+1):
            if oracle.gcd(a, b) != 1:
                continue
            count += 1
            v = intersection(a, b)
            if a % 25 == 0:
                check(v >= base-1850*eps, ("heavy", a, b))
            if a % 125 == 0:
                check(v >= base-160*eps, ("heavy unit", a, b))
            if b % 5:
                t = a * pow(b, -1, 125) % 125
                t = min(t, 125-t)
                if t in costs:
                    check(v >= costs[t], ("light", a, b))
            if a+b <= 20:
                # Independent check by lengths of the arcs crossing the unit cell.
                total = F(0)
                for i, j in product(range(a+1), range(b+1)):
                    lo = max(0, F(i-D, a), F(j-D, b))
                    hi = min(1, F(i+D, a), F(j+D, b))
                    total += max(0, hi-lo)
                check(total == v, "pair formula")
    margins = [1-20*D+9*base-((9-b)*160+b*1850)*eps
               + 8*(5870 if b else 5260)*eps for b in range(5)]
    check(min(margins) == F(12803, 39675000) > 0, "forest")
    print("ten speeds", count, "ordered pairs, margin", min(margins))


def demand(z, w):
    # Every endpoint is integrated exactly, including partial cells.
    limits = [F(1, k) for k in range(1, 11)] + [D]
    limits += [F(211, 400*k) for k in range(11, 1+1//z[0])]
    return sum(t*max(F(), min(u, d)-l)
               for t, l, u in zip(w, z, z[1:]) for d in limits)


def variation(z, w):
    check(len(z) == len(w) and z[-1] == 1 and w[-1] == 0 and min(w) >= 0, "mesh")
    integral = sum(t*(v-u)*(F(1, u)+F(1, v))*F(1, 2)
                   for t, u, v in zip(w, z, z[1:]))
    var = sum(t*(v-u)+u*abs(t-w[j-1])
              for j, (t, u, v) in enumerate(zip(w, z, z[1:]+[F(1)])))
    return integral, var


def singleton():
    z = sorted({j*d for d in [D]+[F(1, i) for i in range(1, 21)]
                for j in range(1, 1+1//d)})
    w = [F(1, 20), F(1, 10), F(29, 200), F(23, 140), F(1, 5),
         F(1, 4), F(17, 56), F(5, 14), F(2, 5), F(7, 15)]
    for x in z[10:-1]:
        w.append(min(F(p-1, p)-sum(F(w[bisect_right(z, F(x, m))-1], m)
                                   for m in range(2, 1+x//z[0]) if m % p)
                     for p in PRIMES[:9]))
    w.append(F())
    check(demand(z, w) == A, "singleton objective")
    integral, var = variation(z, w)
    check(integral+F(var, 6) < 1, "relative single-prime discrepancy")
    events = defaultdict(list)
    for j, x in enumerate(z):
        if w[j] != w[j-1]:
            for m in range(1, 1+6//x):
                events[x*m].append((m, F(w[j]-w[j-1], m)))
    mass = F()
    loss = dict.fromkeys(PRIMES[:8], F())
    for x, row in sorted(events.items()):
        for m, delta in row:
            mass += delta
            for p in loss:
                if m % p == 0:
                    loss[p] += delta
        check(mass <= F(19, 20), ("large primes", x))
        for p in loss:
            check(mass-loss[p] <= F(p-1, p), (x, p))
    print("singleton", len(events), "joint jumps, demand", A)


def fixed_pair(p, q):
    """Replace primes above 23 by factors 28/29 and 30/31 without sieving."""
    t = 18
    tests = [(F(j-1, j), j) for j in PRIMES[:9] if j not in (p, q)]
    tests += [(F(28, 29), 1), (F(p-1, p)*F(q-1, q),
                               (p if p < 29 else 1)*(q if q < 29 else 1))]
    w = [F()]
    for j in range(1, t):
        w.append(min(h-sum(F(w[j//m], m) for m in range(2, j+1)
                           if oracle.gcd(m, b) == 1) for h, b in tests))
    z = [F(j, t) for j in range(1, t+1)]
    cells = w[1:]+[F()]
    integral, var = variation(z, cells)
    ends = []
    for h, b in tests:
        gap = h-integral*F(oracle.euler_phi(b), b)
        check(gap > 0, "pair integral")
        ends.append(1+(var*(2 if b > 1 else 1))//gap)
    nmax = t*max(ends)
    u = [F() for _ in range(nmax)]
    for j in range(1, t+1):
        for m in range(1, 1+(nmax-1)//j):
            u[j*m] += F(cells[j-1]-w[j-1], m)
    for n in range(1, nmax):
        u[n] += u[n-1]
    for h, b in tests:
        divisors = [j for j in PRIMES[:9] if b % j == 0]
        for n in range(nmax):
            v = u[n]-sum(F(u[n//j], j) for j in divisors)
            if len(divisors) == 2:
                v += F(u[n//b], b)
            check(v <= h, ("fixed pair", p, q, n, b))
    return demand(z, cells)


def variable(r, t, target):
    """Integer lower prices with rigorous one-sided slack certificates."""
    scale = 10**12
    w = [0]
    u = [0]
    seen = [0]*(r+1)

    @lru_cache(None)
    def estimate(n, s):
        if not s:
            return u[n]
        return estimate(n, s[:-1])-estimate(n//s[-1], s[:-1])//s[-1]

    def slack(n):
        best = scale if n < t else 0

        def visit(s, a, b, start):
            nonlocal best
            l = len(s)
            seen[l] += 1
            v = estimate(n, s)+2**l*(n+1)
            best = min(best, a*scale//b-v)
            if l == r:
                return
            for j in range(start, len(PRIMES)):
                p = PRIMES[j]
                if (v+best)*b*p**(r-l) <= a*scale*(p-1)**(r-l):
                    return
                visit(s+(p,), a*(p-1), b*p, j+1)
            raise ValueError(("missing prime tail", n, s))

        visit((), 1, 1, 0)
        check(best >= 0, ("variable", n, best))
        return best

    for n in range(1, t):
        u.append(sum(w[n//m]//m for m in range(2, n+1)))
        w.append(slack(n))
        u[-1] += w[-1]
        estimate.cache_clear()
    w.append(0)
    z = [F(j, t) for j in range(1, t+1)]
    cells = [F(a, scale) for a in w[1:]]
    integral, var = variation(z, cells)
    h = multiply(F(p-1, p) for p in PRIMES[:r])
    check(integral < 1, "positive tail gap")
    end = 1+(var*2**(r-1))//(h*(1-integral))
    value = demand(z, cells)
    check(value > target, ("objective", r, value))
    nmax = t*end
    u[:] = [0]*nmax
    for j in range(1, t+1):
        for m in range(1, 1+(nmax-1)//j):
            u[j*m] += w[j]//m-w[j-1]//m
    for n in range(1, nmax):
        u[n] += u[n-1]
    for n in range(t, nmax):
        slack(n)
        if n % 100 == 0:
            estimate.cache_clear()
    estimate.cache_clear()
    print("arity", r, "end", end, "nodes", sum(seen), "demand", value)


def barriers():
    check(F(3, 2)*B > 1 and B < F(3, 4), "two-prime score")
    for a, b in product(range(-5, 6), repeat=2):
        u, v = F(1, 2**(1+max(-a, 0))), F(2, 3**(1+max(-b, 0)))
        check(min(u, v)*2 >= 3*u*v, "shifted layer")
    # Seven independent blocks. Two endpoint probabilities suffice for this test.
    modes = [F(1, 2), F(1, 3), F(1, 4), F(1, 5), F(2, 7), F(2, 5), F(3, 7)]
    law = {}
    for bits in product((0, 1), repeat=7):
        raw = multiply(a if i else 1-a for i, a in zip(bits, modes))
        factor = 1+multiply(1 if i else F(-a, 1-a) for i, a in zip(bits, modes))
        check(factor >= 0, "density")
        law[bits] = factor*raw
    for j in range(7):
        for bits in product((0, 1), repeat=6):
            check(sum(law[bits[:j]+(i,)+bits[j:]] for i in (0, 1))
                  == multiply(a if i else 1-a for i, a in zip(bits, modes[:j]+modes[j+1:])),
                  "six marginals")
    check(law[(1,)*7] == 2*multiply(modes), "product boost")


if __name__ == "__main__":
    baseline()
    ten()
    singleton()
    check(min(fixed_pair(p, q) for p, q in combinations(PRIMES[:11], 2))
          == B > F(2, 3), "fixed-pair minimum")
    print("55 pair classes, minimum", B)
    for args in [(2, 20, F(16, 25)), (3, 40, F(3, 5)), (6, 110, F(5427, 10000))]:
        variable(*args)
    barriers()
    print("Wave 77A exact replay passed")

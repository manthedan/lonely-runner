"""Exact finite checks for Wave 62I. The estimates in the blueprint are analytic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm
from pathlib import Path
import sys


def check(ok, label):
    if not ok:
        raise ValueError(label)


def primes(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]


def omega(n):
    count = 0
    for p in range(2, isqrt(n)+1):
        while n % p == 0:
            count += 1
            n //= p
    return count + (n > 1)


def band(k):
    return range((6*k+4)//5, 19*k//10+1)


def step_count(v, d):
    # Divide the two obstructions. Zero residues are deliberately ignored here.
    residues = {x % d for x in v}
    good = [u for u in range(1, d) if gcd(u, d) == 1
            and u not in residues and d-u not in residues]
    direct = [a for a in range(1, d) if gcd(a, d) == 1
              and all(min(a*r % d, -a*r % d) > 1 for r in residues if r)]
    check(sorted(pow(u, -1, d) for u in good) == direct, "inverse reflection")
    return len(good)


def clears(v, p):
    residues = {x % p for x in v}
    if 0 in residues:
        return False
    radius = p//len(v)
    for u in range(1, p//2+1):
        if all(j*u % p not in residues for j in range(-radius, radius+1)):
            a = pow(u, -1, p)
            check(all(len(v)*min(a*x % p, -a*x % p) > p for x in v), "strict")
            return True
    return False


# Cubics from the Wave 60B table, checked independently by full power cycles.
CUBICS = {5: (2, 0, 1), 7: (2, 1, 1), 11: (3, 0, 1), 13: (2, 0, 1),
          17: (3, 0, 2), 19: (4, 0, 4), 23: (2, 0, 2), 29: (2, 0, 3),
          31: (7, 0, 6)}


def singer(q):
    c, h, a = CUBICS[q]
    m = q*q+q+1
    powers = []
    x, y, z = 1, 0, 0
    for _ in range(q**3-1):
        powers.append((x, y, z))
        x, y, z = -c*z % q, (x-h*z) % q, (y-a*z) % q
    check((x, y, z) == (1, 0, 0) and len(set(powers)) == q**3-1
          and all(map(any, powers)), "field and primitive element")
    s = [i for i in range(m) if all(sum(col) % q == 0 for col in zip(
        *(powers[i*j % len(powers)] for j in (1, q, q*q))))]
    check(len(s) == q+1 and len({(x-y) % m for x in s for y in s if x != y})
          == m-1, "perfect differences")
    return s


def smooth(s, m, b, d, centers, w):
    y = [x+m*(x <= b) for x in s]
    counts = Counter((z-t) % d for z in centers for t in y)
    # Tagged interval on each side of the cut, triangular weights scaled by w.
    windows = Counter(((z-t) % d, x <= b, x+j) for z in centers
                      for t, x in zip(y, s) for j in range(w))
    e = sum(n*n for n in windows.values())
    t = len(centers)
    check(w*w*sum(n*n for n in counts.values()) <= (m+2*w)*e,
          "side smoothing lower bound")
    check(e*d <= w*d*t*len(s)+t*t*w*(d+w), "progression upper bound")


def weighted(s, m):
    k = len(s)
    scale = 2**max(omega(d) for d in band(k))
    weights = {d: scale//2**omega(d) for d in band(k)}
    kernel = [sum(h for d, h in weights.items() if x % d == 0) for x in range(1, m+1)]
    eq = sum(a*b*(m//lcm(d, e)) for d, a in weights.items() for e, b in weights.items())
    check(sum(x*x for x in kernel) == eq, "lcm")
    upper = sum(g*sum(weights[d] for d in weights if d % g == 0)**2
                for g in range(1, 2*k))
    check(eq*(6*k)**2 <= 25*m*upper, "gcd majorant")
    loads = [sum(kernel[(x-b-1) % m] for x in s) for b in range(m)]
    check(sum(x*x for x in loads) == (k-1)*eq+sum(kernel)**2, "Singer moments")
    for cutoff in {max(loads), sorted(loads)[m//2]}:
        cuts = [b for b in range(m) if loads[b] >= cutoff]
        r = Counter((x-b-1) % m for x in s for b in cuts)
        t = len(cuts)
        check(sum(x*x for x in r.values()) == k*t+t*(t-1), "incidences")
        check((t*cutoff)**2 <= (k*t+2*t*t)*eq, "dual estimate")
    return F(max(loads), scale)


def scan(q):
    s = singer(q)
    k, m = q+1, q*q+q+1
    ps = [p for p in primes(2*k) if p in band(k)]
    wide = [p for p in primes(8*k) if p > 4*k]
    blocked, least, wide_miss = [], len(wide), 0
    for b in range(m):
        v = [(x-b-1) % m+1 for x in s]
        if all(any(x % p == 0 for x in v) for p in ps):
            blocked.append(b)
        successes = 0
        for p in wide:
            if all(x % p for x in v):
                if clears(v, p):
                    successes += 1
                else:
                    wide_miss += 1
        least = min(least, successes)
        if b in (0, m//2, m-1) or (blocked and b == blocked[0]):
            for d in band(k):
                step_count(v, d)
                if d in (ps[0], ps[-1]):
                    smooth(s, m, b, d, range(0, d, 3), max(1, m//20))
    if q == 5:
        check(s == [6, 8, 9, 14, 26, 30] and not clears(s, 31), "free but fails")
    return len(blocked), blocked[0], least, wide_miss, weighted(s, m)


def design(m, k, n, w):
    # Match the moments of the number of selected points in n equal bins.
    u = F(k*n*w, m)
    var = u*F(m-n*w, m)*F(m-k, m-1)
    a = (u-var/(n-u)).__floor__()
    top = F(var+(u-a)*(u-a-1), (n-a)*(n-a-1))
    mid = u-a-(n-a)*top
    law = {a: 1-top-mid, a+1: mid, n: top}
    check(0 <= a < a+1 < n and min(law.values()) >= 0, "integer extremizer")
    check(sum(t*p for t, p in law.items()) == u, "first moment")
    check(sum((t-u)**2*p for t, p in law.items()) == var, "second moment")
    size = n*w
    check(sum(t*(t-1)*p for t, p in law.items()) ==
          F(k*(k-1)*size*(size-1), m*(m-1)), "pair marginals inside")
    check(sum(t*(k-t)*p for t, p in law.items()) ==
          F(k*(k-1)*size*(m-size), m*(m-1)), "cross pairs")
    packed = (n//w)*w*(w-1)+(n % w)*(n % w-1)
    mix = F(n*(n-1)*(w-1), (size-1)*packed)
    check(0 <= mix <= 1 and mix*packed == F(n*(n-1)*(w-1), size-1),
          "same-bin pairs")
    check((1-mix)*top > 0, "positive all-hit mass")


def controls():
    for j in range(90):
        t = j-j//2-j//3-j//5+j//30
        check(t in (0, 1) and (j % 30 > 5 or t == int(j % 30 > 0)), "floor sieve")
    for k in (100, 1000, 10000, 100000):
        for n, w in ((k//10, k//2), (k//2, k//8), (k, k//7)):
            design(k*k-k+1, k, n, w)
    for k in (10, 50, 100):
        s = range(6*k//5, 6*k//5+k)
        check(all(d+b in s for b in range(k//4) for d in band(k)), "interval")
    for s in combinations(range(10), 4):
        if len({x-y for x in s for y in s if x > y}) == 6:
            for b in range(10):
                for d in (5, 6, 7):
                    smooth(s, 10, b, d, range(0, d, 2), 3)
                    step_count([(x-b-1) % 10+1 for x in s], d)
    for root in Path(__file__).resolve().parents:
        if (root / "native" / "oracle.py").is_file():
            sys.path.insert(0, str(root / "native"))
            import oracle
            check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "oracle")
            for v, _ in oracle.CANONICAL_SETS.values():
                for d in band(len(v)):
                    step_count(v, d)
            break


if __name__ == "__main__":
    controls()
    rows = [scan(q) for q in CUBICS]
    check(rows == [
        (11, 3, 3, 21, F(11, 8)), (13, 2, 4, 20, F(5, 2)),
        (28, 11, 6, 10, F(21, 8)), (17, 30, 8, 11, F(61, 16)),
        (33, 5, 8, 5, F(129, 32)), (37, 3, 7, 2, F(69, 16)),
        (11, 12, 11, 3, F(171, 32)), (25, 9, 14, 0, F(105, 16)),
        (27, 69, 14, 0, F(209, 32))], "all cut extrema")
    print("Wave 62I exact controls passed for orders", *CUBICS)

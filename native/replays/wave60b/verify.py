"""Finite exact controls only. No finite experiment certifies the asymptotic bounds."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

# Support the repo, reproduce_all's layout, and an independent six-file copy.
for parent in Path(__file__).resolve().parents:
    if (parent / "native" / "oracle.py").is_file():
        sys.path.insert(0, str(parent / "native"))
        import oracle
        break
else:
    oracle = None


def check(ok, name):
    if not ok:
        raise ValueError(name)


# Monic primitive polynomial, constant term first, leading one omitted.
POLYS = {
    5: (2, 0, 1), 7: (2, 1, 1), 11: (3, 0, 1), 13: (2, 0, 1),
    17: (3, 0, 2), 19: (4, 0, 4), 23: (2, 0, 2), 29: (2, 0, 3),
    31: (7, 0, 6),
    8: (1, 0, 0, 0, 0, 1, 0, 0, 0),
    27: (1, 0, 0, 0, 0, 0, 2, 1, 0),
}


def singer(q):
    p = {8: 2, 27: 3, 32: 2}.get(q, q)
    c = (1, 1)+(0,)*13 if q == 32 else POLYS[q]
    one = (1,) + (0,)*(len(c)-1)
    x = one
    powers = []
    for _ in range(q**3-1):
        powers.append(x)
        x = tuple((a-x[-1]*b) % p for a, b in zip((0,)+x[:-1], c))
    check(x == one and len(set(powers)) == p**len(c)-1 and all(map(any, powers)),
          "full nonzero cycle proves field and primitivity")
    m = q*q+q+1
    line = set()
    for i in range(m):
        rows = [powers[i*j % len(powers)] for j in (1, q, q*q)]
        if all(sum(col) % p == 0 for col in zip(*rows)):
            line.add(i)
    check(len(line) == q+1 and {p*z % m for z in line} == line, "trace locus")
    diffs = Counter((x-y) % m for x in line for y in line if x != y)
    check(len(diffs) == m-1 and set(diffs.values()) == {1}, "directed differences")
    if q in (8, 27):
        # Frobenius orbits on the projective line and actual norm vectors.
        check(m == {8: 73, 27: 757}[q] and gcd(m, p*p+p+1) == 1, "cube modulus")
        norms = {powers[m*i % len(powers)] for i in range(m)}
        scalars = {powers[m*i] for i in range(q-1)}
        base = {powers[i*len(powers)//(p-1)] for i in range(p-1)}
        scalar_norms = {powers[m*m*i % len(powers)] for i in range(q-1)}
        check(norms == scalars == scalar_norms and scalars > base, "no descent")
        check({m*z % m for z in line} == {0}, "trivial projective norm")
        orbits = {frozenset((z, q*z % m, q*q*z % m)) for z in line}
        check(Counter(map(len, orbits)) == {8: {3: 3}, 27: {3: 9, 1: 1}}[q],
              "order-three action")
    return line


def discrete_quotients():
    for s in (2, 3, 4, 5, 7, 8, 9, 11, 13):
        for r in range(1, 36, 2):
            q = s**r
            for j in range(1, 3*r):
                d = gcd(3*r, j)
                g = gcd(q*q+q+1, s**j-1)
                expected = gcd(3, s**d-1) if r % d == 0 else s**(2*(d//3))+s**(d//3)+1
                check(g == expected and g**5 <= 3**5*q*q, "quotient order")
    for s, r in ((2, 3), (3, 3), (2, 5), (7, 1)):
        q = s**r
        m = q*q+q+1
        line = singer(q)
        for j in range(1, 3*r):
            g = gcd(m, s**j-1)
            for h in range(1, m+1):
                if m % h:
                    continue
                invariant = all((s**j-1)*z % h == 0 for z in line)
                check(invariant == (g % h == 0), "invariance iff divisibility")
                if invariant:
                    counts = Counter(z % h for z in line)
                    row = [counts[i] for i in range(h)]
                    check(sum(x*(x-1) for x in row) == m//h-1, "pairs")
                    check(sum((h*x-q-1)**2 for x in row) == h*q*(h-1), "variance")
                    if q == 32 and h == 7:
                        check(row == [0, 5, 5, 6, 5, 6, 6], "fifth power")
        if q == 32:
            check(gcd(m, s**3-1) == 7, "sharp quotient")


def split_controls():
    for p in (5, 7, 11):
        line = [(t, (-1-t) % p) for t in range(1, p-1)]
        ratios = Counter()
        fibers = Counter()
        for (a, b), (c, d) in product(line, repeat=2):
            ratios[a*pow(c, -1, p) % p, b*pow(d, -1, p) % p] += 1
            fibers[a*c % p, b*d % p] += 1
        check(ratios.pop((1, 1)) == p-2 and set(ratios.values()) == {1}, "block")
        check(Counter(fibers.values()) == {1: p-2, 2: (p-2)*(p-3)//2}, "square flip")
    for r in range(1, 10):
        orders = Counter(3*r//gcd(j, 3*r) for j in range(1, 3*r) if j % 3)
        check(sum(orders.values()) == 2*r and all(d > 2 and n % 2 == 0
                                                  for d, n in orders.items()), "ranks")
        if r == 3:
            check(orders == {9: 6}, "irreducible cube")
        # Each coordinate basis picks 0,1,2 functions per block. Rotate a support.
        for counts in product(range(3), repeat=r):
            h = sum(counts)
            if not 0 < h < r:
                continue
            for j in range(1, r+1):
                # Sum over rotations is j*h for every j-subset, by double counting.
                check(j*h//r < j, "strict dimension")
                if r <= 5:
                    for support in combinations(range(r), j):
                        hits = [sum(counts[(a+i) % r] for a in support) for i in range(r)]
                        check(sum(hits) == j*h and min(hits) < j, "support bound")


def primes(n):
    return [p for p in range(2, n) if all(p % d for d in range(2, isqrt(p)+1))]


def witness(v, k, p):
    occupied = {x % p for x in v}
    if 0 in occupied:
        return 0
    radius = p//k
    for step in range(1, p//2+1):
        if all(j*step % p not in occupied for j in range(-radius, radius+1)):
            a = pow(step, -1, p)
            check(all(k*min(a*x % p, -a*x % p) > p for x in v), "direct distance")
            return a
    return 0


def finite_lifts(q):
    line = singer(q)
    m, k = q*q+q+1, q+1
    keys = {min(tuple(sorted((u*(z-c)) % m for z in line)) for c in line)
            for u in range(1, m) if gcd(u, m) == 1}
    ps = primes(4*k)
    band = [p for p in ps if 6*k <= 5*p and 10*p <= 19*k]
    rest = [p for p in ps if p not in band]
    missed, failed = 0, 0
    for key in keys:
        for b in range(m):
            v = [(z-b-1) % m + 1 for z in key]
            if not any(witness(v, k, p) for p in band):
                missed += 1
                if not any(witness(v, k, p) for p in rest):
                    failed += 1
                    check(q == 5 and any(witness(v, k, p) for p in (29, 31)),
                          "remaining prime denominators")
    return len(keys)*m, missed, failed


def inverse_tests():
    sets = [[1, 3, 4, 7], [1, 2, 3, 6, 10], [5, 8, 9, 23, 28, 30]]
    if oracle is not None:
        sets.extend(v for v, _ in oracle.CANONICAL_SETS.values())
        check(oracle.exact_L(sets[0])[0] == Fraction(1, 5), "oracle control")
    for v in sets:
        k = len(v)
        for p in primes(4*k):
            for c in (1, 2, 3):
                r = c*p//k
                for a in range(1, p):
                    d = pow(a, -1, p)
                    forbidden = {j*d % p for j in range(-r, r+1)}
                    hit = any(x % p in forbidden for x in v)
                    safe = all(k*min(a*x % p, -a*x % p) > c*p for x in v)
                    check(safe != hit, "inverse test")
                    if oracle is not None and c == 1 and a <= 2:
                        check(safe == all(oracle.dist_to_int(Fraction(a*x, p))
                                          > Fraction(1, k) for x in v), "oracle distance")


def common_steps():
    # A finite density input at 5/8 for triples, independent of asymptotic Szemeredi.
    n, p = 8, 101
    for sub in combinations(range(n), 5):
        check(any(x+z == 2*y for x, y, z in combinations(sub, 3)), "density input")
    modulus = lcm(*range(1, n+1))
    sets = [set(range(p))-bad for bad in (set(range(9)), {i*i % p for i in range(10)})]
    size = len(sets[0])*len(sets[1])
    check(4*size >= 3*p*p, "product density")
    candidates = set()
    for h in range(1, p):
        masks = [Counter(sum(1 << i for i in range(n) if (x+i*h) % p in t)
                         for x in range(p)) for t in sets]
        good = sum(u*v for a, u in masks[0].items() for b, v in masks[1].items()
                   if bin(a & b).count("1") >= 5)
        check(2*good >= p*p, "origins")
        counts = {}
        for d in range(1, (n+1)//2):
            for i in range(d, n-d):
                mask = (1 << i) | (1 << (i-d)) | (1 << (i+d))
                counts[d, i] = prod_counts = [
                    sum(v for a, v in row.items() if a & mask == mask) for row in masks]
                direct = [sum((x-h*d) % p in t and (x+h*d) % p in t for x in t)
                          for t in sets]
                check(prod_counts == direct, "projected centers")
        (d, _), both = max(counts.items(), key=lambda item: item[1][0]*item[1][1])
        check(n*n*both[0]*both[1] >= good, "common pattern")
        a = pow(h*d, -1, p)
        candidates.add(a)
        if h == pow(modulus, -1, p):
            check(a == (modulus//d) % p, "bounded numerator")
    check(n*len(candidates) >= p-1, "many numerators")


def cut_controls():
    for k in (40, 100, 160):
        m = k*k
        band = [p for p in primes(2*k) if 6*k <= 5*p and 10*p <= 19*k]
        w = (k+9)//10
        for s in (list(range(6*k//5, 6*k//5+k)), [i*i for i in range(1, k+1)]):
            blocks = {}
            for b in range(m):
                i = sum(x <= b for x in s)//w
                blocks.setdefault(i, []).append(b)
            check(len(blocks) <= 11, "rank partition")
            for cuts in blocks.values():
                y = {x+m*(x <= b) for b in (cuts[0], cuts[-1]) for x in s}
                check(len(y) <= k+w-1, "union cost")
                for b in (cuts[0], cuts[len(cuts)//2], cuts[-1]):
                    check({(x-b-1) % m+1+b for x in s} <= y, "moving cuts")
                for p in band:
                    check(12*(p-len({z % p for z in y})) >= p, "hole density")
            if s[0] != 6*k//5:
                continue
            bad = list(range(k//4))
            total = 0
            for p in band:
                check(all(p+b in s for b in bad), "all numerators blocked")
                t = set(range(p))-{z % p for z in s}
                centers = {x for x in t if (x+1) % p in t and (x-1) % p in t}
                check(centers and centers.isdisjoint(bad), "center deficit")
                freq = Counter(b % p for b in bad)
                energy = p*sum(x*x for x in freq.values())-len(bad)**2
                check(energy == sum(p*((a-b) % p == 0)-1 for a in bad for b in bad),
                      "orthogonality")
                check(energy*p >= len(centers)*len(bad)**2, "variance lower")
                total += energy
            check(total <= (4*k*k+16*m)*len(bad), "sampling upper")


# Number of distinct lifts, misses in the stated band, misses for primes below 4k.
EXPECTED = {
    5: (310, 128, 3), 7: (684, 246, 0), 8: (584, 104, 0),
    11: (4788, 1147, 0), 13: (7320, 1003, 0), 17: (31314, 3193, 0),
    19: (32004, 3034, 0), 23: (86268, 1825, 0), 27: (63588, 1246, 0),
    29: (229944, 5665, 0), 31: (218460, 4988, 0),
}

if __name__ == "__main__":
    discrete_quotients()
    split_controls()
    inverse_tests()
    common_steps()
    cut_controls()
    for order in sorted(POLYS):
        row = finite_lifts(order)
        check(row == EXPECTED[order], ("lifts", order, row))
        print(order, row)
    print("Wave 60B passed. Shared oracle present:", oracle is not None)

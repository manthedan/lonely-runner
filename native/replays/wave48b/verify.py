"""Exact arithmetic replay. Analytic limits are proved in the blueprint."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, comb, factorial


def check(condition, label):
    if not condition:
        raise ValueError(label)


def logs(degree):
    # Coefficients in ascending order, over F_5.
    for poly in product(range(5), repeat=degree):
        x = (1,) + (0,) * (degree-1)
        table = {}
        while any(x) and x not in table:
            table[x] = len(table)
            x = tuple((b-a*x[-1]) % 5 for a, b in zip(poly, (0,)+x[:-1]))
        if len(table) == 5**degree-1 and x in table:
            return poly, table
    raise ValueError("no generator")


def samples():
    for degree, modulus, shift in [(3, 31, 8), (2, 24, 1)]:
        poly, table = logs(degree)
        values = [table[(a, 1)+(0,)*(degree-2)] for a in range(5)]
        if degree == 3:
            values.append(0)
        yield poly, modulus, sorted((v+shift-1) % modulus+1 for v in values)
    check({pow(2, i, 5) for i in range(4)} == set(range(1, 5)), "primitive root")
    yield (2,), 20, [x for x in range(1, 21) if x % 5 == pow(2, x, 5)]


def relation_count(triple, h):
    x, y, z = sorted(triple)
    d = gcd(y, z)
    m = z//d
    inverse = pow(y//d, -1, m)
    total = -1
    for a in range(-h, h+1):
        if a*x % d:
            continue
        residue = (-a*x//d * inverse) % m
        low = max(-h, -((h*z+a*x)//y))
        high = min(h, (h*z-a*x)//y)
        if low <= high:
            total += (high-residue)//m - (low-1-residue)//m
    return total


def clearance(v):
    candidates = {F(j, d) for d in {x+y for x in v for y in v}
                  for j in range(1, d//2+1)}
    return max((min(abs(t*x-round(t*x)) for x in v), -t) for t in candidates)


def diagnostic(m, v):
    k = len(v)
    h = 400*(k+1)
    counts = [relation_count(t, h) for t in combinations(v, 3)]
    witnesses = [q for q in range(2, k) if all(x % q for x in v)]
    wins = Counter()
    for c in range(m):
        qs = [q for q in range(2, k) if all(((x-c-1) % m+1) % q for x in v)]
        wins[len(qs)] += 1
    return (sum(counts), F(sum(counts), comb(k, 3)), min(counts),
            clearance(v), witnesses, dict(wins))


def exponents():
    # Exponents of Y. b^(C*b) <= Y^(C/10000); b^j and log Y
    # cost arbitrarily small fixed powers in the eventual estimates.
    e = lambda c: F(c, 10000)
    u = e(10)
    check(u == F(1, 1000), "U")
    check(100*F(1, 2) > 100*F(1, 4)+13, "collision")
    check(11+1+1 <= 13 and 3*3 < 10, "integer parts, Bezout")
    check(8*3 == 24 < 30 and 2*8 == 16, "rough factor counts")
    check(2*F(1, 40)-1 < -F(9, 10), "dyadic rough density slack")
    check(e(4)+1+F(1, 40)-3 < -F(3, 2), "large smooth part")
    check(4+2+1 < 10, "rough harmonic total")
    check(F(100, 2) > 5+1, "matching: log 2 > 1/2")
    check(32*F(1, 8) == 4 and 1-4 == -3, "walk endpoint")
    check(4*16 == 64 and 1+16*32 <= 100**2, "candidate rough divisors")
    check(e(64+4)-F(9, 10) < -F(1, 3), "walk exclusions")
    check(5+5 <= 20 and 8+2 <= 20, "short windows")
    # For Y^2 samples the two variance terms before summing O(Y) bands.
    check(2*(1-2) == -2 and -5+2 <= -2, "sampling")
    costs = [u-F(1, 3), u-2, -F(3, 2), e(6)-F(9, 10), e(3)+u-2+1]
    check(max(costs)+e(1) < -F(3, 10), "patterns, 4^b <= b^b")
    check(e(23) < F(1, 20) and -F(3, 10)+F(1, 20) == -F(1, 4),
          "packing loss")
    check(20+1 <= 23 and 1+1 < 3, "cutoff and minors")
    # At b>=100 the kernel tail <= b^(1+18*(1-2b)).
    check(19-1 == 18 and 19+1 == 20 and 1+18 < (36-10)*100,
          "kernel normalization and degree")
    check(F(1, 10)+F(2, 100**2) <= F(1, 9), "arc lengths")
    check(3**11 < 9**10 and 3**2 < 25, "exp truncation and clearance")
    check(F(1, 9)+F(1, 10) < F(10000, 4), "moment error")
    check(2*4 == 8 and 8*F(1, 2) == 4, "sumset constants")
    check(2*F(1, 100)+2*F(1, 100) < F(1, 4), "gap contradiction")
    check(1-F(1, 16)-F(4, 100)-F(2, 16) > F(1, 2), "strip margins")
    factor = 2*3*400**2//4
    check(factor == 240000 and factor-2 == 239998 > F(1, 30), "triple threshold")
    check(factor*F(3, 2)-2 == 359998, "dense threshold")
    check(2*F(1, 2) == 1 and 3 > 2, "height and shift strip")
    for b in (100, 256, 1024):
        l = 32*b
        check(1+16*b*l <= b**4 and 100*b**3 <= b**4, "walk base")
        check(24*b*b+2 <= 30*b*b and 30*b**(4*b+2) < b**(10*b)//2,
              "rough counts")
        check(2*(2*(b+1)*b**20)**b <= b**(23*b), "factor envelope")
        check(F(2**(2*b), (2*b**18)**(2*b-1)*(2*b-1)) < F(1, b**(10*b)),
              "kernel tail")
        check(F(3, 9)**b * 3**(b//10+1) < F(1, 100), "odd truncation")


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**i*x*determinant([r[:i]+r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]))


def minor(rows, cols):
    return determinant([[row[i] for i in cols] for row in rows])


def rank_audit():
    # A unimodular leading block ensures saturation. Extra coordinates
    # permit two exchanges, including a zero in a different row.
    for r in range(1, 7):
        rows = [[int(i == j) for j in range(r)]+[-i-1, -(i % 3)] for i in range(r)]
        speeds = [7*(i+1)+11*(i % 3) for i in range(r)]+[7, 11]
        # The coordinates need only be positive for this linear algebra check.
        h = r+2
        for row in rows:
            check(sum(u*v for u, v in zip(row, speeds)) == 0, "orthogonality")
        cols = list(combinations(range(r+2), r))
        n, pivot = max((abs(minor(rows, p)), p) for p in cols)
        check(1 <= r <= len(speeds)-1 and 1 <= n <= factorial(r)*h**r, "rank range")
        for p in cols:
            det = minor(rows, p)
            if not det:
                continue
            for i, label in enumerate(p):
                rhs = 0
                for j in set(range(r+2))-set(p):
                    co = minor(rows, p[:i]+(j,)+p[i+1:])
                    check(abs(co) <= n, "minor exchange")
                    rhs -= co*speeds[j]
                check(det*speeds[label] == rhs, "Cramer equation")
        if r <= 4:
            box = range(-h, h+1)
            points = []
            for v in product(box, repeat=r):
                x = v + tuple(sum(v[i]*rows[i][j] for i in range(r)) for j in (r, r+1))
                if max(map(abs, x)) <= h:
                    points.append(tuple(x[j] for j in pivot))
            check(len(points) == len(set(points)), "projection")
            check(len(points)*n <= (2*(r+1)*h)**r, "packing")
    # Two different representations with common divisor 3.
    check(gcd(12, 21) == 3 and 2*12-21 == 3, "Bezout sign")
    vectors = [(F(1, 3), F(2, 3)), (F(3, 5), F(1, 5)), (F(1, 6), F(2, 6))]
    residues = {tuple(sum(a*v[i] for a, v in zip(c, vectors)) % 1 for i in range(2))
                for c in product(range(10), repeat=3)}
    check(len(residues) <= 3*5*6, "fractional vector bound")


def walk_audit():
    # Repeated fresh primes and a partly cancelled earlier denominator.
    ratios = [(7, 11), (7*11, 13), (17, 19)]
    num = den = 1
    for i, (c, a) in enumerate(ratios, 1):
        check(gcd(c, a) == gcd(a, num) == 1 and den % c != 0, "admissible walk")
        num *= c
        den *= a
        check(F(num, den).numerator > 5**i, "protected numerator")
        check(den % F(num, den).denominator == 0, "endpoint divisor")
    check(gcd(7, num) > 1 and den % 11 == 0, "two rejected steps")
    # A small instance of the pooled-anchor second moment, all overlaps.
    vals = range(1, 6)
    R = 2
    totals = squares = masses = 0
    for a, b, c, d in product(vals, repeat=4):
        counts = Counter(u+v for u in (a, b) for v in (c, d) if u != v and u+v <= 5)
        w = sum(counts.values())
        ss = sum(i*i for i in counts.values())
        check(w*w <= len(counts)*ss, "sample Cauchy")
        totals += w
        squares += ss
        masses += w*w
    check(totals**2 <= 5**4*masses and squares*5 <= (5+R**2)*totals, "overlap bound")


def volume(h):
    return 3*h*h//4+3*h//2+1


def triple_audit():
    for h in (2, 4, 6, 8):
        pts = [(a, b) for a, b in product(range(h+1), repeat=2) if h <= 2*(a+b) <= 3*h]
        check(len(pts) == volume(h), "hexagon")
        for v in combinations(range(1, 10), 3):
            x, y, z = v
            actual = sum(a*x+b*y+c*z == 0
                         for a, b, c in product(range(-h, h+1), repeat=3))-1
            check(relation_count(v, h) == actual >= 2*((volume(h)-1)//z), "direct triples")


def cut_audit(m, v):
    k = len(v)
    for q in range(2, k):
        length = m//q
        counts = [sum((c+j*q) % m in {x % m for x in v}
                      for j in range(1, length+1)) for c in range(m)]
        empty = [int(n == 0) for n in counts]
        check(sum(counts) == k*length, "first moment")
        check(sum(empty[c] != empty[(c+q) % m] for c in range(m)) <= 2*k, "variation")
        for c, x in enumerate(counts):
            check(x == sum(((a-c-1) % m+1) % q == 0 for a in v), "cut criterion")
            check(abs(x-1) == x-1+2*empty[c], "signed count")
            if not x:
                check(min(min(t % q, -t % q) for t in [(a-c-1) % m+1 for a in v])
                      * k > q, "strict witness")
        if m % q == 0:
            continue
        period = m//gcd(m, q)
        check(period*q >= 2*m, "period")
        gaps = {a: next(j for j in range(1, period+1)
                        if (a+j*q-1) % m+1 in v) for a in v}
        for u in range(1, length):
            mult = max(Counter((x-y) % m for x in v for y in v if x != y).values())
            check(mult <= 2, "modular difference multiplicity")
            check(sum(abs(g-length) <= u for g in gaps.values()) <= mult*(2*u+1), "distinct gaps")
            long, short = Counter(), Counter()
            for a, g in gaps.items():
                for j in range(1, u+1):
                    if g > length+u:
                        long[(a+j*q) % m] += 1
                    if g < length-u:
                        short[(a-j*q) % m] += 1
            check(all(x == 1 and counts[c] == 0 for c, x in long.items()), "long")
            check(all(x <= counts[c] <= 2*abs(counts[c]-1) for c, x in short.items()), "short")


def sumset_audit(m, v):
    for d in range(2, 2*m+1):
        for j in range(1, d//2+1):
            h = min(min(x*j % d, -x*j % d) for x in v)
            if not h:
                continue
            a = [x for x in range(1, m//2+1) if 2*min(x*j % d, -x*j % d) < h]
            check(8*d*len(a) >= h*m-4*d, "tent")
            check(not {x+y for x in a for y in a}.intersection(v), "empty sumset")
            missing = m-1-len(v)*(len(v)-1)
            check((len(v)*len(a))**2 <= (len(v)-1+missing)*(m-len(a))**2,
                  "squared character bound")


def residue_audit(m, v):
    n = len(v)+1
    tested = 0
    check(m % n == 0, "canonical modulus")
    for unit in range(1, m):
        if gcd(m, unit) != 1:
            continue
        for shift in range(m):
            w = [(unit*x+shift-1) % m+1 for x in v]
            classes = {x % n: x for x in w}
            check(len(classes) == n-1, "class uniqueness")
            r, = set(range(n))-classes.keys()
            if r == 0:
                check(min(min(x % n, -x % n) for x in w) == 1, "canonical lift")
            elif gcd(r, n) == 1 and 2*classes[0] > m and classes[2*r % n] < classes[0]:
                a = pow(-r, -1, n)
                t = F(a, n)+(1+F(1, 2*m))/(n*classes[0])
                check(min(abs(x*t-round(x*t)) for x in w) > F(1, n), "perturbed lift")
                tested += 1
    check(tested > 0, "perturbation nonvacuous")


def main():
    exponents()
    rank_audit()
    walk_audit()
    triple_audit()
    expected = [
        ((2, 0, 1), 31, [6, 8, 9, 14, 26, 30], 2068706, F(3, 10), F(1, 20), {0:18, 1:11, 2:2}),
        ((2, 1), 24, [2, 11, 15, 16, 18], F(7048797, 5), F(3, 11), F(5, 33), {0:18, 1:6}),
        ((2,), 20, [3, 14, 16, 17], F(1811309, 2), F(3, 10), F(1, 10), {0:15, 1:5})]
    examples = list(samples())
    check(len(examples) == len(expected), "sample count")
    for entry, (poly, m, v) in zip(expected, examples):
        check(entry[:3] == (poly, m, v), "construction")
        k = len(v)
        check(len({(x-y) % m for x in v for y in v if x != y}) == k*(k-1), "Sidon")
        total, avg, smallest, (best, neg_t), qs, hist = diagnostic(m, v)
        check((avg, best, -neg_t, hist) == entry[3:], "diagnostics")
        check(not qs and best > F(1, k) and avg > F(1, 30), "negative controls")
        check(smallest >= 2*((volume(400*(k+1))-1)//m), "height obstruction")
        check(min(abs(x*neg_t-round(x*neg_t)) for x in v) == best, "witness")
        if m == 31:
            check(all(min(min(x*j % m, -x*j % m) for x in v)*7 < m
                      for j in range(m)), "Singer grid")
        else:
            canonical = [(x-2) % m+1 for x in v] if m == 24 else v
            check({x % (k+1) for x in canonical} == set(range(1, k+1)), "canonical")
            residue_audit(m, canonical)
        cut_audit(m, v)
        sumset_audit(m, v)
        print(m, v, "relations", total, "mean", avg, "L", best, "time", -neg_t, "cuts", hist)
    residue_audit(6, [2, 4])
    # Ordinary Sidon in [1,13] with repeated directed modular differences.
    ordinary = [1, 2, 4, 8, 13]
    diff = [x-y for x in ordinary for y in ordinary if x != y]
    check(len(set(diff)) == len(diff) > len(set(x % 13 for x in diff)), "wraparound")
    cut_audit(13, ordinary)
    for d in range(1, 7):
        for j in range(1, 11):
            r = Counter(x+d*t for x in ordinary for t in range(1, j+1))
            n = len(ordinary)*j
            m = 13+d*j
            check(sum(r.values()) == n and sum(t*t for t in r.values()) <= n+j*(j-1),
                  "shift energy")
            dist = sum(abs(F(r[i], n)-F(1, m)) for i in range(1, m+1))
            check(dist**2 <= F(m*(n+j*(j-1)), n*n)-1, "shift uniformity")
    print("Exact checks passed")


if __name__ == "__main__":
    main()

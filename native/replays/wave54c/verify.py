"""Wave 54C. Finite algebraic identities and exact witnesses, not asymptotic certification."""
from collections import Counter
from fractions import Fraction
from itertools import chain, product
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, label):
    if not ok:
        raise ValueError(label)


def signed_test(v, n, d, u, level=1):
    a = pow(d*u, -1, n)
    limit = level*d
    signed = {j for j in range(-limit, limit+1)
              if any((x-j*u) % n == 0 and (n*x-j) % d == 0 for x in v)}
    den = n*d
    num = a*d+n
    r = min(min(x*num % den, -x*num % den) for x in v)
    check((not signed) == (r > limit), (n, d, u, v))
    return r


def bands():
    k = 10**6
    m = k*k-k+1
    primes = (101, 103, 107, 109, 113)
    intervals = []
    for d in primes:
        length = m//(k-d)
        for a in range(1, d):
            for j in range(1, 16):
                lo, hi = [m*(Fraction(a, d)+Fraction(4*j+t, 4*d*length))
                          for t in (1, 3)]
                check(hi//1-lo//1 >= k//(8*d), "short band")
                intervals.append((lo, hi))
                for p in primes:
                    if d != p:
                        check(p*(Fraction(hi, m)-Fraction(a, d)) < Fraction(1, 2*d),
                              "overlap displacement")
    intervals.sort()
    check(all(b < c for (_, b), (c, _) in zip(intervals, intervals[1:])), "band overlap")
    return len(intervals)


class Field:
    """Nonzero elements encoded by log to X. None is the field zero."""
    def __init__(self, p, degree):
        self.p = p
        self.size = p**degree-1
        one = (1,)+(0,)*(degree-1)
        preferred = {(5, 6): (2, 0, 0, 0, 0, 1)}
        first = [preferred[p, degree]] if (p, degree) in preferred else []
        for coeff in chain(first, product(range(p), repeat=degree)):
            if not coeff[0]:
                continue
            logs, z = {}, one
            while z not in logs and any(z):
                logs[z] = len(logs)
                z = tuple((b-z[-1]*a) % p for a, b in zip(coeff, (0,)+z[:-1]))
            if z == one and len(logs) == self.size:
                self.logs = logs
                self.vectors = list(logs)
                self.zero = (0,)*degree
                return
        raise ValueError("primitive polynomial missing")

    def add(self, *args):
        vectors = [self.zero if x is None else self.vectors[x % self.size] for x in args]
        return self.logs.get(tuple(sum(column) % self.p for column in zip(*vectors)))

    def neg(self, x):
        return x if self.p == 2 or x is None else (x+self.size//2) % self.size

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, *args):
        return None if None in args else sum(args) % self.size


def group_identity(field, exponent, ratio, j):
    power = 1
    while j % (power*field.p) == 0:
        power *= field.p
    r = abs(j)//power
    b = (1 if j > 0 else -1)*exponent*pow(power, -1, field.size)
    left = field.sub(0, exponent+ratio*j)
    if j < 0 and left is not None:
        left = (left-field.neg(exponent+ratio*j)) % field.size
    check(left == field.mul(*([field.sub(0, b+ratio*r)]*power)), "signed Frobenius")
    check((left is None) == (field.sub(0, b+ratio*r) is None), "root")


def scalar(field, s, singer):
    m = 3 if singer else 1
    n = s*s-s+1 if singer else s+1
    mod = s**4+s*s+1 if singer else field.size
    delta = 0 if field.p == 2 else field.size//(2*(s-1))
    check(field.sub(delta*s**m, field.neg(delta)) is None, "anti-invariance")
    if singer:
        base = [x for x in range(mod) if field.add(x, x*s*s, x*s**4) is None]
    else:
        base = [x for x in range(mod) if field.sub(x, s*x) == delta]
    check(len(base) == (s*s+1 if singer else s), "size")
    check(len({(x-y) % mod for x in base for y in base if x != y})
          == len(base)*(len(base)-1), "Sidon")
    trials = 0
    for c in (0, 1, n-1):
        fibers = [[] for _ in range(n)]
        for x in base:
            v = (x-c-1) % mod+1
            fibers[v % n].append(v)
        check(len(fibers[-c % n]) == (s+1 if singer else 0), "exceptional fiber")
        for u in range(1, 3*n+1):
            for j in range(-8, 9):
                if j:
                    slope = s**4+s**5-s-s*s if singer else s-1
                    group_identity(field, c*slope, u*slope, j)
                x = c+j*u
                if singer:
                    b = field.sub(x*(s+s*s), x*(s**4+s**5))
                else:
                    b = field.sub(x, s*x)
                check((b is None) == (x % n == 0), "degeneracy")
                if b is None:
                    continue
                r = delta+(b if singer else -b)
                check(r*(s**m-1) % field.size == 0, "subfield")
                check(fibers[j*u % n] == [(j*u+r-1) % mod+1], "scalar inversion")
                trials += 1
        if n > 5:
            v = sum(fibers, [])
            for d in (2, 3, 5):
                if gcd(n, d) == 1:
                    for u in range(1, n):
                        if gcd(u, n) == 1:
                            signed_test(v, n, d, u)
    return trials


def complement(field, s):
    n, h = s*s-s+1, s*s+s+1
    mod = n*h
    theta = field.size//(s**3-1)
    base = [None]+list(range(0, field.size, field.size//(s-1)))
    ext = [None]+list(range(0, field.size, field.size//(s*s-1)))
    plane = {0} | {field.add(theta, a) % mod for a in ext}
    check(Counter(x % n for x in plane)[0] == s+1, "heavy class")
    counts = Counter(x % h for x in plane)
    seen = set()
    for a, b, c in product(base, repeat=3):
        if next((x for x in (a, b, c) if x is not None), None) != 0:
            continue
        value = field.add(a, field.mul(b, theta), field.mul(c, 2*theta))
        check(value % theta == 0, "norm projection")
        r = value//theta % h
        seen.add(r)
        roots = int(c is None)+sum(field.add(a, field.mul(b, x), field.mul(c, x, x))
                                   is None for x in base)
        check(counts[r] == 2-roots, "splitting fiber")
        if field.p == 2:
            if b is None:
                check(roots == 1, "inseparable")
            else:
                z = field.mul(a, c, -2*b)
                terms = [] if z is None else [z*2**i for i in range(s.bit_length()-1)]
                check((not terms or field.add(*terms) is None) == (roots == 2), "trace")
        else:
            four = field.mul(field.add(0, 0), field.add(0, 0))
            disc = field.sub(field.mul(b, b), field.mul(four, a, c))
            check(roots == (1 if disc is None else 2 if disc*(s-1) % (2*field.size) == 0
                            else 0), "discriminant")
    check(len(seen) == h, "all norm classes")
    appearances = Counter()
    for shift in range(0, mod, n):
        lift = [(x+shift-1) % mod+1 for x in plane]
        fiber = [x for x in lift if x % h == 0]
        appearances.update(fiber)
        check(len(fiber) < 2 or sum(fiber) == mod, "involution")
        for u in range(1, h):
            if gcd(u, h) == 1:
                signed_test(lift, h, 2, u)
    check(appearances == Counter({h*t: 1 for t in range(1, n)}) + Counter({mod: s+1}),
          "exception count")
    return len(seen)


def canonical_lines():
    tests = 0
    for d in (3, 5, 7, 11, 13):
        indices = [j for j in range(-d, d+1) if j]
        for drop in indices[:-1]:
            poly = [1]
            for j in indices:
                if j not in (d, drop):
                    poly = [(a+j*b) % d for a, b in zip(poly+[0], [0]+poly)]
            check(poly[d-1] == (-1-int(drop == -d)) % d, "switch coefficient")
        for p in (29, 47, 101, 257):
            k = p-1
            if k % d == 0:
                continue
            g = next(i for i in range(2, p) if len({pow(i, j, p) for j in range(k)}) == k)
            logs = {pow(g, i, p): i for i in range(k)}
            for scale in (1, 3):
                v = [x for x in range(1, k*p+1) if (scale*pow(g, x, p)-x) % p == 0]
                wall = [Fraction(2*i+1, 4*d) for i in range(2*d)]
                weights = [2]*len(wall)
                for j in indices[1:-1]:
                    count = 0
                    for i, x in enumerate(wall):
                        y = (d-j)*x+Fraction(logs[j % p]-logs[d], k)
                        if oracle.dist_to_int(y) <= Fraction(d-j, d**3):
                            count += 1
                            weights[i] += 1
                    if d >= 11:
                        check(count <= 2, "jump count")
                check(min(weights) <= 6, "light interval")
                for u in range(1, p):
                    y = logs[u*pow(scale, -1, p) % p]
                    bad = False
                    for j in indices:
                        c = logs[j % p]
                        f = (p*(y+c)-k*j*u)//(p*k)
                        x = -k*j*u+p*(y+c-k*f)
                        check(x in v and x % p == j*u % p, "canonical CRT")
                        bad |= (p*x-j) % d == 0
                    check(bad == (signed_test(v, p, d, u) <= d), "canonical line union")
                    tests += 1
    return tests


def translated():
    p, d = 101, 7
    g = next(i for i in range(2, p) if len({pow(i, j, p) for j in range(p-1)}) == p-1)
    totals = []
    for b in range(4):
        lift = [x for x in range(1, p*(p-1)+1) if (b+pow(g, x, p)-x) % p == 0]
        check({x % p for x in lift} == set(range(p))-{b}, "missing residue")
        wins = 0
        for u in range(1, p):
            value = signed_test(lift, p, d, u)
            if value > d:
                t = Fraction(pow(d*u, -1, p), p)+Fraction(1, d)
                check(min(oracle.dist_to_int(t*x) for x in lift)
                      == Fraction(value, p*d) > Fraction(1, p-1), "rational witness")
                wins += 1
        totals.append(wins)
    check(totals == [10, 7, 14, 13], "translated wins")
    return totals


def controls():
    samples = [v for v, _ in oracle.CANONICAL_SETS.values()]
    samples += [[1, 3, 4, 7], [5, 8, 9, 23, 28, 30]]
    for v in samples:
        signed_test(v, 17, 3, 5)
    for v, value in zip(samples[-2:], (Fraction(1, 5), Fraction(2, 7))):
        check(oracle.exact_L(v)[0] == value, "oracle")
    return len(samples)


if __name__ == "__main__":
    print("oracle controls", controls(), "bands", bands())
    for p0, exponent in ((2, 1), (3, 1), (2, 2), (5, 1)):
        order = p0**exponent
        sf = Field(p0, 6*exponent)
        bf = Field(p0, 2*exponent)
        print("s, Bose, Singer, norm", order, scalar(bf, order, False),
              scalar(sf, order, True), complement(sf, order))
    print("Ruzsa tests", canonical_lines(), "wins at 101", translated())

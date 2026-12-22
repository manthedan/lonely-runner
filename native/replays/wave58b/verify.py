"""Exact finite controls for Wave 58B. No numerical proxy for character estimates."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(ok, label):
    if not ok:
        raise ValueError(label)


# Lower coefficients, in ascending degree, of monic polynomials.
POLYS = {
    (2, 6): (1, 0, 0, 0, 0, 1),
    (3, 6): (2, 0, 0, 0, 0, 1),
    (2, 12): (1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1),
    (5, 6): (2, 0, 0, 0, 0, 1),
    (5, 3): (2, 0, 1),
    (2, 9): (1, 0, 0, 0, 0, 1, 0, 0, 0),
}


class Field:
    """Nonzero elements by log, with None for field zero."""
    def __init__(self, p, degree):
        coeffs = POLYS[p, degree]
        self.p = p
        self.order = p**degree - 1
        self.zero = (0,)*degree
        self.vec = []
        self.log = {}
        one = (1,) + (0,)*(degree-1)
        x = one
        for i in range(self.order):
            check(x != self.zero and x not in self.log, "primitive orbit")
            self.log[x] = i
            self.vec.append(x)
            x = tuple((a-x[-1]*c) % p for a, c in zip((0,)+x[:-1], coeffs))
        check(x == one, "field cycle")

    def add(self, *logs):
        rows = [self.zero if i is None else self.vec[i % self.order] for i in logs]
        return self.log.get(tuple(sum(c) % self.p for c in zip(*rows)))

    def neg(self, i):
        if i is None or self.p == 2:
            return i
        return (i+self.order//2) % self.order

    def mul(self, *logs):
        return None if None in logs else sum(logs) % self.order


def singer(field, q):
    m = q*q+q+1
    S = {v for v in range(m) if field.add(v, q*v, q*q*v) is None}
    check(len(S) == q+1 and {field.p*v % m for v in S} == S, "trace orbit")
    # This autocorrelation gives all squared nonprincipal Fourier magnitudes.
    diffs = Counter((v-w) % m for v in S for w in S)
    check(diffs[0] == q+1 and all(diffs[j] == 1 for j in range(1, m)), "Singer")
    return S


def branches(field, S, s):
    h, n = s*s+s+1, s*s-s+1
    m = h*n
    check(gcd(h, n) == 1 and (s**3-1) % h == (s**3+1) % n == 0, "flip")
    fibers = {i: {z for z in S if z % h == i} for i in range(h)}
    for i, pair in fibers.items():
        X, Y, Z = [i*(s**3+1)*s**j for j in (0, 2, 4)]
        B = field.add(Z, field.neg(X), field.neg(Y))
        delta = field.add(field.mul(B, B), field.neg(field.mul(field.add(0, 0, 0, 0), X, Y)))
        check(len(pair) <= 2 and (delta is None) == (len(pair) == 1), "branch")
        for z in pair:
            other = s**3*z % m
            check(pair == {z, other}, "ordered fiber")
            t = (s*s-1)*z
            w = t*s**3
            check(field.mul(t, w) == field.mul(Y, -X), "norm product")
            check(field.add(t, w) == field.mul(B, -X), "factor sum")
            if len(pair) == 2:
                ordered = {((z+a*h) % m, (other-a*h) % m) for a in range(n)}
                check(ordered == {(b, a) for a, b in ordered}, "flip symmetry")
                check(len({a for a, b in ordered}) == n, "uniform marginal")
    for a in range(1, n):
        check((a*(1-s**3)) % n == 2*a % n != 0, "nontrivial quotient")
    return fibers


def lift(v, m):
    return (v-1) % m+1


def grouped(S, fibers, s, p):
    h, n = s*s+s+1, s*s-s+1
    m = h*n
    cases = 0
    for b in (0, 1, h, n, m-1):
        V = [lift(z-b, m) for z in S]
        for u in range(1, h):
            if gcd(u, h) != 1:
                continue
            for d in (2, 3, 4, 5, 6, 25, 10*s+1):
                if gcd(m, d) != 1:
                    continue
                a = pow(d*u, -1, h)
                den = d*h
                offset = d-1 if u % 2 else 1
                groups = defaultdict(list)
                hits = {0} if any(v % den == 0 for v in V) else set()
                for j in range(-d, d+1):
                    if j == 0:
                        continue
                    power = 1
                    while j % (power*p) == 0:
                        power *= p
                    r, c = j//power, b*pow(power, -1, h) % h
                    groups[r, c].append((power, j))
                    fiber = fibers[(c+r*u) % h]
                    vals = {lift(power*z-b, m) for z in fiber}
                    check(vals == {v for v in V if (v-j*u) % h == 0}, "power group")
                    if any((offset*h*v-j) % d == 0 for v in vals):
                        hits.add(j)
                direct = {j for j in range(-d, d+1)
                          if any(((a*d+offset*h)*v-j) % den == 0 for v in V)}
                check(hits == direct, "signed CRT")
                for (r, c), indices in groups.items():
                    fiber = fibers[(c+r*u) % h]
                    if len(fiber) != 2:
                        continue
                    z, w = sorted(fiber)
                    count = sum(any((offset*h*lift(power*y-b, m)-j) % d == 0
                                    for y in (z+i*h, w-i*h) for power, j in indices)
                                for i in range(n))
                    check(Fraction(count, n) <= 2*len(indices)*(Fraction(1, d)+Fraction(1, n)),
                          "paired group union")
                cases += 1
    return cases


def prime_list(bound):
    return [x for x in range(2, bound+1) if all(x % i for i in range(2, x))]


def heavy_moments(U, s):
    h, n = s*s+s+1, s*s-s+1
    A = [z//n for z in U if z % n == 0]
    check(len(A) == s+1, "heavy cardinality")
    check(len({(a-b) % h for a in A for b in A if a != b}) == h-1, "compressed")
    for d in range(1, h+1):
        w = h//(d//gcd(d, n))
        counts = [sum(n*lift(a-i, h) % d == 0 for a in A) for i in range(h)]
        check(sum(counts) == (s+1)*w, "heavy mean")
        check(sum(c*(c-1) for c in counts) == w*(w-1), "heavy pairs")
        check(counts.count(0)*(s+w) <= s*(h-w), "heavy zeros")


def all_cuts(S, s):
    q = s*s
    h, n = q+s+1, q-s+1
    m, k = h*n, q+1
    patterns = Counter(tuple(sorted(a*z % m for z in S)) for a in range(1, m)
                       if gcd(a, m) == 1)
    trials = [(d, a) for d in prime_list(131) if gcd(d, m) == 1
              for a in range(1, h) if gcd(a, h) == 1]
    seen = heavy = last = 0
    for U, weight in patterns.items():
        heavy_moments(U, s)
        for b in range(m):
            V = [lift(z-b, m) for z in U]
            for d, a in trials:
                den = d*h
                num = a*d+h
                if all(k*min(v*num % den, -v*num % den) > den for v in V):
                    break
            else:
                raise ValueError(("no signed witness", s, U, b))
            if b % n == 0 or d > 31:
                check(min(oracle.dist_to_int(Fraction(v*num, den)) for v in V) >
                      Fraction(1, k), "oracle witness")
            last = max(last, d)
            seen += weight
            heavy += weight*int(b % n == 0)
    check(seen == m*oracle.euler_phi(m) and seen == n*heavy, "all cuts")
    check(last == {2: 131, 3: 23, 4: 29, 5: 17}[s], "prime cutoff")
    return seen, heavy, last


def truncation():
    probabilities = [Fraction(j, 101) for j in range(1, 10)]
    exact = prod(1-x for x in probabilities)
    partial = Fraction(1)
    for r in range(1, 10):
        term = sum(prod(row) for row in combinations(probabilities, r))
        partial += (-1)**r*term
        if r % 2:
            check(partial <= exact <= partial+term, "odd truncation")
    for l in range(1, 8):
        r = 200*l+1
        check(Fraction(15, 200)**r < Fraction(1, 3**(12*l)), "tail")
    for n in range(1, 20):
        check(sum((-1)**i*comb(n, i) for i in range(6)) <= 0, "binomial")


def cuts(S, m):
    S = sorted(lift(z, m) for z in S)
    k = len(S)
    check(len({v-w for v in S for w in S if v != w}) == k*(k-1), "integer Sidon")
    primes = [q for q in prime_list(k-1) if 2*q >= k and m % q]
    total = reciprocal = 0
    for q in primes:
        sets = [{(s+m*int(s <= b)) % q for s in S} for b in range(m)]
        good = {b for b in range(m) if b % q not in sets[b]}
        reciprocal += len(good)
        for b in good:
            V = [lift(s-b, m) for s in S]
            check(min(oracle.dist_to_int(Fraction(v, q)) for v in V) >
                  Fraction(1, k), "pure reciprocal")
        for width in (1, 2, 5, 11, 20):
            labels = set()
            for b in range(0, m-width, width):
                end = b+width
                A = range(b, end)
                counts = Counter(i % q for i in A)
                light = {r for r in range(q) if 2*q*counts[r] < width}
                variance = sum((q*counts[r]-width)**2 for r in range(q))
                check(len(light)*width**2 <= 4*variance, "light residues")
                K = [s for s in S if b < s <= end]
                missing = q-len(sets[b])
                check(missing <= len(K)+len(light)+Fraction(2*q*len(good.intersection(A)), width),
                      "representative misses")
                pairs = [(s, t) for s in K for t in K if (s-t-m) % q == 0]
                check(len(pairs) >= len(K)-missing-(k-len(sets[end])), "match bound")
                for s, t in pairs:
                    check(s != t and s-t not in labels, "disjoint difference labels")
                    labels.add(s-t)
                total += len(pairs)
            check(len(labels) <= 1+2*width//q, "packed band")
    return total, reciprocal


def main():
    truncation()
    for s, p, degree in [(2, 2, 6), (3, 3, 6), (4, 2, 12), (5, 5, 6)]:
        field = Field(p, degree)
        S = singer(field, s*s)
        fibers = branches(field, S, s)
        print("s, signed cases, (all, heavy, last prime)", s, grouped(S, fibers, s, p),
              all_cuts(S, s))
        if s == 2:
            values = [oracle.exact_L([lift(z-b, 21) for z in S])[0] for b in range(21)]
            check(min(values) == Fraction(4, 17), "exact minimum")
    for p, degree in [(5, 3), (2, 9)]:
        q = p**(degree//3)
        S = singer(Field(p, degree), q)
        print("nonsquare order, (matches, reciprocal witnesses)", q, cuts(S, q*q+q+1))
    V = [1, 2, 4, 8, 13, 21]
    check(oracle.exact_L(V)[0] == Fraction(7, 29), "ordinary control")
    print("ordinary Sidon", cuts(V, 28))


if __name__ == "__main__":
    main()

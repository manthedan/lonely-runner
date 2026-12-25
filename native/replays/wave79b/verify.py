"""Finite exact regressions for Wave 79B. Run with -OB."""
try:
    import oracle
except ModuleNotFoundError as error:
    if error.name != "oracle":
        raise
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parents[2]))
    import oracle

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product

gcd = oracle.gcd
powers = tuple(p**b for p in (2, 3, 5) for b in (1, 2, 3))
moduli = (1,) + powers + (12, 18, 72)


def check(condition, *data):
    if not condition:
        raise ValueError(data)


@lru_cache(None)
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@lru_cache(None)
def primes(n):
    return tuple(d for d in divisors(n) if len(divisors(d)) == 2)


@lru_cache(None)
def mu(n):
    return 0 if any(n % (p*p) == 0 for p in primes(n)) else (-1)**len(primes(n))


def nu(n):
    result = n
    for p in primes(n):
        result += result // p
    return result


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


@lru_cache(None)
def line(q):
    # Construct actual unit orbits, independently of the affine charts.
    points, index = [], {}
    units = [u for u in range(q) if gcd(u, q) == 1]
    check(len(units) == oracle.euler_phi(q), "units", q)
    for a, b in product(range(q), repeat=2):
        if gcd(gcd(a, b), q) != 1 or (a, b) in index:
            continue
        for u in units:
            key = (u*a % q, u*b % q)
            check(key not in index, "free action", q, key)
            index[key] = len(points)
        points.append((a, b))
    check(len(points) == nu(q), "direction count", q)
    return points, index


def direction(q, x):
    return line(q)[1].get((x[0] % q, x[1] % q))


@lru_cache(None)
def fibers(q, a):
    groups = [[] for _ in line(a)[0]]
    for j, x in enumerate(line(q)[0]):
        groups[direction(a, x)].append(j)
    check(all(len(row)*nu(a) == nu(q) for row in groups), "lift sizes", q, a)
    return groups


def average(q, a, values):
    """nu(q) times the averaging projection at a."""
    result = [0]*nu(q)
    for group in fibers(q, a):
        value = nu(a)*sum(values[j] for j in group)
        for j in group:
            result[j] = value
    return result


def project(q, s, averages):
    return [sum(mu(s//a)*averages[a][i] for a in divisors(s)) for i in range(nu(q))]


def projections(q):
    ds, size = divisors(q), nu(q)
    for j, point in enumerate(line(q)[0]):
        column = [int(i == j) for i in range(size)]
        av = {a: average(q, a, column) for a in ds}
        for a in ds:
            direct = [nu(a)*int(det(point, x) % a == 0) for x in line(q)[0]]
            check(av[a] == direct, "point-mass kernel", q, j, a)
            for b in ds:
                check(average(q, b, av[a]) == [size*x for x in av[gcd(a, b)]],
                      "commuting averages", q, j, a, b)
        parts = {s: project(q, s, av) for s in ds}
        check(list(map(sum, zip(*parts.values()))) == [size*x for x in column],
              "resolution of identity", q, j)
        for s, vector in parts.items():
            lifts = {a: average(q, a, vector) for a in ds}
            for p in primes(s):
                check(not any(lifts[s//p]), "last lift", q, s, p, j)
            for t in ds:
                factor = size if t == s else 0
                check(project(q, t, lifts) == [factor*x for x in vector],
                      "orthogonal projections", q, s, t, j)


def finite_fourier(q):
    # Reduce the polynomial of the unit sum modulo Phi_(p^b).
    p, = primes(q)
    step = q//p
    values = []
    for z in range(q):
        poly = Counter(u*z % q for u in range(q) if u % p)
        for i in range(step):
            top = poly[i+(p-1)*step]
            for k in range(p):
                poly[i+k*step] -= top
        expected = q*int(z == 0) - step*int(z % step == 0)
        check(poly[0] == expected and not any(poly[i] for i in range(1, q)),
              "unit sum", q, z)
        values.append(expected)
    points = line(q)[0]
    for a, b in product(range(q), repeat=2):
        target = direction(q, (-b, a))
        errors = [values[(a*x+b*y) % q] - q*int(i == target)
                  for i, (x, y) in enumerate(points)]
        # Test the differences of point masses spanning every last-lift kernel.
        for group in fibers(q, step):
            check(all(errors[i] == errors[group[0]] for i in group), "Fourier", q, a, b)


def lattice(d, g):
    m = d//g
    frozen = g
    for p in primes(m):
        while frozen % p == 0:
            frozen //= p
    entries = []
    data = [i*i - 3*i + 7 for i in range(nu(d))]
    values = project(d, d, {a: average(d, a, data) for a in divisors(d)})
    energy = 0
    for k, (a, b) in enumerate(line(g)[0]):
        b = b or g
        while gcd(a, b) != 1:
            a += g
        v = pow(a, -1, b) if b > 1 else 0
        u = (a*v-1)//b
        # A = [(a,b),(u,v)] diag(1,g) [[1,1],[1,2]].
        def apply(i, j):
            return a*(i+j) + u*g*(i+2*j), b*(i+j) + v*g*(i+2*j)
        check(det(apply(1, 0), apply(0, 1)) == g, "index", d, g, k)
        images, residual = [], []
        for i, j in line(m)[0]:
            # At frozen primes impose (i+j,i+2j)=(1,0) by CRT.
            if frozen > 1:
                inv = pow(m, -1, frozen)
                i += m*((2-i)*inv % frozen)
                j += m*((-1-j)*inv % frozen)
            image = direction(d, apply(i, j))
            check((image is not None) == (gcd(i+j, gcd(g, m)) == 1), "chart", d, g, k)
            images.append(image)
            residual.append(0 if image is None else values[image])
        good = sorted(i for i in images if i is not None)
        check(good == fibers(d, g)[k], "branch bijection", d, g, k)
        entries.extend(good)
        energy += sum(x*x for x in residual)
        for p in primes(m):
            old = {tuple(row) for row in fibers(d, d//p)}
            for row in fibers(m, m//p):
                active = tuple(sorted(images[i] for i in row if images[i] is not None))
                check(not active or active in old, "last-lift bijection", d, g, k, p)
                check(sum(residual[i] for i in row) == 0, "last-lift sum", d, g, k, p)
        # Compare all coarser branch partitions after division, including mixed powers.
        for t in divisors(m):
            forward, reverse = {}, {}
            for i, image in enumerate(images):
                if image is None:
                    continue
                left = direction(t, line(m)[0][i])
                right = direction(g*t, line(d)[0][image])
                check(forward.setdefault(left, right) == right and
                      reverse.setdefault(right, left) == left, "coarser branches", d, g, t)
        for x, y in product(range(-6, 7), repeat=2):
            if gcd(x, y) != 1 or direction(g, (x, y)) != k:
                continue
            s, w = v*x-u*y, a*y-b*x
            check(w % g == 0, "membership", g, x, y)
            i, j = 2*s-w//g, w//g-s
            check(apply(i, j) == (x, y) and gcd(i, j) == gcd(i+j, g) == 1,
                  "primitive preimage", g, x, y)
            check(images[direction(m, (i, j))] == direction(d, (x, y)), "evaluation", d, g)
    check(sorted(entries) == list(range(nu(d))) and energy == sum(x*x for x in values),
          "counting norm", d, g)


def shared_expansion():
    for d, e in product(moduli, repeat=2):
        coefficients = Counter()
        for h in divisors(gcd(d, e)):
            if not mu(h):
                continue
            allocation = Counter()
            for a, b in product(divisors(d), divisors(e)):
                if gcd(a, b) != 1 or not mu(a*b):
                    continue
                u, w = a//gcd(a, h), b//gcd(b, h)
                allocation[u, w] += 1
                check(d % (h*u) == e % (h*w) == 0 and a*b >= u*w, "shared split", h, a, b)
                coefficients[a*b] += mu(h)*mu(a*b)
            check(all(n == 3**len(primes(h)) for n in allocation.values()), "allocation", d, e)
        for c in set(divisors(d*e)) | set(coefficients):
            check(coefficients[c] == int(gcd(d, e) == 1)*mu(c), "ray expansion", d, e, c)


def label_coefficients(q, limit):
    return {l: sum(mu(l//b) for b in divisors(l) if b <= limit) for l in divisors(q)}


def labels():
    examples = {x for speeds, _ in oracle.CANONICAL_SETS.values() for x in speeds}
    for q in set(moduli) | set(range(1, 65)):
        for limit in [Fraction(q, 7)] + [d-shift for d in divisors(q)
                                         for shift in (0, Fraction(1, 2))]:
            coefficients = label_coefficients(q, limit)
            for v in set(range(1, q+1)) | examples:
                value = sum(coefficients[l] for l in divisors(gcd(q, v)))
                check(value == int(gcd(q, v) <= limit), "label inversion", q, v, limit)
    # The gcd threshold acts on v. Applying it to dn would erase this term.
    q, M, d, n, v = 12, 12, 3, 5, 13
    check(gcd(n, q//d) == 1 and M*gcd(q, v) <= q < M*gcd(q, d*n), "cut location")
    # Arbitrary signed per-denominator adjoints. Group BEFORE squaring.
    full = range(40, 81)
    tests = (12, 15, 16, 18, 20, 21, 22)
    cuts = {q: label_coefficients(q, Fraction(q, 5)) for q in tests}
    grouped = defaultdict(int)
    lhs = pairs = restricted = 0
    for x in full:
        raw = 0
        for q in tests:
            value = (q*x+q+x) % 17 - 8
            raw += value*int(5*gcd(x, q) <= q)
            for l, c in cuts[q].items():
                grouped[x, l] += value*c
        if x % 3:
            lhs += (-1)**x*raw
            check(raw == sum(grouped[x, l] for l in divisors(x)), "grouped sum", x)
            pairs += len(divisors(x))
            restricted += sum(grouped[x, l]**2 for l in divisors(x))
    full_square = sum(value*value for value in grouped.values())
    check(0 < lhs*lhs <= pairs*restricted < pairs*full_square, "divisor Cauchy")


def cyclic_pairs():
    blocks = []
    for q in (1, 4, 6, 8, 9, 12, 18, 25, 27):
        for d in divisors(q):
            r = q//d
            k = oracle.euler_phi(q)//oracle.euler_phi(r)
            n = 2*r-1
            units = [a*n % r for a in range(q) if gcd(a, q) == 1]
            check(Counter(units) == Counter({b: k for b in range(r) if gcd(b, r) == 1})
                  and k <= d, "lift", q, d)
            blocks.append((q, r, n, units))
    for (q, r, n, ws), (s, t, m, zs) in product(blocks, repeat=2):
        R = oracle.lcm(r, t)
        counts = Counter((n*a*(R//r)-m*b*(R//t)) % R for a, b in product(range(q), range(s)))
        check(len(counts) == R and all(c*R == q*s for c in counts.values()),
              "cyclic fibers", q, r, s, t)
        distances = Counter()
        for w, z in product(ws, zs):
            residue = (w*(R//r)-z*(R//t)) % R
            if residue:
                distances[min(residue, R-residue)] += 1
            else:
                check((r, w) == (t, z), "reduced equality", w, z, r, t)
        total = 0
        for i in sorted(distances):
            total += distances[i]
            check(total*R <= 2*q*s*i, "nonzero differences", q, r, s, t, i)


def conductor_sums():
    # Real primitive characters and their lifts, including the principal case.
    for f, chi in ((1, (1,)), (3, (0, 1, -1)), (4, (0, 1, 0, -1)),
                   (5, (0, 1, -1, -1, 1)), (8, (0, 1, 0, -1, 0, -1, 0, 1))):
        for r in range(f, 81, f):
            extras = [l for l in divisors(r) if mu(l) and gcd(l, f) == 1]
            if f == 1:
                check(sum(Fraction(mu(l), l) for l in extras) ==
                      Fraction(oracle.euler_phi(r), r), "full pole", r)
            for n in range(1, 2*r+1):
                expansion = sum(mu(l)*chi[l % f]*chi[(n//l) % f] for l in extras if n % l == 0)
                check(expansion == chi[n % f]*int(gcd(n, r) == 1), "ordinary coefficient", f, r, n)
            # Squared Gauss magnitude by averaging its conjugates over units.
            corr = [sum(chi[a % f]*chi[(a+k) % f] for a in range(r)
                        if gcd(a, r) == gcd(a+k, r) == 1) for k in range(r)]
            ram = [sum(b*mu(r//b) for b in divisors(gcd(r, k))) for k in range(r)]
            for v in range(r):
                norm = Fraction(sum(c*ram[k*v % r] for k, c in enumerate(corr)), oracle.euler_phi(r))
                coefficient = sum(mu(l)*chi[l % f]*(r//(f*l))*chi[(v//(r//(f*l))) % f]
                                  for l in extras if v % (r//(f*l)) == 0)
                check(norm == f*coefficient**2 <= f*sum(divisors(gcd(r//f, v)))**2,
                      "Gauss bound", f, r, v)


def principal_regression():
    # q=M prime, N=q^3, U=d=1, all labels [ceil(N/2), N], gcd cap one.
    for q in (11, 17, 37, 101):
        N = q**3
        check(primes(q) == (q,) and Fraction(q*q, N) == Fraction(1, q), "scale", q)
        left = (N+1)//2
        retained = N-left+1 - (N//q-(left-1)//q)
        mass = Fraction(retained, N)
        check(label_coefficients(q, 1) == {1: 1, q: -1} and mass >= Fraction(1, 3),
              "principal cut", q)
        plateau = [n for n in range(q+1, 2*q) if 6*q <= 5*n <= 9*q and gcd(n, q) == 1]
        lam_lower = Fraction(len(plateau), 2)
        check(lam_lower >= Fraction(q, 4), "large length principal multiplier", q)
        # cos >= 1/2 on the support, z^(-1/2) >= 1, plateau width 1/32.
        density_lower = lam_lower*mass*Fraction(1, (q-1)*64)
        check(density_lower >= Fraction(1, 768), "principal density survives", q)


def main():
    check(oracle.verify_f_kill_mass() and oracle.verify_239_240_exact()
          and oracle.verify_g2_barrier_exact() and oracle.verify_coprime_window_barriers(),
          "oracle controls")
    for q in moduli:
        projections(q)
        if q in powers:
            finite_fourier(q)
        for g in divisors(q):
            lattice(q, g)
    shared_expansion()
    print("PASS directions, projectors, Fourier, lattice and ray expansion", moduli)
    labels()
    cyclic_pairs()
    conductor_sums()
    principal_regression()
    print("PASS label cut, completed grouping, cyclic pairs, Gauss sums and principal exception")


if __name__ == "__main__":
    main()

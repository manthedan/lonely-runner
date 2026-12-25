"""Finite witnesses and identities for Wave 77E. No asymptotic inference by sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError as exc:
    if exc.name != "oracle":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(condition, label):
    if not condition:
        raise ValueError(label)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def lcm(a, b):
    return a * b // gcd(a, b)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def det(rows):
    matrix = [list(row) for row in rows]
    previous = sign = 1
    for i in range(len(matrix) - 1):
        pivot = next((j for j in range(i, len(matrix)) if matrix[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            sign *= -1
        for row in matrix[i + 1:]:
            for j in range(i + 1, len(matrix)):
                num = matrix[i][i] * row[j] - row[i] * matrix[i][j]
                row[j], rem = divmod(num, previous)
                check(rem == 0, "nonintegral Bareiss step")
        previous = matrix[i][i]
    return sign * matrix[-1][-1]


def gram(rows):
    return det([[dot(a, b) for b in rows] for a in rows])


def sidon(v):
    counts = Counter(x + y for x in v for y in v)
    k = len(v)
    check(sum(n * n for n in counts.values()) == 2*k*k-k, "pair sums")
    check(len({x-y for x in v for y in v}) == k*k-k+1, "differences")


def covolume(v):
    # Two coprime initial entries yield a unimodular splitting of the dot map.
    a, b, *tail = v
    y = pow(b, -1, a)
    x = (1 - y*b) // a
    dual = [x, y] + [0]*len(tail)
    relations = [[b, -a] + [0]*len(tail)]
    for i, z in enumerate(tail):
        row = [-z*t for t in dual]
        row[i+2] = 1
        relations.append(row)
    check(dot(v, dual) == 1 and all(dot(v, row) == 0 for row in relations), "kernel")
    check(abs(det(relations + [dual])) == 1, "saturation")
    check(gram(relations) == dot(v, v), "complementary covolume")


def lattices():
    for k in range(4, 15):
        d = w = 1
        for i in range(1, k+1):
            d = lcm(d, i)
        w = d
        for i, j in combinations(range(k-1), 2):
            w = lcm(w, 2**j-2**i)
        v = [w*d] + [1+w*2**i for i in range(k-1)]
        check(all(gcd(a, b) == 1 for a, b in combinations(v, 2)), "legacy gcd")
        sidon(v)
        rows = [[0]*(i+1) + [2, -3, 1] + [0]*(k-i-4) for i in range(k-3)]
        check(all(dot(v, r) == 0 for r in rows), "legacy recurrence")
        check(det([r[3:] for r in rows]) == 1, "unit minor")
        check(0 < gram(rows) <= 14**(k-3), "Hadamard")
        D, T = F(1, k), 1
        if T >= D * min(v):
            raise RuntimeError("legacy cutoff must be strictly below D min V")
        check(oracle.exact_wave7b_B_T(v, T) == 0, "legacy normalized cutoff")
    for k in (4, 5, 8, 16, 32, 40, 48, 64, 96, 128):
        v = [k**5+2*k*k*i+i*i for i in range(k)]
        check(gcd(v[0], v[1]) == 1 and v[-1] < k**6, "poly primitive height")
        sidon(v)
        if k <= 48:
            covolume(v)
        if k >= 32:
            check(dot(v, v) <= 4**(k-1), "full rank determinant budget")
        check(all(2*b > k*k*gcd(a, b) for a, b in combinations(v, 2)), "ratio gap")
        for c in (F(1, 2), F(3, 4), F(94, 125), F(1)):
            check(oracle.exact_wave7b_B_T(v, c*k, c=c) == 0, "scaled zero")
        check(min(oracle.dist_to_int(F(x, 2*k**5)) for x in v)
              >= F(1, 2)-F(1, k*k), "clearance witness")


def arithmetic():
    c = F(94, 125)
    check(2*c == F(188, 125) and c > F(3, 4), "threshold")
    check(oracle.exact_p_N([1, 2, 3], F(3, c)) == 0, "small-k warning")
    check(oracle.exact_p_N([1, 2, 3, 4], F(4, c)) == F(1, 20), "strict miss")
    for k in range(2, 6):
        D = F(2*c, k)
        for v in combinations(range(1, 11), k):
            for T in (F(1, 2), F(1), 2*c, F(3)):
                energy = oracle.exact_wave7b_B_T(v, T, c=c)
                limit = T // D
                s = max(sum(x % g == 0 and x <= g*limit for x in v)
                        for g in range(1, max(v)+1))
                tau = sum(x % g == 0 for x in v for g in range(1, x+1))
                check(D*D*s*(s-1) <= energy <= D*D*tau*max(0, s-1), "grid bounds")
                defect = 2*sum(min(D*D, F(D*gcd(a, b), b)) for a, b in combinations(v, 2))
                check(defect <= energy + F(4*c*c, T), "Palm defect")
                check(energy == 4*c*c*oracle.exact_B_T(v, F(T, D)), "oracle conversion")
    d = 1
    for k in range(1, 49):
        d = lcm(d, k)
        if k < 2:
            continue
        v = [d//i for i in range(1, k+1)]
        check(oracle.exact_wave7b_B_T(v, 2*c, c=c) == F(4*c*c*(k-1), k), "reciprocal")
        for i, x in enumerate(v, 1):
            for j in range(1, 2*k+1):
                if x % j == 0:
                    g = x//j
                    check(d % g == 0 and d//g == i*j <= 2*k*k, "grid divisor")


def lifts():
    # Count exact point fibers of the two-label lift on a cyclic sample.
    for n in (12, 17, 30):
        for p, r in product(range(1, 9), repeat=2):
            g = gcd(p, r)
            a, b = p//g, r//g
            for t, s in product(range(n), repeat=2):
                if (p*t-r*s) % n:
                    continue
                nu = (p*t-r*s)//n
                i, j = next((i, j) for i, j in product(range(g), repeat=2)
                            if (a*i-b*j-nu) % g == 0)
                us = [F(F(t, n)-F(i, g)+l, b) % 1 for l in range(b)]
                check(sum((a*u+F(j, g)-F(s, n)) % 1 == 0 for u in us) == 1,
                      "two-label lift")
    for u, v in combinations(range(1, 14), 2):
        g = gcd(u, v)
        diffs = Counter((F(i, u)-F(j, v)) % 1 for i in range(u) for j in range(v))
        check(diffs == Counter({F(i, lcm(u, v)): g for i in range(lcm(u, v))}),
              "difference mesh")
        for p in (2, 3, 5, 7):
            if u % p == 0 or v % p == 0:
                continue
            for i, j in product(range(u), range(v)):
                a, b = (-i*pow(u, -1, p)) % p, (-j*pow(v, -1, p)) % p
                check((a == b) == ((u*j-v*i) % p == 0), "narrow branches")
                if a == b:
                    check(u*((j+a*v)//p)-v*((i+a*u)//p) == (u*j-v*i)//p,
                          "branch determinant")


def endpoint_index():
    # Rank-two endpoint lattice from Step 18, including perturbations.
    cases = 0
    for q in range(2, 19):
        for i, j in product(range(1, q), repeat=2):
            if gcd(gcd(i, j), q) != 1:
                continue
            pairs = [(a, b) for a, b in product(range(1, 11), repeat=2)
                     if (a*i-b*j) % q == 0 and gcd(a, b) <= 2]
            index = largest = 0
            for (a, b), (c, d) in combinations(pairs, 2):
                area = abs(a*d-b*c)
                index = gcd(index, area)
                largest = max(largest, area)
            if not index:
                continue
            check(index % q == 0, "rational denominator")
            check(index*(len(pairs)-1) <= 8*largest, "triangulation bound")
            t, u = F(i, q)+F(1, 100003), F(j, q)-F(1, 100019)
            error = max(oracle.dist_to_int(a*t-b*u) for a, b in pairs)
            for x in (t, u):
                check(largest*oracle.dist_to_int(index*x) <= 20*index*error,
                      "endpoint approximation")
            cases += 1
    check(cases >= 100, "insufficient independent endpoints")


def mobius(n):
    m = 1
    for p in range(2, n+1):
        if n % p == 0:
            n //= p
            m *= -1
            if n % p == 0:
                return 0
    return m


def projective():
    for q in range(1, 27):
        # Enumerate actual unit orbits and compare reduction and projector ranks.
        reps = {}
        for a, b in product(range(q), repeat=2):
            if gcd(gcd(a, b), q) != 1:
                continue
            image = min((a*j % q, b*j % q) for j in range(1, q+1) if gcd(j, q) == 1)
            reps[image] = 1
        nu = {d: sum(gcd(i, d) == 1 for i in range(1, d+1)) for d in range(1, q+1)}
        for d in range(1, q+1):
            nu[d] = F(sum(gcd(gcd(a, b), d) == 1 for a, b in product(range(d), repeat=2)), nu[d])
        check(len(reps) == nu[q], "projective cardinality")
        m = list(reps)
        for a, b in m:
            row = []
            for u, v in m:
                z = a*v-b*u
                check((z % q == 0) == ((a, b) == (u, v)), "direction test")
                row.append(sum(mobius(q//d)*F(nu[d], nu[q]) for d in range(1, q+1)
                               if q % d == 0 and z % d == 0))
            check(sum(row) == (q == 1), "fiber cancellation")
            check(dot(row, row) == row[m.index((a, b))], "projected mass")
    for a, b, c in product(range(1, 13), repeat=3):
        g = gcd(gcd(a, b), c)
        check(sum(mobius(d) for d in range(1, g+1) if g % d == 0) == (g == 1),
              "primitive triples")


def terminal_plane():
    # x,y,n on 11*x+3*y=7*n, with speeds 37*x+10*y.
    c, d, r, s, q = 37, 10, 11, 3, 7
    t = F(r, q*c)
    points = [(x, y, (r*x+s*y)//q) for x in range(-6, 7) for y in range(-2, 3)
              if (r*x+s*y) % q == 0 and c*x+d*y > 0]
    check(len({F(n, c*x+d*y) for x, y, n in points}) > 1, "distinct centers")
    check(all(abs((c*x+d*y)*t-n) <= F(2, q*c) for x, y, n in points), "plane")
    images = {}
    for x, y in product(range(-18, 19), range(-6, 7)):
        v = c*x+d*y
        check(2*abs(q*t*v-(r*x+s*y)) < 1, "rounding")
        check(v not in images, "enlarged injection")
        images[v] = (x, y)


if __name__ == "__main__":
    lattices()
    arithmetic()
    lifts()
    endpoint_index()
    projective()
    terminal_plane()
    print("Wave 77E finite checks passed (lattices, B_T, grids, lifts, endpoints, projectors, plane)")

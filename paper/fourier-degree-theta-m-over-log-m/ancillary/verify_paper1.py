#!/usr/bin/env python3
"""Exact checks for "The Fourier degree of slab-avoiding tests".

Standard library only; integers and fractions.Fraction only, no floating point.
Run:  python3 -OB verify_paper1.py      (a few seconds; exit status 0 on success)

Each check names the statement of the paper it supports. The finite data are
checked here; the general arguments that use them are proved in the paper. In
particular, passing from Lambda_m(f) < 0 to d*(m,0) <= deg f uses the
criterion proposition ("reduction to positivity").
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial


def require(ok, message):
    # An explicit exception: unlike an assert statement, it survives python3 -O.
    if not ok:
        raise SystemExit("FAILED: " + message)


# ---------------------------------------------------------------- polynomials
# A polynomial is a dict {exponent tuple: Fraction} without zero coefficients.
# Exponents may be negative, so the same code serves polynomials in u_i and
# Laurent polynomials in z_i = e(x_i).

def add(p, q, scale=1):
    out = dict(p)
    for n, c in q.items():
        out[n] = out.get(n, F(0)) + scale * c
    return {n: c for n, c in out.items() if c}


def mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            n = tuple(i + j for i, j in zip(a, b))
            out[n] = out.get(n, F(0)) + x * y
    return {n: c for n, c in out.items() if c}


def linear(size, constant, coefficients, atom):
    """constant + sum_i coefficients[i] * atom(size, i)."""
    p = {(0,) * size: F(constant)} if constant else {}
    for i, c in coefficients.items():
        p = add(p, atom(size, i), c)
    return p


def unit(size, i, e):
    return tuple(e if l == i else 0 for l in range(size))


def variable(size, i):
    return {unit(size, i, 1): F(1)}


def cosine(size, i):
    """cos(2 pi x_i) = (z_i + 1/z_i)/2."""
    return {unit(size, i, 1): F(1, 2), unit(size, i, -1): F(1, 2)}


def degree(p):
    return max(sum(abs(e) for e in n) for n in p)


def mean(p):
    return p.get((0,) * len(next(iter(p))), F(0))


def set_to_one(p, i):
    out = {}
    for n, c in p.items():
        n = n[:i] + (0,) + n[i + 1:]
        out[n] = out.get(n, F(0)) + c
    return {n: c for n, c in out.items() if c}


def gamma(m, s):
    return F((-1) ** s, comb(m - 1, s))


# --------------------------------------------------------------------- checks
def shifted_witness():
    """Introduction: v = (1,...,5), phases (0,46,38,47,72)/94."""
    V, A, Q = (1, 2, 3, 4, 5), (0, 46, 38, 47, 72), 94

    def height(t):
        values = [(v * t + F(a, Q)) % 1 for v, a in zip(V, A)]
        return min(min(x, 1 - x) for x in values)

    # The minimum of the distances is piecewise linear in t. A maximum lies where
    # one distance peaks or where two agree: v t + a = +-(w t + b) mod 1.
    times = set()
    for i, (v, a) in enumerate(zip(V, A)):
        for w, b in list(zip(V, A))[i:]:
            for sign in (1, -1):
                d = v - sign * w
                if d:
                    times.update(F(sign * b - a + Q * n, Q * d) % 1 for n in range(abs(d)))
    best = max(height(t) for t in times)
    require(best == F(15, 94) and best < F(1, 6), "shifted witness")
    return f"max_t min_i ||v_i t + phi_i|| = {best} < 1/6 ({len(times)} candidate times)"


def beta_moments():
    """Lemma (Beta moments): the moments and the averaging recurrence."""
    for m in range(2, 41):
        for s in range(m):
            integral = m * sum((-1) ** i * comb(m - 1 - s, i) * F(1, s + i + 1)
                               for i in range(m - s))
            require(integral == F(1, comb(m - 1, s)), "Beta moment")
            if s:
                require((m - s) * gamma(m, s) + s * gamma(m, s - 1) == 0, "averaging recurrence")
                require((m - s) * F(1, comb(m - 1, s))
                        == F(factorial(s) * factorial(m - s), factorial(m - 1)), "common value")
    return "moments and (m-s)gamma_s + s gamma_(s-1) = 0 for 2 <= m <= 40"


def grid_cubature():
    """Elementary cubature proposition: weights, total mass and moments."""
    cases = 0
    for d in range(1, 5):
        for m in range(d + 1, 31):
            if m * (m - 1) < d ** 3 * (d + 1):
                continue
            total = (d + 1) ** m
            binomial = [F(comb(m, j) * d ** (m - j), total) for j in range(m + 1)]
            w = [b - F((-1) ** j * comb(d + 1, j) * d ** m, total)
                 for j, b in enumerate(binomial)]
            require(w[0] == 0 and min(w) >= 0 and sum(w) == 1, "grid weights")
            for q in range(d + 1):
                require(sum(x * comb(j, q) for j, x in enumerate(w))
                        == sum(x * comb(j, q) for j, x in enumerate(binomial)), "grid moments")
            cases += 1
    return f"weights and moments for {cases} pairs (d,m) with d <= 4, m <= 30"


def kernels():
    """Reproducing kernel lemma, parts (i) and (iii)."""
    def fejer(j, l):
        return max(F(0), 1 - F(abs(l), j))

    def K(j, l):
        return -2 * fejer(j, l) + 5 * fejer(2 * j, l) - 2 * fejer(4 * j, l)

    for a in range(8):
        j = 2 ** a
        require(all(K(j, l) == 1 for l in range(-j, j + 1)), "K_j reproduces degree j")
        require(sum(K(j, l) for l in range(-4 * j, 4 * j + 1)) == 0, "K_j(0) = 0")
        require(K(j, 4 * j - 1) == F(-1, 2 * j) and K(j, 4 * j) == 0, "top coefficient")
        if a:
            require(all(K(j, l) == K(j // 2, l) for l in range(j // 2 + 1)), "increment support")
    return "reproducing kernels K_j for j = 1, 2, ..., 128"


def taper_example():
    """Harmonic taper with m = 226, r_i = 1/227 and (D,B,M) = (9,50,14)."""
    m, r, D, B, M = 226, F(1, 227), 9, 50, 14
    H = sum(F(1, j) for j in range(1, D + 1))
    p = [F(1, j * H) for j in range(1, D + 1)]
    Omega = 1 + sum(x * x for x in p) * F(1, 2)
    Gamma = B - F(m, 2 * H * Omega)
    c = F(D + 10 * B * r * r * D * (D + 1), H)
    c_sum = sum(x * (j + B * 20 * j * j * r * r) for j, x in enumerate(p, 1))
    slab = 1 - 4 * (M * M - 1) * r * r
    require(sum(p) == 1 and c == c_sum, "taper weights")
    require(H == F(7129, 2520), "H_9")
    require(Omega == F(111423423, 101645282), "Omega")
    require(c == F(2520, 7129) * (9 + F(45000, 51529)), "slab constant")
    require(slab == F(50749, 51529), "slab minimum")
    require(Gamma > 0 and slab > 0, "signs")
    left, right = F(m * c * c, M * slab), Omega * Gamma * Gamma
    # Printed decimals are truncations.
    for value, digits in ((Gamma, 135614), (left, 1996515), (right, 2016050)):
        require(F(digits, 10000) <= value < F(digits + 1, 10000), "printed decimals")
    require(left < right, "criterion of the taper proposition")
    cost = 2 * B + M - 3
    require(cost == 111 and cost <= 113 == m // 2, "cost")
    return "m = 226, (D,B,M) = (9,50,14): 199.6515... < 201.6050..., cost 111 <= 113"


def degree_two_tests():
    """d*(2,0) <= 2 and d*(3,0) <= 2: explicit tests."""
    def P2(atom):
        return mul(linear(2, 1, {0: -1}, atom), linear(2, 1, {1: -1}, atom))

    def P3(atom):
        p = linear(3, 3, {0: -2, 1: -2, 2: -2}, atom)
        for i in range(3):
            p = add(p, mul(atom(3, i), atom(3, i)), -1)
        for i, l in combinations(range(3), 2):
            p = add(p, mul(atom(3, i), atom(3, l)), 2)
        return p

    require(degree(P2(cosine)) == 2 and mean(P2(cosine)) == 1, "m = 2 test")
    require(all(not set_to_one(P2(variable), i) for i in range(2)), "m = 2 vanishing")
    require(degree(P3(cosine)) == 2 and mean(P3(cosine)) == F(3, 2), "m = 3 test")
    for i in range(3):
        a, b = (l for l in range(3) if l != i)
        gap = linear(3, 0, {a: 1, b: -1}, variable)
        require(set_to_one(P3(variable), i) == mul({(0, 0, 0): F(-1)}, mul(gap, gap)),
                "m = 3 separator on u_i = 1")
    return "m = 3: degree 2, mean 3/2, P = -(u_j-u_k)^2 on u_i = 1; m = 2 product test"


def frequencies(size, bound):
    return [n for n in product(range(-bound, bound + 1), repeat=size)
            if sum(map(abs, n)) <= bound]


def characters(law, n):
    """Real and imaginary part of the mean of e(n.y), y in quarter units."""
    parts = [F(0)] * 4
    for y, weight in law.items():
        parts[sum(a * b for a, b in zip(n, y)) % 4] += weight
    return parts[0] - parts[2], parts[1] - parts[3]


def six_cubature():
    """d*(6,r) >= 4: the measure on T^5 and its lift to six hyperplanes."""
    recipe = {(0, 1, 4): F(2, 3), (0, 4, 1): F(1, 6), (3, 1, 1): F(1, 6)}
    require(sum(recipe.values()) == 1, "recipe weights")
    law = Counter()
    for (zero, half, quarter), weight in recipe.items():
        words = set(permutations("0" * zero + "h" * half + "q" * quarter))
        for word in words:
            choices = [{"0": (0,), "h": (2,), "q": (1, 3)}[x] for x in word]
            for y in product(*choices):
                law[y] += weight * F(1, len(words) * 2 ** quarter)
    require(sum(law.values()) == 1 and min(law.values()) > 0, "measure on T^5")
    for n in frequencies(5, 3):
        s = sum(map(bool, n))
        require(characters(law, n) == (gamma(6, s), 0), "moments on T^5")
    require([gamma(6, s) for s in range(4)] == [1, F(-1, 5), F(1, 10), F(-1, 10)], "gamma_6")

    # The printed table: sums over ordered tuples of distinct positions.
    kinds = {(1,): (-1, -4, 2), (3,): (-1, -4, 2), (2,): (-3, 3, 3), (1, 1): (0, 12, 0),
             (1, 2): (4, -8, 4), (1, 1, 1): (0, -24, -12)}
    means = {(1,): -1, (3,): -1, (2,): -1, (1, 1): 2, (1, 2): 2, (1, 1, 1): -6}
    for kind, row in kinds.items():
        for triple, entry in zip(recipe, row):
            value = {l: [1] * triple[0] + [(-1) ** l] * triple[1]
                     + [{0: 1, 1: 0, 2: -1, 3: 0}[l % 4]] * triple[2] for l in kind}
            total = 0
            for spots in permutations(range(5), len(kind)):
                term = 1
                for l, i in zip(kind, spots):
                    term *= value[l][i]
                total += term
            require(total == entry, "table entry")
        average = sum(w * x for w, x in zip(recipe.values(), row))
        tuples = factorial(5) // factorial(5 - len(kind))
        require(average == means[kind] and average * F(1, tuples) == gamma(6, len(kind)),
                "table mean and normalization")

    lift = Counter()
    for y, weight in law.items():
        for i in range(6):
            lift[y[:i] + (0,) + y[i:]] += weight * F(1, 6)
    require(sum(lift.values()) == 1 and all(0 in x for x in lift), "support on the hyperplanes")
    tested = [n for n in frequencies(6, 3) if any(n)]
    require(all(characters(lift, n) == (0, 0) for n in tested), "cubature on T^6")
    return (f"{len(lift)}-point cubature on the hyperplanes of T^6 kills all {len(tested)} "
            "frequencies 0 < |n|_1 <= 3")


def support_sums(f):
    sums = {}
    for n, c in f.items():
        s = sum(map(bool, n))
        sums[s] = sums.get(s, F(0)) + c
    return [sums.get(s, F(0)) for s in range(max(sums) + 1)]


def negative_functionals():
    """d*(7,0) <= 4 and d*(5,0) <= 3: nonnegative f with Lambda_m(f) < 0."""
    first = mul(linear(6, 0, {0: 1, 1: -1}, cosine),
                linear(6, 1, {0: 4, 1: 4, 2: -2, 3: -2, 4: -2, 5: -2}, cosine))
    f7 = mul(first, first)                       # a square
    root = linear(4, 1, {0: -2, 1: 1, 2: 1, 3: 1}, cosine)
    f5 = mul(linear(4, 1, {0: 1}, cosine), mul(root, root))   # (1+u_1) times a square
    cases = ((7, f7, 4, [13, 13, -58, 128, -96],
              [1, F(-1, 6), F(1, 15), F(-1, 20), F(1, 15)], F(-35, 6)),
             (5, f5, 3, [F(5, 2), 4, F(-9, 2), 6], [1, F(-1, 4), F(1, 6), F(-1, 4)], F(-3, 4)))
    for m, f, d, sums, gammas, value in cases:
        require(degree(f) == d and d < m, "degree")
        require(support_sums(f) == sums and mean(f) == sums[0], "support sums")
        require([gamma(m, s) for s in range(d + 1)] == gammas, "gamma values")
        require(sum(a * g for a, g in zip(sums, gammas)) == value and value < 0, "functional")
    return "Lambda_7(f) = -35/6 (degree 4), Lambda_5(f) = -3/4 (degree 3)"


CHECKS = (
    ("Shifted witness", shifted_witness),
    ("Beta moments and recurrence", beta_moments),
    ("Elementary grid cubature", grid_cubature),
    ("Reproducing kernels", kernels),
    ("Harmonic taper example", taper_example),
    ("d*(2,0), d*(3,0) <= 2", degree_two_tests),
    ("d*(6,r) >= 4", six_cubature),
    ("d*(7,0) <= 4, d*(5,0) <= 3", negative_functionals),
)

if __name__ == "__main__":
    for title, check in CHECKS:
        print(f"ok  {title}: {check()}", flush=True)
    print(f"All {len(CHECKS)} checks passed.")

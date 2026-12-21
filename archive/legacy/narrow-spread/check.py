"""Exact finite checks for the narrow speed interval argument."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, gcd, lcm, prod


def check_neighbors():
    cases = 0
    # The labels can be much larger than the reduced ratios.
    v = lcm(*range(1, 98)) * 10**80
    neighbors = {}
    for m in range(40, 98):
        for k in (-3, -2, -1, 1, 2, 3):
            if gcd(k, m) != 1:
                continue
            w = v * (m + k) // m
            assert w not in neighbors
            neighbors[w] = m, k
    for w, other in combinations(neighbors, 2):
        m, k = neighbors[w]
        n, ell = neighbors[other]
        div = gcd(w, other)
        a, b = w // div, other // div
        assert 1 <= max(a, b) <= 100**2
        first = (a - b) * m - b * k
        second = (a - b) * n + a * ell
        assert first * second == -a * b * k * ell != 0
        assert (first + b * k) // (a - b) == m
        cases += 1
    return cases


def check_projection():
    cases = shifts = 0
    # Use integer multiples of 1/(N L D_*) for every interval and shift.
    n = 17
    for v, w, modulus in product(range(1, 17), repeat=3):
        div = gcd(v, w)
        level = lcm(v, w)
        extra = modulus // gcd(modulus, level)
        mesh = level * extra
        base = n * mesh
        phases = [(j * base // modulus) % (n * extra) for j in range(modulus)]
        assert sorted(phases) == sorted(
            list(range(0, n * extra, n)) * (modulus // extra)
        )
        for first, second in [(1, 1), (3, 2), (2, 5)]:
            left = first * mesh // v
            right = second * mesh // w

            def overlap(displacement, left=left, right=right):
                return max(
                    0,
                    min(left, displacement + right) - max(-left, displacement - right),
                )

            bound = (left + right) // n + 2
            averaged = sum(
                overlap(i * n * extra + phase)
                for phase in phases
                for i in range(-bound // extra - 1, bound // extra + 2)
            )
            refined = sum(overlap(i * n) for i in range(-bound, bound + 1))
            assert averaged * extra == refined * modulus
            assert (
                refined - overlap(0)
            ) * div * n**2 <= 4 * first * second * base * extra
            assert overlap(0) * max(v, w) <= 2 * max(first, second) * mesh
            cases += 1
            shifts += len(phases)
    return cases, shifts


def cross(v, w):
    return tuple(v[a] * w[b] - w[a] * v[b] for a, b in [(1, 2), (2, 0), (0, 1)])


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def norm(v):
    return max(map(abs, v))


def shortest_relation(v):
    x, y, z = v
    best = (y // gcd(x, y), -x // gcd(x, y), 0)
    for height in range(1, norm(best) + 1):
        for i, j in product(range(-height, height + 1), repeat=2):
            if not (i or j):
                continue
            k, rem = divmod(-i * x - j * y, z)
            if not rem and abs(k) <= height:
                return i, j, k
    raise AssertionError("the initial relation should have been found")


def check_determinants():
    collinear = central = noncentral = 0
    for n, start, c, k in [(7, 74, 2, 2), (9, 111, 2, 2)]:
        q = 173
        for v in combinations(range(start, start + 16), 3):
            _x, y, z = v
            assert (z - start) * n <= c * start
            d = gcd(y, z)
            b = shortest_relation(v)
            assert gcd(*b) == 1 and dot(b, v) == 0
            for step in range(q):
                nums = tuple((step * w + q // 2) // q for w in v)
                if any(
                    abs(step * w - q * i) * n > k * q
                    for w, i in zip(v, nums, strict=True)
                ):
                    continue
                u = cross(v, nums)
                if 0 in u:
                    continue
                g = gcd(*u)
                a = tuple(i // g for i in u)
                assert gcd(*a) == 1 and dot(a, v) == dot(a, nums) == 0
                r = -u[0] // d
                assert -d * r == u[0] and r % (g // gcd(g, d)) == 0
                assert abs(r) * n * d <= k * (y + z)
                assert abs(sum(u)) * n**2 <= 6 * c * k * start
                if sum(u) == 0:
                    collinear += 1
                elif dot(b, nums) == 0:
                    assert norm(b) == norm(a)
                    assert g * norm(b) >= d * abs(r)
                    assert norm(b) * 3 * c >= n
                    central += 1
                else:
                    assert norm(b) * 3 * k >= n
                    assert 2 * norm(b) * norm(a) * gcd(*v) >= z
                    noncentral += 1
    assert min(collinear, central, noncentral) > 0
    return collinear, central, noncentral


def check_slices():
    # For uniforms on [-a_i,a_i] evaluate the convolution density
    # by inclusion-exclusion on a simplex. Test lattice spacing 4.
    cases = 0
    for dim in [2, 3]:
        for widths in combinations_with_replacement(range(1, 14), dim):
            total = sum(widths)
            denominator = factorial(dim - 1) * prod(2 * a for a in widths)
            values = []
            for x in range(0, total + 1, 4):
                numerator = sum(
                    (-1) ** len(subset)
                    * max(x + total - 2 * sum(subset), 0) ** (dim - 1)
                    for size in range(dim + 1)
                    for subset in combinations(widths, size)
                )
                assert numerator >= 0
                if values:
                    assert numerator <= values[-1]
                values.append(numerator)
            assert 2 * 4 * sum(values[1:]) <= denominator
            cases += 1
    return cases


def valuation(value, prime):
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def check_finite_windows():
    cases = 0
    for primes in [(2, 3, 5, 7, 11, 13), (3, 5, 7), (11, 13, 17, 19, 23)]:
        a = Fraction(11, 10)
        majorant = prod((p - 1) / (p - a) for p in primes)
        partial = Fraction()
        for value in range(1, 4001):
            factors = sum(valuation(value, p) for p in primes)
            distinct = sum(value % p == 0 for p in primes)
            partial += a**factors
            assert partial <= value * majorant
            for j in [0, 2, 4, 6]:
                even = sum(
                    comb(distinct, i) * Fraction(-1, 2) ** i for i in range(j + 1)
                )
                odd = even + comb(distinct, j + 1) * Fraction(-1, 2) ** (j + 1)
                assert odd <= Fraction(1, 2**distinct) <= even
                assert Fraction(1, 2**factors) <= even
                cases += 1
    return cases


def check_common_division():
    cases = 0
    lists = list(combinations(range(1, 18), 5))
    for left in lists[::21]:
        for right in lists[::23]:
            assert len(left) == len(right) == 5
            # eta=1/5, use the largest integer dividing one label per role.
            largest = max(gcd(y, z) for y in left for z in right)
            for loss in [1, 2, 6]:
                modulus = largest // gcd(largest, loss)
                divided = [
                    [x // modulus for x in labels if x % modulus == 0]
                    for labels in (left, right)
                ]
                if min(map(len, divided)) < 3:
                    continue
                assert max(gcd(y, z) for y in divided[0] for z in divided[1]) <= loss
                cases += 1
    return cases


def check_anchor():
    cases = 0
    for x in range(1, 130):
        for left_start, right_start in product(range(1, 30, 3), repeat=2):
            left = list(range(left_start, left_start + 10, 2))
            right = list(range(right_start, right_start + 15, 3))
            # Here each q>3 divides at most half of one list.
            top = factorial(3) ** 5
            for y in left + right:
                top *= (x // gcd(x, y)) ** 2
            for q in range(4, x + 1):
                if x % q == 0:
                    assert (
                        min(sum(y % q == 0 for y in role) for role in (left, right))
                        <= 2
                    )
            assert x**5 <= top
            cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print("Common neighbor factorizations", check_neighbors())
    print("Projected meshes and shifts", check_projection())
    print("Collinear, central and noncentral determinants", check_determinants())
    print("Convolution slices", check_slices())
    print("Finite divisor and Bonferroni cases", check_finite_windows())
    print("Common scale restrictions", check_common_division())
    print("Height bounds after retaining an anchor", check_anchor())

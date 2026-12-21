"""Finite checks for the homogeneous determinant and line estimate."""

from itertools import combinations, product
from math import comb, gcd
from random import Random


def determinant(rows):
    rows = [list(r) for r in rows]
    n = len(rows)
    assert all(len(r) == n for r in rows)
    sign = previous = 1
    for i in range(n - 1):
        if not rows[i][i]:
            j = next((j for j in range(i + 1, n) if rows[j][i]), None)
            if j is None:
                return 0
            rows[i], rows[j] = rows[j], rows[i]
            sign = -sign
        pivot = rows[i][i]
        for j in range(i + 1, n):
            value = rows[j][i]
            for k in range(i + 1, n):
                num = pivot * rows[j][k] - value * rows[i][k]
                assert num % previous == 0
                rows[j][k] = num // previous
        previous = pivot
    return sign * rows[-1][-1]


def direction(x, p):
    for a in x:
        if a % p:
            c = pow(a, -1, p)
            return tuple(y * c % p for y in x)
    raise AssertionError("zero residue")


def projective(p):
    return sorted({direction(x, p) for x in product(range(p), repeat=3) if any(x)})


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def prime_groups():
    rng = Random(240607)
    count = nonzero = total = 0
    for p in (2, 3, 5, 7):
        points = projective(p)
        for d in (3, 4, 5, 6):
            monomials = [
                (i, j, d - i - j) for i in range(d + 1) for j in range(d - i + 1)
            ]
            J = len(monomials)

            for mask in range(4):
                for split in (J // 4, J // 2, J * 3 // 4):
                    rows = []
                    power = 0
                    for i, n in enumerate((split, J - split)):
                        point = (mask >> i) & 1
                        normal = rng.choice(points)
                        permitted = (
                            [normal]
                            if point
                            else [x for x in points if dot(normal, x) % p == 0]
                        )
                        least = sorted(x + point * y for x, y, z in monomials)
                        power += sum(least[:n])
                        for _ in range(n):
                            base = rng.choice(permitted)
                            triple = tuple(a + p * rng.randrange(-11, 12) for a in base)
                            g = gcd(*triple)
                            x, y, z = (a // g for a in triple)
                            rows.append([x**a * y**b * z**c for a, b, c in monomials])
                    det = determinant(rows)
                    assert det % p**power == 0
                    count += 1
                    nonzero += int(det != 0)
                    total += power
    assert nonzero > count * 0.95
    return count, nonzero, total


def residues():
    intersections = conic = shared = 0
    for p in (2, 3, 5, 7):
        points = projective(p)
        lines = [{x for x in points if dot(x, y) % p == 0} for y in points]
        for a, b in combinations(lines, 2):
            assert len(a & b) == 1
            intersections += 1
        curve = {x for x in points if (x[0] * x[2] - x[1] ** 2) % p == 0}
        for line in lines:
            assert len(line & curve) <= 2
            conic += 1
    triples = [
        (i * i, i * j, j * j)
        for i, j in product(range(1, 14), repeat=2)
        if gcd(i, j) == 1
    ]
    for x, y in combinations(triples, 2):
        minor = x[0] * y[1] - x[1] * y[0]
        assert minor

        primes = [p for p in (2, 3, 5, 7, 11, 13) if direction(x, p) == direction(y, p)]
        for p, q in combinations(primes, 2):
            assert minor % (p * q) == 0
            shared += 1
    return intersections, conic, shared


def multiplicity():
    # F(v,u) = product_i (v-i)^{m_i} - u.
    # At u=0, the multiplicities sum m_i-1 predicts a determinant zero.
    checked = 0
    for exponents in product(range(1, 4), repeat=3):
        coeff = [1]
        for i, n in enumerate(exponents):
            for _ in range(n):
                coeff = [a - i * b for a, b in zip([0] + coeff, coeff + [0])]
        deriv = [i * c for i, c in enumerate(coeff) if i]
        degree = len(coeff) - 1
        vals = []
        for u in range(degree):
            poly = [coeff[0] - u] + coeff[1:]
            rows = [[0] * i + poly + [0] * (degree - 2 - i) for i in range(degree - 1)]
            rows += [[0] * i + deriv + [0] * (degree - 1 - i) for i in range(degree)]
            vals.append(determinant(rows))
        # Degree at most degree-1 in u. Extract the root order by
        # interpolating with common scale (degree-1)!.
        vanishing = sum(n - 1 for n in exponents)
        coeff = [0] * degree
        for i, value in enumerate(vals):
            basis = [1]
            for j in range(degree):
                if i != j:
                    basis = [a - j * b for a, b in zip([0] + basis, basis + [0])]
            scale = value * comb(degree - 1, i) * (-1) ** (degree - 1 - i)
            coeff = [a + scale * b for a, b in zip(coeff, basis)]
        assert not any(coeff[:vanishing]) and coeff[vanishing]
        checked += 1
    return checked


def exponents():
    # Units of .001, sampling arithmetic progressions with exact endpoints.
    count = [0] * 4
    for beta in range(0, 501, 25):
        for omega in range(0, beta + 1, 25):
            for rho in range(0, omega + 1, 25):
                for chi in range(0, beta - omega + 1, 25):
                    t = rho + chi
                    for eta in range(600, 1001, 40):
                        d = 755 - eta // 2
                        m = 2000 - eta
                        assert m - 3 * d >= 35 and m - 2 * d - 20 >= 470
                        if 2 * t > beta or 2 * rho > omega:
                            j = int(2 * t <= beta)
                            g, u = ((beta, t), (omega, rho))[j]
                            e = g - u + 5
                            assert e <= 255 and e > g - u and 2 * u > g
                        elif chi == 0:
                            j = 2
                            g = 1000 - omega
                            u = eta - t
                            assert 2 * u - g >= 200 and d > g - u
                        else:
                            j = 3
                            u = eta - t
                            g = 1000 + beta - 2 * omega - 2 * chi
                            assert 3 * u - g >= 50 and 2 * d >= g - u + 10
                        count[j] += 1
    return count


if __name__ == "__main__":
    print("valuation", *prime_groups())
    print("residues", *residues())
    print("multiple roots", multiplicity())
    print("parameters", *exponents())

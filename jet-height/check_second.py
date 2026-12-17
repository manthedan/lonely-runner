"""Finite checks for the derivative determinant. Run python3 -IB check_second.py."""

from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd, prod
from random import Random


def central_count(k, width):
    m = k * width // 2
    return sum(
        (-1) ** i * comb(k, i) * comb(m - i * (width + 1) + k - 1, k - 1)
        for i in range(m // (width + 1) + 1)
    )


def check_exponents():
    expected = {
        5: (1058, 337),
        6: (374, 127),
        7: (79054, 28007),
        8: (9362, 3421),
        9: (41036234, 15357157),
    }
    checked = 0
    for k in range(4, 15):
        b = Fraction(
            sum(
                (-1) ** i * comb(k, i) * (k - 2 * i) ** (k - 1)
                for i in range(k // 2 + 1)
            ),
            2 ** (k - 1) * factorial(k - 1),
        )
        sigma = (k - Fraction(2, k)) / (Fraction(k, 2) - 1 / (2 * b) - Fraction(1, k))
        if k in expected:
            assert sigma == Fraction(*expected[k])
        if k <= 7:
            for d in range(5):
                assert central_count(k, d) == sum(
                    sum(e) == k * d // 2 for e in product(range(d + 1), repeat=k)
                )
        order_sum = 0
        for d in range(1, 2049):
            n = central_count(k, d)
            order_sum += central_count(k, d - 1)
            if d % 2:
                continue
            w = (k * d * n - (d + 1) ** k + n) // 2
            assert order_sum * k <= d * n
            assert w > order_sum
            finite = Fraction(k * d * n - 2 * order_sum, w - order_sum)
            assert abs(finite - sigma) < Fraction(12, d)
            checked += 1
    return checked


def perturb(b, c, x, p):
    g = gcd(b, c)
    modulus = abs(c // g)
    cp = (-(x * p) * pow(b // g, -1, modulus)) % modulus
    bp = (x * p + cp * (b // g)) // (c // g)
    assert bp * c - b * cp == g * x * p
    assert abs(cp) <= modulus
    return bp, cp


def terms(e, d, b, c, bp, cp):
    values = [0] * (d + 1)
    for i in range(e + 1):
        for j in range(d - e + 1):
            values[i + j] += (
                comb(e, i)
                * b ** (e - i)
                * bp**i
                * comb(d - e, j)
                * c ** (d - e - j)
                * cp**j
            )
    assert sum(values) == (b + bp) ** e * (c + cp) ** (d - e)
    return values


def insert(row, basis):
    for i in range(len(row)):
        if not row[i]:
            continue
        if i not in basis:
            basis[i] = row
            return True
        pivot = basis[i]
        row = [pivot[i] * a - row[i] * b for a, b in zip(row, pivot)]
        g = gcd(*row)
        if g:
            row = [a // g for a in row]
    return False


def determinant(matrix):
    a = [row.copy() for row in matrix]
    prev = 1
    sign = 1
    for i in range(len(a) - 1):
        if a[i][i] == 0:
            j = next(j for j in range(i + 1, len(a)) if a[j][i])
            a[i], a[j] = a[j], a[i]
            sign *= -1
        for j in range(i + 1, len(a)):
            for m in range(i + 1, len(a)):
                num = a[j][m] * a[i][i] - a[i][m] * a[j][i]
                assert num % prev == 0
                a[j][m] = num // prev
        prev = a[i][i]
    return sign * a[-1][-1]


def jets(k, d, x, p, columns, toric, stats):
    mon = [e for e in product(range(d + 1), repeat=k) if 2 * sum(e) == k * d]
    n = len(mon)
    assert n == central_count(k, d)
    w = (k * d * n - (d + 1) ** k + n) // 2
    blocks = []
    x0 = x
    for entries in columns:
        coeff = []
        for b, c in entries:
            x0 = gcd(x0, x // gcd(x, c))
            bp, cp = perturb(b, c, x, p)
            coeff.append([terms(e, d, b, c, bp, cp) for e in range(d + 1)])
            stats["pairs"] += 1
            stats["gcd_loss"] += gcd(c, x) > 1
            stats["negative"] += b * c < 0
        blocks.append(coeff)
    basis = {}
    matrix = []
    j_sum = 0
    for a in sorted(product(range(d + 1), repeat=k), key=sum):
        for coeff in blocks:
            row = [prod(coeff[i][e[i]][a[i]] for i in range(k)) for e in mon]
            if insert(row, basis):
                j_sum += sum(a)
                matrix.append(row)
            if len(basis) == n:
                break
        if len(basis) == n:
            break
    assert len(matrix) == n
    det = determinant(matrix)
    assert det and det % ((p * x0) ** w) == 0
    stats["orders"] += j_sum
    stats["determinants"] += 1
    if toric:
        # R_1...R_(k/2) = R_(k/2+1)...R_k on these columns.
        assert j_sum == sum(central_count(k, t) for t in range(d))
        stats["hypersurfaces"] += 1


def check_rectangles():
    rng = Random(15357157)
    stats = {
        "pairs": 0,
        "gcd_loss": 0,
        "negative": 0,
        "orders": 0,
        "determinants": 0,
        "hypersurfaces": 0,
    }
    for k, d in [(3, 2), (4, 1), (4, 2), (6, 1)]:
        for trial in range(32):
            x, p = [(35, 6), (21, 10), (12, 5), (5, 1)][trial % 4]
            units = [u for u in range(1, x * p) if gcd(u, x * p) == 1]
            ys = rng.choices(units, k=k)
            rs = rng.choices(units, k=k)
            columns = []
            for _ in range(1 + trial % 5):
                z, s = rng.choices(units, k=2)
                entries = []
                for y, r in zip(ys, rs):
                    c = rng.choice(units) * rng.choice([1, 1, 1, x])
                    t = z * pow(y, -1, x) % x
                    t += x * (((s * r - t) * pow(x, -1, p)) % p)
                    b = c * t + x * p * rng.randint(-10, 10)
                    b = b or x * p
                    a, rem = divmod(z * c - b * y, x)
                    assert not rem and (b - c * r * s) % p == 0
                    bp, cp = perturb(b, c, x, p)
                    assert (bp * y - cp * z) * c == x * (gcd(b, c) * p * y - a * cp)
                    assert (bp - r * s * cp) % p == 0
                    entries.append((b, c))
                columns.append(entries)
            jets(k, d, x, p, columns, False, stats)
    for k, d in [(4, 1), (4, 2), (6, 1)]:
        for x, p in [(5, 6), (6, 5), (13, 1)]:
            columns = []
            for _ in range(25):
                values = [1 + x * p * rng.randint(-20, 20) for _ in range(k - 1)]
                entries = [(v, 1) for v in values]
                entries.append((prod(values[: k // 2]), prod(values[k // 2 :])))
                columns.append(entries)
            jets(k, d, x, p, columns, True, stats)
    return stats


if __name__ == "__main__":
    print("Finite thresholds", check_exponents())
    print("Derivative determinants", check_rectangles())

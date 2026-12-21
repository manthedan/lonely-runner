"""Integer directional jets and radial cancellation."""

from itertools import combinations_with_replacement, product
from math import comb, gcd


def central_count(k, width):
    m = k * width // 2
    return sum(
        (-1) ** i * comb(k, i) * comb(m - i * (width + 1) + k - 1, k - 1)
        for i in range(m // (width + 1) + 1)
    )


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


def perturb(b, c, x, p):
    g = gcd(b, c)
    modulus = abs(c // g)
    cp = (-(x * p) * pow(b // g, -1, modulus)) % modulus
    bp = (x * p + cp * (b // g)) // (c // g)
    assert bp * c - b * cp == g * x * p
    assert abs(cp) <= modulus
    return bp, cp


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def projected(v, h):
    # Scale the perpendicular projection by the integer squared length H.
    H = dot(h, h)
    a = dot(v, h)
    return tuple(H * x - a * y for x, y in zip(v, h))


def factorial_direction(entries, mon, d, vs):
    # Extract t1...tj in T(sum_a t_a v_a) by polarization at total degree j.
    order = len(vs)
    result = [0] * len(mon)
    for take in product((0, 1), repeat=order):
        weight = (-1) ** (order - sum(take))
        direction = [
            sum(f * v[i] for f, v in zip(take, vs)) for i in range(len(entries))
        ]
        for idx, e in enumerate(mon):
            coeff = [1] + [0] * order
            for (b, c, bp, cp), p, a in zip(entries, e, direction):
                for base, step in [(b, bp)] * p + [(c, cp)] * (d - p):
                    for j in range(order, 0, -1):
                        coeff[j] = coeff[j] * base + coeff[j - 1] * step * a
                    coeff[0] *= base
            result[idx] += weight * coeff[order]
    return result


def column(k, d, q, x, p, stats):
    assert (q - 1) % (x * p) == 0 and gcd(x, p) == 1
    h = [q**i for i in range(k)]
    H = dot(h, h)
    entries = [(b, 1, *perturb(b, 1, x, p)) for b in h]
    # Here h_i=B_i C_i/g_i. The opposite pairs share the prescribed line
    # at X and P. The geometric sequence makes very short lifts explicit.
    lifts = [tuple(v // q**i for v in h) for i in range(1, k)]
    assert abs(determinant([h] + [list(v) for v in lifts])) == 1
    for v in lifts:
        z = projected(v, h)
        assert dot(z, h) == 0
        assert dot(z, z) * (q * q - 1) < H**2
        stats["lifts"] += 1
    for j in range(k - 1):
        dual = [0] * k
        dual[j], dual[j + 1] = -q, 1
        assert dot(dual, h) == 0
        assert [dot(dual, v) for v in lifts] == [int(i == j) for i in range(k - 1)]
    mon = [v for v in product(range(d + 1), repeat=k) if 2 * sum(v) == k * d]
    n = central_count(k, d)
    assert len(mon) == n
    w = (k * d * n - (d + 1) ** k + n) // 2
    basis = {}
    integer = []
    small = []
    J = 0
    for order in range(k * d // 2 + 1):
        lower_order_basis = basis.copy()
        for vs in combinations_with_replacement(lifts, order):
            a = factorial_direction(entries, mon, d, vs)
            b = factorial_direction(entries, mon, d, [projected(v, h) for v in vs])
            difference = [H**order * u - v for u, v in zip(a, b)]
            assert not insert(difference, lower_order_basis.copy())
            stats["radial"] += 1
            if insert(a, basis):
                integer.append(a)
                small.append(b)
                J += order
    assert len(basis) == n
    det = determinant(integer)
    assert J == w and det and det % (x * p) ** w == 0
    assert determinant(small) == H**J * det
    stats["determinants"] += 1


def check_jets():
    stats = {"lifts": 0, "radial": 0, "determinants": 0}
    for k, d in [(3, 2), (4, 1), (4, 2), (6, 1)]:
        for q, x, p in [(7, 3, 2), (13, 4, 3), (16, 15, 1)]:
            column(k, d, q, x, p, stats)
    return stats


def check_divisor_count():
    # Recover every omitted signed coefficient without guessing it.
    count = 0
    for k in range(2, 6):
        h = [1, -3, 5, -7, 11][:k]
        for a in product(range(-4, 5), repeat=k):
            if dot(a, h):
                continue
            for i, x in enumerate(a):
                if not x:
                    continue
                s = sum(h[j] * a[j] for j in range(k) if i != j)
                assert s and s % x == 0 and -s // x == h[i]
                count += 1
    return count


if __name__ == "__main__":
    print("Directional determinants", check_jets())
    print("Omitted factors", check_divisor_count())

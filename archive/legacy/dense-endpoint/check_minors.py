"""Check the minor valuation on complete blocks of several Smith types."""

from math import gcd, prod


def determinant(rows):
    a = [r[:] for r in rows]
    n = len(a)
    sign, previous = 1, 1
    for i in range(n - 1):
        if not a[i][i]:
            swap = next((j for j in range(i + 1, n) if a[j][i]), None)
            if swap is None:
                return 0
            a[i], a[swap] = a[swap], a[i]
            sign = -sign
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                q, rem = divmod(a[j][k] * a[i][i] - a[j][i] * a[i][k], previous)
                assert rem == 0
                a[j][k] = q
        previous = a[i][i]
    return sign * a[-1][-1]


def rows(r, smith, modulus, units):
    """Use diagonal and symmetric tensors, then one triangular perturbation."""
    s = len(smith)
    result = []
    for i in range(r):
        for j in range(s):
            unit = units[len(result) % len(units)]
            u = [int(k in (i, j)) for k in range(r)]
            if s > i > j:
                u[i] = 0
            p = [unit * z for z in u[:s]]
            if s > i > j:
                p[i] += modulus // smith[i]
            result.append((unit, u, p))
    return result


def pairing(a, d, b):
    return sum(x * y * z for x, y, z in zip(a, d, b, strict=True))


def test(r, smith, modulus):
    s = len(smith)
    units = [x for x in range(1, modulus) if gcd(x, modulus) == 1]
    left = rows(r, smith, modulus, units)
    right = rows(r, smith, modulus, units[::-1])
    matrix = []
    for y, u, p in left:
        row = []
        for inv_z, v, q in right:
            b = pairing(u, smith + [modulus] * (r - s), v)
            c = pairing(p, smith, q)
            assert (y * b * inv_z - c) % modulus == 0
            row.append(b * c)
        matrix.append(row)
    det = determinant(matrix)
    divisor = modulus ** (s * (r - 1))
    refined = divisor * prod(d ** (r + s - 2 * i) for i, d in enumerate(smith))
    assert det and det % refined == 0
    assert gcd(det // refined, modulus) == 1
    return (r * s) ** 2


def main():
    count = total = sharp = 0
    for modulus in (2, 3, 4, 8, 12, 18, 25, 30, 45, 72, 343):
        for r in range(1, 7):
            for s in range(1, min(r, 8 - r) + 1):
                p = next(k for k in range(2, modulus + 1) if modulus % k == 0)
                for level in range(s + 1):
                    for scale in [1] if level == s else sorted({p, modulus}):
                        smith = [1] * level + [scale] * (s - level)
                        count += 1
                        sharp += int(smith[-1] == 1)
                        total += test(r, smith, modulus)
    print("Minor tests", count, "of which sharp at every modulus prime", sharp)
    print("Congruences", total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required.")
    main()

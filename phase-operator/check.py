"""Finite checks of phase collisions, the minorant and uniform signed bases."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def rows(x, y, u, height):
    """The pair of speeds is u*x, u*y. Use every realizable f once."""
    data = []
    for f in range(1, height // u + 1):
        for a, b in product(range(-height, 1), range(-height, height + 1)):
            z, rem = divmod(-a * x - b * y, f)
            if not rem and gcd(z, u) == 1 and z > 0 and gcd(a, b, u * f) == 1:
                data.append((z, a, b, f, 1 + (z + f) % 4))
                break
    return data


def collisions():
    tests = pairs = 0
    for x, y, u, h in [
        (41, 19, 2, 16),
        (89, 65, 3, 33),
        (31, 1, 1, 31),
        (97, 26, 1, 12),
    ]:
        j = pow(y, -1, x) + 2 * x
        data = rows(x, y, u, h)
        dstar = max(
            sum(w for z, a, b, f, w in data if d % f == 0) for d in range(1, x + 1)
        )
        for m in (1, 2, 7, 15, 50):
            for radius in (0, 1, 4, x // 2):
                rho = {r: (r * r - 3 * r + 5) % 11 for r in range(-radius, radius + 1)}
                left = 0
                for z, a, b, f, w in data:
                    bins = defaultdict(int)
                    values = defaultdict(list)
                    for r, weight in rho.items():
                        rr = j * r
                        k = (rr * y - r) // x
                        ell, rem = divmod(rr * z, x * u)
                        i = m * rem // (x * u)
                        bins[i] += weight
                        v = a * rr + b * k + f * u * ell
                        assert v * x == -b * r - f * rem
                        for s in values[i, v]:
                            assert (r - s) % f == 0
                            pairs += 1
                        values[i, v].append(r)
                    left += w * sum(t * t for t in bins.values())
                rhs = (
                    sum(w for *_, w in data) * sum(t * t for t in rho.values())
                    + dstar * sum(rho.values()) ** 2
                )
                assert left * x * m <= (x * m + h * (2 * radius * m + x)) * rhs
                tests += 1
    return tests, pairs


def arc_test():
    count = 0
    for n in range(2, 65):
        # Numerators after multiplying the square of the kernel by n^2.
        c = defaultdict(int)
        for i, k in product(range(1 - n, n), repeat=2):
            c[i + k] += (n - abs(i)) * (n - abs(k))
        for m in range(-2 * n, 2 * n + 1):
            b = F((16 - 2 * n * n) * c[m] + n * n * (c[m - 1] + c[m + 1]), 16 * n**3)
            assert abs(b) <= F(5, 4)
            if m == 0:
                assert b >= F(5, 12)
            count += 1
    return count


def choose(x, y, u, h):
    data = rows(x, y, u, h)
    total = sum(w for *_, w in data)
    multiple = [0] * (x + 1)
    for z, a, b, f, w in data:
        for i in range(f, x + 1, f):
            multiple[i] += w
    cap = max(multiple)
    assert cap < total
    den = 1
    basis = []
    j = pow(y, -1, x)
    ell = (j * y - 1) // x
    while den * h < x or not basis:
        for z, a, b, f, w in data:
            new = lcm(den, f)
            if new * cap >= den * total:
                t = -a * j - b * ell
                assert gcd(t, f) == 1
                basis.append((z, a, b, f, t, den, new))
                den = new
                break
        else:
            raise AssertionError("no new denominator")
    assert total ** (len(basis) - 1) * h <= cap ** (len(basis) - 1) * x
    return basis


def represent(v, x, y, u, h, basis):
    j = pow(y, -1, x)
    z, a, b, f, *_ = basis[0]
    r = v * pow(z, -1, u) % u
    den = basis[-1][-1]
    target = j * ((v - r * z) // u) - F(r * b, u * f)
    pos = round(target * den / x)
    err = target - F(pos * x, den)
    assert 2 * abs(err) <= h
    residues = []
    for z, a, b, f, t, old, new in reversed(basis):
        mul = new // old
        n = pos * pow(t * (new // f), -1, mul) % mul
        pos, rem = divmod(pos - n * t * (new // f), mul)
        assert rem == 0
        residues.append(u * n)
    residues.reverse()
    residues[0] += r
    shifts = [(m, m - u * row[3]) for row, m in zip(basis, residues)]
    for ms in product(*shifts):
        suma = sumb = 0
        remainder = v
        for m, (z, a, b, f, *_) in zip(ms, basis):
            assert abs(m) <= u * f
            suma += F(a * m, u * f)
            sumb += F(b * m, u * f)
            remainder -= m * z
        if max(abs(suma), abs(sumb)) <= h:
            p = F(v, u * x) + suma - err * F(y, x)
            q = err + sumb
            assert p.denominator == q.denominator == 1
            assert p * u * x + q * u * y == remainder
            assert 2 * max(abs(p - F(v, u * x)), abs(q)) <= 3 * h
            return
    raise AssertionError("no representatives")


def bases():
    lists = targets = longest = 0
    for x in [24, 43, 101, 239, 631, 1459, 5099, 16001]:
        for y in (1, 2 * x // 3, x - 1):
            if gcd(x, y) > 1:
                continue
            for h, u in [(24, 1), (24, 2), (45, 3), (60, 4), (100, 5)]:
                if h > x:
                    continue
                basis = choose(x, y, u, h)
                lists += 1
                longest = max(longest, len(basis))
                length = u * x
                for v in range(-length, length + 1, max(1, length // 45)):
                    represent(v, x, y, u, h, basis)
                    targets += 1
    return lists, targets, longest


if __name__ == "__main__":
    print("weighted inequalities and off-diagonal equalities", collisions())
    print("minorant coefficients", arc_test())
    print("lists, targets and largest list length", bases())

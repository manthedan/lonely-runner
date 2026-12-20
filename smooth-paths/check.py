"""Finite checks for the smooth multiplier theorem and recursive projection."""

from collections import Counter
from itertools import product
from math import gcd


def divisors(n):
    return [a for a in range(1, n + 1) if n % a == 0]


def selection():
    """Check the prefix choice with additive exponents in the degree bounds."""
    choices = [
        (d, degree, u)
        for d in range(3)
        for degree in range(d + 1)
        for u in range(2 * d + 1)
    ]
    ordinary = surplus = 0
    for rows in product(choices, repeat=3):
        increments = [degree + u - 2 * d for d, degree, u in rows]
        if sum(increments) < 0 or sum(degree for _, degree, _ in rows) == 0:
            continue
        prefixes = [sum(increments[: j + 1]) for j in range(len(rows))]
        if max(prefixes) > 0:
            j = prefixes.index(max(prefixes))
        else:
            j = max(i for i, (_, degree, _) in enumerate(rows) if degree > 0)
        assert prefixes[j] >= max(0, sum(increments))
        assert increments[j] >= 0
        d, degree, u = rows[j]
        assert degree > 0
        for f in range(d + 1):
            if 2 * f + u > 2 * d:
                continue
            for r in range(d - degree + 1):
                assert 2 * f <= degree and 2 * (d - f - r) >= degree
        ordinary += 1
        surplus += sum(increments) > 0
    return ordinary, surplus


def copies():
    """Recover both branch residues from one denominator with no coprimality cut."""
    checked = overlap = congruences = 0
    for u, r in product(range(1, 11), repeat=2):
        m = u * r
        for F in divisors(m):
            f = gcd(r, F)
            g = F // f
            assert u % g == 0
            for q in (11, 17):
                for t in range(q):
                    i0, z = divmod(u * t, q)
                    J, y = divmod(r * z, q)
                    Im = r * i0 + J
                    jy = Im % F
                    assert (jy - J) % f == 0
                    jz = (jy - J) // f * pow(r // f, -1, g) % g
                    assert i0 % g == jz
                    direct = (Im - jy) // F
                    last = (J + r * jz - jy) // F
                    assert direct == last + r // f * ((i0 - jz) // g)
                    assert t * m == y + jy * q + q * F * direct
                    assert r * (z + jz * q) == y + jy * q + q * F * last
                    for rt in divisors(m):
                        Rt = rt // gcd(rt, F)
                        a = m // (F * Rt)
                        assert F * Rt * a == m and a * rt <= m
                    for rz in divisors(r):
                        Rz = rz // gcd(rz, f)
                        b = r // (f * Rz)
                        assert f * Rz * b == r and b * rz <= r
                        assert (direct - last) % b == 0
                        congruences += 1
                    checked += 1
                    overlap += gcd(f, g) > 1
    return checked, overlap, congruences


def repeated():
    """Gcd recurrence and determinant growth for every two-step record."""
    count = surviving = primitive = 0
    edges = list(product(range(1, 7), range(1, 7), range(-2, 3)))
    for (a0, b0, c0), (a, b, c) in product(edges, repeat=2):
        A = a * a0
        B = b * b0
        C = a * c0 + b0 * c
        old = gcd(a0, b0, c0)
        new = gcd(A, B, C)
        g = gcd(A, b0, C)
        assert g <= gcd(a, b0) * old
        h = new // g
        assert new == h * g and b % h == 0
        assert g % gcd(h, b0) == 0
        modulus = h // gcd(h, b0)
        if modulus > 1:
            assert all(
                (k - c) % modulus == 0 for k in range(h) if (a * c0 + b0 * k) % h == 0
            )
        else:
            assert new <= g * g
            surviving += 1
        primitive += new == 1
        count += 1
    for G, D, F, f, R, n in product(range(1, 5), repeat=6):
        numerator = G**2 * D ** (2 * n)
        denominator = R ** (2 * n) * F * f**n
        # Multiply (10) by the square of the denominator of D_*.
        assert (
            numerator * (F * (f * R) ** n) ** 2
            == denominator * (G * D**n) ** 2 * F * f**n
        )
    return count, surviving, primitive


def center(hit):
    v, n = hit
    g = gcd(v, n)
    return (v // g, n // g)


def remove(hits):
    counts = Counter(center(x) for x in hits)
    if not counts:
        return set()
    largest = max(counts, key=counts.get)
    return {x for x in hits if center(x) != largest}


def hits(a, q, M):
    """Raw hits at the time a/q with inverse radius M > 2."""
    result = set()
    for v in range(1, 32):
        n = (2 * v * a + q) // (2 * q)
        if M * abs(v * a - q * n) <= q:
            result.add((v, n))
    return result


def short_images():
    tested = lifted = multiple = pairs = signs = 0
    for q in (59, 60):
        for s in range(q):
            projected = hits(s, q, 4)
            trimmed = remove(projected)
            for d in range(1, 10):
                seen = Counter()
                for j in range(d):
                    source = hits(s + j * q, q * d, 4 * d)
                    image = {(v, d * n - j * v) for v, n in source}
                    assert image == {
                        (v, n) for v, n in projected if (n + j * v) % d == 0
                    }
                    assert len(image & trimmed) >= len(remove(source))
                    tested += 1
                    lifted += len(image)
                    for x in image & trimmed:
                        for y in image & trimmed:
                            if x[0] < y[0] and center(x) != center(y):
                                seen[x, y] += 1

                    for m in range(-6, 7):
                        if not m:
                            continue
                        assert (m * d * (s + j * q) - d * m * s) % (q * d) == 0
                        signs += 1
                for ((v, a), (w, b)), k in seen.items():
                    assert v * b != w * a and (v * b - w * a) % d == 0
                    assert k == gcd(v, w, d)
                    pairs += 1
                    multiple += k > 1
    return tested, lifted, pairs, multiple, signs


if __name__ == "__main__":
    assert __debug__
    print("prefix choices", *selection())
    print("copies", *copies())
    print("repeated", *repeated())
    print("short images", *short_images())

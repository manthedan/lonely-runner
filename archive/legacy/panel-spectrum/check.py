"""Exact tests for binary signs, coset spectra, affine discrepancy and prime lifts."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd


def sign(mask, vector):
    return -1 if (mask & vector).bit_count() % 2 else 1


def subcollections(size):
    for mask in range(1 << size):
        yield frozenset(i for i in range(size) if mask >> i & 1)


def span(vectors):
    result = {0}
    for x in vectors:
        result |= {x ^ y for y in result}
    return result


def binary_signs():
    checks = 0
    for subset in subcollections(8):
        if 0 in subset:
            continue
        generated = span(subset)
        count = sum(all(sign(r, x) == 1 for x in subset) for r in range(8))
        assert count * len(generated) == 8
        if len(generated) < 2 ** len(subset) and all(
            len(span(subset - {x})) == len(generated) == 2 ** (len(subset) - 1)
            for x in subset
        ):
            for r in range(8):
                assert sum(sign(r, x) == -1 for x in subset) % 2 == 0
        checks += 1
    print(checks, "binary sign tables")


def event_weights():
    count = 0
    for q in (2, 3, 5):
        # Basis of length two. Points (i,j,1) are outside its span.
        grid = list(product(range(q), repeat=2))
        linear_forms = list(product(range(q), repeat=3))
        values = {
            (i, j): [
                q * int((a * i + b * j + c) % q == 0) - 1 for a, b, c in linear_forms
            ]
            for i, j in grid
        }
        for mask in subcollections(2):
            weights = [
                (q * int(a == 0) - 1 if 0 in mask else 1)
                * (q * int(b == 0) - 1 if 1 in mask else 1)
                for a, b, _ in linear_forms
            ]
            for x, y in product(grid, repeat=2):
                expected = {j for j in range(2) if x[j] != y[j]}
                total = sum(
                    w * u * v
                    for w, u, v in zip(weights, values[x], values[y], strict=True)
                )
                assert total == (q - 1) * q**3 * int(mask == expected)
                count += 1
    print(count, "circuit support tests over three fields")


def spectra():
    count = 0
    for subset in subcollections(8):
        f = [(2 * x - 7) * (x in subset) for x in range(8)]
        g = [(x * x - 5) * (x in subset) for x in range(8)]
        correlation = [sum(f[z] * g[z ^ u] for z in range(8)) for u in range(8)]
        coeff = []
        for r in range(8):
            left = sum(sign(r, z) * f[z] for z in range(8))
            right = sum(sign(r, z) * g[z] for z in range(8))
            value = sum(sign(r, u) * correlation[u] for u in range(8))
            assert left * right == value
            coeff.append(value)
        for u in range(8):
            assert sum(sign(r, u) * coeff[r] for r in range(8)) == 8 * correlation[u]
            count += 1
    print(count, "translated signed correlations")


def affine_transfer():
    records = []
    for subspace in subcollections(8):
        if not subspace or any(
            x ^ y ^ z not in subspace for x, y, z in product(subspace, repeat=3)
        ):
            continue
        for count in range(len(subspace) + 1):
            for points in combinations(subspace, count):
                correlation = [sum((x ^ h) in points for x in points) for h in range(8)]
                records.append((subspace, count, correlation))
    checked = 0
    for i, (left, m, r) in enumerate(records):
        for right, n, s in records[i:]:
            value = sum(a * b for a, b in zip(r, s, strict=True))
            assert value * len(left) * len(right) >= len(left & right) * m**2 * n**2
            checked += 1
    print(checked, "affine correlation transfers")


def level(value, prime):
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def election(speeds, center):
    den = center.denominator
    return next((v for v in speeds if v % den == 0), None)


def prime_lifts():
    count = low = ordinary = extra = 0
    for b, p in product((2, 3), (3, 5, 7)):
        if b == p:
            continue
        k = b
        while k < p:
            k *= b
        speeds = [v for v in range(1, 26) if gcd(b, v) == 1]
        for v in speeds:
            for n in range(v):
                x = Fraction(n, v)
                if election(speeds, x) != v:
                    continue
                for e, c, shift in product(range(3), range(p), range(k)):
                    denominator = p**e
                    offset = Fraction(2, denominator)
                    y = k * (x + c * offset) / p + shift
                    # y modulo the prime power k determines the shift, regardless
                    # of which label witnesses the input center.
                    assert gcd(y.denominator, k) == 1
                    assert y.numerator * pow(y.denominator, -1, k) % k == shift
                    count += 1
                    if level(v, p) < e:
                        residue = (y - shift) * denominator * p / k
                        assert residue.denominator % p != 0
                        assert (
                            residue.numerator * pow(residue.denominator, -1, p) % p
                            == 2 * c % p
                        )
                        low += 1
                        continue
                    assert (p * v * y).denominator == 1
                    selected = (n + c * v * offset) % p == 0
                    assert ((v * y).denominator == 1) == selected
                    if selected:
                        continue
                    w = election(speeds, y)
                    if w is not None:
                        assert w > v
                        assert (w * x).denominator == 1
                        assert election(speeds, p * y) <= v
                        ordinary += 1
                        continue
                    for d in range(2, 7):
                        w = election(speeds, d * y)
                        if w is None:
                            continue
                        a = int(d * w * y)
                        assert not any(u * a % (d * w) == 0 for u in speeds)
                        assert p * a * v % (d * w) == 0
                        extra += 1
    assert min(low, ordinary, extra) > 0
    print(
        count,
        "prime lifts including",
        low,
        "lower levels,",
        ordinary,
        "election losses",
    )
    print(extra, "additional denominator-window losses")


if __name__ == "__main__":
    binary_signs()
    event_weights()
    spectra()
    affine_transfer()
    prime_lifts()

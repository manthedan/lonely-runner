"""Pairing in one row and prescribing two distinct prime factors."""

from collections import defaultdict
from itertools import combinations, product
from math import gcd


def row_tests():
    rows = defaultdict(list)
    for x, z in product(range(7, 13), repeat=2):
        if x == z:
            continue
        for a, b, c in product(range(1, 13), range(1, 11), range(1, 13)):
            if gcd(a, b, c) > 1:
                continue
            y, s = divmod(a * x - c * z, b)
            if s or y <= 0 or y in (x, z):
                continue
            rows[x, z, b].append((y, -a, c))

    pairs = nonunit = shared = 0
    coprime = prescribed = kept = 0
    moduli = [p * q for p, q in combinations((2, 3, 5, 7, 11), 2)]
    for (x, z, b), data in rows.items():
        j = gcd(x, z)
        for (y1, a1, c1), (y2, a2, c2) in combinations(data, 2):
            det = a1 * c2 - a2 * c1
            if y1 == y2 or det == 0:
                continue
            pairs += 1
            A, s = divmod(j * det, b)
            assert not s and A * x + j * c2 * y1 - j * c1 * y2 == 0
            nonunit += det % b != 0
            D = gcd(A, j * c1, j * c2)
            F = gcd(c1, c2)
            assert D % (F // gcd(F, b)) == 0
            assert (j * F) % D == 0
            shared += gcd(F, b) > 1
            for m in moduli:
                if gcd(m, b * c1 * c2) > 1:
                    continue
                coprime += 1
                matches = (a1 * pow(c1, -1, m) - a2 * pow(c2, -1, m)) % m == 0
                assert matches == (det % m == 0)
                # A prescribed product survives if it is coprime to the content.
                if not matches:
                    continue
                prescribed += 1
                assert A % m == 0
                if gcd(D, m) == 1:
                    kept += 1
                    assert (A // D) % m == 0
    assert nonunit and shared and kept
    print("rows, pairs, gcd corrections, shared", len(rows), pairs, nonunit, shared)
    print("coprime, prescribed, retained", coprime, prescribed, kept)


def boundary():
    # Units of 1/100. Test the height interval and both endpoints.
    count = 0
    for A in range(76, 101):
        for h in range(A, 101):
            for r in range(h - A + 1):
                theta = h - r
                assert theta >= A
                for lam in range(r + 1):
                    t = theta + lam
                    assert 2 * h - t < 2 * A
                    assert r - h + t == lam
                    assert t - lam >= A
                    for f in range(t - A + 1):
                        assert f < A
                        count += 1
    print("exponent tests", count)


if __name__ == "__main__":
    row_tests()
    boundary()

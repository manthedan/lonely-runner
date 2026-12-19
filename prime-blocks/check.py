"""Finite checks for independent representatives. Run with assertions enabled."""

from itertools import combinations, permutations, product
from math import gcd


def roots():
    families = counts = 0
    for r in range(3, 8):
        indices = tuple(range(r))
        pairs = set(permutations(indices, 2))
        maximal = set()
        for a, b in pairs:
            for c, d in pairs:
                if (a, b) >= (c, d):
                    continue
                coordinates = [
                    int(i == a) - int(i == b) - int(i == c) + int(i == d)
                    for i in indices
                ]
                valid = sorted(coordinates) == [-1] + [0] * (r - 2) + [1]
                assert valid == (a == c or b == d)
                counts += 1
                if valid:
                    maximal.add(
                        frozenset(
                            (x, y)
                            for x, y in pairs
                            if (a == x or b == y) and (c == x or d == y)
                        )
                    )
        assert len(maximal) == 2 * r
        covers = [
            group for group in combinations(maximal, r) if set().union(*group) == pairs
        ]
        assert len(covers) == 2
        families += len(maximal)
    return counts, families


def valuation(n, p):
    assert n != 0
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def primitive():
    cases = fixed = grows = 0
    for a, b, c, d in product(range(-5, 6), repeat=4):
        det = a * d - b * c
        if not det or gcd(a, b, c, d) != 1:
            continue
        for p in (2, 3, 5):
            for sign in (-1, 1):
                deltas = []
                for k in (4, 5):
                    vect = (
                        a * p**k,
                        b * p ** (k - sign * k),
                        c * p ** (k + sign * k),
                        d * p**k,
                    )
                    z = gcd(*vect)
                    x, y, w, t = (u // z for u in vect)
                    det_new = x * t - y * w
                    assert z * z * det_new == p ** (2 * k) * det
                    deltas.append(valuation(det_new, p) - valuation(det, p))
                    cases += 1
                if (b if sign == 1 else c) != 0:
                    assert deltas[0] > 0 and deltas[1] == deltas[0] + 2
                    grows += 1
                elif b == c == 0:
                    assert deltas == [0, 0]
                    fixed += 1
    return cases, grows, fixed


if __name__ == "__main__":
    print("roots", *roots())
    print("primitive", *primitive())

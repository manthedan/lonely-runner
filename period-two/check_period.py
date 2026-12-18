"""Small exact checks for the two-direction proof, in standard Python."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def profiles():
    # At z=c/k and at fixed distance, membership is a speed threshold.
    # Check all thresholds of several lists with their actual winning masks.
    groups = [list(range(1, 29)), [6, 8, 9, 10, 12, 15, 18, 20, 22, 25, 26, 30]]
    cases = bins = residues = 0
    for group in groups:
        for s in range(1, 36):
            eligible = {v: (v // gcd(v, s), s // gcd(v, s)) for v in group}
            for k in range(1, max(a for a, q in eligible.values()) + 1):
                rows = [v for v, (a, q) in eligible.items() if a % k == 0]
                if not rows:
                    continue
                for j, stop in enumerate(rows):
                    active = rows[: j + 1]
                    congruence_bound = 1 - prod(
                        Fraction(eligible[v][1] - 1, eligible[v][1]) for v in active
                    )
                    counts = set()
                    for c in range(k):
                        if gcd(k, c) > 1:
                            continue
                        bins += 1
                        before = []
                        for y in range(s):
                            actual = (c + k * y) % (s * k)
                            hits = [v for v in group if actual * v % (k * s) == 0]
                            value = int(bool(hits) and min(hits) <= stop)
                            projected = [
                                v for v in active if (k * y + c) % eligible[v][1] == 0
                            ]
                            assert value == bool(projected)
                            if projected:
                                assert min(projected) == min(hits)
                            residues += 1
                            before.append(value)
                        counts.add(sum(before))
                        assert Fraction(sum(before), s) <= congruence_bound
                        # Remove all prime powers in s sharing primes with k.
                        base = s
                        while gcd(base, k) > 1:
                            base //= gcd(base, k)
                        shift = (c * pow(k, -1, base)) % base
                        by_gcd = {}
                        for y, value in enumerate(before):
                            z = gcd(y + shift, s)
                            assert by_gcd.setdefault(z, value) == value
                    assert len(counts) == 1
                    cases += 1
    return cases, bins, residues


def actual_and_projected():
    # Ordered intersections of one speed grid and one orbit of a second grid.
    grids = edges = 0
    for v, w, s in product(range(1, 14), range(1, 14), range(1, 19)):
        q = s // gcd(s, w)
        G = gcd(v, w)
        c = gcd(v // G, q)
        Q = q // c
        modulus = lcm(v, w * q)
        assert modulus == lcm(v, w) * Q
        assert gcd(v, w * q) == G * c
        assert Q == s // gcd(s, lcm(v, w))
        # Use a non-monotone gcd mask on the projected row.
        scores = [0] * (w * q)
        for b, y in product(range(w), range(s)):
            numerator = (b * q - y * w * q // s) % (w * q)
            scores[numerator] += gcd(w, b) % 3 == 1
        by_class = {}
        for i, score in enumerate(scores):
            assert score * q <= s
            assert by_class.setdefault(gcd(i, w * q), score) == score
        direct = [0] * modulus
        for a, b, y in product(range(v), range(w), range(s)):
            n = a * (modulus // v) - b * (modulus // w) + y * (modulus // s)
            direct[n % modulus] += gcd(b, w) % 3 == 1
        projected = [0] * modulus
        for a, b in product(range(v), range(w * q)):
            n = a * (modulus // v) - b * (modulus // (w * q))
            projected[n % modulus] += scores[b]
        assert direct == projected
        grids += 1
        edges += modulus
    return grids, edges


def deduction():
    # Mesh of the limiting inequalities after eliminating M_ij.
    n = 8
    triples = [
        (mu, h, e)
        for mu, h, e in product(range(n + 1), repeat=3)
        if mu + h <= n and e <= mu and n - mu - h + e > 0
    ]

    def feasible(i, j, beta):
        mu, h, e = i
        other, cost, excess = j
        b = n - mu + e
        lower = (b - h) * excess
        D = (n - beta) * (n - other) - n * cost
        for p in range(1, b + 1):
            if lower <= p * (n - mu - h) and n * lower <= beta * b * excess - p * D:
                return True
        return False

    stages = surviving = 0
    for i, j, beta in product(triples, triples, range(n + 1)):
        if i[1] + j[1] + beta >= n or i[0] + i[1] + j[0] + j[1] + beta > 2 * n:
            continue
        stages += 1
        if feasible(i, j, beta):
            surviving += 1
            assert not feasible(j, i, beta)
    return stages, surviving


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("profiles, bins, residues", *profiles())
    print("grid triples, displacement classes", *actual_and_projected())
    print("mass tuples, one-sided survivors", *deduction())

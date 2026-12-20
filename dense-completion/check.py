"""Finite tests of centered projections, two multipliers, entropy and assignments.
Requires Python 3.10 or later with assertions enabled.
"""

from collections import Counter
from itertools import product
from math import gcd, lcm, prod
from random import Random

rng = Random(20261220)


def projections(P):
    # Work on the circle Z/Y, with Y divisible by all label sizes.
    labels = range(P, 2 * P)
    Y = 2 * lcm(*labels)
    # Spectrum multiplicity at nonzero frequencies. Include the p
    # factor from summing over the p identical inverse branches.
    dmax = max(sum(p for p in labels if k % p == 0) for k in range(1, Y))
    cases = pieces = 0
    for scale in range(1, 6):
        for trial in range(6):
            points = (
                rng.sample(range(Y), max(1, Y * scale // 6))
                if trial > 0
                else list(range(0, Y, scale))
            )
            n = len(points)
            qsum = totalerr = 0
            for p in labels:
                counts = Counter((p * y) % Y for y in points)
                # qsum/Y² is the sum of squares of centered counts.
                qsum += sum((Y * counts[j] - n * p) ** 2 for j in range(0, Y, p))
                pieces += Y // p
                # A coarse bin consists of P residues starting at z.
                # With two bins of slack on each side, the number of
                # accessible multiples of p is at most 5.
                if Y < 5 * P:
                    continue
                for z in range(0, Y, P):
                    image = [j % Y for j in range(z - 2 * P, z + 3 * P) if j % p == 0]
                    assert len(image) <= 5
                    m = sum(counts[j] for j in image)
                    totalerr += max(0, Y * m - 5 * p * n) ** 2
            assert qsum <= dmax * Y * n * (Y - n)
            assert totalerr <= 25 * qsum
            cases += 1
    return cases, pieces


def graph(P):
    Y = P * 29
    X = P * Y
    labels = range(P, 2 * P)
    n = Y // P

    def fine(x, p):
        return x * p // P % Y

    def coarse(y, q):
        return y * q // P % n

    def dist(z, w):
        return min((z - w) % n, (w - z) % n)

    # At given p,q and two fine bins there are at most gcd(p,q)
    # rows on this X-grid. There is no pair coprimality assumption.
    counts = Counter(
        (p, q, fine(x, p), fine(x, q)) for x in range(X) for p in labels for q in labels
    )
    assert all(v <= gcd(p, q) for (p, q, _, _), v in counts.items())
    tests = first = extra = 0
    for trial in range(32):
        rows = {
            x: rng.sample(labels, 2 + trial % (P - 2))
            for x in rng.sample(range(X), Y // 3)
        }
        S = {fine(x, p) for x in rows for p in rows[x]}
        Az = Counter(
            (coarse(y, q) + j) % n for y in S for q in labels for j in range(3)
        )
        represented = Counter()
        for x, L in rows.items():
            for p, q in product(L, repeat=2):
                if gcd(p, q) != 1:
                    continue
                z = (p * q * x // (P * P)) % n
                assert (z - coarse(fine(x, p), q)) % n <= 2
                assert (z - coarse(fine(x, q), p)) % n <= 2
                represented[z] += 1
                first += 1
        assert all(represented[z] <= Az[z] ** 2 for z in represented)
        levels = {a.bit_length() for a in Az.values()}

        # Use all multipliers taking the first fine bin near the
        # selected coarse band, including absent edges at x.
        for lev in levels:
            Z = {z for z in Az if Az[z].bit_length() == lev}
            for x, L in rows.items():
                for q in labels:
                    for p in L:
                        if any((coarse(fine(x, p), q) + j) % n in Z for j in range(3)):
                            assert min(dist(coarse(fine(x, q), p), z) for z in Z) <= 4
                            extra += int(q not in L)
                            tests += 1
    return len(counts), first, tests, extra


def entropy():
    # Compare exponentiated entropies at uniform probabilities.
    # X is the row, Y the first bin. P,Q,S are iid given X.
    # E[A] below abbreviates exp(-n H(A)) times n**n.
    tests = gaps = 0
    for k in range(2, 10):
        for _ in range(20):
            d = rng.randrange(2, 4)
            labels = {x: rng.sample(range(4, 8), d) for x in range(k)}
            data = [
                (x, x * p // 4 % 5, p, q, s)
                for x in labels
                for p, q, s in product(labels[x], repeat=3)
            ]
            n = len(data)

            def E(*indices, data=data):
                return prod(
                    v**v
                    for v in Counter(
                        tuple(z[i] for i in indices) for z in data
                    ).values()
                )

            # H(P|Q,S) ≥ H(P|Y,Q,S) and its lower bound from
            # H(X,P,Q,S) − H(Y) − 2H(Q|Y) − H(X|Y,P).
            lower_lhs = E(0, 2, 3, 4) * E(1) * E(1, 2)
            lower_rhs = E(1, 3) ** 2 * E(0, 1, 2)
            assert E(2, 3, 4) * E(1, 3, 4) <= E(1, 2, 3, 4) * E(3, 4)

            # The full joint entropy is at least three times
            # the entropy of any one label given the two others.
            assert E(1, 3, 4) * lower_lhs >= lower_rhs * E(1, 2, 3, 4)
            assert n**n * E(2, 3, 4) ** 2 >= E(3, 4) ** 3
            gaps += int(E(3, 4) * lower_lhs > lower_rhs * E(2, 3, 4))
            tests += 1
    return tests, gaps


def assignments():
    # A bin about a/d of radius U/X covers x/X iff
    # the cyclic distance of d*x to zero is at most d*U.
    def norm(x, n):
        return min(x % n, -x % n)

    compressed = lifted = reduced = unique = 0
    for X in (211, 257, 303):
        for R in range(2, 6):
            for r in range(R, 2 * R):
                for t in range(X):
                    for e in (-R, 0, R):
                        tau = (r * t + e) % X
                        for d in range(1, 8):
                            for U in range(1, 4):
                                if norm(d * tau, X) > R * d * U:
                                    continue
                                assert norm(d * r * t, X) <= 2 * r * d * U
                                compressed += 1
        for P in range(3, 7):
            for y in range(X * P):
                for d in range(1, 8):
                    for U in (1, 3):
                        if norm(d * y, X * P) > d * U:
                            continue
                        for g in range(1, 4):
                            for i in range(g):
                                # t=(P-1)u+i/g with u=y/(XP).
                                num = (P - 1) * g * y + i * X * P
                                assert norm(d * g * num, g * X * P) <= d * g * g * P * U
                                lifted += 1
        for U in (1, 2, 3):
            points = {}
            for d in range(1, 22):
                for t in range(X):
                    if norm(d * t, X) > d * U:
                        continue
                    a = (2 * d * t + X) // (2 * X)
                    q = d // gcd(a, d)
                    assert norm(q * t, X) <= q * U
                    reduced += 1
                    if 2 * U * d * d < X:
                        assert points.setdefault(t, q) == q
                        unique += 1
    return compressed, lifted, reduced, unique


if __name__ == "__main__":

    def add(values):
        return tuple(map(sum, zip(*values, strict=True)))

    print("Projection systems and classes", add(projections(P) for P in range(2, 6)))
    print(
        "Fibers, first pairs, completed and extra", add(graph(P) for P in range(4, 7))
    )
    print("Entropy tests and strict gains", *entropy())
    print("Compressed, lifted, reduced and unique denominator cases", *assignments())

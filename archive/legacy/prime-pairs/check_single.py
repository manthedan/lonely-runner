"""Finite checks for the one-cap proof. Standard Python, no third-party modules."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def quotient_cells():
    counts = defaultdict(int)
    for X in range(2, 33):
        for Q in range(2, 13):
            cells = defaultdict(list)
            for d in range(Q, 2 * Q):
                if gcd(X, d) > 1:
                    continue
                for Y in range(1, 2 * X + 1):
                    cells[Y * pow(d, -1, X) % X, Y * Q // (d * X)].append((Y, d))
            for cell in cells.values():
                for (Y1, d1), (Y2, d2) in product(cell, repeat=2):
                    for F0 in divisors(gcd(d1, d2)):
                        r1, r2 = d1 // F0, d2 // F0
                        C = r2 * Y1 - r1 * Y2
                        assert C % X == 0
                        assert abs(C) * F0 * Q < X * d1 * d2
                        assert gcd(r1, X * Y1) == gcd(r1, Y1)
                        assert gcd(r2, X * Y2) == gcd(r2, Y2)
                        counts["pairs"] += 1
                        counts["zero"] += C == 0
                        counts["nontrivial_F"] += F0 > 1
                        counts["common_labels"] += Y1 == Y2 and d1 != d2
                        counts["exact_gcds"] += (
                            gcd(X, Y1 * Y2) * gcd(r1, r2 * Y1) * gcd(r2, Y2) == 1
                        )
    assert min(counts.values()) > 0
    print("Quotient cells", dict(counts))


def recovery():
    counts = defaultdict(int)
    for X in range(2, 31):
        for Q in range(2, 9):
            for Z, b0, e0 in product(range(1, 11), range(Q, 2 * Q), [1, 2, 3]):
                for b, e in product([-b0, b0], [-e0, e0]):
                    residues, bins = set(), set()
                    for d in range(Q, 2 * Q):
                        if gcd(X, d) != 1:
                            continue
                        for a0 in range(Q, 2 * Q):
                            for a in [-a0, a0]:
                                Y, rem = divmod(-a * X - e * d * Z, b)
                                if rem or Y <= 0:
                                    continue
                                residue = (Y * pow(d, -1, X)) % X
                                assert (b * residue + e * Z) % X == 0
                                assert gcd(b, X) <= gcd(e * d, X) * gcd(Z, X)
                                residues.add(residue)
                                bins.add(Y * Q // (d * X))
                                counts["equations"] += 1
                                counts["nonunit_b"] += gcd(b, X) > 1
                    # Y/d lies at distance < 2X/Q from -e Z/b.
                    assert len(residues) <= gcd(b, X)
                    assert len(bins) <= 5
                    counts["settings"] += 1
                    counts["multiple_residues"] += len(residues) > 1
    assert min(counts.values()) > 0
    print("Recovery", dict(counts))


def normalized_pairs():
    cases = 0
    for n in range(1, 4):
        for weights in product([1, 2, 5], repeat=n):
            m = sum(weights)
            P = [[F(w * v, m) for v in weights] for w in weights]
            assert [sum(row) for row in P] == list(weights)
            assert [sum(col) for col in zip(*P)] == list(weights)
            for mask in range(1 << (n * n)):
                covered = [
                    [j for j in range(n) if (mask >> (i * n + j)) & 1] for i in range(n)
                ]
                old = max(sum(weights[j] for j in row) for row in covered)
                paired = sum(P[i][j] for i, row in enumerate(covered) for j in row)
                assert old >= paired
                cases += 1
    print("Normalized pair restrictions", cases)


def exponents():
    # Scale all exponents by H0, using only integer comparisons.
    H0 = 120
    count = 0
    for mu in range(5 * H0 // 2 + 1, 3 * H0 + 1):
        for h in range(1, H0 + 1):
            if mu > H0 + 2 * h:
                continue
            L = 2 * h + H0 - mu
            U = 2 * h - H0
            assert 2 * L < U and H0 - h < U and h - L > H0 // 2
            assert 3 * (mu - H0) >= 4 * mu - 6 * H0
            assert 2 * (mu - H0 - h) + (2 * h - H0) == 2 * mu - 3 * H0
            for t in range(h):
                for r in range(h - t + 1):
                    # Even length 2 with left residual h, right residual r.
                    if 2 * h - t <= H0 + max(0, 2 * h + 2 * r - mu):
                        assert t <= L or t >= U
                    count += 1
            for pi in range(U, h + 1):
                assert h - pi < U
                if h - pi <= L:
                    assert pi >= mu - H0 - h
    print("Divisor exponent windows", count)


if __name__ == "__main__":
    quotient_cells()
    recovery()
    normalized_pairs()
    exponents()

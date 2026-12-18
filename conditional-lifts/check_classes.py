"""Finite tests for unit adjustments and combining disjoint column classes."""

from fractions import Fraction
from itertools import product
from math import gcd


def check_units():
    count = 0
    nonunit = 0
    for X in range(2, 39):
        by_value = [[] for _ in range(X)]
        for Y in range(1, X + 1):
            for B in range(-7, 8):
                if B:
                    by_value[Y * B % X].append((Y, B))
        for pairs in by_value:
            for (Y, B), (Z, C) in product(pairs, repeat=2):
                dY, dB, dZ, dC = (gcd(X, v) for v in (Y, B, Z, C))
                A, D = dY * dB, dZ * dC
                F = gcd(A, D)
                M = X // gcd(X, F)
                if M == 1:
                    continue
                y, z = Y // dY, Z // dZ
                b, c = (A // F) * (B // dB), (D // F) * (C // dC)
                assert gcd(y * z * b * c, M) == 1
                assert (y * b - z * c) % M == 0
                assert Fraction(b, c) == Fraction(B * dY, C * dZ)
                count += 1
                nonunit += M < X
    print("Unit reductions", count, "with modulus loss", nonunit)


def residue(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m


def check_gluing():
    M = 1009 * 1013
    rows = [Fraction(2 * j + 3, j + 1) for j in range(15)]
    cols = [Fraction(5 * j + 2, 3 * j + 1) for j in range(24)]
    assert len({residue(v, M) for v in rows}) == len(rows)
    assert len({residue(v, M) for v in cols}) == len(cols)
    paired = {}
    anchors = {}
    hits = 0
    for c in range(4):
        scale = Fraction(7 * c + 1, c + 3)
        row_lifts = [x / scale for x in rows]
        col_lifts = [x / scale for x in cols]
        assert all(
            residue(x, M) * residue(scale, M) % M == residue(y, M)
            for x, y in zip(row_lifts + col_lifts, rows + cols)
        )
        for j in range(c, len(cols), 4):
            edge = {
                i: col_lifts[j] / row_lifts[i]
                for i in range(len(rows))
                if (2 * i + j) % 5
            }
            for i, k in product(edge, repeat=2):
                r = edge[i] / edge[k]
                assert residue(r, M) == residue(rows[k] / rows[i], M)
                assert 2 * max(abs(r.numerator), r.denominator) ** 2 < M
                if (i, k) in paired:
                    assert paired[i, k] == r
                else:
                    paired[i, k] = r
                anchors.setdefault(i, []).append((k, j, edge[i], edge[k]))
                hits += 1
    for i, triples in anchors.items():
        lift = {}
        for k, j, z, value in triples:
            assert lift.setdefault(j, z) == z
            assert residue(z, M) == residue(cols[j] / rows[i], M)
            assert lift[j] / paired[i, k] == value
    print("Class triples", hits, "anchor choices", len(anchors))


if __name__ == "__main__":
    check_units()
    check_gluing()

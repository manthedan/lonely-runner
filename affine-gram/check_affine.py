"""Exact lifted-center diagnostics. Run under Python 3.10 or later."""

from collections import Counter
from fractions import Fraction
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions for these diagnostics")


def election(W, j, shift, h, b, moving):
    centers = {}
    for v in sorted(W):
        d = h * v * shift
        assert d.denominator == 1
        d = int(d)
        a = h * j * v
        for l in range(h * b * a):
            if (l + d) % h:
                continue
            n = (l + d) // h
            if moving and n % b == 0:
                continue
            if any(u < v and (n * u) % v == 0 for u in W):
                continue
            c = Fraction(l, a)
            assert c not in centers
            centers[c] = (v, n % b, a, l)
    return centers


def preimages(rows, m, p):
    counts = Counter()
    bad = 0
    for c, (v, residue, a, l) in rows.items():
        t = (p * c) % m
        if t in rows and rows[t][0] == v:
            assert rows[t][1] == residue
            assert rows[t][2:] == (a, p * l % (m * a))
            counts[t] += 1
        else:
            bad += 1
    for c, (_, _, a, l) in rows.items():
        predicted = p * int(l % p == 0) if a % p == 0 else 1
        assert counts[c] == predicted
    assert sum(counts.values()) + bad == len(rows)
    return counts, bad


def run():
    singles = tuples = losses = 0
    for moving in (False, True):
        h, b = 2, 8
        m = h * b
        scale = 8 if moving else 1
        W = [scale * d for d in (2, 3, 5, 8, 9, 17, 34)]
        data = [(1, 0), (2, 1), (3, -1), (2, 0)]
        rows = [election(W, j, Fraction(r, h * scale), h, b, moving) for j, r in data]
        for p in (17, 97):
            results = [preimages(row, m, p) for row in rows]
            singles += sum(map(len, rows))
            losses += sum(bad for _, bad in results)
            for k in range(2, 5):
                for block in combinations(range(4), k):
                    common = set.intersection(*(set(rows[i]) for i in block))
                    counts = Counter()
                    failed = 0
                    for c in common:
                        target = (p * c) % m
                        if all(
                            target in rows[i] and rows[i][target][:2] == rows[i][c][:2]
                            for i in block
                        ):
                            counts[target] += 1
                        else:
                            failed += 1
                    assert failed <= sum(results[i][1] for i in block)
                    assert sum(counts.values()) + failed == len(common)
                    for t, count in counts.items():
                        assert all(count <= results[i][0][t] for i in block)
                    tuples += len(common)
    assert singles and tuples and losses
    print(f"{singles} single images, {tuples} tuples, {losses} lost images")


if __name__ == "__main__":
    run()

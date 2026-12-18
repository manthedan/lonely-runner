"""Finite arithmetic and counting checks for deletion of a two-generator box."""

from collections import Counter
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def transfer():
    relations = transfers = fractional = rank_one = 0
    for a, b in product(range(1, 4), repeat=2):
        rows = list(product(range(-a, a + 1), range(-b, b + 1)))
        for u, v in product(range(-5, 6), repeat=2):
            g = gcd(u, v)
            if not g:
                continue
            labels = {r: u * r[0] + v * r[1] for r in rows}
            box = set(labels.values())
            height = max(abs(x) for x in box) // g
            minimum = max(abs(v) * b, abs(u) * a) // g
            assert 2 * minimum >= height
            for (i, j), x in labels.items():
                if not x and (i or j):
                    assert max(abs(i) * b, abs(j) * a) >= minimum
                    assert gcd(i, j) * minimum == max(abs(i) * b, abs(j) * a)
                    relations += 1

            for q in range(2, 8):
                selected = {x: r for r, x in labels.items() if x > 0 and x % q == 0}
                determinants = set()
                for x, y in combinations(selected, 2):
                    i, j = selected[x]
                    k, ell = selected[y]
                    det = abs(i * ell - j * k)
                    if not det:
                        assert max(x, y) // gcd(x, y) <= max(a, b)
                        rank_one += 1
                        continue
                    assert det <= 2 * a * b
                    determinants.add(det)

                for det in determinants:
                    assert (u * det) % q == (v * det) % q == 0
                    uu, vv = u * det // q, v * det // q
                    new_box = {uu * i + vv * j for i, j in rows}
                    for t in range(1, max(box) // q + 3):
                        assert (det * t in new_box) == (q * t in box)
                    transfers += 1
                    fractional += int(det % q != 0)
    assert min(relations, transfers, fractional, rank_one) > 0
    print(
        "Relations, transfers, nonintegral ratios, collinear pairs",
        relations,
        transfers,
        fractional,
        rank_one,
    )


def sampled_lines():
    m = 6
    lines = witnesses = reversed_order = repeated = 0
    for sides in [(19,), (8, 11), (5, 7, 6)]:
        steps = (
            [range(1, 3), range(-3, 3)]
            if len(sides) == 2
            else [range(-2, 3)] * len(sides)
        )
        points = list(product(*(range(length) for length in sides)))
        directions = list(product(*(range(length // (m - 1) + 1) for length in sides)))
        for coeff in product(*steps):
            if not any(coeff):
                continue
            reps = {}
            for point in points:
                value = 100 + sum(i * j for i, j in zip(coeff, point, strict=True))
                if value % 7 != 2:
                    reps[value] = point
            image = {point: value for value, point in reps.items()}
            repeated += int(len(reps) < len(points) // 2)
            counts = Counter()
            for x, y in product(image, directions):
                if not any(y):
                    continue
                lines += 1
                values = [
                    image.get(tuple(a + ell * b for a, b in zip(x, y, strict=True)))
                    for ell in range(m)
                ]
                for i, j in combinations(range(m), 2):
                    k = 2 * j - i
                    if k >= m or None in (values[i], values[j], values[k]):
                        continue
                    r, s, t = values[i], values[j], values[k]
                    assert r != t and r + t == 2 * s
                    if r > t:
                        r, t = t, r
                        first = k
                        reversed_order += 1
                    else:
                        first = i
                    assert all(
                        (q - p) == (j - first) * h
                        for p, q, h in zip(reps[r], reps[s], y, strict=True)
                    )
                    assert (
                        tuple(p - first * h for p, h in zip(reps[r], y, strict=True))
                        == x
                    )
                    counts[r, s, t] += 1
                    witnesses += 1
            assert max(counts.values(), default=0) <= m * (m - 1)
    assert min(lines, witnesses, reversed_order, repeated) > 0
    print(
        "Lines, witnesses, reversed witnesses, thin images",
        lines,
        witnesses,
        reversed_order,
        repeated,
    )


if __name__ == "__main__":
    transfer()
    sampled_lines()

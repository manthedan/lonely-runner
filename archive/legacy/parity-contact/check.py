"""Exact diagnostics for the local comparison, the length sum and the weights."""

from fractions import Fraction
from itertools import combinations, product


def integral(window, segments):
    """Integral of absolute deviation of coverage count from one."""
    left, right = window
    events = []
    for a, b in segments:
        if b <= left or a >= right:
            continue
        events.extend(((max(left, a), 1), (min(right, b), -1)))
    position = left
    count = total = 0
    for point, change in sorted(events):
        total += (point - position) * abs(count - 1)
        count += change
        position = point
    assert count == 0
    return total + right - position


def defect(window, rows):
    assert all(length > 0 and length % 2 == 0 for _, length, _ in rows)
    value = integral(
        window, ((s - length // 2, s + length // 2) for s, length, _ in rows)
    )
    for j in range(2):
        value += integral(
            window, ((s - length, s + length) for s, length, c in rows if c == j)
        )
    return value


def local():
    # L=256, epsilon=1/40. All coordinates and all defects are integral.
    length = 256
    lo, hi = length // 2, length
    window = -length // 2, 5 * length // 4
    cases = small = nonzero = 0
    for near, far, offset, mask in product(
        (2, 16, 30, 32, 34, 64, 128, 224, 254, 256, 258, 288, 512),
        (32, 128, 248, 256, 264, 512),
        range(-16, 17),
        range(8),
    ):
        a = lo + offset
        rows = [
            (0, length, 0),
            (-length, length, mask & 1),
            (a + near // 2, near, (mask >> 1) & 1),
            (a + near + far // 2, far, mask >> 2),
        ]
        value = defect(window, rows)
        cases += 1
        if 40 * value < length:
            small += 1
            nonzero += value > 0
            assert any(
                c == 1
                and 8 * h >= length
                and s + h // 2 >= lo
                and s - h // 2 <= hi
                and 40 * abs(s - h // 2 - lo) <= length
                for s, h, c in rows
            )
    fragments = 0
    for h in range(2, 32, 2):
        for offset in range(-h, 1):
            rows = [(0, length, 0), (-length, length, 1)]
            rows.extend((a + h // 2, h, 1) for a in range(lo + offset, hi + 1, h))
            assert 24 * defect(window, rows) >= length
            fragments += 1
    assert small > nonzero > 0
    return cases, small, nonzero, fragments


def subcovers():
    intervals = list(combinations(range(7), 2))
    values = {(a, b): {x for x in range(2 * a, 2 * b + 1)} for a, b in intervals}
    count = double = 0
    for family in combinations(intervals, 5):
        sets = [values[item] for item in family]
        union = set.union(*sets)
        for item in sets.copy():
            if set().union(*(s for s in sets if s != item)) == union:
                sets.remove(item)
        assert set.union(*sets) == union
        mult = max(sum(x in member for member in sets) for x in union)
        assert mult <= 2
        count += 1
        double += mult == 2
    return count, double


def summed():
    # A periodic tiling across I, with controlled defects near the middle.
    bound, lower = 6400, 2
    inner = 9 * bound // 10
    trials = positive = truncated = 0
    for offset, changed, extra in product(
        range(-5, 6), (8, 14, 16, 156, 158, 160, 162, 164, 202, 6402), (0, 2, 12, 24)
    ):
        rows = [(160 * j, 160, j % 2) for j in range(-43, 44) if j]
        rows.append((offset, changed, 0))
        if extra:
            rows.append((101, extra, 1))
        value = defect((-bound, bound), rows)
        tail = q = total = 0
        for i, (s, length, _) in enumerate(rows):
            left, right = s - length // 2, s + length // 2
            if not 8 * lower <= length <= bound // 32:
                tail += max(0, min(inner, right) - max(-inner, left))
            q += length > bound and left <= bound and right >= -bound
            if abs(s) > bound or not lower <= length <= bound:
                continue
            if any(
                i != j
                and lower <= h <= bound
                and 8 * h >= length
                and 40 * abs(t - s - (length + h) // 2) <= length
                for j, (t, h, _) in enumerate(rows)
            ):
                total += length
        rhs = 2 * inner * (1 - q) - tail - (1 + 7 * 20) * value
        assert total >= rhs
        trials += 1
        positive += rhs > 0
        truncated += tail > 0
    return trials, positive, truncated


def weights():
    d, eps = Fraction(1, 64000), Fraction(1, 2560)
    assert 0 < eps < Fraction(1, 32)
    assert Fraction(9, 10) + Fraction(7, 128) < 1
    assert 1 + Fraction(7, 2) / eps == (6 + 21 / eps) / 6
    assert 16 * 2 * 2 * 4 * 9 == 2304
    assert Fraction(512) / Fraction(2, 3) == 768
    rhs = (6 + 21 / eps + 768) * d + 2304 * eps * (1 + d) ** 2
    lhs = Fraction(9, 5) * Fraction(996, 1000)
    assert rhs < Fraction(176, 100) < lhs
    n = 0
    for length, h in product(range(1, 257), repeat=2):
        if 8 * h >= length:
            assert length * (length + h) <= 9 * length * h
            n += 1
    return n, lhs, rhs


if __name__ == "__main__":
    print("Local tests", *local())
    print("Subcovers", *subcovers())
    print("Length sums", *summed())
    print("Weights", *weights())

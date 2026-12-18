"""Exact tests for the reference displacements and the assignment of spans."""

from collections import Counter
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check_spans():
    # Original half lengths 2r, 2w. The clipping half length is 2L.
    # Expand by 3/2. Centers are 0 and p in increasing order.
    counts = Counter()
    for r, w, cap in product(range(1, 5), repeat=3):
        a, b = min(r, cap), min(w, cap)
        left = 3 * (r - a)
        x = 3 * r
        for p in range(1 + 3 * abs(r - w), 3 * (r + w) + 8):
            y = p - 3 * w
            right = p - 3 * (w - b)
            # Integer t in the span and outside the two near portions.
            if right <= left + 1:
                continue
            if x >= y:
                length = max(0, p - left - 3 * (w - b))
                assert right - left == length
                counts["slow pair"] += right - left - 1
                continue
            for t, shift in product(
                range(left + 1, right), range(-2 * min(a, b), 2 * min(a, b) + 1)
            ):
                u = t + shift
                d = abs(shift)
                if x < u < y:
                    counts["anchor in gap"] += 1
                    continue
                # Orient toward the exit x when u<=x, reverse when u>=y.
                if u <= x:
                    assert -3 * a < t - x <= -shift
                    point, radius, end = t, r, x
                else:
                    assert -shift <= t - y < 3 * b
                    point, radius, end = p - t, w, p - y
                if abs(point - end) <= d:
                    counts["within displacement"] += 1
                    continue
                assert point < end - d
                counts["distant end"] += 1
                # All faster intervals covering that end, at original size.
                for fast in range(1, (d + 1) // 2):
                    assert 2 * fast < d
                    assert fast < min(radius, cap)
                    for center in range(end - 2 * fast, end + 2 * fast + 1):
                        assert 3 * abs(radius - fast) < center < 3 * (radius + fast)
                        assert 3 * (radius - min(radius, cap)) < point < center
                        counts["slow-fast pair"] += 1
    assert all(counts[key] for key in ["slow pair", "slow-fast pair"])
    print("Span and endpoint cases", sorted(counts.items()))


def check_ends():
    # Both orientations combine even when the observation oscillates.
    # Test by lengths in unit cells indexed by their left endpoints.
    checks = 0
    for radius in range(1, 5):
        clip = range(-3 * radius, 3 * radius)
        for shift in range(-2 * radius, 2 * radius + 1):
            d = abs(shift)
            for period in range(1, 5):
                for mask in product((0, 1), repeat=period):
                    right = range(-3 * radius, -shift)
                    left = range(-shift, 3 * radius)

                    def charge(cell, mask=mask, period=period, d=d):
                        return int(
                            mask[cell % period] == 0 or abs(2 * cell + 1) < 2 * d
                        )

                    cost = sum(map(charge, right)) + sum(map(charge, left))
                    removed = sum(
                        mask[cell % period]
                        for cell in clip
                        if abs(2 * cell + 1) > 2 * d
                    )
                    assert cost + removed == len(clip)
                    checks += 1
    print("Terminal cancellations", checks)


def check_reference():
    # Half lengths 1,2,3 with multiplicities 3,2,1, scaled to unit
    # intervals on each side of zero. Condition on absolute-value bin.
    heights = (6, 3, 1)
    total = 2 * sum(heights)
    checks = 0
    for successful_signs in product(range(3), repeat=3):
        hits = [x * y for x, y in zip(heights, successful_signs, strict=True)]
        masses = [*hits, total - sum(hits)]  # Final bin represents failures.
        for k in range(1, 5):
            omitted = Fraction()
            for draw in product(range(4), repeat=k + 1):
                extra = draw[-1]
                if extra == 3 or extra != min(draw):
                    continue
                weight = 1
                for i in draw:
                    weight *= masses[i]
                # Within the first occupied successful bin, every draw
                # is equally likely to be closest by continuity.
                omitted += Fraction(weight, draw.count(extra))
            assert (k + 1) * omitted == total ** (k + 1) - masses[-1] ** (k + 1)
            assert (k + 1) * omitted <= total ** (k + 1)
            checks += 1
    print("Reference displacement laws", checks)


if __name__ == "__main__":
    check_spans()
    check_ends()
    check_reference()

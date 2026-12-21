"""Test weighted repeated-gap detection on finite Farey frames."""

from collections import Counter
from math import gcd


def active_columns(n):
    """Return active k with signed errors, in horizontal units 1/n."""
    for q in range(1, n + 1):
        for r in range(n - q + 1, n + 1):
            if gcd(q, r) != 1 or min(q, r) * 8 < n:
                continue
            denominator = 4 * q * r
            for s in range(5):
                numerator = (-pow(r, -1, q) % q) * 4 * r + s
                active = {}
                for k in range(1, 24 * n + 1):
                    nearest = (k * numerator + denominator // 2) // denominator
                    y = n * (k * numerator - nearest * denominator)
                    if abs(y) < denominator:
                        active[k] = y
                yield active


def mass(mask, x, u):
    """Length inside [x-u,x+u], omitting the common division by u."""
    return sum(mask.get(k, 0) for k in range(x - u, x + u))


def test_block(active, left, right, mask, u):
    xs = [k for k in active if left + u <= k <= right - u]
    atoms = [mass(mask, x, u) for x in xs]
    pairs = Counter()
    for j, x in enumerate(xs):
        for i in range(j):
            z = xs[i]
            if (active[z] < 0) != (active[x] < 0):
                continue
            gap = x - z
            assert active[gap] == active[x] - active[z]
            if atoms[i] and atoms[j]:
                pairs[gap] += atoms[i] * atoms[j]

    if not pairs:
        return 0
    # The left endpoint of one interval attains maximum multiplicity.
    overlap = max(sum(0 <= y - x <= 2 * u for x in xs) for y in xs)
    values = {x: mass(mask, x, 2 * u) for x in range(left, right + 1)}
    for gap in pairs:
        integral = 0
        for t in range(left, right - gap):
            a, b = values[t], values[t + 1]
            c, d = values[t + gap], values[t + gap + 1]
            # Six times the integral of two linear functions on a unit cell.
            integral += (2 * a + b) * c + (a + 2 * b) * d
        assert 6 * 2 * u * pairs[gap] <= overlap * integral
    return len(pairs)


def main():
    blocks = tested = 0
    for n in (4, 6, 8):
        grids = list(active_columns(n))
        for s in (3, 5, 11):
            mask = {k: k % s in {0, 1} for k in range(8 * n, 16 * n)}
            for u in (1, 2, 4):
                for active in grids:
                    for left in (8 * n, 12 * n):
                        tested += test_block(active, left, left + 4 * n, mask, u)
                        blocks += 1
    print("Blocks and weighted correlations", blocks, tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()

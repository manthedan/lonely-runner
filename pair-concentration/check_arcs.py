"""Arc overlaps in exact integer coordinates on the period circle."""

from math import gcd


def overlap(a, b, u, centered):
    left_a = -a if centered else 0
    left_b = u - b if centered else u
    return max(0, min(a, u + b) - max(left_a, left_b))


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    pairs = tests = 0
    for d in range(1, 24):
        for h in range(1, 24):
            g = gcd(d, h)
            lattice = d * h // g
            base = 19
            period = base * lattice
            shifts = []
            for i in range(d):
                for j in range(h):
                    u = (j * (period // h) - i * (period // d)) % period
                    if 2 * u > period:
                        u -= period
                    shifts.append(u)
            assert len(set(shifts)) == lattice
            assert shifts.count(0) == g
            pairs += len(shifts)
            for a0, b0 in ((1, 4), (4, 1), (2, 3), (2, 2), (4, 4)):
                a = a0 * (lattice // d)
                b = b0 * (lattice // h)
                for centered in (False, True):
                    total = sum(overlap(a, b, u, centered) for u in shifts if u)
                    exact = g * sum(
                        overlap(a, b, k * base, centered)
                        for k in range(-lattice, lattice + 1)
                        if k
                    )
                    assert total == exact
                    factor = 2 if centered else 1
                    assert total * period <= d * h * a * b * factor**2
                    central = sum(overlap(a, b, u, centered) for u in shifts if u == 0)
                    assert central == factor * min(a, b) * g
                    assert central * (max(d, h) // g) <= factor * 4 * lattice
                    tests += 1
    print("arcs", pairs, "center pairs", tests, "grid and overlap tests")


if __name__ == "__main__":
    run()

"""Slow levels and transported time windows, using exact rational arithmetic."""

from fractions import Fraction
from math import gcd


def marked_bin(h, c):
    left = (h + 3 * c) % 9 - 5
    return (left, left + (2 * h + c) % 4 + 1)


def time_changes():
    checks = hits = shifts = 0
    for p, level in ((2, 3), (3, 4), (5, 6)):
        for i in (1, 2):
            q = p**i
            for j in (1, 2):
                for b in (3, 4):
                    for factor in (1, 2, 7):
                        h = level * p ** (b + 2) * factor
                        v = h // p**j
                        for r in range(q):
                            if not r % p:
                                continue
                            shift = Fraction(r, p**b)
                            added = v * shift
                            assert added.denominator == 1
                            assert not added % level
                            for n in range(-level, level * 2):
                                for off in range(-6, 7):
                                    # The real displacement coordinate uses NB=11.
                                    u = Fraction(n, q * v) + Fraction(
                                        off * p**j, 11 * q
                                    )
                                    t = q * u + shift
                                    m = n + int(added)
                                    before = Fraction(11 * q, p**j) * (
                                        u - Fraction(n, q * v)
                                    )
                                    after = Fraction(11, p**j) * (t - Fraction(m, v))
                                    assert before == after == off
                                    assert n % level == m % level
                                    a, z = marked_bin(h, n % level)
                                    c, y = marked_bin(h, m % level)
                                    assert (a <= before < z) == (c <= after < y)
                                    hits += a <= before < z
                                    checks += 1
                            for a in range(b + 3):
                                for k in range(6):
                                    assert (h * k // p**a) % level == 0
                                    shifts += 1
    print(
        "dilated coordinates", checks, "marked acceptances", hits, "high shifts", shifts
    )


def cluster_marks():
    tests = shared = 0
    for d in range(1, 6):
        period = d**2
        labels = list(range(1, 15))
        for v in labels:
            for n in range(period * v):
                g = gcd(n, v)
                den = v // g
                reduced = (n // g) % period
                recovered = {
                    (w, ((w // den) * reduced) % period) for w in labels if w % den == 0
                }
                actual = {
                    (w, (w * n // v) % period) for w in labels if (w * n) % v == 0
                }
                assert recovered == actual
                assert all(
                    x % period == (w // den) * reduced % period for w, x in actual
                )
                tests += 1
                shared += len(actual) > 1
                # Change the two compact quotient coordinates by the same lift.
                for k in (-1, 0, 2):
                    beta = k + d * 7
                    z = Fraction(n, d * v) + k
                    residue = d * v * (beta - z)
                    assert residue.denominator == 1
                    assert residue % period == -n % period
    print("marked centers", tests, "with several witnesses", shared)


if __name__ == "__main__":
    time_changes()
    cluster_marks()

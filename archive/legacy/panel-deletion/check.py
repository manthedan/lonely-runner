"""Finite checks for removal by local divisibility frequencies."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm


def outside_part(n: int, modulus: int) -> int:
    """Return the part of n supported outside the primes in modulus."""
    while (common := gcd(n, modulus)) > 1:
        n //= common
    return n


def check_reduced_residue() -> int:
    checked = 0
    for period in (1, 2, 3, 6):
        for modulus in (1, 2, 3, 5, 6, 10):
            for speed in range(modulus, 31, modulus):
                for n in range(period * speed):
                    g0 = outside_part(gcd(n, speed), modulus)
                    for shift in range(modulus):
                        m = n + period * shift * (speed // modulus)
                        h0 = outside_part(gcd(m, speed), modulus)
                        assert g0 == h0
                        assert (n // g0 - m // h0) % period == 0
                        checked += 1
    return checked


def check_simultaneous_marks() -> int:
    checked = 0
    for period in (1, 3, 4, 6, 8):
        for speed in range(1, 25):
            for n in range(-speed, 2 * speed):
                g = gcd(n, speed)
                b = speed // g
                residue = (n // g) % period
                for w in range(1, 25):
                    m, r = divmod(w * n, speed)
                    assert (r == 0) == (w % b == 0)
                    if not r:
                        assert (-m) % period == (-(w // b) * residue) % period
                    checked += 1
    return checked


def valuation(n: int, p: int) -> int:
    assert n > 0
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def check_pairs() -> tuple[int, int]:
    checked = 0
    matching = 0
    for p in (2, 3):
        for v, w in product(range(1, 15), repeat=2):
            base = min(valuation(v, p), valuation(w, p))
            u, u1 = v // p**base, w // p**base
            width = max(valuation(u, p), valuation(u1, p))
            # Observe a time interval of length 1/5 in the T coordinate.
            scale = lcm(v, w)
            for d, k in product((1, p), (1, 2)):
                period = d * p ** (k + 2 * width)
                modulus = p ** (k + valuation(d, p) + width)
                by_difference: dict[int, int] = {}
                # One unit of period. All other units are simultaneous translates.
                for n in range(v):
                    for m in range(-w, 2 * w):
                        det = (w * n - v * m) // gcd(v, w)
                        if not det or 5 * abs(det) > scale:
                            continue
                        checked += 1
                        observed = u1 * (n % period) - u * (m % period)
                        if observed % modulus:
                            continue
                        assert det % p**k == 0
                        by_difference[det] = by_difference.get(det, 0) + 1
                        matching += 1
                assert len(by_difference) * 5 * p**k <= 2 * scale
                assert all(count == gcd(v, w) for count in by_difference.values())
                # Exact intersection lengths on the period, counting translates.
                integral = sum(
                    count * (Fraction(1, 5) - Fraction(abs(det), scale))
                    for det, count in by_difference.items()
                )
                assert integral <= Fraction(2 * v * w, 25 * p**k)
    return checked, matching


def check_deletion() -> int:
    speeds = range(1, 9)
    size = len(speeds)
    length = size * lcm(*speeds)
    intervals: dict[int, list[tuple[int, int]]] = {}
    for v in speeds:
        radius = length // (size * v)
        intervals[v] = []
        for n in range(v):
            center = n * length // v
            start = (center - radius) % length
            bits = ((1 << (2 * radius)) - 1) << start
            bits = (bits & ((1 << length) - 1)) | (bits >> length)
            intervals[v].append((center, bits))

    def election(colors: tuple[int, ...], remove: bool) -> tuple[int, int, int, int]:
        seen: set[int] = set()
        mass = coverage = retained = removed_mass = 0
        for v, color in zip(speeds, colors):
            if color == 2 and remove:
                continue
            for center, bits in intervals[v]:
                if center in seen:
                    continue
                seen.add(center)
                mass += bits.bit_count()
                coverage |= bits
                if color == 0:
                    retained |= bits
                elif color == 2:
                    removed_mass += bits.bit_count()
        return mass, coverage, retained, removed_mass

    checked = 0
    # Colors 0, 1, 2 denote L, H \ U and U respectively.
    for colors in product(range(3), repeat=size):
        mass, coverage, retained, budget = election(colors, False)
        new_mass, new_coverage, new_retained, _ = election(colors, True)
        assert 0 <= mass - new_mass <= budget
        assert (coverage ^ new_coverage).bit_count() <= budget
        assert (retained ^ new_retained).bit_count() <= budget
        assert coverage | new_coverage == coverage
        assert retained | new_retained == new_retained
        checked += 1
    return checked


if __name__ == "__main__":
    print("Projected residue shifts", check_reduced_residue())
    print("Marks at shared centers", check_simultaneous_marks())
    print("Distinct pairs and matching pairs", check_pairs())
    print("Deletion partitions", check_deletion())

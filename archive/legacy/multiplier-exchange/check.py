"""Finite identities for prime exchanges between the two sparse positions."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, prod

PRIMES = (2, 3, 5)
MODULUS = prod(PRIMES)


def subsets(items):
    return [
        frozenset(x for x, keep in zip(items, bits) if keep)
        for bits in product((0, 1), repeat=len(items))
    ]


def check_substitution():
    count = 0
    for b in (2, 3):
        for chosen in subsets(range(1, 10)):
            winners = {}
            for d in sorted(chosen):
                for n in range(b * d):
                    winners.setdefault(Fraction(n, b * d), d)
            for center, actual in winners.items():
                primitive = (b * center).denominator
                multiple = min(a for a in range(1, 10) if a * primitive in chosen)
                assert actual == primitive * multiple
                time = center + Fraction(7, 111)
                assert (
                    b * primitive * (time - center)
                    == b * actual * (time - center) / multiple
                )
                count += 1
    return count


def unit_ratio(x, p):
    return x.numerator % p != 0 and x.denominator % p != 0


def state(d, first, second, v, marker):
    x = v * first[1] - first[0] * marker
    y = v * second[1] - second[0] * marker
    a, assigned = set(), set()
    for p in PRIMES:
        assert gcd(p, v) == 1
        assert sum(z % p == 0 for z in (d, x, y)) <= 1
        assert all(z % (p * p) != 0 for z in (d, x, y))
        if d % p == 0:
            a.add(p)
        if y % p == 0:
            assigned.add(p)
    return frozenset(a | assigned), frozenset(assigned)


def election(w, n):
    others = (1, 2, 3, 7, 8, 10, 11)
    return all(n * h % w for h in others if h < w)


def finite_table(w, outside):
    outside_gcd = gcd(w, outside)
    for p in PRIMES:
        while outside_gcd % p == 0:
            outside_gcd //= p
    return {s: election(w, outside_gcd * prod(s)) for s in subsets(PRIMES)}


def coupling(omega, table):
    """A bistochastic transition within each fiber of the bit."""
    cases = subsets(omega)
    columns = defaultdict(Fraction)
    result = {}
    for s in cases:
        same = [t for t in cases if table[s] == table[t]]
        row = {t: Fraction(1, len(same)) for t in same}
        assert sum(row.values()) == 1
        result[s] = row
        for t, mass in row.items():
            columns[t] += mass
    assert all(columns[s] == 1 for s in cases)
    return result


def integral(number):
    assert number.denominator == 1
    return number.numerator


def check_transport():
    count = retained = 0
    for v, marker in product((7, 11), (7, 14, 21)):
        # Keep the congruence 7 | marker.
        level = MODULUS**3
        r0 = 7 * (marker // 7 * pow(v, -1, level) % level)
        time = Fraction(17, 23)
        for omega, w, b in product(
            subsets(PRIMES), (2, 6, 8, 15, 22, 30, 35, 90), (1, 2, 5)
        ):
            table = finite_table(w, 11 - w * r0)
            transition = coupling(omega, table)
            for assigned in subsets(omega):
                d = prod(omega - assigned)
                first = b * d, b * d * r0 + 1
                second = w, w * r0 + 11 * prod(assigned)
                assert state(d, first, second, v, marker) == (omega, assigned)
                assert election(*second) == table[assigned]
                for target in transition[assigned]:
                    ratio = Fraction(prod(target), prod(assigned))
                    if ratio <= 1:
                        continue
                    assert unit_ratio(ratio, 7)
                    new_time = r0 + ratio * (time - r0)
                    new_marker = integral(v * r0 + ratio * (marker - v * r0))
                    new_d = integral(d / ratio)
                    new_first = b * new_d, first[1] + b * (new_d - d) * r0
                    new_second = w, integral(w * r0 + ratio * (second[1] - w * r0))
                    assert new_marker % 7 == 0
                    assert state(new_d, new_first, new_second, v, new_marker) == (
                        omega,
                        target,
                    )
                    assert gcd(new_d, new_first[1]) == 1
                    assert finite_table(*new_second) == table
                    assert election(*new_second) == election(*second)
                    assert v * new_time - new_marker == ratio * (v * time - marker)
                    for (old_w, n), (new_w, n1), factor in (
                        (first, new_first, 1),
                        (second, new_second, ratio),
                    ):
                        assert new_w * new_time - n1 == factor * (old_w * time - n)
                        assert Fraction(n1, new_w) == r0 + ratio * (
                            Fraction(n, old_w) - r0
                        )
                    count += 1
                    retained += election(*second)
    assert 0 < retained < count
    return count, retained


def check_conditioning():
    """The shifted valuation table remains independent of the marker shift."""
    count = 0
    for w in (6, 8, 15, 22, 30, 35, 90, 110):
        reference = None
        for shift in range(MODULUS):
            totals = defaultdict(int)
            for n in range(MODULUS**2):
                y = n - w * shift
                if any(y % (p * p) == 0 for p in PRIMES):
                    continue
                assigned = frozenset(p for p in PRIMES if y % p == 0)
                outside = gcd(w, 11)
                actual = election(w, gcd(n, MODULUS**2) * outside)
                forced = election(w, prod(assigned) * outside)
                assert actual == forced
                totals[actual, assigned] += 1
                count += 1
            if reference is None:
                reference = totals
            assert reference == totals
    return count


if __name__ == "__main__":
    print("primitive substitutions", check_substitution())
    print("state exchanges, including retained", *check_transport())
    print("conditional residue cases", check_conditioning())

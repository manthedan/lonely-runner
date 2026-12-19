"""Shared tuple compatibility tests over small common periods."""

from collections import Counter
from fractions import Fraction
from math import gcd, prod
from random import Random

PRIMES = (3, 5, 7, 11)
T = 2 * prod(PRIMES)


def run_case(rows, tally):
    speeds = [a for a, _, _ in rows]
    g = gcd(*speeds)
    scale = max(speeds)

    def allowed(row, numerator):
        _, d, excluded = row
        return (numerator + d) % 2 == 1 and gcd(numerator + d, excluded) == 1

    def vector(c):
        return [c * (a // g) for a in speeds]

    candidates = [
        (c, vector(c))
        for c in range(T * g)
        if all(allowed(row, l) for row, l in zip(rows, vector(c)))
    ]
    normalizer = scale * T
    mass = Fraction(len(candidates), normalizer)
    bessel = Fraction(0)
    row_bessel = [Fraction(0) for _ in rows]
    for p in PRIMES:
        losses = []
        for i, row in enumerate(rows):
            a, d, excluded = row
            assert d % excluded == 0
            valid = a // excluded * sum(allowed(row, l) for l in range(2 * excluded))
            success = (
                a // excluded * sum(allowed(row, p * l) for l in range(2 * excluded))
            )
            delta = Fraction(valid - success, 2 * a * p)
            assert delta >= 0
            losses.append(delta)
            row_bessel[i] += p * delta * delta
        first = sum(ls[0] % p == 0 for _, ls in candidates)
        usable = sum(all(l % p == 0 for l in ls) for _, ls in candidates)
        survived = sum(
            all(allowed(row, l * p) for row, l in zip(rows, ls)) for _, ls in candidates
        )
        assert survived == p * usable
        gap = Fraction(first, normalizer) - mass / p
        bessel += p * gap * gap
        assert Fraction(usable, normalizer) >= mass / p - sum(losses)
        assert Fraction(first - usable, normalizer) <= abs(gap) + sum(losses)
        tally["incompatible incidences"] += first - usable
        tally["usable incidences"] += usable
        tally["comparison primes"] += 1
    assert bessel <= 1 and all(x <= 1 for x in row_bessel)
    for c, ls in candidates:
        assert all(l == c * a // g for l, a in zip(ls, speeds))
        designated = next((p for p in PRIMES if all(l % p == 0 for l in ls)), None)
        decodings = []
        for p in PRIMES:
            if any(l % p != 0 for l in ls):
                continue
            preimage = [l // p for l in ls]
            assert all(allowed(row, l) for row, l in zip(rows, preimage))
            if not any(all(l % r == 0 for l in preimage) for r in PRIMES if r < p):
                decodings.append(p)
        assert decodings == ([] if designated is None else [designated])
        tally["assigned tuples"] += int(designated is not None)
        tally["tuple tests"] += 1


def main():
    rng = Random(20261220)
    tally = Counter()
    for _ in range(32):
        base = rng.choice([1, 2, 3, 4, 5])
        rows = []
        for _ in range(rng.randint(2, 4)):
            odd = rng.choice([1, 3, 5, 7, 9, 11, 15, 21, 25, 33, 35])
            power = rng.randrange(4)
            a = base * odd * (2**power)
            odd_part = a // (a & -a)
            excluded = rng.choice([1, 1, odd_part])
            # d/a has 2-power denominator and d has parity opposite a/base.
            d = odd_part * (int(power > 0) + 2 * rng.randrange(3))
            rows.append((a, d, excluded))
        run_case(rows, tally)
    assert tally["incompatible incidences"] > 0 and tally["assigned tuples"] > 0
    for key in sorted(tally):
        print(f"{key}: {tally[key]:,}")


if __name__ == "__main__":
    main()

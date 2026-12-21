"""Finite identities for the sparse pair estimates. Only the standard library is needed."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd

PRIMES = (2, 3, 5, 7)


def valuation(number, prime):
    assert number != 0
    exponent = 0
    while number % prime == 0:
        exponent += 1
        number //= prime
    return exponent


def magnitudes(prime, max_power):
    return tuple(
        unit * prime**power for unit in (1, prime + 1) for power in range(max_power + 1)
    )


def check_determinants():
    count = 0
    for prime in PRIMES:
        # The congruence test alone only requires a level prime to p.
        level = prime + 1
        choices = magnitudes(prime, 4)
        for v, w in product(choices, repeat=2):
            if v == w:
                continue
            common = gcd(v, w)
            beta = valuation(common, prime)
            for m, n in product(range(prime), repeat=2):
                reduced = (v // common) * n - (w // common) * m
                shifts = []
                for u in range(prime):
                    mv = m - level * u * (v // prime**beta)
                    nw = n - level * u * (w // prime**beta)
                    if mv % prime == 0 and nw % prime == 0:
                        assert (v // common) * (nw // prime) - (w // common) * (
                            mv // prime
                        ) == reduced // prime
                        shifts.append(u)
                assert len(shifts) == int(reduced % prime == 0)
                count += 1
    return count


def check_inverse_branches():
    """Test the lifted numerators in Mixed §4 with a negative structural row."""
    count = branches = 0
    for p in PRIMES:
        level = p - 1
        period = p * level
        choices = magnitudes(p, 3)
        for v, magnitude in product(choices, repeat=2):
            if v == magnitude:
                continue
            x = -magnitude
            common = gcd(v, x)
            a, b = v // common, x // common
            scale = p ** valuation(common, p)
            for m, n in product(range(-p, p + 1), repeat=2):
                target = a * n - b * m
                eligible = 0
                for u in range(p):
                    dv, dx = (level * u * s // scale for s in (v, x))
                    if (m - dv) % p or (n - dx) % p:
                        continue
                    eligible += 1
                    lifts = set()
                    for j in range(p):
                        mv, rx = divmod(m - dv + j * period * v, p)
                        nx, ry = divmod(n - dx + j * period * x, p)
                        assert rx == ry == 0
                        assert (mv - m) % level == (nx - n) % level == 0
                        assert p * (a * nx - b * mv) == target
                        assert p * mv + dv - j * period * v == m
                        assert p * nx + dx - j * period * x == n
                        lifts.add((mv % (period * v), nx % (period * magnitude)))
                        branches += 1
                    assert len(lifts) == p
                assert eligible == int(target % p == 0)
                count += 1
    return count, branches


def check_masks():
    count = 0
    for labels in (
        (3, 5, 6, 25, 30, 75, 150),
        (4, 6, 9, 12, 36, 72, 108),
        (1, 2, 3, 4, 12, 24),
    ):
        for v in labels:

            def retain(m, v=v, labels=labels):
                return int(not any(w < v and w * m % v == 0 for w in labels))

            crt_loss = Fraction()
            harmonic = Fraction()
            for p in PRIMES:
                delta = Fraction(sum(retain(m) - retain(p * m) for m in range(v)), v)
                assert delta >= 0
                if v % p:
                    assert delta == 0
                else:
                    assert delta == Fraction(
                        sum(retain(m) * (1 - p * (m % p == 0)) for m in range(v)), v
                    )
                crt_loss += delta / p
                harmonic += Fraction(1, p)
                for beta in range(valuation(v, p) + 1):
                    discrepancy = Fraction(
                        sum(
                            abs(
                                retain(m) - retain(p * m + (p - 1) * u * (v // p**beta))
                            )
                            for m in range(v)
                            for u in range(p)
                        ),
                        v * p,
                    )
                    assert discrepancy <= delta + Fraction(2, p)
                    count += 1
            assert crt_loss**2 <= harmonic
    return count


def check_sorting():
    """Test the pair-dependent threshold against one fixed sorted order."""
    count = 0
    for p in PRIMES:
        labels = magnitudes(p, 3)
        orders = {s: valuation(s, p) for s in labels}
        for size in range(2, len(labels) + 1):
            for hits in combinations(labels, size):
                ordered = sorted(hits, key=lambda s: (-orders[s], s))
                for v, w in combinations(hits, 2):
                    beta = min(orders[v], orders[w])
                    required = {s for s in hits if orders[s] >= beta}
                    assert required == set(ordered[: len(required)])
                    for u in range(p):
                        # Integrality of the extra translation in the target numerator.
                        raw = {s for s in hits if (p - 1) * u * s % p**beta == 0}
                        assert required <= raw
                        assert {v, w} <= set(ordered[: len(raw)])
                    count += 1
    return count


def check_departures():
    count = 0
    for common, departing, arriving, first, second in product(range(7), repeat=5):
        total = common + departing
        if total + first >= 1 and common + arriving + second >= 1:
            assert departing <= total - 1 + first + departing * (arriving + second)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are enabled.")
    print("determinant cases", check_determinants())
    signed, branches = check_inverse_branches()
    print("signed congruence cases", signed)
    print("inverse branches", branches)
    print("winner mask cases", check_masks())
    print("valuation sorting cases", check_sorting())
    print("two-window cases", check_departures())

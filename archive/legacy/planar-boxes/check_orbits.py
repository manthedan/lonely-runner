"""Arithmetic checks for the regular arcs, using integers only."""

from collections import Counter
from itertools import product
from math import gcd


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    sign = 1
    for d in range(2, n + 1):
        if n % d == 0:
            n //= d
            if n % d == 0:
                return 0
            sign = -sign
    return sign


def ramanujan(q, n):
    return sum(d * mobius(q // d) for d in divisors(gcd(q, n)))


def units(q):
    return [a for a in range(q) if gcd(a, q) == 1]


def check_unit_lifts():
    # Möbius-expand the fiber of the unit group over 1 modulo l.
    # Group all phases by their exponents modulo q. Each progression
    # is a translate of a subgroup, with amplitude its size or zero.
    cases = 0
    for q in range(1, 61):
        for l in divisors(q):
            fiber = [a for a in units(q) if (a - 1) % l == 0]
            assert len(fiber) * len(units(l)) == len(units(q))
            for n in range(q):
                direct = Counter((n * a) % q for a in fiber)
                expansion = Counter()
                amplitude = 0
                for d in divisors(q):
                    if gcd(l, d) != 1 or not mobius(d):
                        continue
                    size = q // (d * l)
                    start = 1 - l * pow(l, -1, d)
                    assert start % d == 0 and (start - 1) % l == 0
                    for j in range(size):
                        expansion[n * (start + j * d * l) % q] += mobius(d)
                    if n % size == 0:
                        amplitude += size
                assert direct == expansion
                assert amplitude <= sum(divisors(gcd(q // l, n)))
                cases += 1
    print(f"subgroup phase expansions {cases}")


def check_operator():
    # The Gram matrix of the modulated unit actions is a convolution.
    # Check its Ramanujan row and the row-sum bound used in the proof.
    groups = rows = 0
    for l in range(1, 65):
        group = units(l)
        ram = [ramanujan(l, r) for r in range(l)]
        for s in range(-6, 7):
            gram = []
            for a in group:
                # Grouping pairs by their ratio must give exactly a
                # Ramanujan phase list, preserving multiplicities.
                phases = sorted((s * (a * u % l - u)) % l for u in group)
                n = s * (a - 1) % l
                assert phases == sorted(n * u % l for u in group)
                gram.append(ram[n])
                rows += 1
            assert sum(abs(v) for v in gram) <= l * len(divisors(l)) * gcd(l, s)
            groups += 1
    print(f"unit operators {groups}, Gram entries {rows}")


def check_nonzero_offsets():
    # Verify additive orthogonality after reduction to least denominators.
    rows = [
        (x, y, (17 * x - 3 * y) % 13 - 6)
        for x, y in product(range(-4, 5), range(-5, 6))
        if x * y
    ]
    tests = orbits = 0
    for q in range(1, 23):
        ds = divisors(q)
        ram = {d: [ramanujan(d, n) for n in range(d)] for d in ds}
        targets = Counter()
        for a, b in product(range(q), repeat=2):
            if gcd(a, b, q) != 1:
                continue
            targets[(10 * a - 14 * b) % q] += 1
            counts = Counter()
            for x, y, weight in rows:
                counts[(x * a + y * b) % q] += weight
            for s in (-3, -1, 0, 1, 4):
                total = sum(
                    val * ram[d][(k - s) % d] for d in ds for k, val in counts.items()
                )
                assert total == q * counts[s % q]
                tests += 1
        for d in ds:
            full = sum(
                (10 * a - 14 * b) % d == 0 for a, b in product(range(q), repeat=2)
            )
            assert full == q * q * gcd(d, 2) // d
            assert sum(v for n, v in targets.items() if n % d == 0) <= full
            orbits += 1
    print(f"offset identities {tests}, target divisibilities {orbits}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check_unit_lifts()
    check_operator()
    check_nonzero_offsets()
